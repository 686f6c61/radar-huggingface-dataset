# Kawlyn/ministral-3-14b-q4_k_m-loom

## Resumen

Kawlyn/ministral-3-14b-q4_k_m-loom es un paquete fuente de inferencia personalizado para AMD Loom (versión `hrx-loom 0.3.0`) construido sobre el checkpoint GGUF cuantizado `Q4_K_M` de Mistral AI `Ministral-3-14B-Instruct-2512`. No es un modelo nuevo: empaqueta pesos, tokenizador y controladores de chat/herramientas en formato `.loom` + `model.json`, con soporte completo de la arquitectura `mistral3` (RoPE interleaved, escalado YaRN `factor=16.0` sobre `orig_ctx=16384`, `attention.temperature_scale=0.1`).

Está optimizado específicamente para la AMD Radeon RX 9070 XT (`gfx1201`, 16 GB VRAM, RDNA4), con un preset `chat-16gb` que fija `context_capacity: 32768`, `rows: 4`, `prefill_capacity: 1024` y `max_tokens: 4096`. Su relevancia radica en que ofrece una alternativa nativa a `llama.cpp` ROCm en hardware AMD consumer, con ganancias medidas de hasta 2,30× en carga, 1,81× en TTFT corto y ~19% en throughput de decodificación.

