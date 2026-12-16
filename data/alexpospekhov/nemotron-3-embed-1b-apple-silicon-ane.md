# alexpospekhov/Nemotron-3-Embed-1B-Apple-Silicon-ANE

## Resumen

`alexpospekhov/Nemotron-3-Embed-1B-Apple-Silicon-ANE` es una conversión nativa para el Apple Neural Engine (ANE) del modelo de embeddings `nvidia/Nemotron-3-Embed-1B-BF16`, un retriever denso de 1.140 millones de parámetros y 16 capas basado en la arquitectura Ministral3. El trabajo lo publica el usuario alexpospekhov y su objetivo es ejecutar el modelo íntegramente en el motor neuronal de los chips Apple Silicon, sin uso alguno de la GPU Metal, de modo que esta quede libre para la decodificación de modelos de lenguaje locales.

El repositorio incluye dos variantes: una build Core ML 9 con paletización agrupada de 8 bits por canal (LUT8, grupo 32), que reduce el cuerpo del transformer de 1.748,3 MB a 878,6 MB y alcanza una latencia mediana de 47,23 ms, y una build Core AI en FP16 de 1.748,3 MB con 83,13 ms de mediana. Ambas mantienen un 100,0 % de Recall@1 en una suite de 24 consultas técnicas en ruso, inglés y español. Es relevante ahora porque demuestra que un retriever multilingüe de más de mil millones de parámetros puede correr en dispositivo con calidad prácticamente idéntica a la referencia FP32 y con un consumo de memoria compatible con portátiles Apple.

La tabla de embeddings de tokens (131.072 x 2.048) se externaliza a un sidecar binario FP16 de 536,9 MB mapeado en memoria con copia cero, de forma que el grafo ANE evita operaciones gather de gran tamaño. El modelo soporta truncado Matryoshka de la dimensión de salida (2.048 dimensiones completas, hasta 128 dimensiones con 16x de ahorro en el índice).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Ministral3 bidireccional, 16 capas, dispuesto en layout BC1S 1x1 convolution nativo de ANE |
| Parametros totales | 1.140 millones (1,14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Secuencia estática de 256 tokens (bucket estático); longitud máxima de entrenamiento no disponible |
| Tipos de cuantizacion | Core ML 9 paletización agrupada de 8 bits por canal (LUT8, grupo 32); Core AI FP16 |
| Idiomas soportados | Multilingüe (evaluado en ruso, inglés y español) |
| Licencia | OpenMDW-1.1 (etiqueta `license: other`) |
| Formato de pesos | Core ML `.mlpackage` y bundle Core AI `.h15c.aimodelc`, más sidecar binario FP16 `nemotron3_embed_tokens_f16.bin` |
| Dimensión de embedding | 2.048 (con truncado Matryoshka a 1.024, 512, 256 y 128) |
| Tamaño del repositorio | 3,2 GB |
| Librería | coreml |
| Modelo base | nvidia/Nemotron-3-Embed-1B-BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es un retriever denso Ministral3 de 16 bloques y 1.140 millones de parámetros. La conversión reescribe los 16 bloques en layout BC1S 1x1 convolution nativo de ANE, con bucket de secuencia estático de 256 y tablas RoPE precalculadas. La tabla de embeddings de tokens (131.072 x 2.048) se externaliza a un sidecar FP16 mapeado en memoria (536,9 MB / 512 MiB) para evitar operaciones gather grandes en el grafo ANE. Sobre el cuerpo del transformer se aplica paletización k-means agrupada de 8 bits con tamaño de grupo 32 mediante Core ML 9, lo que reduce el tráfico de DRAM del ANE. El plan de cómputo verificado por MLComputePlan reporta 913 operaciones ANE, 0 operaciones GPU y 0 operaciones CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La model card indica que el modelo base es `nvidia/Nemotron-3-Embed-1B-BF16` y enlaza un paper (arXiv:2612.02850), pero no detalla el proceso de entrenamiento. Como innovación técnica destacable, la conversión mantiene la calidad de recuperación con cuantización de 8 bits (coseno FP64 de 0,999083 frente a 0,999972 en FP16) y permite truncado Matryoshka con renormalización L2 posterior.

## Capacidades

- Generación de embeddings de texto para recuperación (feature-extraction) con salida de 2.048 dimensiones.
- Recuperación multilingüe y cross-lingual: evaluado en pares RU->EN, EN->RU, EN->EN y ES->EN.
- Truncado Matryoshka de la dimensión de salida con renormalización L2 (2.048, 1.024, 512, 256 y 128 dimensiones).
- Ejecución 100 % en Apple Neural Engine con 0 % de uso de GPU Metal.
- Soporte de máscara de atención y pesos de pooling (entradas `mask` y `pool_w` en la API de Core ML).
- No se mencionan capacidades de generación de texto, tool calling, agentes, visión ni audio; el pipeline es exclusivamente `feature-extraction`.

## Casos de uso

- Búsqueda semántica local en aplicaciones macOS: el modelo genera embeddings en el ANE en unos 47 ms por consulta, permitiendo indexar y recuperar documentos sin conexión y sin ocupar la GPU, que queda libre para un LLM local.
- RAG en dispositivo para asistentes personales: con vectores de 256 dimensiones (8x menos almacenamiento que 2.048) y Recall@1 del 95,8 % en la build LUT8, se puede mantener un índice vectorial compacto en un portátil Apple Silicon.
- Recuperación cross-lingual en ruso, inglés y español: útil para bases de conocimiento técnicas con documentación en varios idiomas, donde una consulta en español debe recuperar pasajes en inglés o ruso.
- Búsqueda de código y documentación técnica: la suite de evaluación emplea consultas técnicas; el modelo puede indexar repositorios o manuales y recuperar fragmentos relevantes por similitud semántica.
- Clasificación y deduplicación de documentos: los embeddings de 2.048 dimensiones permiten agrupar o detectar duplicados en corpus multilingües mediante similitud coseno.
- Filtrado previo en pipelines de LLM: usar el retriever para seleccionar los k fragmentos más relevantes antes de pasarlos a un modelo generativo, reduciendo el contexto enviado y el coste de inferencia.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el ANE sin GPU ni servicios externos, es adecuado para procesar documentos sensibles que no deben salir del dispositivo.

## Benchmarks y rendimiento

Resultados medidos en un Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC) sobre una suite propia de 24 consultas técnicas en ruso, inglés y español, comparados con referencias PyTorch FP32 con coseno y SNR calculados en FP64:

| Variante | Tamaño del cuerpo (MB) | Mediana (ms) | Coseno FP64 | Recall@1 |
|---|---:|---:|---:|---:|
| Core ML 9 ANE LUT8 | 878,6 | 47,23 | 0,999083 | 100,0 % |
| Core AI ANE FP16 | 1.748,3 | 83,13 | 0,999972 | 100,0 % |

En 48 llamadas de corpus en vivo, la build Core ML 9 LUT8 alcanza 48,85 ms de mediana (p10 de 47,12 ms) y 27,37 dB de SNR, con NDCG@10 de 1,0000 en los cuatro pares de idiomas; es 1,76x más rápida en modo aislado y 2,03x más rápida en las 48 llamadas de corpus que la build Core AI FP16 (mediana de corpus de 99,07 ms y 42,50 dB de SNR). Los tamaños de cuerpo excluyen el sidecar FP16 de 536,9 MB: 1,42 GB para LUT8 más sidecar y 2,29 GB para FP16 más sidecar.

Barrido de truncado Matryoshka en la build Core AI FP16 ANE sobre la misma suite de 24 consultas:

| Dimensiones de salida | Ahorro en índice | Recall@1 | NDCG@10 |
|---:|---:|---:|---:|
| 2048 | 1,0x | 100,0 % | 1,0000 |
| 1024 | 2,0x | 100,0 % | 1,0000 |
| 512 | 4,0x | 95,8 % | 0,9846 |
| 256 | 8,0x | 100,0 % | 1,0000 |
| 128 | 16,0x | 91,7 % | 0,9692 |

## Requisitos de hardware

