# Crispyginger/NemoChonk-Nano-95B-A7B-Preview-RAD

## Resumen

NemoChonk-Nano-95B-A7B-Preview-RAD es un contenedor multimodal en formato Radiance (`.rad`) derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario Crispyginger el 18 de diciembre de 2026. Se trata de un modelo MoE (Mixture of Experts) de Mistral con 95B de parametros totales y 7B activos, empaquetado con cuantizacion OCP MXFP4 nativa en los expertos enrutados y tronco en BF16, sin recuantizacion adicional respecto al modelo base.

El contenedor conserva ademas la torre de vision Pixtral de 30 capas en BF16 (3,11 GiB) y la cabeza de decodificacion especulativa MTP (Multi-Token Prediction) nativa de 3 tokens, junto con una plantilla de chat Tekken v15 que soporta razonamiento con etiquetas think, tool calling y marcadores multimedia. El objetivo es ofrecer un artefacto listo para el motor `opengfx1030/radiance` en GPUs AMD Radeon PRO V620 (`gfx1030`), verificado a 125-129 tok/s en decodificacion de un solo flujo y ~981 tok/s de prefill en 134K tokens.

Su relevancia es acotada pero especifica: es el unico contenedor disponible para esta combinacion de arquitectura NemoChonk + vision Pixtral en el runtime Radiance, con soporte nativo de ventana de contexto de hasta 262.144 tokens y decodificacion especulativa de 3 tokens. Sin embargo, tiene 0 descargas y 0 likes, depende de un motor no mainstream y su licencia es "other" bajo la Mistral 5 Ecosystem Open Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder Pixtral (30 capas) y cabeza MTP |
| Parametros totales | 95B |
| Parametros activos | 7B (MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | OCP MXFP4 nativo (expertos enrutados), BF16 (tronco y vision tower) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`other`) |
| Formato de pesos | `.rad` (Radiance), 58,80 GiB (`63.137.099.776` B), 30.963 tensores |

## Arquitectura y entrenamiento

Arquitectura MoE de Mistral (NemoChonk) con 95B de parametros totales y 7B activos, lo que permite un ratio de calculo por token de aproximadamente 7/95. Los expertos enrutados se distribuyen en formato OCP MXFP4 nativo (4 bits) mientras que el tronco completo (embeddings, atencion, router, layernorm) queda en BF16. La torre de vision es un encoder Pixtral de 30 capas en BF16 de 3,11 GiB, con PatchMerger y adaptador VL, que soporta imagenes de hasta `1540x1540` y hasta 10K patches (2,5K tokens visuales).

