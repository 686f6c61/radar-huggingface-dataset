# Eureka-COM/MistralMosaic-24B-Instruct-GGUF

## Resumen

MistralMosaic-24B-Instruct es un modelo de investigación desarrollado por Eureka-COM que sustituye la atención de las 40 capas de Mistral-Small-24B-Instruct-2501 por memorias del mecanismo Two-stage Memory Mosaics+ de Meta, destilando después el comportamiento del modelo original. El resultado es un transformer híbrido con atención reemplazada por módulos de memoria asociativa, pensado para explorar alternativas a la atención clásica en modelos conversacionales. Esta ficha cubre la versión GGUF, cuantizada con llama.cpp para su ejecución local.

El modelo conserva el formato de chat del profesor (Mistral-Small-24B-Instruct-2501) y responde en inglés y japonés, pero su capacidad de recordar información previa de la conversación es limitada: según el autor, solo recupera correctamente lo dicho más de unos 256 tokens atrás en aproximadamente un tercio de los casos. No obstante, la perplexity se mantiene muy cerca del BF16 incluso en cuantizaciones agresivas, y todos los ficheros publicados pasan las pruebas de chat del autor.

La relevancia de esta ficha reside en que la arquitectura `mistral-mosaic` no es compatible con llama.cpp upstream: requiere el fork `Eureka-COM/llama.cpp-mosaic` (release mosaic-b2 o superior) para cargar los pesos. Con 31.145.308.800 parámetros reales en safetensors (pese al nombre "24B"), el repositorio GGUF ocupa 324,9 GB e incluye desde BF16 hasta Q2_K, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `mistral-mosaic` (atención de 40 capas sustituida por memorias Two-stage Memory Mosaics+) |
| Parametros totales | 31.145.308.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Configurable en llama.cpp; por defecto 4096, ejemplos con 8192; consumo de memoria de ~0,78 MiB por token de contexto |
| Tipos de cuantizacion | BF16, Q8_0_L, Q8_0, Q6_K_L, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K |
| Idiomas soportados | Inglés y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 dividido en dos partes por el límite de 50 GB por fichero de HF); safetensors disponible en el modelo base |
| Modelo base | Eureka-COM/MistralMosaic-24B-Instruct (a su vez derivado de Mistral-Small-24B-Instruct-2501) |
| Tamaño del repo | 324,9 GB |
| Descargas | 2.585 |
| Fecha de creación | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Small-24B-Instruct-2501 y reemplaza la atención de sus 40 capas por memorias del mecanismo Two-stage Memory Mosaics+ de Meta. Tras esa sustitución, se destila el comportamiento del modelo original (el "profesor") para recuperar la capacidad conversacional. El resultado es una arquitectura propietaria denominada `mistral-mosaic`, que no es compatible con llama.cpp estándar y exige el fork `Eureka-COM/llama.cpp-mosaic` (release mosaic-b2 o superior para `llama-server`; en mosaic-b1 el servidor fallaba en el segundo mensaje de un chat).

Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card sí detalla el proceso de cuantización: la importance matrix `imatrix.gguf` se calculó sobre 200 fragmentos de 512 tokens de artículos de Wikipedia en inglés y japonés más chats held-out, ninguno usado en entrenamiento. Los pesos de la memoria del cluster no reciben valores de esta matriz (se calculó documento a documento), por lo que IQ3_XXS mantiene esos pesos en Q4_K. La línea de publicación se fijó antes de medir: los ficheros de 3 bits o menos se publican solo si su perplexity es como máximo 1,30 veces la de BF16 y pasan las 5 pruebas de chat; IQ2_M (ratio 1,404) e IQ2_XS (ratio 1,861) no pasaron y no se publicaron.

## Capacidades

- Generación de texto conversacional en inglés y japonés, en el formato de chat del profesor (Mistral-Small-24B-Instruct-2501) con su system prompt por defecto.
- Razonamiento y respuesta multi-turno, aunque con recall débil más allá de ~256 tokens de contexto previo.
- Codificación y matemáticas: no hay datos específicos publicados en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües limitadas a inglés y japonés.
- Capacidades especiales: ninguna documentada (sin visión, audio ni modo thinking explícito).
- Compatible con endpoints (`endpoints_compatible` en los tags) y con el servidor `llama-server --jinja` para plantilla de chat embebida.

