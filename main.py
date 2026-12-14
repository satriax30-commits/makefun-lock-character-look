#!/usr/bin/env python3
"""LOKRA-9 entry for make.fun: Lock the Character, Lock the Look.

A tiny program that writes one dense, reusable AI video formula to
/output/entry.txt. The formula locks one original character, Kova the
rain-town lantern courier, with nine numbered identity anchors, then
gives a shot template, continuity locks, sound-first audio, quality
gates and a fix ladder, all in telegraphic Mandarin so the thousand
character budget carries a whole pipeline instead of vague advice.

Deterministic on purpose: no clock, no randomness, no network calls
and no reads of anything outside this file, so every run prints the
exact same entry.
"""

import os

HEAD = "LOKRA-9"
NAME = "科瓦Kova"
TITLE = "9锚锁定公式"
SPECS = "24fps 16:9,8镜×3-5s,换角色改1-9"
TOOLS = "工具SDXL/Kling/11Labs/CapCut"
FIRST = HEAD + "|" + NAME + "·" + TITLE + "|" + SPECS + "|" + TOOLS
PARTS = [
FIRST,
"1.定妆表:1024²正/3-4/侧/背+6表情+2动作,灰底#808080平光,CFG6.5,30步,seed4209→12图LoRA r16/800步",
"1脸暖肤#D8A37F琥珀眼#E09F3E左颊3雀斑清唇|2发靛黑波波#1E2433左额青挑染#2EC4B6额铜护目镜|3衣姜黄雨披#F4B942黑高领蓝背带裤#263859左袖红补丁#D95D39黑靴|4色45%姜黄30%深蓝15%暖肤5%青5%琥珀#FFB703|5比4.5头身头22%大靴15%5指|6具右手六角铜灯芯#FFB703|7情静奇喜惊定忧|8影额护目镜钟披重靴右灯|9尺125cm下巴齐95cm门把灯14cm",
"2.镜头(CFG6,28步,seed4209+镜):[角Kova+9锚+表情][动动词0-4s][镜特中全35-50mm运镜][光5600K主+3200K轮廓][风3D哑光赛璐璐]|NEG换脸换装偏色多指双灯遮眼闪烁水印",
"3.连续锁:同场seed4209镜+1|表+末帧I2V降噪.45接次镜|LoRA.75+IPFace.65+CN.4|CARRY衣具3衣+6右灯|背景光向景深180°轴|转场硬切/.25s J-cut/跨场.4s叠化",
"4.声画先录音:声线克隆10s样本10岁微沙+2st速1.0x稳.75似.85 s88|词3.2字/s句首停.3s|口型LatentSync≤33ms静音闭口|雨巷-26dB不断|乐92BPM木琴对白-12dB|SFX灯叮0ms步溅-20ms-8dB|总-14LUFS/-1dBTP",
"5.质检导出:超分2x ESRGAN降噪≤.25|插帧锁24fps仅缓摇RIFE2x口手禁插|修瑕去闪.3脸修≤.35手眼重绘|门禁FaceSim≥.78 ΔE≤4|导出MP4/H264/CRF18/1080p24/Rec709+AAC48k/192k",
"6.排错:脸漂→IP+.1/CFG-.5/换正脸|衣偏→Hex前30词+重绘|闪融手→降幅/去闪+.1/手CN重绘|口漂→先音/脸≥18%/禁插|声漂→锁单源+稳.8|切跳→末帧I2V+180°轴",
]
# The entry is the seven parts joined by single newlines: header line,
# then sections 1 to 6. No trailing newline, so the character count is
# the sum of the parts plus six separators.
FORMULA = "\n".join(PARTS)
assert len(FORMULA) >= 1 and len(FORMULA) <= 1000, "entry must be 1-1000 characters"
assert FORMULA.strip() != "", "entry must not be blank"
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(FORMULA)
assert open("/output/entry.txt", encoding="utf-8").read() == FORMULA, "entry.txt on disk does not match FORMULA"
