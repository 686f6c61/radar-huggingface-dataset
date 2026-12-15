# kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn

## Resumen

Qwen4-35B-A3B-NVFP4-FP8-Attn es una cuantización de la comunidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kenwaylabs. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, diseñado para tareas de imagen-texto a texto (image-text-to-text) y con soporte de razonamiento en modo thinking. La cuantización combina expertos enrutados en NVFP4 con atención, atención lineal y experto compartido en FP8, manteniendo router, embeddings, `lm_head`, capa MTP y codificador de visión en BF16.

El objetivo de esta variante es reducir el ancho de banda de memoria por token de 6,7 GB a 3,8 GB respecto a BF16, manteniendo una calidad cercana a BF16 en tareas de razonamiento largo y difícil. Frente a la variante todo-NVFP4 del mismo autor, es aproximadamente un 12 % más lenta para un solo usuario pero con mejor fidelidad en pruebas de razonamiento. El modelo está pensado para servirse con vLLM mediante una imagen específica (`vllm/vllm-openai:qwen4`), ya que Qwen4 aún no está integrado en una release estable de vLLM. La licencia es Apache 2.0 y el repositorio ocupa 47,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención lineal, capa MTP y codificador de visión |
| Parámetros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados), FP8 (atención, atención lineal, experto compartido), BF16 (router, embeddings, `lm_head`, capa MTP, codificador de visión) |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y 3B activos por token, e incorpora atención lineal además de atención estándar, una capa MTP (multi-token prediction) para decodificación especulativa y un codificador de visión que habilita la modalidad image-text-to-text. La model card menciona también una tabla de n-gramas ("engram") de 20,5 GB que se carga en memoria de GPU por defecto y puede offloarse a disco con una penalización del 7–12 % en velocidad.

Esta variante de cuantización, producida con `llm-compressor` y el formato `compressed-tensors`, aplica NVFP4 a los expertos enrutados y FP8 a la atención, la atención lineal y el experto compartido. El router, los embeddings, `lm_head`, la capa MTP y el codificador de visión permanecen en BF16. El autor indica que el 12 de diciembre el repositorio incorporó la capa MTP actualizada de Qwen (publicada el 7 de diciembre), que mejora el segundo y tercer borrador especulativo; los pesos principales no cambiaron. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking (la model card menciona etiquetas think y un `reasoning-parser` específico `qwen4`).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión en BF16.
- Generación de código, con pruebas de velocidad sobre respuestas en Python.
- Razonamiento matemático y de sentido común en varios idiomas (pruebas en inglés y alemán con MGSM, MMLU-Pro y MMLU-ProX).
- Soporte de tool calling y function calling mediante `--tool-call-parser qwen4` y `--enable-auto-tool-choice` en vLLM.
- Decodificación especulativa con MTP (1, 2 o 3 borradores) y compartición de índice entre iteraciones MTP.
- Capacidades multilingües: la model card reporta resultados en inglés y alemán; no se detalla la lista completa de idiomas soportados.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Razonamiento largo y difícil con calidad cercana a BF16: el modelo está orientado a tareas de razonamiento prolongado (GPQA, MMLU-Pro) donde la variante FP8 en atención mantiene la fidelidad respecto a BF16 y reduce el consumo de memoria por token a 3,8 GB.
- Servicio de inferencia multiusuario en vLLM: con `--max-num-seqs 128` y MTP configurado, el autor reporta 568,3 tok/s totales con 32 usuarios, adecuado para despliegues con concurrencia moderada.
- Asistentes multimodales imagen-texto: el codificador de visión en BF16 permite responder preguntas sobre imágenes dentro de un pipeline image-text-to-text.
- Generación de código en producción: soporta tool calling y parser de tool calls en vLLM, integrable en pipelines que requieran llamadas a funciones.
- Razonamiento matemático multilingüe: con MGSM en alemán al 92,4 % (igual que BF16), es adecuado para tareas de matemáticas en inglés y alemán.
- Despliegue en hardware consumer de gama alta: el autor reporta 240 tok/s para un usuario en 2× RTX 3090 con tensor parallel 2, lo que permite servir el modelo en estaciones de trabajo con dos GPUs de 24 GB.
- Evaluación de cuantizaciones: útil como referencia para comparar NVFP4 puro frente a NVFP4+FP8 en atención mediante KLD y coincidencia de siguiente token frente a BF16.

## Benchmarks y rendimiento

Calidad (1.206 preguntas por modelo, thinking activado, hasta 30K tokens por respuesta):

| Benchmark | BF16 | NVFP4 | NVFP4-FP8-Attn (este) | RadixArk NVFP4 |
|---|---|---|---|---|
| GPQA Diamond, inglés (198) | 79,8 | 77,8 | 83,8 | 81,8 |
| GPQA Diamond, alemán (198) | 84,3 | 77,8 | 81,3 | 83,3 |
| MMLU-Pro (280) | 80,4 | 82,9 | 82,9 | 83,9 |
| MMLU-ProX, alemán (280) | 76,4 | 75,7 | 79,3 | 75,4 |
| MGSM, alemán (250) | 92,4 | 90,0 | 92,4 | 92,4 |
| Correctas de 1.206 | 995 | 977 | 1.012 | 1.004 |
| GPQA thinking, tokens mediana (inglés / alemán) | 695 / 828 | 941 / 1.142 | 776 / 783 | 764 / 756 |
| KLD medio frente a BF16, Wikitext-2 / chats inglés / alemán | – | 0,108 / 0,119 / 0,155 | 0,053 / 0,064 / 0,084 | 0,046 / 0,056 / 0,077 |
| Mismo siguiente token que BF16, inglés / alemán | – | 87,9 % / 85,4 % | 91,8 % / 89,2 % | 92,3 % / 89,7 % |

