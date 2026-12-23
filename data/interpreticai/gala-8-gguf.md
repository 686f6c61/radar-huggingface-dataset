# InterpreticAI/GALA-8-GGUF

## Resumen

GALA-8 es una edición de contexto largo del modelo multimodal Inkling 2 Mini, desarrollada y publicada por INTERPRETIC AI. Se distribuye en formato GGUF cuantizado para su uso con llama.cpp y combina una arquitectura MoE (mixture of experts) con compresión de la caché KV, lo que permite manejar ventanas de contexto de hasta 1.048.576 tokens con un consumo de memoria muy reducido: 2,25 KiB por token en lugar de los 18 KiB de una caché KV en FP8.

El modelo base, Inkling 2 Mini de Thinking Machines, tiene 26.428.473.856 parámetros totales según los metadatos del Hub. GALA-8 añade una capa de optimización de contexto largo y cuantización con imatrix, con variantes que van desde 10,86 GB (IQ2_S-MX4) hasta 28,22 GB (Q8_0), más un proyector de visión F16 de 0,64 GB para entrada de imágenes.

Su relevancia actual radica en que demuestra que es posible procesar contextos de un millón de tokens en GPUs de consumo (RTX 3090 de 24 GB y RTX 5090 de 32 GB) con tasas de prefill de 4.353 a 15.173 tokens por segundo, manteniendo una precisión cercana al modelo original en tareas de razonamiento y recuperación de información en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con compresión de caché KV |
| Parametros totales | 26.428.473.856 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q8_0, Q4_K_M (imatrix), Q2_K-IQ4NL, IQ2_S-MX4; proyector de visión F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

GALA-8 se construye sobre Inkling 2 Mini, un modelo de arquitectura MoE con capacidad multimodal (image-text-to-text). La innovación principal de esta edición es la compresión de la caché KV: el modelo utiliza 2,25 KiB por token en la caché de atención completa, frente a los 18 KiB que ocuparía una caché KV en FP8. En una ventana de 1.048.576 tokens, esto supone 2,25 GiB en lugar de 18 GiB, excluyendo el resto de memoria GPU.

El entrenamiento del modelo base no está detallado en la información disponible. La cuantización se realizó con imatrix para las variantes Q4_K_M y Q2_K-IQ4NL, y el modelo incluye un modo de prefill disperso (sparse prefill) activado por defecto para entradas largas. Este modo permite que los tokens posteriores de un chunk afecten a posiciones anteriores, por lo que las cachés de prefijo pueden diferir entre peticiones; para tareas sensibles al prefijo o evaluación de perplejidad, el autor recomienda desactivarlo.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de contexto largo de hasta 1.048.576 tokens con memoria reducida.
- Entrada de imágenes mediante el proyector de visión F16 (`mmproj-GALA-8-F16.gguf`).
- Recuperación de información en contexto largo: el modelo recuperó 12 de 12 needles entre 250K y 1M tokens.
- Razonamiento matemático (GSM8K) y conocimiento general (MMLU, CTI-MCQ).
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar hasta 1M de tokens en una sola secuencia, lo que permite analizar libros completos, expedientes legales o bases de código sin fragmentación. Con 2,25 GiB de caché KV a 1M de tokens, cabe en GPUs de 24 GB con cuantización Q2_K-IQ4NL.
- Recuperación de información en contexto largo (needle in a haystack): el modelo recuperó 12 de 12 needles entre 250K y 1M tokens, lo que lo hace adecuado para sistemas de preguntas y respuestas sobre corpus masivos.
- Asistente multimodal local: con el proyector de visión F16 (0,64 GB), puede procesar imágenes junto con texto en un servidor llama.cpp local, útil para transcripción de documentos escaneados o análisis de capturas.
- Razonamiento matemático en producción: con un 96,7% en GSM8K (variante NVFP4), es adecuado para resolución de problemas aritméticos en pipelines automatizados.
- Evaluación de conocimiento general: con un 79,0% en MMLU, puede emplearse en sistemas de clasificación y respuesta a preguntas de dominio general.
- Despliegue en GPU de consumo: las variantes Q2_K-IQ4NL (11,86 GB) e IQ2_S-MX4 (10,86 GB) caben en GPUs de 12 GB, lo que permite ejecutar un modelo de 26.400 millones de parámetros en hardware asequible.
- Procesamiento de código en contexto largo: la ventana de 1M tokens permite analizar repositorios completos en una sola pasada, aunque no se dispone de benchmarks específicos de código en la información proporcionada.

## Benchmarks y rendimiento

Resultados de la variante GALA-8-NVFP4 comparados con el modelo original Inkling 2 Mini:

| Benchmark | GALA-8-NVFP4 | Modelo original |
|---|---:|---:|
| GSM8K | 96,7% | 96,4% |
| MMLU | 79,0% | 78,4% |
| CTI-MCQ | 73,6% | 72,0% |
| Needle retrieval (250K-1M) | 12/12 | no disponible |

Rendimiento de prefill en llama.cpp con `GALA-8-Q2_K-IQ4NL.gguf` y el parche correspondiente (tok/s):

