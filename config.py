import os

class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///lms.db"
    SECRET_KEY = os.environ.get("secret_key", "dev-key")