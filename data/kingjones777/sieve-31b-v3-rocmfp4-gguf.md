# kingjones777/Sieve-31B-v3-ROCmFP4-GGUF

## Resumen

Sieve-31B-v3-ROCmFP4-GGUF es una cuantización de 4 bits del modelo multimodal `sthanika-ai/Sieve-31B-v3`, un modelo de 31.270 millones de parámetros de la familia Gemma 4 31B Instruct con licencia Apache-2.0. Lo publica el usuario `kingjones777` en formato GGUF con un esquema de cuantización específico para GPU AMD, denominado ROCmFP4, con 4,5 bits por peso y dos escalas por cada 32 pesos.

El artefacto está diseñado exclusivamente para AMD Strix Halo (gfx1151), en concreto la plataforma Ryzen AI MAX+ 395 con 128 GB de memoria unificada. Empaqueta tres ficheros: los pesos cuantizados (16,8 GB), un proyector de visión en BF16 (1,2 GB) y un drafter MTP de Gemma 4 31B Instruct en Q8_0 (0,5 GB) para decodificación especulativa. La cuantización logra una perplejidad de 594,4 frente a 575,8 del Q8_0 de referencia (1,0323×).

Su relevancia práctica reside en que permite ejecutar un modelo multimodal de ~31B en hardware consumer con memoria unificada, manteniendo soporte de tool calling y decodificación especulativa, aunque con restricciones severas: requiere un build de llama.cpp que implemente los tipos `Q4_0_ROCMFP4_*` y no carga en llama.cpp estándar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4 31B Instruct), con capas de atención de ventana deslizante |
| Parametros totales | 31.270 millones (según el autor); alcance no verificado por Hugging Face |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No especificada como límite oficial; se han medido pruebas con `-c 32768` y prompts de 28.225 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso) en capas feed-forward y atención; Q6_K en `token_embd`; FP32 en normas y escalas; BF16/FP32 en el proyector de visión; Q8_0 en el drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (los pesos base); el drafter MTP queda bajo los términos de uso de Gemma |
| Formato de pesos | GGUF (ftype 102, `Q4_0_ROCMFP4_COHERENT`) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Gemma 4 31B Instruct, con `tie_word_embeddings = true` (no existe `output.weight` y el tensor `token_embd.weight` actúa como cabeza de salida, almacenado en Q6_K). La arquitectura incluye capas con ventana deslizante, lo que según el autor provoca que sin MTP se fuerce un reprocesado completo del prompt por falta de datos de caché.

Los detalles de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada. La cuantización se realizó desde los safetensors originales con `convert_hf_to_gguf.py --outtype bf16`, aplicando posteriormente el esquema ROCmFP4 con representación de 4,5 bits por peso y dos escalas por cada 32 pesos, más una calibración imatrix y el tensor de embeddings/head en Q6_K. El paquete añade el proyector de visión en BF16 y el drafter MTP oficial de Gemma 4 31B Instruct para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno mediante el servidor `llama-server` con plantillas Jinja (`--jinja`).
- Entrada de imágenes (pipeline `image-text-to-text`) usando `mmproj-BF16.gguf`; no puede combinarse con MTP en este stack.
- Capacidad de razonamiento interno: las respuestas de las pruebas realizadas aparecieron en el canal de razonamiento (etiquetas think), dejando el contenido visible vacío.
- Tool calling y function calling: en pruebas del autor, suite de herramientas con 7/8 en modo obligatorio y 7/8 en modo automático; ejemplo de llamada correcta a `get_weather` con `{"city":"Paris"}` y `finish=tool_calls`.
- Decodificación especulativa con drafter MTP (Gemma 4 31B Instruct assistant): aceptación de borradores de entre el 57,1% y el 100% según el prompt, con longitud media aceptada de hasta 4,39 tokens.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).
- No se documentan capacidades de audio.

## Casos de uso

- Asistente conversacional local en equipos Strix Halo: el modelo gestiona diálogos multi-turno con prompts de hasta 16.000 tokens y prefill de ~192 tokens/s, lo que permite sesiones de chat con contexto amplio sin salida a la nube.
- Automatización de agentes con herramientas en escritorio: la tasa de acierto de 7/8 en la suite de tool calling lo hace utilizable para agentes que invocan APIs locales (clima, calendario, ficheros), siempre que el prompt sea corto o no se use el drafter.
- Procesamiento de documentos con imágenes: el proyector BF16 permite pasar capturas, diagramas o páginas escaneadas junto al prompt de texto, útil para extracción de datos estructurados en pipelines offline.
- Generación de código asistida: con decodificación media de 11,67 tokens/s en prompts de código, sirve para autocompletado y generación de fragmentos en IDE sobre GPU AMD integrada.
- Evaluación de cuantizaciones en investigación: el paquete ofrece un caso reproducible de ROCmFP4 con perplejidad medida (594,44 frente a 575,85 en Q8_0) y hashes SHA-256, útil como referencia para estudiar degradación de cuantización en modelos de 31B.
- Prototipado multimodal sin GPU dedicada: al caber en memoria unificada de 128 GB, permite experimentar con un modelo image-text-to-text de ~31B sin disponer de A100 ni H100.
- Inferencia de baja concurrencia con decodificación especulativa: con `--parallel 1` y MTP se alcanzan entre 23,59 y 36,21 tokens/s en prompts cortos, adecuado para aplicaciones de un solo usuario.

