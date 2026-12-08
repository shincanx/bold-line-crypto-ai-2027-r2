"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line to $MAKEFUN_OUTPUT_DIR/entry.txt
and nowhere else.
"""

import os

PREDICTION = (
    "In 2027, an AI agent will lose $40M of its own treasury to a "
    "phishing link \u2014 and its DAO will vote to reimburse it."
)

# The line is a single sharp statement: a concrete loss ($40M), a concrete
# mechanism (phishing link), and a twist in the second half (the DAO bails
# the agent out). No lists, no caveats, no hedges.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = PREDICTION.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
