# Kawlyn/gemma-4-12b-it-mtp-q4_k_m-loom

## Resumen

`Kawlyn/gemma-4-12b-it-mtp-q4_k_m-loom` es un paquete de codigo fuente para AMD Loom (`hrx-loom 0.3.0`) que empaqueta el checkpoint GGUF cuantizado en Q4_K_M de Gemma 4 12B-it (procedente de `unsloth/gemma-4-12b-it-GGUF`) junto con su drafter MTP en Q8_0 (`mtp-gemma-4-12b-it.gguf`) para decodificacion especulativa. El autor, Kawlyn, lo publica el 24 de diciembre de 2026 y lo actualiza el 27 de diciembre de 2026.

El paquete no duplica los pesos: incluye programas `.loom` y un `model.json` con origenes, tamanos y digests SHA-256 fijados contra el repositorio upstream, que se descargan automaticamente mediante `lemonade pull` o `loom-fetch`. La configuracion esta especificamente afinada para la AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB de VRAM).

Su relevancia es practica: demuestra que la combinacion de Gemma 4 12B-it en Q4_K_M con decodificacion especulativa mediante MTP cabe en una GPU de consumo de 16 GB con contexto de 12.288 tokens y cuatro filas concurrentes, y reporta mejoras de hasta 4,67x en TTFT y +49,9% en velocidad de decodificacion frente a `llama.cpp` ROCm `b12973` sobre los mismos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con decodificacion especulativa MTP (drafter `gemma4-assistant`); detalles de la arquitectura base no disponibles |
| Parametros totales | No disponibles de forma explicita; el fichero principal Q4_K_M ocupa 7.121.861.440 bytes (el nombre indica 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 12.288 tokens en el preset `chat-16gb` (`context_capacity: 12288`); maximo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos principales) y Q8_0 (drafter MTP) |
| Idiomas soportados | No disponible |
| Licencia | MIT para los ficheros `.loom` del paquete; los pesos mantienen los terminos upstream de Gemma |
| Formato de pesos | GGUF (empaquetados en el ecosistema Loom; `hrx-loom`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B-it en su variante instruction-tuned, publicado en GGUF por Unsloth en el commit `fc034cfff751157913579611efad8462ac1be606`. Sobre ese checkpoint, este repositorio anade un drafter MTP (`mtp-gemma-4-12b-it.gguf`, 465.109.248 bytes, Q8_0) que actua como modelo auxiliar de decodificacion especulativa con profundidad de borrador configurable (`draft_depth: 3` en el preset `chat-16gb`). El paquete se distribuye como programas `.loom` y un `model.json` con digests SHA-256 bloqueados, sin copiar los pesos.

La innovacion del paquete es de infraestructura, no de entrenamiento: se compila con `SPEC_PROPOSE_SPANS=4`, lo que libera mas de 3,5 GB de VRAM scratch en `llm_as_propose` y permite ajustar `ctx=12288` con `rows=4` dentro de un presupuesto de `--memory_bytes=15000000000`. No hay informacion en la model card sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno (validado en servidor Lemonade con SSE y `get_weather` tool call).
- Decodificacion especulativa con equivalencia byte a byte exacta frente al modo sin borrador (`depth=2,3,4` vs `0` sobre 1.374, 933 y 1.116 caracteres).
- Modo thinking conmutable: `enable_thinking` se puede desactivar via `chat_template_kwargs` en `/v1/chat/completions`.
- Soporte de tool calling / function calling (probado con la funcion `get_weather`).
- Capacidad de gestionar prompts largos: admision validada con un prompt de 12.109 tokens (HTTP 200) y rechazo por encima del limite (HTTP 400).
- Inferencia concurrente con `rows: 4` y `--workers=8` en el preset `chat-16gb`.
- No hay datos en la informacion disponible sobre capacidades de vision, audio, matematicas o agentes multi-paso mas alla de lo citado.

## Casos de uso

- Servicio de chat local en una RX 9070 XT: el preset `chat-16gb` admite 12.288 tokens de contexto y 4 filas concurrentes dentro de 15 GB de presupuesto, adecuado para asistentes personales con historial largo en una unica GPU de consumo.
- Generacion de codigo asistida: el benchmark de decodificacion en tareas de codigo alcanza 178,3 tok/s con MTP (`depth=3`), lo que permite completado interactivo en editores locales sin depender de la nube.
- Despliegue en entornos con GPU AMD sin CUDA: el paquete esta compilado para `gfx1201` (RDNA4) y se sirve con `loom-serve` o Lemonade Server, cubriendo un nicho donde el soporte de `vLLM` o `TGI` es limitado.
- Evaluacion y benchmarking reproducible: `model.json.lock` fija digests SHA-256 de pesos, drafter y tokenizer; util para comparativas controladas entre backends (Loom vs `llama.cpp` ROCm).
- Procesamiento de documentos largos en local: una ventana de 12.288 tokens con prefill de 3.527 tok/s para 8k permisos cubre resumen o extraccion sobre articulos y expedientes de longitud media sin salir del equipo.
- Integracion via API OpenAI-compatible: Lemonade Server expone `/v1/chat/completions` con streaming SSE (48,6 ms de TTFT medidos), aprovechable como backend de herramientas internas o prototipos de agentes con tool calling.
- Reduccion de latencia en aplicaciones de chain-of-thought opcional: desactivando `enable_thinking` se obtiene un TTFT corto de 29,9 ms, util en tareas de clasificacion o respuestas cortas.

## Benchmarks y rendimiento

Resultados del autor sobre RX 9070 XT, mismos pesos, `temperature: 0`, `enable_thinking: false`, frente a `llama.cpp` ROCm `b12973`:

| Metrica | Loom MTP (`depth=3`) | Loom (`depth=0`) | `llama.cpp` ROCm (`n_max=4`) | Loom vs `llama.cpp` |
|---|---:|---:|---:|---:|
| TTFT corto | 29,9 ms | 29,5 ms | 139,7 ms | 4,67x menor (-78,6%) |
| Decodificacion ensayo (tok/s) | 122,3 | 66,8 | 81,6 | +49,9% |
| Decodificacion codigo (tok/s) | 178,3 | 66,8 | 134,9 | +32,2% |
| Decodificacion ctx 2k (tok/s) | 108,2 | 62,3 | 81,4 | +32,9% |
| Decodificacion ctx 8k (tok/s) | 69,2 | 61,2 | 62,1 | +11,4% |
| Prefill 1k (tok/s) | 3.721,2 | 3.721,5 | 1.518,8 | 2,45x mas rapido |
| Prefill 2k (tok/s) | 3.831,2 | 3.828,1 | 1.602,6 | 2,39x mas rapido |
| Prefill 8k (tok/s) | 3.527,5 | 3.519,0 | 1.950,9 | 1,81x mas rapido |

Validacion adicional reportada: 116 de 116 tests de kernel en `gfx1201` superados; salida de codigo de 933 caracteres identica a `llama.cpp` ROCm `b12973`; streaming SSE en Lemonade con 48,6 ms de TTFT y 118,8 tok/s. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks de calidad del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM: ajustable en 15.000.000.000 bytes (`--memory_bytes=15000000000`) para `ctx=12288` y `rows=4`; el ahorro de mas de 3,5 GB en `llm_as_propose` con `SPEC_PROPOSE_SPANS=4` es lo que permite encajar este preset en 16 GB.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, 16 GB, RDNA4).
- Caben en GPU de consumo: si, en la RX 9070 XT con el preset `chat-16gb`; no hay datos para otras GPU de consumo ni para NVIDIA.
- Despliegue: `hrx-loom 0.3.0` (`loom-fetch` y `loom-serve`) o Lemonade Server via `lemonade pull`; la comparativa emplea `llama.cpp` ROCm como referencia. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: TTFT de 29,9 ms en prompt corto, 48,6 ms en streaming SSE; decodificacion entre 69,2 tok/s (8k de contexto) y 178,3 tok/s (codigo); prefill entre 3.527 y 3.831 tok/s.
- Nota de configuracion: en sistemas hibridos con iGPU y dGPU hay que verificar que `/dev/dri/renderD*` corresponde a la RX 9070 XT antes de definir `HAL_AMD_GPU_ASSIGNMENT`.

