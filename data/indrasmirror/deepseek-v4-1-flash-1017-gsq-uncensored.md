# IndrasMirror/DeepSeek-V4.1-Flash-1017-GSQ-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-Uncensored es una cuantización extrema de tipo mixto (ternaria, 2-bit, 3-bit y FP4 nativo) del modelo MoE DeepSeek-V4.1-Flash-1017, publicada por el usuario IndrasMirror en Hugging Face. El objetivo es permitir la ejecución de un modelo MoE de aproximadamente 552.000 millones de parámetros (543,6B en expertos enrutados más el experto compartido) en un único PC de consumo: una RTX 4090 de 24 GB, 90 GB de RAM y un NVMe.

La cuantización emplea un mapa de niveles por experto (XQ mixed-tier): los expertos más "calientes" conservan su formato FP4 nativo MXFP4, mientras que el resto se comprime a formatos ternarios PTQ1_0, Q2_0 y Q3_K, con una media de 2,25 bits por peso en los expertos. La mitad densa (atención, experto compartido y cabeza de salida) se mantiene en Q8_0, con opción de recuantizar a Q6_K al cargar.

Es relevante porque demuestra que un modelo MoE de escala frontera puede servirse en hardware de consumo con una pérdida de calidad acotada (86,9 % de coincidencia top-1 con el modelo de precisión completa en filas de validación no usadas en la calibración), y porque va acompañada de un motor de inferencia específico, Xolotl, ya que los formatos por experto no son compatibles con llama.cpp, Ollama ni LM Studio. La licencia es MIT, lo que facilita el uso comercial y la experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas, 384 expertos enrutados por capa (top-6 por token), experto compartido, Hyper-Connections, atención dispersa CSA y memoria n-gram Engram |
| Parametros totales | Aproximadamente 552B (543,6B en 15.360 expertos enrutados); metadatos del Hub: 35.405.824 (campo de pesos completos, no refleja el total real) |
| Parametros activos | no disponible (top-6 de 384 expertos por capa más experto compartido; no se indica el total activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos: PTQ1_0 ternario (1,75 bits), Q2_0 (2,25 bits), Q3_K (3,44 bits), MXFP4 nativo (4,25 bits); media 2,25 bits en expertos. Densa: Q8_0 (recuantizable a Q6_K al cargar). Embedding, compresor e indexador en F16; normas, router y mHC en F32 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | Propietario de Xolotl (no GGUF compatible con llama.cpp/Ollama/LM Studio); builds v4, v4-fast, v3 y v2 en el repositorio |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un MoE con 40 capas y 384 expertos enrutados por capa, de los que se activan 6 por token, lo que suma 15.360 expertos enrutados con 543,6B de pesos, además de un experto compartido. Incorpora Hyper-Connections, atención dispersa CSA y una memoria n-gram denominada Engram. Esta publicación es únicamente una cuantización del modelo base: no se ha reentrenado ni ajustado con RLHF o DPO a partir de él.

La innovación técnica principal es el esquema de cuantización mixta por experto denominado XQ mixed-tier. A cada experto se le asigna un formato según su importancia o "calor" (hotness), calculado con un conjunto de calibración ampliado de prompts reales de código y agentes. La build V4 asigna: 57,7 % de los pesos de expertos en PTQ1_0 (rejilla {-1, 0, +1} con escala fp16 por cada 128), 22,7 % en Q2_0 (rejilla {-1, 0, +1, +2} con escala fp16 por cada 64), 12,7 % en Q3_K (3 bits con subescalas de 6 bits por cada 16 y fp16 por cada 256) y 6,9 % en MXFP4 nativo sin tocar (FP4 de DeepSeek con escala E8M0 por cada 32). Los 1.056 expertos más calientes permanecen en su formato FP4 original de forma lossless. Existe además un modo rápido opcional (`v4-fast/`) que sustituye los dos formatos más grandes (1.056 expertos FP4 nativos y 1.778 Q3_K) por copias Q2_K de 2 bits generadas con una matriz de importancia a partir de 120 prompts de código y agentes, inspirado en la idea "compress-then-correct" de PROMETHEVS.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (las tareas del Gauntlet se ejecutan con thinking activado).
- Generación de código y tareas de programación agéntica (resolución de tareas con tests ocultos).
- Soporte de flujos multi-turno y agentes de varios pasos (hasta 10 turnos en las pruebas del Gauntlet).
- Cuantización "uncensored": el modelo se distribuye sin las capas de rechazo típicas del modelo original, según la denominación del autor (no se detalla el procedimiento de ablación).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Programación agéntica en local: el modelo resuelve tareas de código de varios turnos con thinking activado (8/12 tareas del Gauntlet v3-small en ambas modalidades, normal y rápida, con puntuación media de 4,99). Es adecuado para iterar sobre repositorios sin enviar código a servicios externos.
- Asistente de código en un PC de consumo: con la build v4 en una RTX 4090 y 90 GB de RAM se obtienen 26,1 tok/s en modo normal y 41,1 tok/s en modo rápido durante tareas agénticas, suficiente para autocompletado y refactorizaciones interactivas.
- Prototipado de agentes multi-paso: el modelo soporta conversaciones de hasta 10 turnos (según las pruebas del Gauntlet) y su modo rápido está pensado para ejecuciones largas de agentes, borradores y chat, donde prima el throughput sobre la calidad exacta del token.
- Investigación sobre cuantización extrema: la publicación incluye rankings de "hotness" de expertos y datos comparativos de calidad (coincidencia top-1, KL, NLL), útiles para estudiar asignación de bits en modelos MoE.
- Despliegue sin censura en entornos controlados: al ser una versión "uncensored" con licencia MIT, puede usarse para investigación de seguridad, red teaming o generación creativa sin restricciones, con la responsabilidad legal que conlleva.
- Sustitución de API en flujos offline: con 163 GB de disco (build v4), todo el modelo cabe en almacenamiento NVMe local, lo que permite servir inferencias sin conexión a servicios en la nube.
- Ajuste fino posterior (no confirmado): al estar distribuido en safetensors/binarios propietarios de Xolotl y no en GGUF estándar, su uso para fine-tuning no está documentado en la información proporcionada; este caso queda como no disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos cuantitativos proporcionados por el autor son:

| Prueba | Resultado |
|---|---|
| Coincidencia top-1 con modelo de precisión completa (7 filas de validación, build V4) | 86,9 % (ranking v4) / 86,8 % (ranking v3) |
| KL al modelo FP8 (100 fixtures, densa Q8_0) | 0,2281 a 0,2306 (V4) |
| Coincidencia top-1 frente a FP8 (100 fixtures) | 85,87 % a 85,76 % |
| Gauntlet v3-small (6 tareas, 10 turnos, thinking on, 2 ejecuciones) | 8/12 resueltas en normal y rápido; puntuación 4,99 vs 4,99 |
| Throughput en Gauntlet (RTX 4090, V4, densa Q6_K) | 41,1 tok/s (fast) vs 32,6 tok/s (normal), +26 % |
| Throughput con prompt fijo de 8K (RTX 4090) | 33,0 tok/s (fast) vs 26,1 tok/s (normal), +27 % |
| Calidad short34 (top-1 / NLL) | 87,01 % / 0,512 (normal) vs 86,16 % / 0,540 (fast) |

## Requisitos de hardware

- VRAM estimada: el modelo completo no cabe en una sola GPU de consumo; se sirve en una RTX 4090 de 24 GB con 90 GB de RAM del sistema y almacenamiento NVMe (lectura durante la decodificación).
- GPU recomendadas: RTX 4090 (24 GB) como caso validado por el autor; no se mencionan A100, H100 ni otras GPU en la documentación.
- Cabe en GPU de consumo: sí, en RTX 4090 con 24 GB, gracias a la cuantización mixta de 2,25 bits en expertos y al offload a RAM/NVMe.
- Almacenamiento: 163 GB para la build v4 (recomendada), 152 GB para v2, más 40 GB adicionales si se usa el modo rápido v4-fast.
- Opciones de despliegue: motor Xolotl (antiguamente Strata-DSV4.1), construido sobre Strata, con `ds41-engine.sh`; no es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: 26,1 tok/s en modo normal y 33,0 tok/s en modo rápido con prompt de 8K; 32,6 vs 41,1 tok/s en tareas agénticas (RTX 4090, densa Q6_K). La recuantización de la densa a Q6_K libera unos 1,7 GB de VRAM y mejora la decodificación un 11 % tras un prompt de 6,5K.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GSQ-Uncensored (este) | ~552B (543,6B en expertos) | no disponible | Mixta: ternaria/2-bit/3-bit/FP4 nativo | MIT | Hugging Face, 8.385 descargas |
| DeepSeek-V4.1-Flash-1017 (base) | ~552B (543,6B en expertos) | no disponible | FP4/FP8 según el modelo original | no disponible | Hugging Face (deepseek-ai) |
| Builds v2 y v3 del mismo repositorio | ~552B | no disponible | v2: 152 GB; v3: 163 GB (sin tier FP4 nativo) | MIT | Mismo repositorio |

No se dispone de datos de benchmarks comparativos con otros modelos MoE de escala similar, como Qwen o Mixtral, en la información proporcionada.

## Limitaciones y advertencias

- Requiere el motor Xolotl: los formatos por experto (PTQ1_0, Q2_0, Q3_K, MXFP4) no son compatibles con llama.cpp, Ollama ni LM Studio; el modelo no es un GGUF estándar pese a las etiquetas.
- Pérdida de calidad cuantificable: la coincidencia top-1 con el modelo de precisión completa es del 86,9 % en la build V4; el modo rápido añade una pérdida adicional (NLL 0,512 a 0,540), por lo que se recomienda solo para borradores y ejecuciones largas.
- La recuantización densa a Q6_K al cargar mejora velocidad (+11 % de decodificación) pero reduce ligeramente la calidad (KL 0,2281 a 0,2306; top-1 85,87 % a 85,76 %).
- Contenido sin censura: la variante "uncensored" puede generar texto ofensivo, sesgado o peligroso; debe usarse en entornos controlados con supervisión.
- No se han publicado datos de sesgos, idiomas soportados ni longitud de contexto; estas carencias dificultan evaluar su idoneidad en producción multilingüe.
- El repositorio ocupa 532,5 GB (incluye todas las builds), por lo que la descarga selectiva de archivos es imprescindible.
- La ejecución depende de lectura NVMe durante la decodificación; un disco más lento que el NVMe degradará el throughput.
- La etiqueta `region:us` y la licencia MIT permiten uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1017-GSQ-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Strata: https://github.com/Niko1221/Strata
- Documentación del modo rápido: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/XOLOTL_FAST.md
- Herramienta Gauntlet: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/gauntlet
- PROMETHEVS: https://github.com/Magnvs7/Promethevs
- Paper 1: arXiv:2605.00649
- Paper 2: arXiv:2610.02185
