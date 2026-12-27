# lucianbicsi/kvbits-qwen3-32b

## Resumen

KVBits Qwen3-32B es un codec de compresión de caché KV (key-value) entrenado para el modelo Qwen/Qwen3-32B, desarrollado por Lucian Bicsi y publicado bajo el identificador `lucianbicsi/kvbits-qwen3-32b`. No es un modelo de lenguaje completo, sino un artefacto complementario de 806,8 MB (1,23 % de los pesos del modelo base) que sustituye la caché KV estándar en `bf16` por un código compartido entre capas de 2.048 bytes por token en `int4`, lo que supone una compresión bruta de 128× respecto a los 262.144 bytes por token que ocupa la caché `bf16` a lo largo de las 64 capas de Qwen3-32B.

El problema que resuelve es el cuello de botella de memoria de la caché KV en inferencia de contexto largo y en serving con lotes grandes: en una GPU de 96 GiB (RTX PRO 6000 Blackwell), el modelo base con caché exacta en `bf16` agota memoria a partir de un lote de 5 a 32k tokens, mientras que con KVBits se alcanzan lotes de 320 (10,24 millones de tokens en caché) con 98,65 GiB de uso. La decodificación se realiza mediante un kernel CUDA fusionado con online-softmax que atiende directamente sobre los códigos `int4` compartidos sin desempaquetar claves y valores a `bf16` ni materializar la matriz de puntuaciones de atención.

Es relevante ahora porque propone un enfoque poco habitual: en lugar de comprimir la caché por capa de forma independiente, factoriza la caché en un espacio compartido entre las 64 capas con un sector global y otro cíclico, manteniendo los pesos del modelo base 100 % congelados y recuperando la precisión mediante destilación propia (KL healing) en 3.600 pasos y 2,3 horas sobre una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec de caché KV compartido entre capas para Qwen/Qwen3-32B (transformer denso de 64 capas); kernel CUDA/Triton con online-softmax fusionado |
| Parametros totales | No disponible (el codec pesa 806,8 MB; el modelo base Qwen3-32B tiene 32B) |
| Parametros activos | No aplica (el modelo base no es MoE) |
| Longitud de contexto | No especificada como límite duro; evaluado a 32k (LongBench y RULER); `max_len=32768` en el ejemplo de uso |
| Tipos de cuantizacion | `int4` con 16 niveles impares (de −15 a 15); 2.048 bytes/token (a 2 bits por coordenada efectiva) |
| Idiomas soportados | No disponibles (heredados de Qwen/Qwen3-32B; no se detallan en la model card) |
| Licencia | MIT + NO CLAUDE (MITNC-1.0), declarada como `other` en metadatos |
| Formato de pesos | Checkpoint PyTorch `.pt` (`kvbits_qwen3-32b_sector1536_r4096_folded.pt`, 806,8 MB); los pesos del base en `bf16` |

## Arquitectura y entrenamiento

El codec factoriza la caché KV de las 64 capas de Qwen3-32B en un espacio compartido de `r = 4096` coordenadas `int4` (16 niveles impares, 2.048 bytes por token). Cada capa lee únicamente `r_layer = 1536` coordenadas: `g = 256` globales compartidas por todas las capas más 1280 de un sector local en anillo cíclico (768 B por capa), lo que reduce las lecturas lógicas de caché 2,67× por debajo de `bf16`. La atención conserva una ventana exacta con `sinks = 4`, `window = 128` y tamaño de bloque `block = 16`.

La decodificación usa un kernel CUDA de online-softmax que opera directamente sobre los códigos `int4` sin descomprimirlos a `bf16` ni materializar la matriz de puntuaciones. Los pesos del modelo base permanecen 100 % congelados; el codec se entrena offline mediante destilación propia con pérdida KL (`self-distilled KL healing`) durante 3.600 pasos, en 2,3 horas sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GiB. No se detalla la composición del conjunto de datos de destilación ni si hubo fases de RLHF o DPO.

## Capacidades

