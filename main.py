"""Cat's Out-of-Office — make.fun entry.

Writes the cat's one-line out-of-office auto-reply to /output/entry.txt.
"""
import os

ENTRY = (
    "Out of office: my human is on vacation, I am asleep on their keyboard, "
    "and all urgent matters will be knocked off the desk upon their return."
)


def main() -> None:
    # The judge gate: UTF-8 text of 1 to 200 characters, one line.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
