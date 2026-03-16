#!/usr/bin/env python3
"""CRC implementations — CRC-32 and CRC-16."""
def crc32(data):
    if isinstance(data,str):data=data.encode()
    crc=0xFFFFFFFF
    for byte in data:
        crc^=byte
        for _ in range(8):
            if crc&1:crc=(crc>>1)^0xEDB88320
            else:crc>>=1
    return crc^0xFFFFFFFF
def crc16(data):
    if isinstance(data,str):data=data.encode()
    crc=0xFFFF
    for byte in data:
        crc^=byte
        for _ in range(8):
            if crc&1:crc=(crc>>1)^0xA001
            else:crc>>=1
    return crc
def main():
    print(f"CRC32('hello') = {crc32('hello'):#010x}")
    print(f"CRC16('hello') = {crc16('hello'):#06x}")
if __name__=="__main__":main()