## Casos de uso

- Investigación sobre alternativas a la atención: el modelo permite experimentar con Memory Mosaics+ en un transformer de 31B parámetros y comparar su comportamiento frente a atención clásica en tareas conversacionales.
- Despliegue local en GPU de consumo: con cuantizaciones IQ4_XS (16,8 GB) o Q4_K_M (18,7 GB) cabe en GPUs de 24 GB como la RTX 4090, permitiendo probar la arquitectura sin infraestructura de datacenter.
- Experimentos de destilación: sirve como caso de estudio de destilación de un modelo profesor (Mistral-Small-24B) hacia una arquitectura con memoria asociativa, útil para investigar qué se preserva y qué se pierde.
- Chat de demostración en inglés o japonés: con `llama-server` y la página de chat integrada, se puede levantar una demo local en un solo comando mediante los scripts `run.ps1` / `run.sh`.
- Evaluación de cuantización: la tabla de perplexity y velocidad por cuantización permite estudiar el impacto de la compresión en arquitecturas con memoria, incluyendo el trato especial de los pesos del cluster de memoria.
- Benchmarking de forks de llama.cpp: útil para validar el fork `llama.cpp-mosaic` y comparar su rendimiento (tokens/s) frente a llama.cpp upstream en otras arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye perplexity medida con `llama-perplexity -c 512 --chunks 64` sobre Wikipedia en inglés y japonés no usada en entrenamiento ni en la importance matrix, además de velocidad de generación en una NVIDIA B300 con todas las capas en GPU:

| Fichero | Tamaño | Perplexity (± ) | Ratio vs BF16 | Chat check | Velocidad (tokens/s) |
|---|---|---|---|---|---|
| BF16 (2 partes) | 62,3 GB | 4,620 ± 0,079 | 1,000 | 5/5 | 50 |
| Q8_0_L | 34,4 GB | 4,625 ± 0,079 | 1,001 | 5/5 | 60 |
| Q8_0 | 33,1 GB | 4,627 ± 0,079 | 1,002 | 5/5 | 61 |
| Q6_K_L | 25,9 GB | 4,630 ± 0,079 | 1,002 | 5/5 | 64 |
| Q6_K | 25,6 GB | 4,628 ± 0,079 | 1,002 | 5/5 | 65 |
| Q5_K_M | 22,0 GB | 4,649 ± 0,079 | 1,006 | 5/5 | 65 |
| Q4_K_M | 18,7 GB | 4,707 ± 0,081 | 1,019 | 5/5 | 67 |
| Q4_K_S | 17,8 GB | 4,720 ± 0,081 | 1,022 | 5/5 | 68 |
| IQ4_XS | 16,8 GB | 4,735 ± 0,082 | 1,025 | 5/5 | 75 |
| Q3_K_L | 15,8 GB | 4,881 ± 0,085 | 1,057 | 5/5 | 68 |
| Q3_K_M | 14,8 GB | 4,907 ± 0,086 | 1,062 | 5/5 | 70 |
| IQ3_S | 13,7 GB | 4,932 ± 0,088 | 1,068 | 5/5 | 59 |
| IQ3_XXS | 12,7 GB | 5,393 ± 0,099 | 1,167 | 5/5 | 63 |
| Q2_K | 11,4 GB | 5,999 ± 0,114 | 1,298 | 5/5 | 76 |

Las velocidades se midieron en una NVIDIA B300; el autor advierte que en GPUs menores serán inferiores. El chat check consiste en 5 conversaciones (3 primeros turnos held-out de las fuentes de entrenamiento y 2 preguntas fijas, en inglés y japonés), greedy, hasta 1.536 tokens, considerando éxito si la respuesta no está vacía y termina en EOS.

## Requisitos de hardware