Sobre ese esqueleto se anade una cabeza de decodificacion especulativa MTP (Multi-Token Prediction) de 3 tokens con ventana adaptativa (`draft-window: adaptive`, `draft-hybrid: "on"`). El vocabulario es Tekken v15 con 262K entradas. El proceso de empaquetado se denomina "zero re-quantization": el repositorio es un reempaquetado directo del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` al formato `.rad`, sin modificar bit a bit los pesos; por tanto, no hay informacion adicional sobre dataset de entrenamiento, tokens consumidos, RLHF o DPO en la fuente disponible.

## Capacidades

- Generacion de texto multilingue (idiomas concretos no disponibles).
- Razonamiento con modo think mediante las etiquetas `[THINK]`/`[/THINK]` de la plantilla Tekken v15.
- Tool calling / function calling con las marcas `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]`, `[ARGS]` y `[TOOL_RESULTS]`.
- Agentes multi-paso con llamadas a herramientas en ciclos de razonamiento.
- Vision multimodal: analisis de imagenes unicas y multiples, OCR, conteo y deteccion espacial, tamano de imagen hasta `1540x1540`.
- Generacion de codigo (C++20 verificado en benchmarks del autor).
- Matematicas y aritmetica de precision (exactitud verificada en `97408265472`).
- Decodificacion especulativa de 3 tokens mediante la cabeza MTP nativa.
- Caching de prefijos (`prefix-cache-mib: 4096`) para conversaciones multi-turno.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes por `image_url` en la API `/v1/chat/completions` y mantiene conversaciones multi-turno de hasta 262K tokens, aprovechando el prefix caching para reutilizar contexto entre turnos de la misma sesion.
- Revision de codigo en pipelines de CI/CD: con soporte de tool calling y 114,9 tok/s en C++20, puede invocarse desde un agente que consulte el repositorio y comente en el PR, usando la cabeza MTP para acelerar la generacion de parches.
- OCR de documentos de alta resolucion: la torre Pixtral maneja imagenes de hasta `1540x1540` y 10K patches, con verificacion de OCR verbatim sobre `RADIANCE-4096` en el benchmark del autor.
- Agentes de investigacion de contexto largo: techo de 262K tokens con prefill medido de ~981 tok/s en 134K tokens permite pasar manuales o bases de conocimiento extensas como prefijo y consultar informacion con needle-in-a-haystack verificado.
- Servicio de inferencia self-hosted en AMD: el empaquetado esta verificado sobre 4x AMD Radeon PRO V620 con `tp: 4`, ofreciendo 214,8-284,9 tok/s agregados en 4-8 streams concurrentes con 180W de limite de energia.
- Analisis de imagenes de producto y conteo: el encoder Pixtral con RoPE espacial exacta usada en las pruebas del autor sirve para tareas de conteo, color y deteccion en imagenes `448x448` en 1,19-2,25 s end-to-end.
- Generacion de codigo en bloque con salida determinista: el benchmark `RUBY-6402` y `EMERALD-8812` demuestra throughput estable entre 4K y 16K de contexto, util para autocompletado de repositorio en un servidor interno.

## Benchmarks y rendimiento

Datos publicados por el autor sobre `opengfx1030/radiance`, 4x AMD Radeon PRO V620 (`gfx1030`), 128 GiB VRAM, 180W, `p2p: "off"`:

| Carga de trabajo | Rendimiento | Notas |
|---|---|---|
| Decode single-stream (Math / Tool Turn 2) | 125,8 - 129,7 tok/s | `ttft = 80 ms`, exacto `97408265472` |
| Decode single-stream (C++20) | 114,9 tok/s | `ttft = 80 ms` |
| Prefill / decode 4K (`RUBY-6402`) | 1.899 tok/s / 111,7 tok/s | PASS |
| Prefill / decode 16K (`EMERALD-8812`) | 1.787 tok/s / 114,0 tok/s | PASS |
| Prefill / decode 64K (`SAPPHIRE-3141`) | 1.380 tok/s / 95,5 tok/s | PASS |
| Needle 134K (`OBSIDIAN-4209`) | ~981 tok/s (136,95 s) | PASS |
| Decode concurrente 4 streams | 214,8 tok/s agregados | 56,6 - 63,2 tok/s por stream |
| Decode concurrente 8 streams | 284,9 tok/s agregados | 37,6 - 41,7 tok/s por stream |
| Vision `448x448` / `560x196` OCR / 2 imagenes | 1,19 - 2,25 s E2E | RoPE espacial exacta, OCR verbatim |
| Vision `1400x1400` (10K patches / 2,5K tok) | 8,02 s E2E | FlashAttention tiled, `VmSwap = 0` |

No hay resultados de benchmarks academicos tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 58,80 GiB en disco; en inferencia, con KV cache fp8 y hasta 8 secuencias, se espera un minimo cercano a 64 GiB. La configuracion verificada requiere `tp: 4` sobre 4x 32 GiB = 128 GiB de VRAM.
- GPUs recomendadas: el autor solo ha verificado AMD Radeon PRO V620 (`gfx1030`), una arquitectura CDNA 2 con 32 GiB por tarjeta. Para GPUs NVIDIA o Intel no hay datos publicados.
- GPU consumer: no es viable en tarjetas consumer conventionales (24 GiB) en BF16/MXFP4 completo; no hay cuantizaciones GGUF ni versiones de 4 bits adicionales disponibles en este repositorio.
- Opciones de despliegue: motor `opengfx1030/radiance` con soporte de arquitectura NemoChonk y Pixtral; no hay conversiones a vLLM, llama.cpp, Ollama o TGI publicadas.
- Latencia y throughput: `ttft = 80 ms` en single-stream, 111-115 tok/s de decode sostenido entre 4K y 64K de contexto, ~981 tok/s de prefill en 134K; en concurrencia bajan a 37,6-63,2 tok/s por stream.
- KV cache y configuracion: `kv-cache-dtype: fp8`, `max-num-seqs: 8`, `max-num-batched-tokens: 4096`, `prefix-cache-mib: 4096`, `num-speculative-tokens: 3`, `p2p: "off"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-RAD (este) | 95B / 7B activos | 262.144 | `.rad` (MXFP4 + BF16) | Mistral 5 Ecosystem Open Weight | 0 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible en la ficha | checkpoint original | Mistral 5 Ecosystem Open Weight | modelo base en HF |
| Mistral Large 2 / Mixtral posteriores | no disponible en la informacion | no disponible | safetensors / GGUF | no disponible | no disponible |

