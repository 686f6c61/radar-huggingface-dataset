# Kawlyn/qwen3-14b-q4_k_m-loom

## Resumen

`Kawlyn/qwen3-14b-q4_k_m-loom` es un paquete de codigo fuente para AMD Loom (`hrx-loom 0.3.0`) que empaqueta el checkpoint GGUF `Qwen3-14B-Q4_K_M.gguf` de Qwen3-14B, reorientado y verificado especificamente para la GPU AMD Radeon RX 9070 XT (`gfx1201`, 16 GB de VRAM). Lo publica el usuario Kawlyn y no duplica los pesos: el repositorio solo contiene programas `.loom` y una ficha `model.json` con los origenes, tamanos y digests SHA-256 del checkpoint upstream, que se descarga desde `ggml-org/Qwen3-14B-GGUF`.

El modelo base es Qwen3-14B, un transformer denso de 14.000 millones de parametros de la familia Qwen3, cuantizado en `Q4_K_M` (9,00 GB de pesos). El paquete define el preset `chat-16gb` con una capacidad de contexto de 27.648 tokens, `rows: 4`, capacidad de prefill de 1.024 y un maximo de 4.096 tokens de generacion, ajustado a los 16 GB de la RX 9070 XT.

Su relevancia es practica: proporciona una ruta de despliegue optimizada para GPUs AMD RDNA4 (`gfx1201`) que, segun los benchmarks del autor en la misma grafica y con los mismos pesos, obtiene menor tiempo de carga, menor TTFT y mayor throughput de prefill y decodificacion que `llama.cpp` ROCm `b12973`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B); el paquete es un contenedor Loom (`hrx-loom`) sobre GGUF |
| Parametros totales | 14.000 millones (modelo base Qwen3-14B); pesos cuantizados de 9.001.753.376 bytes |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 27.648 tokens en el preset `chat-16gb` (`context_capacity: 27648`) |
| Tipos de cuantizacion | `Q4_K_M` (GGUF) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT para los archivos `.loom` del paquete; los pesos mantienen la licencia upstream de Qwen (Apache-2.0 segun la model card) |
| Formato de pesos | GGUF (`Qwen3-14B-Q4_K_M.gguf`), descargado del repositorio upstream; el paquete usa `.loom` + `model.json` |

