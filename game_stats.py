from pathlib import Path


class GameStats:
    """跟踪游戏的统计信息"""
    def __init__(self, ai_game):
        """初始化统计信息"""
        self.settings = ai_game.settings
        self.init_high_score()
        self.reset_stats()

    def reset_stats(self):
        """初始化在游戏运行期间可能变化的统计信息"""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
    def store_high_score(self):
        """将最高得分写入文件"""
        path = Path("high_score.txt")
        path.write_text(str(self.high_score))
    def init_high_score(self):
        """从文件中读取最高得分"""
        path = Path("high_score.txt")
        if path.exists():
            self.high_score = int(path.read_text())
        else:
            self.high_score = 0