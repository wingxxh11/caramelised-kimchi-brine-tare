import re
from pathlib import Path

ENTRY = (
    "Fry 100g kimchi in pork fat 3 min till edges caramelise, "
    "add 500ml chicken stock + 2 tbsp brine tare, "
    "thin noodles 90 sec, "
    "top pork belly, scallion, sesame; "
    "1 tsp vinegar off-heat keeps tang bright."
)


def validate(entry):
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 200, "entry must be 1 to 200 characters"
    assert any(char.isdigit() for char in entry), "entry must contain a digit anchor"
    assert re.search(r"\btare\b", entry), "entry must contain the word tare"


def main():
    validate(ENTRY)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
