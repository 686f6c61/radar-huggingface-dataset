# Enpeai/enpeai-cube-15m

## Resumen

EnpeAI Cube-15M (`RubikResNet15M`) es una red residual profunda de doble cabeza (política y valor) con 15,04 millones de parámetros, entrenada desde cero por Enpeai para guiar la búsqueda Batch-Weighted A* (BWAS) en la resolución del cubo de Rubik 3x3x3 bajo la métrica de medio giro (HTM). No es un modelo de lenguaje: es un solucionador de puzles especializado que combina aprendizaje por refuerzo con búsqueda heurística, y su relevancia radica en que demuestra que un modelo de apenas 15M de parámetros puede alcanzar tasas de resolución del 100 % en cubos completamente mezclados.

El modelo se entrenó en una única GPU NVIDIA L4 con precisión `bfloat16` y `TF32`, y ha visto 275 millones de estados (250M en una fase supervisada y 25M en una fase de refuerzo mediante iteración autodidacta, ADI). Se distribuye en formatos safetensors, ONNX y PyTorch, con licencia Apache 2.0, e incluye una demo en navegador que ejecuta el modelo ONNX directamente en dispositivos de consumo.

La ficha incluye la arquitectura exacta, los resultados de benchmark verificados en L4 y una comparativa con los principales solucionadores publicados (DeepCubeA, EfficientCube, Cayley/Schreier ML y FrugalCube), además de advertir de que no dispone de capacidades de generación de texto pese a las etiquetas multilingües del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet MLP: `288 -> 1024 -> 7x ResBlock(1024, LayerNorm, SiLU) -> [Policy: 18, Value: 1]` |
| Parametros totales | 15.040.531 (~15,04M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es un vector de 288 dimensiones) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors, ONNX y PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | Etiquetas multilingües en el repositorio (en, tr, de, fr, es, pt, it, ru, zh, ja, ko, ar, hi, nl, pl, sv, id, vi, th, uk, fa, he, el, cs, ro, hu, fi, da, no, bg, hr, sr, sk, sl, ca, ms, tl, bn, ur, az, kk, uz), pero el modelo no procesa texto |
| Licencia | Apache 2.0 (`apache-2.0`) |
| Formato de pesos | safetensors (`rubik_ai_15m.safetensors`), ONNX (`rubik_ai_15m.onnx`), PyTorch (`rubik_ai_15m.pt`) y `config.json` |

## Arquitectura y entrenamiento

La arquitectura es una red residual de tipo MLP con codificación one-hot del estado del cubo: los 48 stickers no centrales se codifican sobre 6 colores, produciendo un vector de entrada de 288 dimensiones (`48 x 6`). El tronco consta de una capa stem lineal de 288 a 1024 con LayerNorm y activación SiLU, seguida de 7 bloques residuales de 1024 unidades con LayerNorm y SiLU, y dos cabezas de salida: una política de 18 logits (los 18 movimientos HTM: `U, U', U2, D, D', D2, L, L', L2, R, R', R2, F, F', F2, B, B', B2`) y una cabeza de valor escalar que estima la distancia restante.

El entrenamiento se realizó en una NVIDIA L4 (22 GB de VRAM) con `bfloat16` y `TF32`, en dos fases: 250 millones de estados en una fase supervisada y 25 millones adicionales en una fase de refuerzo mediante iteración autodidacta (ADI), sumando 275 millones de estados vistos. La innovación principal no está en la arquitectura (una ResNet convencional), sino en el uso de la política y la función de valor para guiar la búsqueda BWAS, lo que permite resolver cubos de profundidad 30 con un presupuesto de expansión de 80.000 nodos y un límite de 15 segundos por instancia.

## Capacidades

- Resolución del cubo de Rubik 3x3x3 bajo la métrica HTM (18 movimientos).
- Predicción de política: distribución de probabilidad sobre los 18 movimientos posibles.
- Predicción de valor: estimación de los movimientos restantes hasta la solución.
- Guía de búsqueda heurística BWAS (Batch-Weighted A*).
- Ejecución en navegador y en dispositivos de consumo mediante ONNX Runtime.
- Inferencia en PyTorch con GPU o CPU y en ONNX con `CPUExecutionProvider`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso en el sentido de los LLM.
- Las etiquetas multilingües del repositorio no implican capacidad de procesamiento de lenguaje natural.

## Casos de uso

- Resolución de cubos de Rubik en aplicaciones educativas: el modelo puede integrarse en una app web o móvil que reciba el estado del cubo y devuelva la secuencia de movimientos mediante BWAS, con latencias de entre 0,05 y 4,40 segundos según la profundidad.
- Demos interactivas en navegador: la demo oficial ejecuta el modelo ONNX directamente en el dispositivo del usuario, lo que permite ofrecer un solucionador gratuito sin servidor backend.
- Investigación en búsqueda guiada por aprendizaje: sirve como referencia reproducible para estudiar cómo una red de 15M de parámetros guía BWAS con 80.000 expansiones, útil para comparar estrategias de entrenamiento supervisado frente a ADI.
- Benchmarking de solucionadores de puzles: los resultados verificados en L4 (98,6 % global, 100 % en profundidad 30) permiten usarlo como línea base en experimentos de planificación y búsqueda.
- Sistemas embebidos y edge computing: al ser un modelo de 15M de parámetros y disponer de exportación ONNX, puede desplegarse en dispositivos con recursos limitados para tareas de planificación combinatoria.
- Generación de datos sintéticos para entrenamiento: la política y la función de valor pueden usarse para etiquetar estados del cubo y construir datasets de distancia o de movimientos óptimos aproximados.
- Integración en pipelines de robótica o automatización de puzles físicos: el modelo puede servir como planificador que genera secuencias de movimientos HTM para un brazo robótico que manipule un cubo real.

