"""Write the single-word entry for The Easiest Bounty in the World."""

from pathlib import Path

WORD = "petrichor"


def checked_word(word: str) -> str:
    cleaned = word.strip()
    if not cleaned or len(cleaned.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return cleaned


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(checked_word(WORD), encoding="utf-8")


if __name__ == "__main__":
    main()
