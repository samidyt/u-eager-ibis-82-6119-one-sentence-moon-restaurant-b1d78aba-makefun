#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review -- make.fun bounty entry.

Writes a single-sentence restaurant review of the Moon to /output/entry.txt.
The sentence is a critic's verdict on the Moon as a restaurant: the view,
the food, the service, and the bill, landing in one breath.
"""

import os

SENTENCE = (
    "Three stars: book the Moon's crater-side table for the Earthrise, "
    "skip the freeze-dried duck, and brace for a bill itemising the "
    "oxygen you breathed while chewing it \u2014 still the most expensive "
    "thing I have ever swallowed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
