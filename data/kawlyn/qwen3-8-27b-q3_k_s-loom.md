# Kawlyn/qwen3.8-27b-q3_k_s-loom

## Resumen

`Kawlyn/qwen3.8-27b-q3_k_s-loom` es un paquete de ejecución para AMD Loom (`hrx-loom 0.3.0`) construido a partir del checkpoint GGUF `Qwen3.8-27B-Q3_K_S.gguf` de `bartowski/Qwen3.8-27B-GGUF`, fijado a un commit concreto (`87410e7b`). No contiene pesos propios: distribuye programas `.loom`, el archivo `model.json` y ficheros de bloqueo (`model.json.lock`) con orígenes, tamaños y hashes SHA-256, de modo que `lemonade pull` o `loom-fetch` descargan los pesos desde el repositorio upstream.

El objetivo es ejecutar un modelo de 27.000 millones de parámetros cuantizado a `Q3_K_S` (12,74 GB de pesos) en una AMD Radeon RX 9070 XT de 16 GB de VRAM (`gfx1201`, arquitectura RDNA4), con un preset de 12.288 tokens de contexto y 512 tokens de capacidad de prefill. El modelo base emplea una arquitectura híbrida con capas Gated DeltaNet, tal como indican los metadatos del paquete.

Su relevancia es doble: por un lado, ofrece una vía de despliegue de un modelo grande en GPU de consumo AMD; por otro, publica comparativas reproducibles frente a `llama.cpp` ROCm `b12973` y un conjunto de validación (91/91 tests de kernels GPU, paridad greedy con `llama.cpp`, prueba de admisión a contexto completo dentro de un presupuesto de 15 GB de memoria).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con capas Gated DeltaNet (etiquetas `hybrid`, `gated-deltanet`) sobre el checkpoint Qwen3.8-27B |
| Parametros totales | No disponible en la información proporcionada (denominación comercial: 27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 12.288 tokens en el preset `chat-16gb` (`context_capacity: 12288`, `prefill_capacity: 512`, `rows: 1`, `max_tokens: 4096`) |
| Tipos de cuantizacion | `Q3_K_S` (GGUF de `bartowski/Qwen3.8-27B-GGUF`); 12.739.884.768 bytes de pesos |
| Idiomas soportados | No disponible |
| Licencia | MIT para los ficheros `.loom` del paquete; pesos sujetos a los términos upstream (Qwen / Apache-2.0 según la model card) |
| Formato de pesos | GGUF (consumido por `hrx-loom` / Lemonade); paquete emitido como programas `.loom` + `model.json` + `model.json.lock` |

## Arquitectura y entrenamiento

El paquete es de inferencia, no de entrenamiento: no se documenta corpus, número de tokens, ni si hubo RLHF o DPO. La arquitectura del modelo base se describe mediante etiquetas como `hybrid` y `gated-deltanet`, lo que indica una combinación de capas de atención de tipo DeltaNet con compuerta y capas de atención convencionales; el paquete valida explícitamente sus kernels GPU, incluidas las capas híbridas Gated DeltaNet (72/72 kernels cubiertos, 91/91 tests superados).

Detalles de ingeniería relevantes del paquete: preset `chat-16gb` con `context_capacity: 12288`, `prefill_capacity: 512` y `max_tokens: 4096`; flags de servicio `--device=amdgpu://?completion_spin_ns=4294967295 --memory_bytes=15000000000 --state_slab_bytes=4mib --weight_slab_bytes=64mib`; y verificación de admisión a contexto completo dentro del límite de 15 GB (con HTTP 400 al superarlo y prueba de recuperación). El tokenizer se empaqueta como `tokenizer.json` (9.833.560 bytes, SHA-256 `ee20a0ca…`). Para `q3_k` se usan rutas de matvec de respaldo no optimizadas para RDNA4 de Loom v0.3.0, lo que explica el menor rendimiento en decode y prefill frente a `llama.cpp` ROCm.

## Capacidades

- Generación de texto en modo conversacional, con plantilla de chat y soporte de conmutador de razonamiento (`enable_thinking`, con cambio en la longitud de razonamiento de 286 a 3 tokens en la prueba E2E).
- Tool calling / function calling: se valida una llamada a herramienta `get_weather` en Lemonade Server.
- Conversaciones multi-turno con seguimiento de contexto (prueba E2E multi-turno con respuesta `Teal`).
- Servicio HTTP local con streaming SSE (25,0 tok/s medidos en la prueba de streaming).
- Ejecución con contexto largo: ventana de 12.288 tokens con prefill en bloques de 512 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio y otras modalidades: no disponibles; el pipeline declarado es solo `text-generation`.

## Casos de uso

- Asistente de código local en estación de trabajo: con 12.288 tokens de contexto y un TTFT de 113,9 ms en el caso `code`, el modelo sirve para autocompletado y explicación de ficheros sobre una RX 9070 XT sin depender de la nube.
- Chat interno con contexto largo: la ventana de 12.288 tokens admite pegar documentos de varias páginas y mantener conversaciones multi-turno verificadas en Lemonade Server.
- Automatización con herramientas: la llamada a función validada (`get_weather`) permite encadenar agentes simples que consulten APIs externas desde un servicio local `loom-serve` en `127.0.0.1:8080`.
- Generación de resúmenes y redacción de documentos: el caso `essay` con 24,8 tok/s de decode da respuestas de varias centenas de palabras en tiempos de decenas de segundos, adecuado para borradores asistidos.
- Laboratorio de cuantización y comparación de motores: el repositorio publica metodología, scripts y paridad greedy frente a `llama.cpp` ROCm (`code` 1.027/1.027 caracteres exactos), por lo que sirve para evaluar motores de inferencia en GPU AMD.
- Integración en pipelines de CI con límites estrictos de memoria: la comprobación de admisión con `--memory_bytes=15000000000` y el rechazo controlado (HTTP 400) permiten desplegar en equipos con 16 GB de VRAM sin fallos por OOM descontrolada.
- Punto de partida para entornos sin CUDA: útil en flotas con GPU AMD RDNA4 donde no se quiere mantener una cadena de herramientas CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos existentes son de rendimiento de inferencia en RX 9070 XT frente a `llama.cpp` ROCm `b12973`:

| Caso | TTFT Loom (ms) | TTFT llama.cpp (ms) | Decode Loom (tok/s) | Decode llama.cpp (tok/s) | Prefill Loom (tok/s) | Prefill llama.cpp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 427,1 | 483,5 | 24,8 | 27,3 | 56,2 | 49,6 |
| `essay` | 427,9 | 437,3 | 24,8 | 35,1 | 72,5 | 70,9 |
| `code` | 113,9 | 444,3 | 24,7 | 35,4 | 324,7 | 83,3 |
| `1k_pp` | 1559,5 | 1267,8 | 24,6 | 35,2 | 656,6 | 807,7 |
| `2k_dec` | 3116,1 | 2096,3 | 24,4 | 35,1 | 653,4 | 971,2 |
| `8k_pp` | 11632,9 | 6942,1 | 23,9 | 33,9 | 689,8 | 1155,8 |
| `8k_dec` | 11633,2 | 6657,7 | 23,9 | 34,2 | 691,0 | 1207,3 |

Otros datos medidos: carga en frío de 2,60 s frente a 7,43 s (2,86× más rápida), TTFT en código 3,9× menor (113,9 ms frente a 444,3 ms), y streaming SSE de 25,0 tok/s en Lemonade Server.

## Requisitos de hardware

- VRAM: los pesos `Q3_K_S` ocupan 12,74 GB; el preset `chat-16gb` se ejecuta con `--memory_bytes=15000000000` (15 GB), por lo que requiere una GPU de 16 GB.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB). En sistemas con iGPU y dGPU híbridas hay que fijar `HAL_AMD_GPU_ASSIGNMENT=linux_device:226:128` tras verificar el `/dev/dri/renderD*` correspondiente.
- Otras GPU: no disponibles en la información proporcionada; no se documenta ejecución en NVIDIA ni en GPU de consumo con menos de 16 GB.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve` (servidor HTTP local, 8 workers, `--listen=127.0.0.1:8080`), o Lemonade Server con `lemonade pull Kawlyn/qwen3.8-27b-q3_k_s-loom`. No se documenta soporte de vLLM, TGI, Ollama ni llama.cpp para este paquete.
- Rendimiento estimado: decode de 23,9 a 24,8 tok/s; prefill de 56,2 a 691 tok/s según longitud; TTFT de 113,9 ms (código corto) a 11,6 s (8k). El estado ocupa `state_slab_bytes=4mib` y los pesos `weight_slab_bytes=64mib` en los slabs configurados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/qwen3.8-27b-q3_k_s-loom | 27B (denominación; exactos no disponibles) | 12.288 tokens (preset) | 24,8 tok/s decode, 113,9 ms TTFT en `code` (RX 9070 XT) | MIT en el paquete; pesos upstream Qwen/Apache-2.0 | Hugging Face, 25 descargas, 0 likes |
| bartowski/Qwen3.8-27B-GGUF (upstream) | 27B | No disponible | No documentado en la información | Qwen / Apache-2.0 según la model card | Hugging Face, commit `87410e7b` |
| Mismo GGUF sobre llama.cpp ROCm `b12973` | 27B | 12.288 en la misma prueba | 33,9–35,4 tok/s decode; prefill hasta 1.207 tok/s | Según el runtime y el checkpoint | Ejecutable localmente |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El paquete no incluye pesos: sin acceso al repositorio `bartowski/Qwen3.8-27B-GGUF` en el commit fijado, `lemonade pull` y `loom-fetch` no pueden completar la descarga.
- El rendimiento en decode y prefill es inferior al de `llama.cpp` ROCm (24,8 frente a 35,4 tok/s; 691 frente a 1.207 tok/s) porque `q3_k` usa rutas matvec de respaldo no optimizadas para RDNA4 en Loom v0.3.0.
- Específico de hardware: preset y flags validados para RX 9070 XT de 16 GB; no hay datos de funcionamiento en otras GPU.
- Cuantización `Q3_K_S`: no se publican evaluaciones de calidad ni de degradación frente al modelo en precisión completa, por lo que el riesgo de alucinación y de pérdida de precisión no está cuantificado.
- Idiomas soportados no documentados; no se puede asumir calidad multilingüe más allá de lo que ofrezca el modelo base.
- La licencia MIT cubre los ficheros `.loom`, pero los pesos mantienen los términos upstream (Qwen / Apache-2.0): hay que verificar las condiciones aplicables antes de uso comercial.
- La ventana de 12.288 tokens es una configuración del preset, no necesariamente el máximo del modelo base; superar el límite de memoria provoca HTTP 400.
- Para respuestas directas hay que enviar `"chat_template_kwargs": {"enable_thinking": false}`; en caso contrario se activa el modo de razonamiento y aumentan los tokens generados y la latencia.
- Repositorio con 25 descargas y 0 likes: ecosistema muy reducido, con menor probabilidad de soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/qwen3.8-27b-q3_k_s-loom
- Checkpoint base: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF (commit `87410e7b9a5c21e6ca70c0c9cc5237de909fe621`)
- Panel de benchmarks RX 9070 XT: https://kawlyn.github.io/rx9070xt-loom-models/
- Comparativa multi-GPU / iGPU: https://kawlyn.github.io/rx9070xt-loom-models/multi-gpu.html
- Repositorio GitHub con scripts y metodología: https://github.com/kawlyn/rx9070xt-loom-models
