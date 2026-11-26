"""Writes one funny 3AM git commit message to /output/entry.txt."""

import os

PART_A = "fix: the bug wrote this commit message. "
PART_B = "it says everything is fine now. do not believe it"

TEXT = PART_A + PART_B


def main() -> None:
    text = TEXT
    if not 1 <= len(text) <= 139:
        raise ValueError("entry must be 1 to 139 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
