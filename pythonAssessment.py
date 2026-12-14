import re
import sys
from collections import Counter

DEFAULT_FILE = "news_article.txt"
DEFAULT_WORD = "the"

# A word is a run of letters/digits, optionally joined by apostrophes or
# hyphens, so "don't" and "well-known" each count as one word.
WORD_PATTERN = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*")


def get_words(text):
    """Return the words in the text, lowercased and without punctuation."""
    return WORD_PATTERN.findall(text.lower())


def count_specific_word(text, search_word):
    """Count whole-word, case-insensitive matches of search_word."""
    target = search_word.strip().lower()
    count = 0
    for word in get_words(text):
        if word == target:
            count += 1
    return count


def identify_most_common_word(text):
    """Return the most common word, or None if there are no words.

    If several words tie, the one that appears first is returned.
    """
    words = get_words(text)
    if not words:
        return None
    else:
        return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text):
    """Return the average word length, counting only letters and digits."""
    words = get_words(text)
    if not words:
        return 0.0

    total_length = 0
    for word in words:
        total_length += sum(1 for character in word if character.isalnum())
    return total_length / len(words)


def count_paragraphs(text):
    """Count blocks of text separated by empty lines. Empty text returns 1."""
    lines = text.splitlines()
    count = 0
    index = 0
    in_paragraph = False

    while index < len(lines):
        if lines[index].strip():
            if not in_paragraph:
                count += 1
                in_paragraph = True
        else:
            in_paragraph = False
        index += 1

    return max(count, 1)


def count_sentences(text):
    """Count sentences ending in . ! or ? Empty text returns 1."""
    # Split only where the punctuation is followed by a space, a closing
    # quote/bracket or the end of the text, so "3.5" is not split.
    parts = re.split(r"""[.!?]+(?=\s|$|["'”’)\]])""", text)
    sentences = [part for part in parts if get_words(part)]
    return max(len(sentences), 1)


def read_article(path):
    """Read and return the contents of a UTF-8 text file."""
    with open(path, encoding="utf-8-sig") as file:
        return file.read()


def main():
    """Read the article and display the results of each analysis."""
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_FILE
    search_word = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_WORD

    try:
        text = read_article(path)
    except FileNotFoundError:
        print(f"Could not find '{path}'. Put the article in that file and try again.")
        return

    print(f"Occurrences of '{search_word}': {count_specific_word(text, search_word)}")
    print(f"Most common word: {identify_most_common_word(text)}")
    print(f"Average word length: {calculate_average_word_length(text):.2f}")
    print(f"Number of paragraphs: {count_paragraphs(text)}")
    print(f"Number of sentences: {count_sentences(text)}")


if __name__ == "__main__":
    main()