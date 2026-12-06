import argparse
from pathlib import Path

from PIL import Image


def upscale(input_path: str, output_path: str, scale: int) -> None:
    src = Path(input_path)
    if not src.exists():
        raise FileNotFoundError(f'Input file not found: {src}')

    img = Image.open(src)
    if img.mode not in ('RGB', 'RGBA'):
        img = img.convert('RGB')

    new_size = (img.width * scale, img.height * scale)
    out = img.resize(new_size, Image.Resampling.LANCZOS)

    dst = Path(output_path)
    dst.parent.mkdir(parents=True, exist_ok=True)
    out.save(dst)

    print(f'Upscaled {src} -> {dst}')
    print(f'Size: {img.width}x{img.height} -> {out.width}x{out.height}')


def main() -> None:
    parser = argparse.ArgumentParser(description='Local image upscaler demo')
    parser.add_argument('input', help='Input image path')
    parser.add_argument('output', help='Output image path')
    parser.add_argument('-s', '--scale', type=int, default=2, choices=(2, 3, 4))
    args = parser.parse_args()

    upscale(args.input, args.output, args.scale)


if __name__ == '__main__':
    main()