Parametros adicionales del paquete: preset `chat-16gb` con `rows: 4`, `prefill_capacity: 1024`, `max_tokens: 4096`; flags de servicio `--memory_bytes=15000000000`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`, `--workers=8`.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-14B, un transformer denso de 14.000 millones de parametros. Esta ficha no dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base, ya que la informacion proporcionada solo describe el empaquetado Loom y los benchmarks de inferencia.

La innovacion del repositorio es el propio runtime: los archivos `.loom` y `model.json` fijan el origen exacto del checkpoint (`ggml-org/Qwen3-14B-GGUF` en el commit `af3732ec4e23a1dfff21a0479cd3545ace763e38`), el `tokenizer.json` y los digests SHA-256, y definen un preset de memoria y planificacion para la RX 9070 XT. El paquete se integra con Lemonade Server (`lemonade pull`) y con las herramientas `loom-fetch` y `loom-serve`, e incluye un flag de dispositivo `--device='amdgpu://?completion_spin_ns=4294967295'` para reducir latencia de sincronizacion en la GPU AMD.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas exactos no disponibles en la informacion proporcionada).
- Modo de razonamiento (thinking) activable o desactivable mediante `chat_template_kwargs` con `enable_thinking`; el autor valida que con thinking desactivado se obtiene menor latencia.
- Generacion de codigo: validada con paridad exacta frente a `llama.cpp` en una salida de 1.114 caracteres.
- Tool calling / function calling: validado con una llamada a herramienta `get_weather` en Lemonade Server.
- Conversaciones multi-turno: validado en Lemonade Server con una respuesta multi-turno.
- Inferencia con contexto largo: admite prompts de hasta 27.411 tokens en el preset `chat-16gb` (HTTP 200) y rechaza los que exceden el limite (HTTP 400).
- Servicio HTTP compatible con la API de chat (`/v1/chat/completions`) y streaming SSE.

## Casos de uso

- Asistente local en estacion de trabajo con GPU AMD: desplegar el modelo en una RX 9070 XT con `lemonade pull` y servir conversaciones en local con 27.648 tokens de contexto, sin depender de la nube.
- Generacion de codigo asistida en el editor: el modelo produce codigo con paridad exacta frente a `llama.cpp` en las pruebas del autor y puede conectarse a herramientas via function calling.
- Automatizacion de flujos con agentes: la combinacion de tool calling, modo thinking y contexto de 27k permite cadenas de varios pasos con llamadas a herramientas.
- Procesamiento de documentos largos: el preset admite prompts de hasta 27.411 tokens, adecuado para resumir o extraer informacion de informes extensos en una sola pasada.
- Backend de chat con streaming: Lemonade Server expone SSE con 49,1 ms de TTFT y 62,4 tok/s en las pruebas del autor, suficiente para interfaces conversacionales interactivas.
- Evaluacion comparativa de runtimes en GPU AMD: el repositorio incluye scripts y metodologia para reproducir los benchmarks frente a `llama.cpp` ROCm `b12973` sobre los mismos pesos.
- Inferencia por lotes en local: el prefill de 3.650 tok/s (1k) y 3.131 tok/s (8k) permite procesar multiples peticiones cortas con buena amortizacion.

## Benchmarks y rendimiento

Resultados publicados por el autor con los mismos pesos, `temperature: 0` y `enable_thinking: false`, en una RX 9070 XT (16 GB):

| Metrica | Loom (`chat-16gb`) | `llama.cpp` ROCm `b12973` | Diferencia |
|---|---:|---:|---:|
| Tiempo de carga | 2,05 s | 5,83 s | 2,84x mas rapido (-64,8%) |
| TTFT corto | 47,3 ms | 109,0 ms | 2,30x menor (-56,6%) |
| Decodificacion ensayo (tok/s) | 62,3 | 54,0 | +15,4% |
| Decodificacion codigo (tok/s) | 62,3 | 55,3 | +12,7% |
| Prefill 1k (tok/s) | 3.650,6 | 2.244,5 | 1,63x mas rapido |
| Decodificacion / prefill 2k | 57,8 / 3.592,8 | 52,6 / 2.145,5 | +9,9% / 1,67x |
| Prefill 8k (tok/s) | 3.131,5 | 2.156,4 | 1,45x mas rapido |
| Decodificacion / prefill 8k | 52,3 / 3.514,6 | 47,0 / 1.982,2 | +11,3% / 1,77x |

Resultados de validacion adicionales: 27.411 tokens de prompt admitidos (HTTP 200) y rechazo HTTP 400 por encima del limite; paridad greedy exacta frente a `llama.cpp` en `short` (5/5) y `code` (1.114/1.114 caracteres); en `essay`, `2k_dec` y `8k_dec` las diferencias se atribuyen a empates de coma flotante. En Lemonade Server E2E: chat en frio (`'Paris'`), streaming SSE con 49,1 ms de TTFT y 62,4 tok/s, conmutacion de thinking (`reasoning_len=893`), tool call `get_weather` y multi-turno (`'Teal.'`).

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset `chat-16gb` reserva `--memory_bytes=15000000000` (15 GB) y esta pensado para los 16 GB de VRAM de la RX 9070 XT. Los pesos GGUF `Q4_K_M` ocupan 9,00 GB, mas 4 MiB de state slab y 64 MiB de weight slab.
- GPU recomendada: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB), unica configuracion verificada por el autor. No hay datos para otras GPU.
- GPU consumer: si cabe en una gama de 16 GB como la RX 9070 XT; no hay datos publicados para tarjetas con menos VRAM ni para GPU NVIDIA.
- Despliegue: Lemonade Server (`lemonade pull`), o `loom-serve` con `pip install "hrx-loom[hf]==0.3.0"` y `loom-fetch`. La comparativa se hace contra `llama.cpp` ROCm `b12973`; no hay soporte documentado de vLLM, Ollama ni TGI en esta informacion.
- Latencia y throughput estimados (RX 9070 XT): carga en 2,05 s, TTFT corto de 47,3 ms, decodificacion de 62,3 tok/s con prompt corto y 52,3 tok/s a 8k, prefill de 3.650,6 tok/s a 1k y 3.131,5 tok/s a 8k. Con Lemonade Server, 49,1 ms de TTFT y 62,4 tok/s en streaming.
- Notas de despliegue: en sistemas hibridos con iGPU y dGPU hay que verificar el `/dev/dri/renderD*` de la RX 9070 XT antes de fijar `HAL_AMD_GPU_ASSIGNMENT`; usar `enable_thinking: false` en `/v1/chat/completions` si no se necesita cadena de razonamiento.

## Comparativa con modelos similares

| Aspecto | Qwen3-14B Q4_K_M Loom (este repo) | `ggml-org/Qwen3-14B-GGUF` (upstream) | `llama.cpp` ROCm `b12973` (runtime) |
|---|---|---|---|
| Tipo | Paquete Loom + GGUF | Solo pesos GGUF | Runtime de inferencia |
| Parametros | 14.000 millones | 14.000 millones | No aplica |
| Contexto | 27.648 tokens (preset `chat-16gb`) | No disponible en la informacion | Configurable |
| Cuantizacion | `Q4_K_M` | GGUF (incluye `Q4_K_M`) | Carga GGUF |
| Licencia | MIT (paquete); Apache-2.0 (pesos) | Apache-2.0 | MIT |
| Disponibilidad | 30 descargas, 0 likes; public un 24-12-2026 | Repositorio oficial de GGUF | Utilizado como referencia de comparacion |
| Rendimiento en RX 9070 XT | 62,3 tok/s decodificacion, carga 2,05 s | Depende del runtime | 54,0 tok/s decodificacion, carga 5,83 s |

## Limitaciones y advertencias

- Alcance de hardware muy reducido: solo esta verificado en RX 9070 XT (`gfx1201`, 16 GB). No hay datos de rendimiento ni de compatibilidad en GPU NVIDIA, otras AMD o CPU.
- Los pesos no estan en el repositorio: dependen de la disponibilidad de `ggml-org/Qwen3-14B-GGUF` en el commit fijado; si el upstream cambia o desaparece, la descarga falla aunque los SHA-256 esten fijados.
- El preset `chat-16gb` limita la salida a 4.096 tokens (`max_tokens: 4096`) y el contexto a 27.648 tokens, por debajo del contexto nativo del modelo base.
- El modo thinking aumenta la latencia; el autor recomienda desactivarlo cuando no se necesite.
- Licencias separadas: los archivos `.loom` son MIT, pero los pesos se rigen por los terminos de Qwen (Apache-2.0 segun la model card); hay que revisar las condiciones del modelo base antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada sobre el modelo base cuantizado.
- Idiomas soportados no documentados en la informacion disponible.
- Proyecto con muy poca adopcion (30 descargas, 0 likes) y creado en diciembre de 2026; el soporte y la continuidad del runtime `hrx-loom 0.3.0` no estan garantizados.
- Las diferencias de salida frente a `llama.cpp` en tareas largas (`essay`, `2k_dec`, `8k_dec`) se deben a empates de coma flotante; no hay garantia de paridad bit a bit fuera de los casos validados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/qwen3-14b-q4_k_m-loom
- Checkpoint upstream: https://huggingface.co/ggml-org/Qwen3-14B-GGUF
- Repositorio GitHub con benchmarks y metodologia: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