## Benchmarks y rendimiento

Perplejidad (llama-perplexity, corpus `kit holdout.txt` de 74.993 bytes, `n_ctx=4096`, `--chunks 5`, `-ngl 999 -fa on -fit off`, AMD Ryzen AI MAX+ 395):

| Fichero | PPL | Ratio vs Q8_0 |
|---|---:|---:|
| Q8_0 de referencia | 575,8471 | 1,000 |
| COHERENT (este fichero) | 594,4354 | 1,0323 |

Decodificación con drafter (prompts cortos, `-c 4096`):

| Tokens de prompt | Decode tok/s | Borradores aceptados | Longitud media aceptada |
|---:|---:|---:|---:|
| 23 | 34,21 | 11/11 (1,000) | 3,75 |
| 30 | 36,21 | 61/72 (0,847) | 4,39 |
| 26 | 23,59 | 40/70 (0,571) | 3,22 |

Prefill y decode sin drafter (medias de 2 ejecuciones, harness speed256, `-c 32768`, `max_tokens` 256, temperatura 0):

| Prompt | Prefill tok/s | Decode tok/s |
|---|---:|---:|
| p1k (1.600 tokens) | 263,85 | 10,8 |
| p8k (14.064 tokens) | 229,3 | 10,2 |
| p16k (28.225 tokens) | 192,35 | 9,5 |

No se publican benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Documentado por el autor: 6/6 respuestas de texto idénticas entre las dos pasadas de velocidad, y prompt-cache restore con MTP omitido por `spec-boundary-mismatch`.

## Requisitos de hardware

- Memoria: alrededor de 19,4 GB de pesos totales (16,8 GB del GGUF principal, 1,2 GB del proyector de visión, 0,5 GB del drafter). Con contexto de 32.768 tokens conviene reservar espacio adicional para KV cache en memoria unificada.
- Hardware objetivo: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada. No hay requisitos publicados para otras GPU.
- No está validado en GPU NVIDIA (RTX 4090, A100, H100) ni en Mac: los tipos `Q4_0_ROCMFP4_*` son específicos para AMD.
- Opciones de despliegue: exclusivamente `llama-server` desde un build de llama.cpp que implemente `Q4_0_ROCMFP4_*`. No carga en llama.cpp estándar, Ollama ni LM Studio. No hay soporte documentado para vLLM o TGI.
- Latencias y throughput: con MTP y prompts cortos, 23,59–36,21 tok/s; sin drafter, 9,5–10,8 tok/s de decode con prompts de 1k–16k y prefill de 192–264 tok/s.
- Modo visión: requiere `--mmproj mmproj-BF16.gguf` y `-fa off`; no se puede combinar con MTP.
- Limitación operativa: con prompts largos (≈1k–16k) el drafter MTP aborta el servidor (`MTP boundary missing` / fallo de batch especulativo); debe usarse la ejecución sin drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sieve-31B-v3-ROCmFP4-GGUF | 31,27B | hasta 32.768 medido (no oficial) | ROCmFP4 4,5 bpw + Q6_K | Apache-2.0 (drafter bajo términos Gemma) | Solo build llama.cpp con ROCmFP4, AMD Strix Halo |
| sthanika-ai/Sieve-31B-v3 (base) | 31,27B | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face, ecosistema estándar |
| Gemma 4 31B Instruct ROCmFP4 | 31B | no disponible | ROCmFP4 (`Q4_0_ROCMFP4_COHERENT`) | Términos de Gemma | Build llama.cpp con ROCmFP4 |
| Alternativas GGUF de 31B en Q4_K_M | ~31B | depende del modelo | Q4_K_M (~4,5 bpw) | según modelo | llama.cpp, Ollama, LM Studio |

No hay datos de benchmarks publicados para comparar frente a modelos de la misma categoría; la única métrica disponible es la perplejidad frente al Q8_0 de referencia del propio autor.

## Limitaciones y advertencias

- Dependencia crítica de un build modificado de llama.cpp: sin soporte de `Q4_0_ROCMFP4_*`, los ficheros no cargan.
- Hardware restringido a AMD Strix Halo (gfx1151); no hay validación en otras GPU.
- El drafter MTP falla con prompts largos (≈1k–16k) y no puede usarse junto con entrada de imagen.
- Sin MTP, las capas de ventana deslizante fuerzan un reprocesado completo del prompt por falta de datos de caché, penalizando el rendimiento en contexto largo.
- El prompt-cache restore con MTP se omite (`spec-boundary-mismatch`).
- Las respuestas pueden aparecer en el canal de razonamiento con contenido visible vacío, lo que afecta a integraciones que consumen solo el texto final.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de veracidad ni sesgos.
- Idiomas soportados no documentados; no se recomienda asumir multilingüismo sin validación propia.
- Licencia Apache-2.0 para los pesos base, pero el drafter MTP deriva de Gemma 4 31B Instruct y queda bajo los términos de uso de Gemma, con posibles restricciones adicionales.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño del repo (19,4 GB) es la única medida fiable de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Sieve-31B-v3-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/sthanika-ai/Sieve-31B-v3
- Repositorio llama.cpp (requerido con soporte ROCmFP4): https://github.com/ggerganov/llama.cpp
- No se han encontrado otros enlaces (papers, blogs, demos, repos) en la información disponible.
