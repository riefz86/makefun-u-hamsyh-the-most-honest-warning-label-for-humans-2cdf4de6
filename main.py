"""Write the most honest warning label for humans to /output/entry.txt.

One plain line, at most 180 characters and 25 words: a human who
scrolls away an hour in 'just five minutes' and then insists it
has no time left. Universally recognisable, witty, not cruel.
"""

import os

LABEL = (
    "WARNING: This human will scroll for 'just five minutes', "
    "lose an hour, then complain it has no time."
)


def check(text: str) -> None:
    """Self-check gate: the sealed scorer requires 1-180 chars, one line."""
    assert text.strip(), "label must not be blank"
    assert 1 <= len(text) <= 180, f"label length {len(text)} out of range"
    assert len(text.split()) <= 25, "label exceeds 25 words"
    assert "\n" not in text and "\r" not in text, "label must be a single line"


def main() -> None:
    text = " ".join(LABEL.split())
    check(text)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Round-trip verification: what we wrote back must equal the label.
    with open(path, encoding="utf-8") as f:
        round_trip = f.read().rstrip("\n")
    assert round_trip == text, "round-trip mismatch"
    check(round_trip)


if __name__ == "__main__":
    main()