- Inferencia de Qwen/Qwen3-32B con caché KV comprimida 128× respecto a `bf16`, sin modificar los pesos del modelo base.
- Atención directa sobre códigos `int4` compartidos mediante kernel CUDA/Triton fusionado con online-softmax.
- Contexto largo: evaluado en las 8 tareas oficiales de LongBench y en RULER a 32k (single-needle, multi-key, multi-value y 5-hop variable tracking).
- Serving por lotes grandes: hasta lote de 320 con 10,24 millones de tokens en caché en 96 GiB.
- Integración directa con `transformers` mediante `kvbits.KVBitsCache` en `model.generate()` sin parchear el modelo, con el valor `attn_implementation="kvbits"`.
- CLI propia (`kvbits generate`) para pruebas rápidas.
- Capacidades de razonamiento, código, matemáticas o tool calling: no documentadas específicamente en la model card (dependen del modelo base, no evaluadas en esta ficha).

## Casos de uso

- Serving de chat con contexto largo y alta concurrencia: con 2 KB por token, un lote de 320 solicitudes de 32k tokens cabe en 98,65 GiB, algo imposible con caché exacta en `bf16` (que agota memoria a partir de lotes muy pequeños a 32k). Es el escenario principal que motiva la publicación.
- Procesamiento de documentos extensos (resúmenes, extracción de datos, QA sobre contratos o informes de decenas de miles de tokens) en una única GPU de 96 GiB, manteniendo la precisión del modelo base (100,59 % de la media de LongBench respecto a `bf16`).
- Evaluación offline de pipelines RAG con prompts largos y repetidos: la caché comprimida reduce la presión de memoria y permite reutilizar prefijos compartidos con coste de almacenamiento 128× menor.
- Investigación en mecanismos de atención y compresión de caché KV: el formato de sector global más anillo cíclico y el kernel de atención directa a `int4` sirven como base reproducible para experimentos de precisión y ancho de banda de memoria.
- Reducción de la huella de memoria en despliegues multiusuario con vLLM o servidores propios cuando el modelo de 32B ocupa ya gran parte de la GPU y la caché KV es el factor limitante.
- Prototipado rápido con `transformers`: el `KVBitsCache` se conecta a `model.generate()` sin reentrenar ni modificar el modelo, lo que permite comparar precisión y rendimiento contra FlashDecoding con un cambio de una línea.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a Qwen/Qwen3-32B en una NVIDIA RTX PRO 6000 Blackwell de 96 GiB.

Precisión en contexto largo (LongBench oficial de 8 tareas, 400 prompts por brazo; RULER 32k):

| Metodo | Cache por token | LongBench 8 tareas (avg, % de bf16) | RULER 32k (S / MK / MV / 5-hop VT) |
|---|---|---|---|
| `bf16` exacto | 262.144 B (1×) | 49,33 (100 %) | 100,0 % (100 / 100 / 100 / 100) |
| KVBits (2 KB/token) | 2.048 B (128×) | 49,62 (100,59 %) | 100,0 % (100 / 100 / 100 / 100) |

Rendimiento de serving a 32k con CUDA Graph (incluye codificación):

| Batch | `bf16` FlashDecoding | KVBits (2 KB/token, 128×) |
|---|---|---|
| B = 1 | 18,4 tok/s (74,02 GB) | 15,8 tok/s (66,55 GB) |
| B = 4 | 55,9 tok/s (99,20 GB, máximo antes de OOM) | 48,9 tok/s (66,85 GB) |
| B = 5 | OOM | 56,9 tok/s (66,95 GB) |
| B = 32 | OOM | 126,3 tok/s (69,73 GB) |
| B = 128 | OOM | 145,0 tok/s (79,32 GB) |
| B = 320 | OOM | 160,3 tok/s (98,65 GB; 10,24M tokens en caché; 2,87× pico) |
| B = 336 | OOM | 149,9 tok/s (100,26 GB; 10,75M tokens en caché; 84× lote) |

En lote 1 KVBits es algo más lento que FlashDecoding (15,8 frente a 18,4 tok/s), pero su ventaja aparece al escalar en lote, donde la caché exacta en `bf16` agota memoria. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento para este codec.

## Requisitos de hardware