- Memoria: el cuerpo LUT8 ocupa 878,6 MB más el sidecar FP16 de 536,9 MB (aproximadamente 1,42 GB en total); la variante FP16 requiere 1.748,3 MB más el sidecar (aproximadamente 2,29 GB). El repositorio completo pesa 3,2 GB.
- Hardware objetivo: Apple Silicon con Neural Engine de 16 núcleos; las mediciones se realizaron en un M3 Max con 48 GB de memoria unificada.
- GPU: no se usa GPU Metal (0 % de uso); el cómputo se reparte en 913 operaciones ANE, 0 de GPU y 0 de CPU.
- Sistemas operativos: Core ML 9 LUT8 requiere macOS 15 o superior; el bundle opcional Core AI `.h15c.aimodelc` está dirigido a M3 Max h15c con macOS 27.3 o superior y la variable `USE_OS_COREAI=1`.
- Despliegue: Core ML mediante `coremltools` con `compute_units=ct.ComputeUnit.CPU_AND_NE`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es Core ML/Core AI y no GGUF o safetensors.
- Latencia: mediana de 47,23 ms por consulta en LUT8 y 83,13 ms en FP16; en llamadas de corpus en vivo, 48,85 ms de mediana en LUT8. El throughput no se reporta explícitamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Nemotron-3-Embed-1B-Apple-Silicon-ANE (LUT8) | 1,14B | 256 tokens (bucket estático) | 47,23 ms mediana; Recall@1 100 % en la suite RU/EN/ES | OpenMDW-1.1 | Hugging Face, formato Core ML |
| Nemotron-3-Embed-1B-Apple-Silicon-ANE (FP16) | 1,14B | 256 tokens (bucket estático) | 83,13 ms mediana; Recall@1 100 % | OpenMDW-1.1 | Hugging Face, formato Core AI |
| nvidia/Nemotron-3-Embed-1B-BF16 (base) | 1,14B | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face, BF16 |

No se han publicado en la información disponible comparativas con otros modelos de embeddings de tamaño similar (por ejemplo, alternativas de la familia BGE o E5), por lo que no se incluyen cifras de esas alternativas.

## Limitaciones y advertencias

- La evaluación se limita a una suite propia de 24 consultas en ruso, inglés y español; no hay resultados en benchmarks públicos estándar como MMLU, MTEB o BEIR, por lo que la generalización fuera de ese dominio no está verificada.
- La secuencia estática de 256 tokens limita la longitud de los textos indexados; documentos más largos deben trocearse antes de generar embeddings.
- La cuantización LUT8 reduce el coseno FP64 a 0,999083 y el SNR a 27,37 dB frente a 0,999972 y 42,50 dB en FP16; para aplicaciones sensibles a la precisión puede preferirse la variante FP16 a costa de mayor tamaño y latencia.
- El truncado Matryoshka a 128 dimensiones baja el Recall@1 al 91,7 %, y el truncado a 512 en la build FP16 lo baja al 95,8 %; no conviene truncar sin revalidar sobre el corpus propio.
- La licencia OpenMDW-1.1 (etiqueta `license: other`) debe revisarse antes de uso comercial; no se detallan en la información disponible las restricciones concretas.
- El modelo está atado al ecosistema Apple: requiere Apple Silicon con Neural Engine y versiones específicas de macOS (15+ para Core ML 9, 27.3+ para Core AI), y no ofrece formatos alternativos para GPU NVIDIA o AMD.
- No se dispone de información sobre sesgos del modelo base ni sobre tasas de alucinación, ya que la tarea es de recuperación y no de generación.
- El repositorio tiene 33 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/Nemotron-3-Embed-1B-Apple-Silicon-ANE
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Repositorio GitHub: https://github.com/alexpospekhov/nemo-retriever-apple-silicon
- Colección en Hugging Face: https://huggingface.co/collections/alexpospekhov/nvidia-nemotron-retriever-on-apple-neural-engine-6b1e413f1c25be2686605b4d
- Paper: https://huggingface.co/papers/2612.02850
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- DOI: 10.57967/hf/12396