Velocidad (misma máquina y flags, contando desde el primer token):

| Escenario | NVFP4 | NVFP4-FP8-Attn (este) | RadixArk NVFP4 (solo expertos) |
|---|---|---|---|
| 1 usuario, texto real (inglés / alemán / código), MTP 2, tok/s | 92,2 | 83,9 | – |
| 32 usuarios, MTP 2, tok/s total | 588,3 | 568,3 | – |
| 1 usuario, texto real, MTP 1, tok/s | 88,4 | 77,3 | 63,9 |
| 1 usuario, MTP 1, tok/s | 81,4 | 72,3 | 59,4 |
| 32 usuarios, MTP 1, tok/s total | 546,7 | 546,7 | 521,1 |
| Espera del primer token, 1 / 32 usuarios, MTP 1 | 0,26 s / 5,4 s | 0,26 s / 4,6 s | 0,27 s / 6,2 s |
| 1 usuario sin MTP, texto real, tok/s | 58,0 | 51,8 | 41,0 |

En 2× RTX 3090 (build NVFP4, no esta variante, capa MTP anterior, tensor parallel 2, MTP 2, `lm_head` FP8, KV cache BF16, tabla n-grama en RAM de CPU, hasta 64 secuencias):

| Escenario | tok/s desde el primer token | Espera del primer token |
|---|---|---|
| 1 usuario, texto real (inglés / alemán / código) | 240 | 0,14 s |
| 1 usuario, prompts aleatorios de 1.024 tokens | 209 | 0,14 s |
| 32 usuarios | 1.495 total (47 por usuario) | 2,3 s |
| 128 usuarios, prompts cortos, MTP off | ~3.100 total | – |

## Requisitos de hardware

- Memoria de pesos: el autor indica 3,8 GB de pesos leídos por token frente a 6,7 GB en BF16; con la tabla n-grama de 20,5 GB en GPU, pesos + tabla + borrador ocupan 43,1 GiB.
- Con `--engram-config '{"disk_offload": true}'`, la tabla se mantiene en disco y los pesos ocupan 21,9 GiB, con una penalización del 7–12 % en velocidad.
- `lm_head` en BF16 ocupa 1,0 GB; si se cuantiza a FP8 con `--quantization-config '{"targets": {"*lm_head": "fp8_per_channel"}}'` se obtiene un 4–6 % de mejora con 2 borradores MTP (9–14 % con 1 borrador).
- GPU recomendadas: no se especifican modelos concretos; el autor reporta pruebas en 2× RTX 3090 con tensor parallel 2, lo que indica que el modelo cabe en dos GPUs consumer de 24 GB con la tabla n-grama en RAM de CPU.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (Qwen4 no está aún en una release de vLLM). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; con MTP 2 y texto real, 83,9 tok/s para un usuario y 568,3 tok/s totales con 32 usuarios en la máquina de referencia.
- Configuración de vLLM recomendada: `--kv-cache-dtype fp8`, `--attention-config.indexer_kv_dtype fp8`, `--speculative-config` con método MTP, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice`.
- Con 64 usuarios o más, MTP off ofrece mayor throughput total que MTP 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (correctas de 1.206) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | 35B totales / 3B activos | no disponible | 995 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 (todo NVFP4) | 35B / 3B | no disponible | 977 | Apache 2.0 | Hugging Face (kenwaylabs) |
| Qwen4-35B-A3B-NVFP4-FP8-Attn (este) | 35B / 3B | no disponible | 1.012 | Apache 2.0 | Hugging Face (kenwaylabs) |
| RadixArk NVFP4 (solo expertos) | 35B / 3B | no disponible | 1.004 | no disponible | no disponible |

La variante de este repositorio obtiene la mejor puntuación total en la batería de 1.206 preguntas del autor (1.012 frente a 995 de BF16 y 977 de NVFP4 puro), con un KLD medio frente a BF16 de 0,053 en Wikitext-2, inferior al 0,108 del build NVFP4. Frente a RadixArk NVFP4, el KLD es ligeramente superior (0,053 frente a 0,046) pero la puntuación total es mayor (1.012 frente a 1.004). El autor advierte que con una sola respuesta muestreada por pregunta hay aproximadamente ±1 punto de ruido.

## Limitaciones y advertencias

- Cuantización de la comunidad, no afiliada a Qwen: el autor lo indica explícitamente.
- Requiere una imagen específica de vLLM (`vllm/vllm-openai:qwen4`) porque Qwen4 no está en una release estable; la cuantización opcional de `lm_head` a FP8 necesita el PR #70214 de vLLM y la imagen `qwen4` la ignora para este modelo.
- La cuantización opcional de `lm_head` a FP8 incrementa el KLD frente a BF16 de 0,053 a 0,056 en Wikitext-2, sin cambios fiables en IFEval ni MATH-500.
- La tabla n-grama de 20,5 GB en GPU eleva el consumo a 43,1 GiB; sin ella (offload a disco) la velocidad cae un 7–12 %.
- Con MTP 2, el rendimiento varía aproximadamente ±3 % entre ejecuciones en días distintos.
- La variante todo-NVFP4 es un 12 % más rápida para un solo usuario; esta variante prioriza calidad en razonamiento largo.
- Las respuestas que alcanzan el límite de 30K tokens se cuentan como incorrectas en la evaluación del autor; el build NVFP4 puro alcanzó 44 de 396 en GPQA frente a 28 de BF16.
- No se dispone de información sobre sesgos, idiomas soportados oficialmente, longitud de contexto ni restricciones adicionales de licencia más allá de Apache 2.0.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante todo-NVFP4 del mismo autor: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
- PR de vLLM #70214 (cuantización de `lm_head` a FP8): https://github.com/vllm-project/vllm/pull/70214
