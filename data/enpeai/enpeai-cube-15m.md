# Enpeai/enpeai-cube-15m

## Resumen

EnpeAI Cube-15M es una red residual profunda de 15,04 millones de parámetros con dos cabezas (política y valor) entrenada desde cero para resolver el cubo de Rubik 3x3x3. El modelo actúa como guía heurística para la búsqueda Batch-Weighted A* (BWAS) usando la métrica Half-Turn (HTM), y ha sido desarrollado por Enpeai y entrenado íntegramente en una única GPU NVIDIA L4 en precisión `bfloat16` con `TF32`.

Su relevancia radica en la eficiencia: con solo 15 millones de parámetros y 275 millones de estados vistos durante el entrenamiento, alcanza un 98,6% de resolución global (138/140) sobre cubos aleatorios no vistos, y un 100% en barajados de 30 movimientos, con una media de 19,80 movimientos HTM y 3,60 segundos por cubo. A modo de comparación, DeepCubeA necesitó 10.000 millones de estados para resolver el cubo con 14,7 millones de parámetros.

El modelo se publica en formato PyTorch, SafeTensors y ONNX, lo que permite desplegarlo tanto en servidores como en navegador o dispositivos edge, y bajo licencia Apache 2.0 sin restricciones comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red residual (ResNet) de 7 bloques con LayerNorm y activación SiLU; entrada 288 → capa 1024 → 7x ResBlock(1024) → cabezas Policy(18) y Value(1) |
| Parámetros totales | 15.040.531 (≈15,04M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de estado, no de secuencia de texto) |
| Tipos de cuantización | No disponible (pesos publicados en `bfloat16`/`float32`; no se documentan cuantizaciones) |
| Idiomas soportados | Multilingüe: en, tr, de, fr, es, pt, it, ru, zh, ja, ko, ar, hi, nl, pl, sv, id, vi, th, uk, fa, he, el, cs, ro, hu, fi, da, no, bg, hr, sr, sk, sl, ca, ms, tl, bn, ur, az, kk, uz |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`rubik_ai_15m.safetensors`), ONNX (`rubik_ai_15m.onnx`), PyTorch (`rubik_ai_15m.pt`) y `config.json` |

## Arquitectura y entrenamiento

El modelo es una red residual fully-connected sobre una codificación one-hot de los 48 stickers no centrales del cubo (6 colores × 48 posiciones = 288 dimensiones de entrada). La representación del estado se transforma mediante una capa stem de 288 a 1024, seguida de 7 bloques residuales con LayerNorm y SiLU, y finalmente dos cabezas lineales: una política de 18 dimensiones (los 18 movimientos HTM: U, U', U2, D, D', D2, L, L', L2, R, R', R2, F, F', F2, B, B', B2) y una cabeza de valor que estima la distancia restante en movimientos. No se emplea mecanismo de atención; el modelo opera sobre vectores de estado fijos, no sobre secuencias.

El entrenamiento se realizó en una sola GPU NVIDIA L4 (22 GB de VRAM) con `bfloat16` y `TF32`, en dos fases: una primera fase supervisada de 250 millones de estados y una segunda fase de aprendizaje por refuerzo mediante Auto-Didactic Iteration (ADI) con 25 millones de estados adicionales, totalizando 275 millones de estados vistos. El modelo actúa como heurística dentro de la búsqueda BWAS (Batch-Weighted A*), que combina la política y el valor para priorizar la expansión del árbol de búsqueda de forma eficiente.

## Capacidades

- Resolución del cubo de Rubik 3x3x3 mediante búsqueda guiada (BWAS) en métrica HTM.
- Predicción de la política sobre los 18 movimientos posibles con probabilidades por acción.
- Estimación de la distancia restante hasta la solución (cabeza de valor).
- Búsqueda multi-paso dentro del algoritmo BWAS, con límite de 80.000 expansiones y 15 segundos por cubo.
- Ejecución en navegador y dispositivos edge vía ONNX Runtime.
- Despliegue en Python con PyTorch y SafeTensors.
- Compatibilidad multilingüe en la documentación/metadatos (más de 40 idiomas declarados), aunque el modelo en sí no procesa lenguaje natural.

## Casos de uso

- Resolución interactiva en navegador: mediante el ONNX y ONNX Runtime se puede ejecutar el solucionador directamente en el móvil o PC sin backend, integrado en la demo de Hugging Face Spaces.
- Automatización de benchmarks de cubo: usar el modelo como heurista en BWAS para evaluar algoritmos de búsqueda o generar datos de referencia sobre tiempos de resolución.
- Investigación en aprendizaje por refuerzo: base reproducible para estudiar Auto-Didactic Iteration (ADI) y comparar estrategias de entrenamiento de solucionadores de puzzles.
- Robótica educativa: integrar el solucionador en un robot físico que manipula el cubo mediante reconocimiento de estado y ejecución de la secuencia de 18 movimientos HTM.
- Aplicaciones de ocio y gamificación: generar soluciones Óptimas o cuasi-óptimas (media 19,80 movimientos) para apps de cubo de Rubik o juegos de lógica.
- Evaluación de búsqueda heurística: emplear la cabeza de valor como estimador de distancia en algoritmos A* o IDA* para demostrar mejoras de poda.
- Análisis comparativo de modelos pequeños: servir como punto de referencia en papers sobre la eficiencia de modelos de 15M parámetros frente a enfoques más grandes.