- Linea base: 96 GiB de VRAM ocupados por Qwen3-32B en `bf16` (pesos ≈ 64 GB) más el codec de 806,8 MB. Con B = 1 y KVBits el uso medido es de 66,55 GB; con `bf16` exacto, 74,02 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GiB) para los resultados publicados; en la práctica, cualquier GPU con ≥ 80 GiB para un lote moderado, o varias GPU con tensor parallelism para contextos y lotes mayores.
- Consumer GPU: no cabe el modelo de 32B en `bf16` en GPUs de consumo estándar (24-48 GiB). KVBits no reduce los pesos del modelo base, solo la caché KV, por lo que no habilita por sí solo inferencia en una RTX 4090.
- Despliegue: paquete `kvbits` (instalable desde el repositorio de GitHub), integración con `transformers` y CLI `kvbits generate`; el kernel está implementado en CUDA con soporte de Triton y añade la opción `attn_implementation="kvbits"`. No se documenta integración directa con vLLM, TGI o llama.cpp.
- Latencia y throughput: 15,8 tok/s a B = 1, 48,9 a B = 4, 126,3 a B = 32 y 160,3 a B = 320 en 32k con un único RTX PRO 6000 Blackwell, según la tabla anterior.

## Comparativa con modelos similares

| Modelo / metodo | Parametros | Contexto | Cache KV | Licencia | Estado |
|---|---|---|---|---|---|
| KVBits Qwen3-32B (este codec) | 32B (base) + codec de 806,8 MB | Evaluado a 32k | 2.048 B/token (128×) | MITNC-1.0 | Publicado, 0 descargas |
| Qwen/Qwen3-32B con `bf16` exacto | 32B | 32k (y superior con RoPE scaling) | 262.144 B/token | Apache 2.0 (modelo base) | Publicado |
| Qwen/Qwen3-32B con FlashDecoding | 32B | 32k | Caché exacta `bf16` optimizada en kernel | Apache 2.0 (modelo base) | Publicado |
| Otros codecs de compresión KV (KIVI, KVQuant) | No aplicable (metodos) | Depende del modelo base | Compresión por capa, sin compartir entre capas | Diversas | No detallados en la información disponible |

La diferencia principal frente a métodos de cuantización KV por capa es la compartición entre capas con sector global + anillo cíclico y el kernel de atención directa a `int4`, evaluado con 100 % en RULER a 32k. No se dispone de comparativas cuantitativas con otros codecs en la fuente proporcionada.

## Limitaciones y advertencias

- Artefacto específico para Qwen/Qwen3-32B: el codec está entrenado para esa arquitectura y esos pesos; no es trasladable sin reentrenamiento a otros modelos ni a otras configuraciones de número de capas o dimensiones de cabeza.
- Requiere GPU NVIDIA con CUDA: el kernel de decodificación fusionado no tiene soporte documentado para CPU, Apple Silicon ni aceleradores no NVIDIA.
- En lote 1 KVBits rinde un 14 % menos (15,8 frente a 18,4 tok/s) que FlashDecoding; la ventaja aparece solo al escalar en lote o longitud de contexto.
- Todos los benchmarks publicados son del propio autor y se centran en LongBench y RULER; no hay evaluación independiente ni resultados de razonamiento, código o matemáticas.
- Longitud máxima soportada: el ejemplo emplea `max_len=32768`; no se documenta comportamiento a contextos mayores a través del codec.
- Licencia MITNC-1.0: es una licencia MIT modificada con cláusula "No Claude"; conviene revisar la compatibilidad con el uso previsto en producción antes de adoptarla.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción, historial de mantenimiento ni soporte de la comunidad.
- La compresión no reduce los pesos del modelo base: la huella en VRAM sigue dominada por los ≈ 64 GB de Qwen3-32B en `bf16`, por lo que no cambia los requisitos mínimos de GPU del modelo.
- Riesgo de alucinación: no cuantificado por el autor; cualquier análisis debe asumir el del modelo base Qwen3-32B.

## Enlaces

- Hugging Face: https://huggingface.co/lucianbicsi/kvbits-qwen3-32b
- Paper (arXiv 2612.40502): https://arxiv.org/abs/2612.40502
- Paper en Hugging Face: https://huggingface.co/papers/2612.40502
- Repositorio GitHub: https://github.com/hashgrid-labs/kvbits
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