Los pesos no se duplican en el repositorio: se descargan automáticamente desde el upstream fijado por SHA-256. Los ficheros `.loom` son MIT; los pesos mantienen la licencia upstream de Mistral (Apache-2.0 según indica la model card, aunque el campo `license` del repo figura como `mit`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (transformer denso, con RoPE interleaved, YaRN scaling y attention temperature scale) |
| Parametros totales | 14B (según nombre del modelo base `Ministral-3-14B-Instruct-2512`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el preset `chat-16gb` (capacidad configurada); `orig_ctx=16384` con YaRN `factor=16.0` |
| Tipos de cuantizacion | `Q4_K_M` (GGUF); el paquete no redistribuye otros formatos |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Paquete `.loom`: MIT. Pesos upstream: Apache-2.0 según la model card (campo `license` del repo: `mit`) |
| Formato de pesos | GGUF (`Ministral-3-14B-Instruct-2512-Q4_K_M.gguf`, 8.239.593.024 bytes), empaquetado como `.loom` + `model.json` |
| Libreria | `hrx-loom` (0.3.0) |
| Pipeline | text-generation |
| Modelo base | `mistralai/Ministral-3-14B-Instruct-2512-GGUF` @ `74fac473c43357d7fb2671713608183cc72496d0` |
| Tokenizador | `mistralai/Ministral-3-14B-Instruct-2512` @ `d5c22c88d8d86ab6a1eb7a0a804720a111810dee` (`tokenizer.json`, 8.155.450 bytes) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo propio: envuelve el checkpoint GGUF `Q4_K_M` de `Ministral-3-14B-Instruct-2512` en el formato de ejecución de `hrx-loom`. La model card declara soporte completo de la arquitectura `mistral3`, incluyendo RoPE interleaved con normalización (`norm`), escalado de contexto YaRN con `factor=16.0` y `orig_ctx=16384`, y escalado de temperatura en atención (`attention.temperature_scale=0.1`) que aplica `Q *= log(floor(pos / 16384) + 1) * 0.1 + 1` cuando la posición supera el umbral de 16.384 tokens.

El paquete incluye un controlador personalizado `mistral3.loom` para chat y uso de herramientas con los tokens de formato Mistral (`[SYSTEM_PROMPT]`, `[AVAILABLE_TOOLS]`, `[INST]`, `[TOOL_CALLS]`, `[ARGS]`, `[TOOL_RESULTS]`). No se detallan en la información disponible los datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO, ya que corresponden al modelo base de Mistral AI y no se documentan en esta ficha.

## Capacidades

- Generación de texto en el marco de un modelo Instruct de Mistral AI (razonamiento, redacción, respuestas conversacionales).
- Chat multi-turno con formato de plantilla Mistral (`[INST]`, `[SYSTEM_PROMPT]`).
- Tool calling / function calling mediante el controlador `mistral3.loom` (validado con la llamada de ejemplo `get_weather`).
- Soporte de contexto extendido hasta 32.768 tokens (validado: prompt de 32.458 tokens devuelve HTTP 200; por encima del límite devuelve HTTP 400).
- Streaming SSE a través de Lemonade Server (medido 30,5 ms TTFT y 66,6 tok/s en el test end-to-end).
- Ejecución en GPU AMD RDNA4 vía `amdgpu://` (RX 9070 XT, `gfx1201`).
- Sin modo de razonamiento (thinking) conmutable; la model card indica explícitamente «No thinking mode toggle needed».
- Capacidades multimodales: no disponibles en esta información.
- Idiomas soportados específicos: no disponibles en esta información.

## Casos de uso

- Servicio de chat local en GPU AMD consumer: desplegar un modelo Instruct de 14B en una RX 9070 XT de 16 GB con `loom-serve`, obteniendo 66 tok/s de decodificación y ~30 ms de TTFT en streaming.
- Asistentes con tool calling sobre datos locales: aprovechar el controlador `mistral3.loom` para integrar llamadas a funciones (`[TOOL_CALLS]<name>[ARGS]<json>`) en agentes que consultan APIs internas sin salir del entorno local.
- Procesado de documentos largos de hasta 32k tokens: usar el preset `chat-16gb` para resumir, extraer información o responder preguntas sobre informes técnicos que no caben en ventanas de 4k–8k.
- Evaluación y benchmarking de kernels AMD: emplear el paquete como caso de referencia validado (77/77 tests de kernel en `gfx1201`) para medir rendimiento frente a `llama.cpp` ROCm en el mismo hardware.
- Prototipado de pipelines de generación de código: con 66 tok/s en decodificación y paridad exacta frente a `llama.cpp` en modo greedy, es adecuado para autocompletado y generación asistida en entornos de desarrollo.
- Integración vía Lemonade Server: `lemonade pull Kawlyn/ministral-3-14b-q4_k_m-loom` permite servir el modelo por HTTP/SSE y conectarlo a clientes estándar compatibles con la API de chat.
- Despliegue en sistemas híbridos iGPU + dGPU: selección explícita de la GPU AMD mediante `HAL_AMD_GPU_ASSIGNMENT=linux_device:226:128`, útil en portátiles y workstations con dos dispositivos render.

## Benchmarks y rendimiento

Rendimiento comparado frente a `llama.cpp` ROCm `b12973` en RX 9070 XT (`gfx1201-16gb`), preset `chat-16gb`:

| Metric | Loom (`chat-16gb`) | `llama.cpp` ROCm `b12973` | Diferencia |
|---|---:|---:|---:|
| Load time | 2,03 s | 4,67 s | 2,30× más rápido (−56,5%) |
| Short TTFT | 25,7 ms | 46,5 ms | 1,81× menor (−44,7%) |
| Essay decode (tok/s) | 66,1 | 55,5 | +19,1% |
| Code decode (tok/s) | 66,0 | 55,7 | +18,5% |
| 1k prefill (tok/s) | 3.904,5 (260 ms TTFT) | 3.793,8 (408 ms TTFT) | 1,57× menor TTFT |
| 2k decode / prefill | 61,4 / 3.905,3 | 53,7 / 2.778,4 | +14,3% / 1,41× |
| 8k prefill (tok/s) | 3.465,4 | 2.516,1 | 1,38× |
| 8k decode / prefill | 55,6 / 3.895,7 | 49,2 / 2.260,5 | +13,0% / 1,72× |

Nota de la model card: `llama.cpp` anteponía un system prompt Jinja por defecto de 533 tokens (cacheado entre prompts cortos), lo que infla su prefill tok/s relativo frente al TTFT bruto.

Validación adicional reportada:

- Tests unitarios de kernel en `gfx1201`: 77/77 aprobados (47/47 kernels lanzados cubiertos, incluidos `qk_rope` y `qk_rope_attn_temp`).
- Admisión a contexto completo (`ctx=32768, rows=4`): prompt de 32.458 tokens → HTTP 200; por encima del límite → HTTP 400; recuperación de cordura `"Paris."`.
- Paridad greedy con el mismo system prompt frente a `llama.cpp` ROCm `b12973`: `essay` (pt=21) exacto 608/608 caracteres; `p17k` (pt=17525, superando el umbral de 16.384 de `attn_temp_scale`) exacto 463/463 caracteres.
- Lemonade Server E2E: chat en frío (`'Paris.'`), stream SSE (30,5 ms TTFT / 66,6 tok/s), tool call `get_weather` y multi-turno (`'Teal.'`) superados.

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8,2 GB de pesos `Q4_K_M`; el preset reserva `--memory_bytes=15000000000` (~15 GB) sobre la GPU de 16 GB.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB VRAM), validada con `rows: 4`, `prefill_capacity: 1024`, `context_capacity: 32768` y `max_tokens: 4096`.
- Compatibilidad con otras GPU: no disponible en la información proporcionada; la model card solo documenta la RX 9070 XT y menciona comparativas con multi-GPU / iGPU en el dashboard externo.
- En consumer GPU: sí, en RX 9070 XT de 16 GB con el preset `chat-16gb`. No se documenta comportamiento en GPUs de 8 GB ni en NVIDIA.
- Opciones de despliegue:
  - Lemonade Server: `lemonade pull Kawlyn/ministral-3-14b-q4_k_m-loom`.
  - Standalone Loom: `pip install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve` con flags `--device='amdgpu://?completion_spin_ns=4294967295'`, `--memory_bytes=15000000000`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`, `--workers=8`.
  - En sistemas híbridos iGPU + dGPU: fijar `HAL_AMD_GPU_ASSIGNMENT=linux_device:226:128` tras verificar el `renderD*` correspondiente.
- Latencia y throughput medidos: TTFT corto 25,7 ms; decodificación 66,1 tok/s (ensayo) y 66,0 tok/s (código); prefill 3.904,5 tok/s a 1k y 3.465,4 tok/s a 8k; carga 2,03 s.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom Q4_K_M) | Ministral-3-14B-Instruct-2512 GGUF upstream | `llama.cpp` ROCm b12973 sobre el mismo GGUF |
|---|---|---|---|
| Formato | `.loom` + `model.json` (referencia al GGUF) | GGUF directo | GGUF cargado con `llama.cpp` |
| Parámetros | 14B (base) | 14B | 14B |
| Contexto | 32.768 (preset `chat-16gb`) | Según GGUF + configuración de sampler | Según configuración; medido hasta 8k en la tabla |
| Throughput decodificación | 66,1 tok/s (essay) | No disponible | 55,5 tok/s (essay) |
| TTFT corto | 25,7 ms | No disponible | 46,5 ms |
| Licencia | MIT (paquete) + Apache-2.0 (pesos) | Apache-2.0 (model card) | Depende del GGUF |
| Plataforma | AMD RDNA4 (`gfx1201`) | Multiplataforma (según soporte GGUF) | Multiplataforma vía llama.cpp |
| Instalación | `lemonade pull` o `loom-fetch`/`loom-serve` | Descarga directa del GGUF | Descarga directa + binario `llama.cpp` |

No se dispone de comparativas frente a otros modelos de 14B (Qwen, Llama, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Repositorio muy nuevo y con poca tracción: 29 descargas y 0 likes en el momento de la consulta; validación comunitaria limitada.
- Los pesos no están incluidos en el repositorio; dependen de la disponibilidad y la integridad del upstream fijado por SHA-256 (`74fac473c43357d7fb2671713608183cc72496d0`). Si ese commit se modifica o desaparece, el paquete no puede resolver los pesos.
- Licencia ambigua entre campos: el README declara MIT para los `.loom` y Apache-2.0 para los pesos, mientras el campo `license` del repo figura como `mit`. Verificar antes de uso comercial lo que aplique a los pesos upstream de Mistral.
- Compatibilidad de hardware restringida: validado únicamente en RX 9070 XT (`gfx1201`, 16 GB). El comportamiento en otras GPU AMD, NVIDIA o CPU no está documentado.
- Requiere `hrx-loom==0.3.0` y la sintaxis de flags `amdgpu://`; en entornos híbridos con iGPU hay que ajustar `HAL_AMD_GPU_ASSIGNMENT` para no cargar el modelo en el dispositivo equivocado.
- Contexto efectivo limitado a 32.768 tokens en el preset; aunque el modelo base escala con YaRN, no se documenta comportamiento más allá de esa ventana.
- Idiomas soportados no documentados; posibles sesgos y calidad fuera del inglés no verificados en esta información.
- Riesgo de alucinación inherente a modelos generativos de 14B; la model card no reporta evaluaciones de seguridad, sesgos ni reducción de alucinaciones.
- No se documenta modo de razonamiento (thinking) ni evaluación de calidad (MMLU, HumanEval, GSM8K) específica del paquete.
- La paridad con `llama.cpp` se valida en modo greedy con el mismo system prompt; diferencias de muestreo o de prompt por defecto pueden alterar resultados.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Kawlyn/ministral-3-14b-q4_k_m-loom
- Modelo base GGUF: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-GGUF
- Dashboard interactivo RX 9070 XT: https://kawlyn.github.io/rx9070xt-loom-models/
- Comparativa multi-GPU / iGPU: https://kawlyn.github.io/rx9070xt-loom-models/multi-gpu.html
- Repositorio GitHub con scripts y metodología: https://github.com/kawlyn/rx9070xt-loom-models
