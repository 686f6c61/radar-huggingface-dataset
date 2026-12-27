# kingjones777/Sieve-31B-v3-ROCmFP4-GGUF

## Resumen

Sieve-31B-v3-ROCmFP4-GGUF es una cuantización de 4 bits del modelo multimodal `sthanika-ai/Sieve-31B-v3`, publicado por el usuario kingjones777. El modelo base pertenece a la familia Gemma 4 31B Instruct, con 31,27 mil millones de parámetros y licencia Apache-2.0, y acepta entradas de texto e imagen (`image-text-to-text`). Esta build aplica el formato propietario ROCmFP4 con la receta `Q4_0_ROCMFP4_COHERENT` (ftype 102), pensada específicamente para GPUs AMD con arquitectura gfx1151 (Strix Halo / Ryzen AI MAX+ 395 con 128 GB de memoria unificada).

El paquete incluye el archivo GGUF principal de 17,65 GB (4,60 bits por peso de media), un proyector visual `mmproj-BF16.gguf` de 1,2 GB necesario para la entrada de imagen y un drafter MTP `mtp-gemma-4-31B-it-Q8_0.gguf` de 0,5 GB para decodificación especulativa. Su relevancia radica en que permite ejecutar un modelo de 31B multimodal en hardware AMD de consumo de gama alta, si bien los archivos no cargan en builds estándar de llama.cpp, Ollama ni LM Studio: requieren una versión de llama.cpp que implemente los tipos de tensor `Q4_0_ROCMFP4_*`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención por ventana deslizante (familia Gemma 4); detalles internos no disponibles |
| Parámetros totales | 31,27 mil millones (según model card) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No especificada de forma oficial; se han medido pruebas con `-c 4096` y `-c 32768` |
| Tipos de cuantización | ROCmFP4 (4,5 bits/peso) en capas feed-forward y atención; Q6_K (6,56 bits/peso) en `token_embd.weight`; FP32 en normas y escalas; proyector visual en BF16/FP32; drafter en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (el drafter MTP proviene del asistente Gemma 4 31B Instruct y se rige por los términos de uso de Gemma) |
| Formato de pesos | GGUF (con tipos de tensor ROCmFP4 propietarios), más `mmproj-BF16.gguf` y `mtp-gemma-4-31B-it-Q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo base, `sthanika-ai/Sieve-31B-v3`, es un Gemma 4 31B Instruct de tipo multimodal que procesa entradas de texto e imagen y genera texto. El GGUF cuantizado conserva la arquitectura original (transformer con capas de ventana deslizante, visible en la limitación de caché descrita por el autor: sin MTP las capas de ventana fuerza un reprocesado completo del prompt) y añade un proyector visual en BF16 y un drafter MTP de 0,5 GB para decodificación especulativa. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni método de alineación (RLHF/DPO) del modelo base.

La cuantización se realizó con `convert_hf_to_gguf.py --outtype bf16` seguido de `llama-quantize` con imatrix y tipo `Q4_0_ROCMFP4_COHERENT`, fijando `token_embedding_type` en q6_K. Como `tie_word_embeddings = true`, no existe tensor `output.weight` y `--output-tensor-type` es un no-op silencioso. ROCmFP4 es un formato de 4 bits para GPUs AMD con 4,5 bits por peso y dos escalas por cada 32 pesos, de ahí la discrepancia entre la etiqueta automática de Hugging Face y la precisión real del archivo (17,64 GB, 4,60 BPW).

## Capacidades

- Generación de texto y razonamiento conversacional (verificado con prompts simples: la capital de Australia responde "Canberra").
- Entrada de imagen y texto (`image-text-to-text`) mediante `mmproj-BF16.gguf`, con `-fa off` obligatorio en modo visión.
- Tool calling / function calling: el autor reporta suite de herramientas con 7/8 en modo required y 7/8 en modo auto (el único fallo es un saludo sin herramienta asociada), y una llamada de ejemplo `get_weather {"city":"Paris"}` con `finish=tool_calls`.
- Decodificación especulativa mediante drafter MTP, con aceptación reportada de hasta 100 % en un prompt corto de 23 tokens (longitud media aceptada 3,75-4,39).
- Capacidad de razonamiento en canal interno: el autor indica que en las pruebas las respuestas "quedaban en el canal de razonamiento" (canal de thinking del modelo).
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistente multimediático local en hardware AMD Strix Halo: un equipo con Ryzen AI MAX+ 395 y 128 GB puede cargar el GGUF completo (17,65 GB) con proyector visual y drafter en memoria unificada, sirviendo un chatbot de texto e imagen sin GPU NVIDIA.
- Automatización de atención al cliente con contexto medio (hasta ~4k-16k tokens): el modelo genera respuestas de texto y puede invocar herramientas; no usar MTP por encima de ~1k tokens según el autor.
- Extracción de información a partir de imágenes (capturas, documentos escaneados, fotos de producto): usar `--mmproj mmproj-BF16.gguf` y `-fa off` para clasificación descriptiva de imagen.
- Asistencia de programación local: el autor reporta decodificación media de 11,67 tok/s en prompts de código sin drafter, apta para generación asistida de código en sesiones interactivas de baja concurrencia.
- Investigación del formato ROCmFP4 y de la metodología de cuantización con imatrix: el repositorio documenta comandos exactos de conversión y cuantización que sirven de receta reproducible.
- Benchmarking comparado de cuantizaciones GGUF en arquitectura AMD gfx1151: los archivos incluyen hashes SHA-256 y métricas de perplejidad (594,44 frente a 575,85 de Q8_0, ratio 1,0323), útiles para comparativas de fidelidad.
- Integración como backend OpenAI-compatible con llama-server (`--jinja --parallel 1`) para pipelines internos de agentes con tool calling.

## Benchmarks y rendimiento

Perplejidad medida con `llama-perplexity` sobre el corpus `kit holdout.txt` (74.993 bytes, `n_ctx=4096`, 5 chunks):

| Archivo | PPL | Ratio vs Q8_0 |
|---|---:|---:|
| Q8_0 de referencia | 575,8471 | 1,000 |
| COHERENT (este archivo) | 594,4354 | 1,0323 |

Rendimiento de prefill y decode sin drafter (medias de 2 ejecuciones, `-c 32768`, `max_tokens 256`, temperatura 0):

| Prompt | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|
| p1k (1600 tokens) | 263,85 | 10,8 |
| p8k (14064 tokens) | 229,3 | 10,2 |
| p16k (28225 tokens) | 192,35 | 9,5 |

Decode con drafter MTP (`-c 4096`, prompts cortos):

| Tokens de prompt | Decode (tok/s) | Borradores aceptados | Longitud media aceptada |
|---:|---:|---:|---:|
| 23 | 34,21 | 11/11 (1,000) | 3,75 |
| 30 | 36,21 | 61/72 (0,847) | 4,39 |
| 26 | 23,59 | 40/70 (0,571) | 3,22 |

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el GGUF principal ocupa 17,65 GB; con proyector (1,2 GB) y drafter (0,5 GB) el total ronda 19,4 GB de memoria.
- Hardware de referencia: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada. Las métricas anteriores se midieron en esa plataforma.
- GPU recomendadas: GPUs AMD compatibles con el formato ROCmFP4; no hay soporte declarado en NVIDIA ni en builds estándar de llama.cpp.
- En GPU de consumo: conceptualmente cabe en equipos con más de 20 GB de memoria unificada, pero solo en el ecosistema AMD objetivo (Strix Halo). No confirmado en otras GPUs de consumo.
- Despliegue: llama.cpp con implementación de `Q4_0_ROCMFP4_*` y llama-server. No carga en llama.cpp stock, Ollama ni LM Studio.
- Latencia y throughput: decode de ~9,5-10,8 tok/s sin drafter con contexto de 32k; hasta 34-36 tok/s con drafter en prompts cortos (23-30 tokens); prefill de 192-264 tok/s.
- Restricciones: MTP se aborta con prompts de ~1k-16k tokens (`MTP boundary missing`), por lo que contextos largos deben usarse sin drafter. Visión y MTP no pueden coexistir en esta build.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Sieve-31B-v3 ROCmFP4 GGUF (este) | 31,27B | No indicada (probado hasta 32k) | Sí (con mmproj) | Apache-2.0 (drafter Gemma terms) | Solo llama.cpp con ROCmFP4, GPU AMD gfx1151 |
| Sieve-31B-v3 (base safetensors) | 31,27B | No indicada | Sí | Apache-2.0 | Hugging Face, formato safetensors, cualquier hardware con VRAM suficiente |
| Gemma 4 31B Instruct | ~31B (familia) | No indicada | Sí | Términos de Gemma | Hugging Face, amplio soporte de runtimes |
| Cuantizaciones GGUF Q4_K_M estándar de 31B | ~31B | Según build | Depende del proyector | Según modelo base | llama.cpp / Ollama / LM Studio estándar |

No hay datos de benchmarks comparativos entre estos modelos en la información disponible.

## Limitaciones y advertencias

- El archivo no carga en llama.cpp estándar, Ollama ni LM Studio: requiere una build con soporte `Q4_0_ROCMFP4_*`.
- Limitación específica de Strix Halo / gfx1151; no hay evidencias de funcionamiento en otras GPUs.
- La decodificación especulativa con MTP falla con prompts largos (≈1k-16k tokens), abortando el servidor (`MTP boundary missing`).
- La entrada de imagen y MTP no se pueden usar simultáneamente en este stack; la visión exige `-fa off`.
- La caché de prompt se omite con MTP (`spec-boundary-mismatch`); sin MTP las capas de ventana deslizante obligan a reprocesar el prompt entero (`lack of cache data`), lo que penaliza la latencia en uso real.
- Sesgos, alucinación y cobertura idiomática del modelo base no documentados en la información disponible.
- El drafter MTP se rige por los términos de uso de Gemma, no por Apache-2.0: revisar antes de redistribuir.
- En las pruebas del autor algunas respuestas quedaron en el canal de razonamiento con contenido visible vacío; conviene validar el formateo del servidor en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Sieve-31B-v3-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/sthanika-ai/Sieve-31B-v3
- Drafter MTP de referencia: familia Gemma 4 31B Instruct (términos de uso de Gemma)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