Datos oficiales de comparativa con otros modelos de 95B-A7B de la misma epoca (Llama, Qwen, DeepSeek) no estan en la fuente. La unica comparativa disponible es frente al checkpoint base, del que este repo solo difiere en formato (`.rad`), plantilla Tekken v15 y configuracion de inferencia del motor Radiance.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validacion independiente.
- Dependencia de un motor no mainstream (`opengfx1030/radiance`); si el proyecto se abandona, el `.rad` no se puede abrir con vLLM, llama.cpp, TGI ni transformers estandar.
- Licencia "other" bajo Mistral 5 Ecosystem Open Weight License: no es equivalente a Apache 2.0 ni a MIT. Hay que revisar los terminos de uso comercial, redistribucion y atribucion en `LICENSE.md` antes de desplegar.
- Los benchmarks son del autor y se han medido exclusivamente sobre 4x AMD Radeon PRO V620 con 180W. Los tiempos en GPUs NVIDIA o en tarjetas mas pequenas son extrapolables y no estan verificados.
- El contexto de 262.144 tokens requiere una configuracion concreta de Radiance (`max-model-len: 262144`, `kv-cache-dtype: fp8`); con configuraciones distintas el limite practico puede ser mucho menor.
- Riesgo de alucinacion propio de un modelo MoE de 95B con cuantizacion MXFP4 en el router; no hay publicados tests de factualidad.
- Idiomas soportados no disponibles: no se puede confirmar el soporte de espanol ni de otras lenguas sin pruebas.
- La torre de vision esta en BF16 (3,11 GiB): no se puede cuantizar sin perder el "zero re-quantization" que promete el autor, lo que eleva el suelo de VRAM.
- El benchmark de needle 134K solo verifica un caso (`OBSIDIAN-4209`), no un systematic eval de longitud de contexto.
- La fecha de creacion es el 18 de diciembre de 2026 y la actualizacion el mismo dia, por lo que el repo puede ser experimental o de un preview intermedio.

## Enlaces

- Hugging Face: https://huggingface.co/Crispyginger/NemoChonk-Nano-95B-A7B-Preview-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Radiance: https://github.com/opengfx1030/radiance
- Licencia (LICENSE.md dentro del repo): https://huggingface.co/Crispyginger/NemoChonk-Nano-95B-A7B-Preview-RAD/blob/main/LICENSE.md
- Plantilla de chat Tekken v15: https://huggingface.co/Crispyginger/NemoChonk-Nano-95B-A7B-Preview-RAD/blob/main/nemochonk-v15.jinja
