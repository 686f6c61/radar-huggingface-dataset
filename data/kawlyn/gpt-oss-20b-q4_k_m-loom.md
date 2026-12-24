# Kawlyn/gpt-oss-20b-q4_k_m-loom

## Resumen

`Kawlyn/gpt-oss-20b-q4_k_m-loom` es un paquete fuente de AMD Loom (`hrx-loom 0.3.0`) para el modelo gpt-oss-20b en cuantizacion Q4_K_M, verificado y con benchmarks sobre la GPU AMD Radeon RX 9070 XT (`gfx1201`, 16 GB de VRAM). No contiene pesos propios: el repositorio fija el checkpoint GGUF `gpt-oss-20b-Q4_K_M.gguf` de `unsloth/gpt-oss-20b-GGUF` (commit `d449b42d93e1c2c7bda5312f5c25c8fb91dfa9b4`) mediante `model.json` y `model.json.lock`, con tamanos y digests SHA-256, y los programas `.loom` que describen la configuracion de ejecucion para RDNA4.

El objetivo del paquete es ofrecer una via de despliegue optimizada para AMD en lugar de `llama.cpp` ROCm: con el preset `chat-16gb` (capacidad de contexto de 38.912 tokens, 4 filas, prefill de 1.024 y `max_tokens` de 4.096) reporta 1,52 s de carga frente a 8,52 s de `llama.cpp` ROCm `b12973`, 55,7 ms de TTFT corto frente a 114,4 ms y unas 180 tok/s de decodificacion en texto y codigo.

