import os
import sys

def main() -> None:
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    asset_path = os.path.join(os.path.dirname(__file__), 'cat.jpg')
    
    with open(asset_path, 'rb') as f:
        data = f.read()
    
    if len(data) > 1048576:
        raise ValueError('asset exceeds 1 MiB')
    if len(data) < 2 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError('asset is not a JPEG')
    
    os.makedirs(out_dir, exist_ok=True)
    out_path = out_dir + os.sep + 'entry.png'
    with open(out_path, 'wb') as f:
        f.write(data)
    
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.png', 'wb') as f:
                f.write(data)
        except OSError:
            pass
    
    print(f'{out_path} {len(data)}')

if __name__ == '__main__':
    main()
