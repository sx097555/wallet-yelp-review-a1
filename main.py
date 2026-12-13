"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet rates its owner, Yelp-style, in a single line:
one star, a 2:13 a.m. impulse buy, forgotten free trials still
billing, 11 cents left — and a closing verdict only a wallet
that gets sat on all day could deliver.
"""

import os

LINE = (
    "★☆☆☆☆ Said 'just looking' at 2:13 a.m., left with a $79 LED toilet "
    "light, three forgotten free trials still billing me, and 11 cents "
    "to my name — would not be sat on again."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 199, f"entry is {len(LINE)} chars, limit is 199"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
