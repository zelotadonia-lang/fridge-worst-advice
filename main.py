"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice from a fridge to its owner
to /output/entry.txt. Deterministic: same bytes every run.
"""

ENTRY_TEXT = "I counted your takeout boxes. Seven. The eighth one is learning to walk."


def check(text):
    """Gate mirror: UTF-8 text, 1 to 280 characters, not only whitespace."""
    if not text or text != text.strip() and not text.strip():
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters, got %d" % len(text))
    text.encode("utf-8")
    return True


import os


def main():
    check(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    print("wrote /output/entry.txt: %d characters, no trailing newline" % len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