## Comparativa con modelos similares

| Modelo | Parametros / cuantizacion | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B-it MTP Q4_K_M Loom (este) | 12B, Q4_K_M + Q8_0 MTP | 12.288 tokens (preset) | 178,3 tok/s codigo, 29,9 ms TTFT | MIT (paquete); pesos bajo terminos Gemma | HF + Lemonade/Loom |
| `llama.cpp` ROCm `b12973` con los mismos pesos | 12B, Q4_K_M | No disponible en la informacion | 134,9 tok/s codigo, 139,7 ms TTFT | Segun runtime y pesos upstream | Si |
| Loom sin drafter (`depth=0`) | 12B, Q4_K_M | No disponible en la informacion | 66,8 tok/s codigo | MIT (runtime) | Si |

No hay datos de otros modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no se distribuyen en este repositorio: dependen de la disponibilidad del repo `unsloth/gemma-4-12b-it-GGUF` en el commit fijado; si se retira, el paquete no se puede desplegar tal cual.
- La licencia MIT cubre solo los ficheros `.loom`; el uso comercial de los pesos esta sujeto a los terminos upstream de Gemma, que no se detallan en la model card.
- La optimizacion esta especifica para `gfx1201` (RX 9070 XT) y 16 GB de VRAM; no hay datos de rendimiento ni de compatibilidad en NVIDIA u otras AMD.
- El contexto maximo documentado es el del preset (12.288 tokens), no necesariamente el limite del modelo base.
- La decodificacion especulativa con MTP puede degradar la ganancia a medida que crece el contexto: la ventaja frente a `llama.cpp` cae del +49,9% en ensayo al +11,4% con 8k de contexto.
- Advertencia de la propia card: activar el modo thinking empeora la latencia; desactivarlo mediante `chat_template_kwargs` cuando no sea necesario.
- No hay datos sobre sesgos, tasas de alucinacion ni cobertura de idiomas en la informacion disponible.
- La validacion reportada es mayoritariamente del autor (tests de kernel, equivalencia byte a byte) y no una evaluacion de calidad independiente del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawlyn/gemma-4-12b-it-mtp-q4_k_m-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Repositorio con scripts y metodologia: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