## Benchmarks y rendimiento

Evaluación verificada en L4 con BWAS (`max_expanded=80,000`, `time_limit_s=15.0`) sobre 20 cubos aleatorios no vistos por profundidad de barajado (138/140 = 98,6% global):

| Profundidad de barajado | Resueltos | Tasa | Movimientos medios (HTM) | Tiempo medio |
|:---:|:---:|:---:|:---:|:---:|
| 5 | 20 / 20 | 100,0% | 4,80 | 0,05 s |
| 10 | 20 / 20 | 100,0% | 9,35 | 0,17 s |
| 12 | 20 / 20 | 100,0% | 11,50 | 0,38 s |
| 15 | 18 / 20 | 90,0% | 17,17 | 1,84 s |
| 18 | 20 / 20 | 100,0% | 19,30 | 3,70 s |
| 20 | 20 / 20 | 100,0% | 19,70 | 4,40 s |
| 30 (barajado total) | 20 / 20 | 100,0% | 19,80 | 3,60 s |

En HTM, el número de Dios es 20; sobre barajados de 30 movimientos el modelo resuelve 20/20 con una media de 19,80 movimientos en 3,60 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente, pero con 15M parámetros en `bfloat16` la huella de pesos es de aproximadamente 30 MB, holgada para cualquier GPU consumer.
- GPU recomendadas: una NVIDIA L4 fue la plataforma de entrenamiento; para inferencia basta cualquier GPU moderna o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o incluso GPU integrada; también en CPU vía ONNX Runtime.
- Opciones de despliegue: PyTorch (`.pt`/SafeTensors), ONNX Runtime (CPU/navegador/edge), scripts propios de búsqueda BWAS; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI porque el modelo no es un LLM.
- Latencia y throughput estimados: en la evaluación L4, entre 0,05 s y 4,40 s por cubo según profundidad de barajado, con BWAS configurado a 80.000 expansiones y 15 s de límite.

## Comparativa con modelos similares

| Solucionador / Paper | Parámetros | Estados | Rendimiento reportado | Configuración |
|---|---:|---:|---|---|
| **EnpeAI Cube-15M (este repo)** | 15,0M | 275M | **100%** (d=18, 20, 30), **98,6%** global (138/140); media 19,80 | HTM, 20 cubos/profundidad, BWAS 80K, 1x L4 |
| DeepCubeA (2019, *Nature MI*) | 14,7M | 10B | 100% resueltos, 60,3% óptimos (media 21,50) | QTM, 1.000 estados |
| EfficientCube (TMLR 2023) | 14,7M | 52B | 69,6% óptimos (media 21,26) | QTM, 1.000 estados, W=2^18 |
| Cayley/Schreier ML (2025) | 4,0M | 8B | 98,4% óptimos (single: 97,3%) | QTM, 1.000 estados, W=2^24 |
| FrugalCube (2026) | 3,9M | Auto-supervisado | Beam search eficiente en cómputo | Búsqueda dual + perímetro |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en el cubo de Rubik 3x3x3; no procesa lenguaje natural ni otras tareas, pese a declarar multilingüismo en metadatos.
- Los datos de evaluación proceden de 20 cubos por profundidad, lo que da una muestra limitada (140 cubos en total); la tasa del 90% en profundidad 15 indica que en barajados intermedios puede aparecer algún fallo.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política y el valor son heurísticas aproximadas y pueden generar secuencias subóptimas o estancamientos en búsquedas con límites estrictos.
- Requiere un motor de búsqueda (BWAS o similar) para obtener soluciones; el modelo por sí solo no garantiza resolver el cubo sin exploración.
- La solución media (19,80 movimientos) está cerca del óptimo HTM (20), pero no se documentan tasas de optimalidad comparables a las de EfficientCube o Cayley/Schreier.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes; aun así, conviene citar el trabajo original en publicaciones.
- La cuantización y el rendimiento en GPUs distintas a la L4 no están documentados; las latencias pueden variar según hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Enpeai/enpeai-cube-15m
- Demo en navegador: https://huggingface.co/spaces/Enpeai/enpeai-cube-15m-demo
- Paper DeepCubeA: https://deepcube.igb.uci.edu/static/files/SolvingTheRubiksCubeWithDeepReinforcementLearningAndSearch_Final.pdf
- Repositorio EfficientCube: https://github.com/kyo-takano/efficientcube
- Paper Cayley/Schreier ML: https://arxiv.org/html/2502.13266v1
- Paper FrugalCube: https://arxiv.org/html/2612.07292v1