| Tokens de entrada | RTX 5090 · 32 GB | RTX 3090 · 24 GB (350 W) |
|---:|---:|---:|
| 4.096 | 20.525 | 5.816 |
| 16.384 | 19.010 | 5.345 |
| 32.768 | 17.775 | 5.010 |
| 65.536 | 17.117 | 4.901 |
| 131.072 | 16.712 | 4.801 |
| 262.144 | 16.360 | 4.528 |
| 524.288 | 15.920 | 4.404 |
| 1M | 15.173 | 4.353,5 |

Con la RTX 3090 a 425 W, la tasa de prefill reportada es de aproximadamente 6.000 tok/s (longitud de entrada no especificada). Con el límite de 350 W y la opción `GGML_CUDA_INT4_TC_MODE=1`, se alcanzaron 7.010 tok/s a 4.096 tokens de entrada.

En vLLM, GALA-8 alcanzó 14.824 tok/s de prefill a 1M de tokens en una RTX 5090. La RTX 3090 sostuvo aproximadamente 6.000 tok/s hasta 983K tokens en la ejecución de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q8_0 (28,22 GB): GPUs de 32 GB o memoria unificada.
  - Q4_K_M (17,71 GB): GPUs de 24 GB o más.
  - Q2_K-IQ4NL (11,86 GB): GPUs de 12 GB o 16 GB (recomendada).
  - IQ2_S-MX4 (10,86 GB): GPUs de 12 GB (la más pequeña).
  - Proyector de visión F16: 0,64 GB adicionales.
- GPUs recomendadas: RTX 5090 (32 GB) y RTX 3090 (24 GB), con parches específicos incluidos en el repositorio. Para Q8_0 se requieren GPUs de 32 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 5090 con las variantes cuantizadas; las variantes Q2 caben en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp (con parche obligatorio, commit `53e4a1a`), vLLM (los resultados de prefill a 1M se obtuvieron con vLLM), llama-server.
- Latencia y throughput: prefill de 15.173 tok/s (RTX 5090) y 4.353,5 tok/s (RTX 3090 a 350 W) a 1M de tokens. La velocidad de decodificación no está disponible en la información proporcionada.
- Requisitos de compilación: Linux, Bash, Git, CLI `hf`, compilador C++, CMake, Ninja y CUDA Toolkit (probado con CUDA 13.2). Para RTX 5090 se necesita CMake y toolkit compatibles con `120a`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GALA-8 (este) | 26,4B | 1M tokens | Apache 2.0 | GGUF | Compresión KV 2,25 KiB/token; multimodal |
| Inkling 2 Mini (base) | 26,4B | no disponible | no disponible | no disponible | Modelo original de Thinking Machines; GALA-8 es su edición de contexto largo |
| GALA-8-NVFP4 | 26,4B | 1M tokens | Apache 2.0 | NVFP4 | Variante del mismo modelo en otro formato; GSM8K 96,7%, MMLU 79,0% |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El prefill disperso está activado por defecto para entradas largas: los tokens posteriores de un chunk pueden afectar a posiciones anteriores, por lo que las cachés de prefijo pueden diferir entre peticiones. Para tareas sensibles al prefijo o evaluación de perplejidad, debe desactivarse (`GALA_SPARSE_PREFILL=0`).
- llama.cpp estándar no puede cargar el layout KV de GALA-8: es obligatorio aplicar uno de los parches incluidos (RTX 3090 o RTX 5090) sobre un checkout limpio del commit `53e4a1a`. No aplicar el parche original primero.
- Los resultados de vLLM (14.824 tok/s a 1M en RTX 5090) no son las velocidades de los archivos GGUF; son mediciones separadas.
- Las cifras de memoria de la caché KV (2,25 GiB a 1M) excluyen el resto de uso de memoria GPU.
- El límite de contexto (`-c`) incluye tanto entrada como salida; si falla la asignación de memoria, debe reducirse.
- Los idiomas soportados no están disponibles en la información proporcionada.
- Los sesgos conocidos no están documentados en la información disponible.
- El riesgo de alucinación no está cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las obligaciones de atribución.
- El modelo requiere un cliente que aplique la plantilla de chat correcta.
- Para la RTX 5090 se necesita una versión de CMake y un toolkit CUDA compatibles con `120a`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/GALA-8-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante NVFP4: https://huggingface.co/InterpreticAI/GALA-8-NVFP4
- Repositorio GitHub con parches e instrucciones: https://github.com/INTERPRETIC/gala-8-llama.cpp
- Guía de configuración original: https://github.com/INTERPRETIC/gala-8-llama.cpp/blob/90022b42aef58c435ec7b4b00512b67d5f161dd4/README.md
- Commit de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/commit/53e4a1aa6f88a40e9046d23f43b28e9d6c32b8ee
- Parche RTX 3090: https://huggingface.co/InterpreticAI/GALA-8-GGUF/resolve/main/patches/rtx3090.patch
- Parche RTX 5090: https://huggingface.co/InterpreticAI/GALA-8-GGUF/resolve/main/patches/rtx5090.patch
- Parche original de llama.cpp: https://huggingface.co/InterpreticAI/GALA-8-GGUF/resolve/main/gala8-llama.cpp.patch
- Sumas de verificación SHA256: https://huggingface.co/InterpreticAI/GALA-8-GGUF/resolve/main/SHA256SUMS.txt
