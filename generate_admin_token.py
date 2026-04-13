#!/usr/bin/env python3
"""
YouTube Shorts OS - Admin Token Generator
Konsol üzerinden admin token oluşturur ve giriş sağlar.

Kullanım:
    python3 generate_admin_token.py
"""

import jwt
import json
import time
from datetime import datetime, timedelta

# Konfigürasyon
APP_ID = "self-hosted"
ADMIN_OPEN_ID = "admin"
ADMIN_NAME = "Admin"
TOKEN_EXPIRY_DAYS = 365

def generate_admin_token(jwt_secret: str, expiry_days: int = TOKEN_EXPIRY_DAYS) -> dict:
    """
    Admin token oluşturur.
    
    Args:
        jwt_secret: JWT imzalama anahtarı (sunucunun JWT_SECRET'ı ile aynı olmalı)
        expiry_days: Token geçerlilik süresi (gün cinsinden)
    
    Returns:
        {
            "token": "eyJ...",
            "expires_at": "2027-04-12T...",
            "console_code": "document.cookie = '...'; location.reload();"
        }
    """
    
    # Token payload'ı oluştur
    now = datetime.utcnow()
    exp_time = now + timedelta(days=expiry_days)
    exp_timestamp = int(exp_time.timestamp())
    
    payload = {
        "openId": ADMIN_OPEN_ID,
        "appId": APP_ID,
        "name": ADMIN_NAME,
        "exp": exp_timestamp,
    }
    
    # JWT token'ı imzala
    token = jwt.encode(payload, jwt_secret, algorithm="HS256")
    
    # Konsol kodu oluştur (cookie'ye token kaydeder)
    console_code = (
        f"document.cookie = \"app_session_id={token}; path=/; max-age={expiry_days * 86400}\"; "
        f"location.reload();"
    )
    
    return {
        "token": token,
        "expires_at": exp_time.isoformat() + "Z",
        "console_code": console_code,
        "payload": payload,
    }

def main():
    print("=" * 70)
    print("YouTube Shorts OS - Admin Token Generator v1.0")
    print("=" * 70)
    print()
    
    # Kullanıcıdan JWT_SECRET'ı iste
    print("⚙️  KONFİGÜRASYON")
    print("-" * 70)
    print()
    
    jwt_secret = input("JWT_SECRET girin (sunucunun .env dosyasından): ").strip()
    if not jwt_secret:
        print("❌ JWT_SECRET boş olamaz!")
        return
    
    expiry_input = input("Token geçerlilik süresi (gün, varsayılan: 365): ").strip()
    expiry_days = int(expiry_input) if expiry_input.isdigit() else 365
    
    print()
    print("🔑 TOKEN OLUŞTURULUYOR...")
    print("-" * 70)
    print()
    
    # Token oluştur
    result = generate_admin_token(jwt_secret, expiry_days)
    
    print(f"✅ Token başarıyla oluşturuldu!")
    print()
    print(f"📅 Geçerlilik: {result['expires_at']}")
    print()
    
    print("🌐 TARAYICI KONSOLUNDAKİ KULLANIM:")
    print("-" * 70)
    print()
    print("1. YouTube Shorts OS sayfasını açın: http://213.142.150.105")
    print("2. F12 tuşuna basıp Developer Console'u açın")
    print("3. Console sekmesine geçin")
    print("4. Aşağıdaki kodu yapıştırıp Enter'a basın:")
    print()
    print(f"   {result['console_code']}")
    print()
    print("5. Sayfa otomatik olarak yenilenir ve giriş yapılır")
    print()
    
    print("📋 TOKEN BİLGİLERİ:")
    print("-" * 70)
    print()
    print(f"Token (JWT):")
    print(f"  {result['token']}")
    print()
    print(f"Payload:")
    print(json.dumps(result['payload'], indent=2))
    print()
    
    print("💾 DOSYAYA KAYDET:")
    print("-" * 70)
    print()
    
    save_choice = input("Token'ı dosyaya kaydetmek ister misiniz? (e/h): ").strip().lower()
    if save_choice == 'e':
        filename = f"admin_token_{int(time.time())}.json"
        with open(filename, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"✅ Token kaydedildi: {filename}")
    
    print()
    print("=" * 70)

if __name__ == "__main__":
    main()