Es relevante ahora porque documenta una ruta completa y reproducible para ejecutar un modelo de 20B en cuantizacion 4 bits sobre hardware RDNA4 de consumo con 16 GB, incluyendo validacion funcional con Lemonade Server (chat, streaming SSE, modo thinking, tool calling y multi-turno) y comparativa medida frente a la alternativa establecida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base gpt-oss-20b; empaquetado como programas `.loom` + `model.json` para AMD Loom) |
| Parametros totales | 20B (segun el identificador del modelo base `gpt-oss-20b`) |
| Parametros activos | no disponible |
| Longitud de contexto | 38.912 tokens de capacidad en el preset `chat-16gb` (`context_capacity: 38912`, `rows: 4`, `prefill_capacity: 1024`, `max_tokens: 4096`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los ficheros del paquete `.loom`; los pesos mantienen los terminos upstream Apache-2.0 |
| Formato de pesos | GGUF (`gpt-oss-20b-Q4_K_M.gguf`, 11.624.759.488 bytes); los pesos no se duplican en este repo y se descargan desde `unsloth/gpt-oss-20b-GGUF` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el entrenamiento del modelo base: el repositorio es un paquete de despliegue (`hrx-loom 0.3.0`) que fija el checkpoint GGUF de `unsloth/gpt-oss-20b-GGUF` y define su ejecucion mediante ficheros `.loom` y una tarjeta `model.json`. El unico artefacto de pesos es `gpt-oss-20b-Q4_K_M.gguf` (11,62 GB) junto al tokenizer `tokenizer.json` (13.281.179 bytes), ambos con SHA-256 fijado.

Como innovaciones tecnicas del paquete destacan: presets de memoria y paralelismo por GPU (`chat-16gb`), flags de `loom-serve` con asignacion explicita de dispositivo AMD (`HAL_AMD_GPU_ASSIGNMENT=linux_device:226:128`) y parametros de slabs (`state_slab_bytes=4mib`, `weight_slab_bytes=64mib`, `memory_bytes=15000000000`), descarga reproducible via `lemonade pull` o `loom-fetch` con lock de digests, y una nota de equivalencia sobre diferencias de formato del header del sistema Harmony (fecha/cutoff) que provocan un desplazamiento de 11 tokens en prompts largos respecto al renderizador Jinja de `llama.cpp`. El modelo usa formato Harmony, que emite razonamiento antes del `content` final.

## Capacidades

- Generacion de texto en formato Harmony, con emision de razonamiento interno antes de la respuesta final (`reasoning_effort: "low"` reduce la verbosidad del razonamiento).
- Tool calling / function calling: validado en las pruebas E2E con una llamada a `get_weather` bajo `reasoning_effort: "low"`.
- Conversaciones multi-turno: prueba E2E aprobada con recuperacion correcta de contexto (`'Teal.'`).
- Streaming de respuestas: servidor SSE con 57,1 ms de TTFT y 179,7 tok/s en la prueba de Lemonade Server.
- Control de contexto largo: admite prompts de 38.207 tokens con HTTP 200 en el preset `chat-16gb` y rechaza (HTTP 400) los que exceden el limite.
- Decodificacion a 180 tok/s en generacion de texto y codigo en la RX 9070 XT.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Vision, audio y otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPUs AMD RDNA4: el preset `chat-16gb` permite servir el modelo en una RX 9070 XT (16 GB) con `loom-serve` o Lemonade Server, sin necesidad de stack CUDA, con 1,52 s de carga y 180 tok/s de decodificacion.
- Asistentes conversacionales multi-turno: la prueba E2E de multi-turno y la ventana de 38.912 tokens permiten mantener conversaciones con historial extenso y, dado que el formato Harmony emite razonamiento antes del `content` final, controlar la profundidad del razonamiento con `reasoning_effort`.
- Integracion de llamadas a herramientas en flujos de agente: el modelo soporta tool calling con el esquema que use el servidor (`get_weather` validado); los servicios pueden exponer funciones via el servidor de inferencia.
- Generacion y autocompletado de codigo en entornos locales: el benchmark de `code decode` a 180,4 tok/s y el uso de `max_tokens: 4096` son adecuados para asistencia de codigo en editores o scripts de CI sin servidores remotos.
- RAG y procesado de documentos largos: la capacidad de contexto de 38.912 tokens con admision de un prompt de 38.207 tokens sirve para resumir documentos extensos o alimentar cadenas RAG.
- Evaluacion comparativa de runtimes AMD: el paquete incluye datos reproducibles frente a `llama.cpp` ROCm `b12973` (carga, TTFT, prefill 1k/2k/8k, decodificacion), util para validar el rendimiento de un despliegue propio en RDNA4.

## Benchmarks y rendimiento

Mismo checkpoint GGUF, `temperature: 0`, `reasoning_effort: "low"`, en AMD Radeon RX 9070 XT:

| Metrica | Loom (`chat-16gb`) | `llama.cpp` ROCm `b12973` | Loom vs `llama.cpp` |
|---|---:|---:|---:|
| Tiempo de carga | 1,52 s | 8,52 s | 5,61x mas rapido (-82,2%) |
| TTFT corto | 55,7 ms | 114,4 ms | 2,05x menor (-51,3%) |
| Decodificacion texto (tok/s) | 180,9 | 98,2 | +84,2% |
| Decodificacion codigo (tok/s) | 180,4 | 123,1 | +46,5% |
| Prefill 1k (tok/s) | 5.170,7 | 1.841,2 | 2,81x mas rapido |
| Decode / prefill 2k | 166,8 / 5.390,1 | 90,0 / 2.704,3 | +85,3% / 1,99x |
| Prefill 8k (tok/s) | 7.506,2 | 3.762,9 | 1,99x mas rapido |
| Decode / prefill 8k | 153,0 / 7.540,0 | 125,1 / 6.036,6 | +22,3% / 1,25x |

Validacion adicional: prompt de 38.207 tokens con `ctx=38912, rows=4` devuelve HTTP 200; un prompt fuera de limite devuelve HTTP 400; recuperacion de sanity `"Paris"`. En Lemonade Server: chat en frio `'Paris'`, stream SSE con 57,1 ms de TTFT y 179,7 tok/s, thinking `'3'`, llamada a herramienta `get_weather` y multi-turno `'Teal.'`, todos aprobados.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint Q4_K_M ocupa 11,62 GB en disco; el servidor se lanza con `--memory_bytes=15000000000` (15 GB) sobre una GPU de 16 GB.
- GPU objetivo validada: AMD Radeon RX 9070 XT (gf1201, RDNA4, 16 GB). No se han publicado datos para otras GPU AMD ni NVIDIA.
- Opciones de despliegue: AMD Loom (`loom-serve` 0.3.0, `hrx-loom[hf]`) con flags `--device=amdgpu://?completion_spin_ns=4294967295` y `--workers=8`; Lemonade Server (E2E validado).
- En sistemas hibridos con iGPU y dGPU, asignar explicitamente el dispositivo via `HAL_AMD_GPU_ASSIGNMENT=linux_device:226:128` tras verificar el minor `/dev/dri/renderD*` correspondiente a la RX 9070 XT.
- Latencia y throughput medidos en RX 9070 XT: 55,7 ms de TTFT, 180,9 tok/s en texto, 180,4 tok/s en codigo, 5.170,7 tok/s en prefill 1k y 7.506,2 tok/s en prefill 8k.
- Estado de validacion: el paquete no fue probado en otras GPU ni con presets distintos de `chat-16gb`.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad / objetivo |
|---|---|---|---|---|---|
| `Kawlyn/gpt-oss-20b-q4_k_m-loom` | 20B | Q4_K_M | 38.912 tokens | MIT (paquete), Apache-2.0 (pesos upstream) | Paquete Loom para RX 9070 XT; pesos via `unsloth/gpt-oss-20b-GGUF` |
| `unsloth/gpt-oss-20b-GGUF` | 20B | GGUF (incluye Q4_K_M) | no disponible | Apache-2.0 | Checkpoint GGUF generico; requiere runtime propio |
| Mismo checkpoint en `llama.cpp` ROCm `b12973` | 20B | Q4_K_M | no disponible | Apache-2.0 / MIT (herramienta) | Runtime generico; benchmark de referencia en este repo: 98,2 tok/s decode texto, 8,52 s de carga |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un paquete de configuracion y scripts, no un modelo con pesos propios: requiere descargar el GGUF de 11,62 GB desde `unsloth/gpt-oss-20b-GGUF` (fijado por SHA-256 en `model.json.lock`).
- Las mediciones son exclusivas de la RX 9070 XT (16 GB). El presupuesto de memoria (`memory_bytes=15000000000`) no cabe en GPU mas pequenas y no se han probado otros dispositivos.
- El formato Harmony emite razonamiento antes del `content` final: para respuestas rapidas se recomienda `reasoning_effort: "low"` y `max_tokens` suficiente; de lo contrario, el thinking puede alargar la latencia percibida y consumir cuota de tokens.
- Diferencia de tokenizacion: hay un desplazamiento de 11 tokens en prompts largos respecto al renderizador Jinja de `llama.cpp`, debido al formateo del header del sistema (fecha/cutoff) de Harmony.
- Capacidad de contexto limitada a 38.912 tokens en este preset; las peticiones que exceden el limite se rechazan con HTTP 400.
- Licencia: los ficheros del paquete son MIT, pero los pesos mantienen Apache-2.0 como terminos upstream; revisar las condiciones de uso comercial del modelo base antes de produccion.
- No se han publicado resultados de benchmarks academicos ni datos sobre sesgos o idiomas; no se deben asumir capacidades multilingues ni calidad de razonamiento extremo sin evaluacion propia.
- El repo reporta 0 descargas y 0 likes y un tamano de 0.0 GB, coherente con que los pesos no estan alojados aqui; la dependencia del repositorio upstream y del commit fijado es critica para la reproducibilidad.
- Requisitos de entorno: drivers AMD y calendario de visibilidad de `/dev/dri/renderD*` correctos; en sistemas con iGPU y dGPU la asignacion manual es obligatoria.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Kawlyn/gpt-oss-20b-q4_k_m-loom
- Checkpoint base fijado: https://huggingface.co/unsloth/gpt-oss-20b-GGUF (commit `d449b42d93e1c2c7bda5312f5c25c8fb91dfa9b4`)
- Instalacion del runtime: `pip install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch huggingface:Kawlyn/gpt-oss-20b-q4_k_m-loom:chat-16gb` o `lemonade pull Kawlyn/gpt-oss-20b-q4_k_m-loom`
- Articulos, papers o repositorios adicionales: no disponibles en la informacion proporcionada.