## Benchmarks y rendimiento

Evaluación verificada en NVIDIA L4 con BWAS (`max_expanded=80.000`, `time_limit_s=15.0`) sobre 20 cubos aleatorios no vistos por profundidad de mezcla (138/140 = 98,6 % global):

| Profundidad de mezcla | Resueltos | Tasa de exito | Movimientos medios (HTM) | Tiempo medio |
|---|---|---|---|---|
| 5 | 20 / 20 | 100,0 % | 4,80 | 0,05 s |
| 10 | 20 / 20 | 100,0 % | 9,35 | 0,17 s |
| 12 | 20 / 20 | 100,0 % | 11,50 | 0,38 s |
| 15 | 18 / 20 | 90,0 % | 17,17 | 1,84 s |
| 18 | 20 / 20 | 100,0 % | 19,30 | 3,70 s |
| 20 | 20 / 20 | 100,0 % | 19,70 | 4,40 s |
| 30 (completamente mezclado) | 20 / 20 | 100,0 % | 19,80 | 3,60 s |

En HTM, el número de Dios es 20; el modelo resuelve 20/20 cubos de profundidad 30 con una media de 19,80 movimientos en 3,60 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene 15,04M de parámetros y el repositorio ocupa 0,2 GB, por lo que cabe holgadamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento y evaluación), A100, H100, RTX 4090 o cualquier GPU con soporte de `bfloat16`/`TF32`; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU; la demo oficial ejecuta ONNX en navegador de móvil o PC.
- Opciones de despliegue: PyTorch (`torch` + `safetensors`), ONNX Runtime (`CPUExecutionProvider`), y la demo estática de Hugging Face Spaces.
- Latencia y throughput estimados: según la tabla de benchmarks, entre 0,05 s (profundidad 5) y 4,40 s (profundidad 20) por cubo con BWAS en L4; no se documenta throughput en lote.

## Comparativa con modelos similares

| Solucionador / paper | Parametros | Estados | Rendimiento reportado | Configuracion |
|---|---|---|---|---|
| EnpeAI Cube-15M (este repo) | 15,0M | 275M | 100 % (d=18, 20, 30), 98,6 % global (138/140); media 19,80 | HTM, 20 cubos/profundidad, BWAS 80K, 1x L4 |
| DeepCubeA (2019, Nature MI) | 14,7M | 10B | 100 % resueltos, 60,3 % optimos (media 21,50) | QTM, 1.000 estados |
| EfficientCube (TMLR 2023) | 14,7M | 52B | 69,6 % optimos (media 21,26) | QTM, 1.000 estados, W=2^18 |
| Cayley/Schreier ML (2025) | 4,0M | 8B | 98,4 % optimos (single: 97,3 %) | QTM, 1.000 estados, W=2^24 |
| FrugalCube (2026) | 3,9M | Auto-supervisado | Busqueda por haz eficiente en computo | Busqueda dual + perimetro |

Nota: las métricas no son directamente comparables porque EnpeAI Cube-15M usa HTM y BWAS con 80.000 expansiones, mientras que las alternativas emplean QTM y presupuestos de busqueda distintos. El modelo de EnpeAI destaca en tasa de resolución con un presupuesto de computo muy reducido y entrenamiento en una sola GPU L4.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no procesa lenguaje natural y no debe usarse para tareas de NLP pese a las etiquetas multilingües del repositorio.
- Dominio muy restringido: solo resuelve el cubo de Rubik 3x3x3 bajo la métrica HTM; no generaliza a otros puzles ni a cubos de otras dimensiones.
- Riesgo de fallo en profundidades intermedias: en la evaluacion se observo un 90,0 % de exito en profundidad 15 (18/20), inferior al 100 % en profundidades 18, 20 y 30; no se documenta la causa.
- Dependencia de la busqueda: el rendimiento depende de BWAS y de sus hiperparametros (`max_expanded=80.000`, `time_limit_s=15.0`); sin la busqueda, la politica por si sola no garantiza soluciones.
- Evaluacion limitada: los benchmarks se basan en 20 cubos por profundidad (140 en total), una muestra pequena que no permite estimar intervalos de confianza robustos.
- Sin cuantizaciones documentadas: no se ofrecen versiones cuantizadas (INT8, INT4) ni se detalla el impacto de la cuantizacion en la tasa de exito.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Caveat de produccion: la demo en navegador ejecuta ONNX en el dispositivo del usuario; para cargas en servidor conviene validar latencias y tasas de exito en el hardware objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Enpeai/enpeai-cube-15m
- Demo en navegador (ONNX): https://huggingface.co/spaces/Enpeai/enpeai-cube-15m-demo
- DeepCubeA (paper): https://deepcube.igb.uci.edu/static/files/SolvingTheRubiksCubeWithDeepReinforcementLearningAndSearch_Final.pdf
- EfficientCube (repositorio): https://github.com/kyo-takano/efficientcube
- Cayley/Schreier ML (paper): https://arxiv.org/html/2502.13266v1
- FrugalCube (paper): https://arxiv.org/html/2612.07292v1