- VRAM estimada: desde ~11,4 GB (Q2_K) hasta ~62,3 GB (BF16), pasando por ~18,7 GB (Q4_K_M), ~22,0 GB (Q5_K_M) y ~33,1 GB (Q8_0). Añadir ~0,78 MiB por token de contexto para la memoria larga.
- GPUs recomendadas: NVIDIA B300 para las velocidades publicadas; A100/H100 para BF16 y Q8_0; RTX 4090 (24 GB) o similar para Q4_K_M, Q5_K_M e IQ4_XS.
- Cabe en GPU de consumo: sí, con cuantizaciones de Q5_K_M hacia abajo en GPUs de 24 GB; IQ4_XS (16,8 GB) y Q4_K_M (18,7 GB) son las opciones más equilibradas.
- Despliegue: exclusivamente con el fork `Eureka-COM/llama.cpp-mosaic` (release mosaic-b2 o superior para `llama-server`). Paquetes precompilados para Windows CUDA 13.5/12.4/CPU y Linux CUDA 12.8/CPU. No compatible con vLLM, TGI, Ollama ni llama.cpp upstream.
- Latencia y throughput: 50 tokens/s en BF16 y hasta 76 tokens/s en Q2_K sobre B300. En GPUs menores, inferiores. El servidor relee todo el prompt en cada mensaje nuevo (sin reutilización de caché ni context shifting), por lo que las conversaciones largas se ralentizan progresivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MistralMosaic-24B-Instruct-GGUF | 31,1B | Configurable (4K–8K en ejemplos) | Apache 2.0 | GGUF | Arquitectura `mistral-mosaic`, requiere fork de llama.cpp |
| Mistral-Small-24B-Instruct-2501 | 24B aprox. | 32K (según modelo original) | Apache 2.0 | safetensors, GGUF | Modelo profesor; atención estándar, compatible con llama.cpp upstream |
| MistralMosaic-24B-v2 | no disponible | no disponible | Apache 2.0 | GGUF | Variante base del mismo autor, ejecutable con `MOSAIC_MODEL=v2` |

La comparación con alternativas de la misma categoría (modelos de ~24–32B para chat) queda limitada porque no se han publicado benchmarks estándar del modelo en la información disponible. El modelo profesor Mistral-Small-24B-Instruct-2501 es la referencia natural, pero no se ofrecen métricas comparativas directas más allá de la perplexity y la observación cualitativa del autor sobre el recall.

## Limitaciones y advertencias

- Recall débil: solo recuerda correctamente lo dicho más de ~256 tokens atrás en aproximadamente un tercio de los casos, lo que lo hace inadecuado para conversaciones largas con dependencia de contexto.
- Sin reutilización de caché ni context shifting: el servidor relee todo el prompt en cada mensaje, por lo que las conversaciones largas se ralentizan y no se puede recortar la secuencia a una posición anterior.
- Un documento por secuencia en las herramientas de línea de comandos y el servidor.
- Incompatibilidad con llama.cpp upstream: requiere el fork `llama.cpp-mosaic` (mosaic-b2 o superior); en mosaic-b1 el servidor falla en el segundo mensaje.
- Idiomas limitados a inglés y japonés; no se documenta soporte de castellano.
- Riesgo de alucinación: no cuantificado en la información disponible, pero esperable en un modelo destilado con recall limitado.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la arquitectura no estándar y el fork necesario añaden complejidad operativa y de mantenimiento.
- Las pruebas del autor son cortas (5 chats por fichero) y solo demuestran que cada fichero responde, no que mida calidad conversacional de forma exhaustiva.
- El nombre "24B" no coincide con los 31,1B parámetros reales en safetensors.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Eureka-COM/MistralMosaic-24B-Instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Eureka-COM/MistralMosaic-24B-Instruct
- Fork de llama.cpp requerido: https://github.com/Eureka-COM/llama.cpp-mosaic
- Releases del fork (paquetes precompilados): https://github.com/Eureka-COM/llama.cpp-mosaic/releases
- Script de arranque Windows: https://raw.githubusercontent.com/Eureka-COM/llama.cpp-mosaic/mosaic/scripts/mosaic/run.ps1
- Script de arranque Linux: https://raw.githubusercontent.com/Eureka-COM/llama.cpp-mosaic/mosaic/scripts/mosaic/run.sh
- README en japonés: https://huggingface.co/Eureka-COM/MistralMosaic-24B-Instruct-GGUF/blob/main/README_ja.md
