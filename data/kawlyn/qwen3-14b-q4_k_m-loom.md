# Kawlyn/qwen3-14b-q4_k_m-loom

## Resumen

Kawlyn/qwen3-14b-q4_k_m-loom es un paquete de fuente para el runtime AMD Loom (hrx-loom 0.3.0) que apunta al checkpoint GGUF Qwen3-14B-Q4_K_M del repositorio ggml-org/Qwen3-14B-GGUF. No contiene pesos duplicados: distribuye ficheros de programa `.loom` y una tarjeta `model.json` con las referencias, tamanos y digests SHA-256 de los ficheros originales, que se descargan automaticamente desde el repositorio upstream fijado al commit `af3732ec4e23a1dfff21a0479cd3545ace763e38`.

El objetivo concreto es ejecutar Qwen3-14B cuantizado en Q4_K_M sobre una AMD Radeon RX 9070 XT (16 GB de VRAM, arquitectura RDNA4, gfx1201) mediante el preset `chat-16gb`, que expone una capacidad de contexto de 27 648 tokens con 4 filas de batching y prefill de 1024. El autor publica comparativas frente a llama.cpp con backend ROCm b12973 sobre el mismo hardware y los mismos pesos, con mejoras en tiempo de carga, TTFT, prefill y decodificacion.

Su relevancia es acotada pero practica: documenta una via de despliegue de un modelo de 14B en GPU consumer AMD con acceleration propia (Loom), incluyendo validacion de admision de contexto completo, paridad greedy frente a llama.cpp e integracion con Lemonade Server para flujos de chat, streaming SSE, modo thinking y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete documenta el runtime Loom y el checkpoint GGUF base Qwen3-14B; no se detalla la arquitectura interna en la informacion proporcionada) |
| Parametros totales | 14B (segun el nombre del checkpoint Qwen3-14B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 27 648 tokens de capacidad en el preset `chat-16gb` (validado con un prompt de 27 411 tokens) |
| Tipos de cuantizacion | Q4_K_M (pesos GGUF `Qwen3-14B-Q4_K_M.gguf`, 9 001 753 376 bytes) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los ficheros del paquete `.loom`; los pesos upstream se rigen por los terminos de Qwen y Apache-2.0 |
| Formato de pesos | GGUF (referenciado, no duplicado en el repo) + ficheros `.loom` y `model.json` / `model.json.lock` |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura ni el proceso de entrenamiento del modelo subyacente: se limita a empaquetar el checkpoint `Qwen3-14B-Q4_K_M.gguf` de `ggml-org/Qwen3-14B-GGUF` para el runtime `hrx-loom 0.3.0`. La informacion disponible indica que se trata de un checkpoint GGUF cuantizado en Q4_K_M con un fichero principal de 9 001 753 376 bytes y un `tokenizer.json` de 5 969 576 bytes, ambos fijados por SHA-256. No se detallan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica aportada por este paquete es de despliegue, no de modelado: define un preset (`chat-16gb`) con `context_capacity: 27648`, `rows: 4`, `prefill_capacity: 1024` y `max_tokens: 4096`, y unas flags de servicio (`--device=amdgpu://?completion_spin_ns=4294967295`, `--memory_bytes=15000000000`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`) orientadas a la RX 9070 XT. El soporte de modo thinking se controla con el parametro `chat_template_kwargs` con `enable_thinking`.

## Capacidades

- Generacion de texto en un modelo de 14B con ventana efectiva de 27 648 tokens bajo el preset documentado.
- Modo razonamiento (thinking) activable o desactivable via `chat_template_kwargs`; la validacion reporta `reasoning_len=893` con el toggle activado.
- Tool calling / function calling: la validacion E2E incluye una llamada `get_weather` correcta.
- Conversaciones multi-turno: la validacion E2E reporta una prueba multi-turno con respuesta `'Teal.'`.
- Streaming mediante Server-Sent Events en el servidor Loom (TTFT de 49,1 ms y 62,4 tok/s en la prueba SSE).
- Servicio HTTP compatible con `/v1/chat/completions` en el puerto 8080 con 8 workers.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de chat local en estacion de trabajo con GPU AMD: el preset `chat-16gb` permite mantener conversaciones largas de hasta 27 648 tokens sobre una RX 9070 XT de 16 GB sin recurrir a GPU de datacenter, con TTFT inferior a 50 ms segun la validacion publicada.
- Procesamiento de documentos largos: la validacion de admision de contexto con un prompt de 27 411 tokens devolviendo HTTP 200 confirma que se pueden pasar contratos, informes o codigo extenso en una sola peticion; los prompts por encima del limite devuelven HTTP 400, lo que permite gestionar el truncado de forma determinista.
- Agentes con tool calling: la prueba E2E de `get_weather` demuestra el soporte de llamadas a funciones, adecuado para agentes que consultan APIs externas (meteorologia, calendario, bases de datos internas) desde un servidor local.
- Razonamiento con modo thinking para tareas de analisis: el toggle `enable_thinking` permite activar cadenas de razonamiento cuando la precision importa (analisis de codigo, diagnostico de errores) y desactivarlo cuando se prioriza la latencia, con la misma instancia de servidor.
- Sustitucion de llama.cpp en entornos ROCm: las comparativas publicadas muestran un prefill de 3650,6 tok/s en 1k frente a 2244,5 tok/s con llama.cpp ROCm b12973 (1,63x) y una carga 2,84x mas rapida (2,05 s frente a 5,83 s); es adecuado cuando el cuello de botella es el prefill de prompts largos.
- Generacion de codigo asistida: la prueba de paridad greedy reporta coincidencia exacta de 1114/1114 caracteres en la salida de codigo frente a llama.cpp, con 62,3 tok/s en decodificacion de codigo, por lo que es viable como autocompletado o generacion de funciones en un IDE local.
- Servicio de inferencia multicliente en localhost: `loom-serve` con `--workers=8` y direccion de escucha `127.0.0.1:8080` expone una API compatible con `/v1/chat/completions` para integrar en aplicaciones internas sin salida a internet.

## Benchmarks y rendimiento

El autor publica comparativas frente a llama.cpp ROCm b12973 sobre RX 9070 XT, con los mismos pesos, `temperature: 0` y `enable_thinking: false`.

| Metrica | Loom (`chat-16gb`) | llama.cpp ROCm b12973 | Diferencia |
|---|---:|---:|---:|
| Tiempo de carga | 2,05 s | 5,83 s | 2,84x mas rapido (-64,8%) |
| Short TTFT | 47,3 ms | 109,0 ms | 2,30x menor (-56,6%) |
| Decodificacion en ensayo (tok/s) | 62,3 | 54,0 | +15,4% |
| Decodificacion de codigo (tok/s) | 62,3 | 55,3 | +12,7% |
| Prefill 1k (tok/s) | 3650,6 | 2244,5 | 1,63x mas rapido |
| Decodificacion / prefill 2k | 57,8 / 3592,8 | 52,6 / 2145,5 | +9,9% / 1,67x |
| Prefill 8k (tok/s) | 3131,5 | 2156,4 | 1,45x mas rapido |
| Decodificacion / prefill 8k | 52,3 / 3514,6 | 47,0 / 1982,2 | +11,3% / 1,77x |

Resultados de validacion adicionales reportados:

| Prueba | Resultado |
|---|---|
| Admision de contexto completo (27 648, 4 filas) | prompt de 27 411 tokens HTTP 200; por encima del limite HTTP 400; recuperacion `"Paris"` |
| Paridad greedy frente a llama.cpp ROCm b12973 | `short` exacto 5/5; `code` exacto 1114/1114 caracteres; `essay`, `2k_dec` y `8k_dec` difieren solo en empates numericos de coma flotante |
| Lemonade Server E2E | chat en frio (`'Paris'`), stream SSE 49,1 ms TTFT / 62,4 tok/s, toggle de thinking (`reasoning_len=893` -> `'3'`), llamada `get_weather`, multi-turno (`'Teal.'`) |

No constan resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada.

## Requisitos de hardware

- VRAM: el preset documentado usa `--memory_bytes=15000000000` (unos 15 GB) sobre una GPU de 16 GB; el fichero de pesos Q4_K_M ocupa 9 001 753 376 bytes (unos 8,4 GiB).
- GPU objetivo: AMD Radeon RX 9070 XT (gfx1201, RDNA4, 16 GB). El paquete esta etiquetado con `rx-9070-xt`, `gfx1201` y `rdna4`; no se documentan otras GPU.
- Cabe en GPU consumer: si, en la RX 9070 XT directamente; el resto de consumer NVIDIA o AMD no esta documentado en la informacion disponible.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/qwen3-14b-q4_k_m-loom`) y Loom autonono (`pip install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve` en el puerto 8080 con 8 workers). El autor compara frente a llama.cpp con ROCm b12973. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: TTFT de 47,3 ms en peticion corta, 62,3 tok/s de decodificacion, 3650,6 tok/s de prefill en 1k y 3131,5 tok/s en 8k; 49,1 ms y 62,4 tok/s en streaming SSE segun la validacion de Lemonade Server.
- En sistemas hibridos con iGPU y dGPU es necesario identificar el `/dev/dri/renderD*` correspondiente a la RX 9070 XT antes de fijar `HAL_AMD_GPU_ASSIGNMENT` (por ejemplo `linux_device:226:128`); se omite si solo hay una GPU AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RX 9070 XT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B Q4_K_M con Loom `chat-16gb` | 14B | 27 648 tokens | 2,05 s carga; 47,3 ms TTFT; 62,3 tok/s decod.; 3650,6 tok/s prefill 1k | MIT (paquete) / pesos Qwen y Apache-2.0 | HF: Kawlyn/qwen3-14b-q4_k_m-loom |
| Qwen3-14B Q4_K_M con llama.cpp ROCm b12973 | 14B | no disponible en la fuente | 5,83 s carga; 109,0 ms TTFT; 54,0 tok/s decod.; 2244,5 tok/s prefill 1k | pesos Qwen y Apache-2.0 | llama.cpp + ggml-org/Qwen3-14B-GGUF |
| Otros modelos de ~14B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa disponible se limita al mismo checkpoint ejecutado en dos runtimes sobre el mismo hardware; no hay datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no duplica los pesos: si `ggml-org/Qwen3-14B-GGUF` o el commit fijado `af3732ec4e23a1dfff21a0479cd3545ace763e38` no estan accesibles, el paquete no puede descargarse. `lemonade pull` y `loom-fetch` dependen de esa descarga.
- El paquete esta validado exclusivamente sobre una AMD Radeon RX 9070 XT (gfx1201, 16 GB) con Loom 0.3.0; el rendimiento en otras GPU no esta documentado.
- La licencia MIT se declara solo para los ficheros `.loom`; los pesos upstream se rigen por los terminos de Qwen y Apache-2.0, que deben revisarse antes de uso comercial.
- Las cifras de rendimiento se obtuvieron con `temperature: 0` y `enable_thinking: false`; con razonamiento activado la latencia y el consumo de tokens aumentan (la validacion registra `reasoning_len=893` en una prueba trivial).
- La paridad frente a llama.cpp no es exacta en `essay`, `2k_dec` y `8k_dec`: difieren en empates numericos de coma flotante, por lo que la reproducibilidad bit a bit solo esta garantizada en `short` y `code`.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del checkpoint; son riesgos aplicables a modelos de 14B en general y deben evaluarse en el dominio concreto de despliegue.
- El modelo tiene 49 descargas y 0 likes en Hugging Face, lo que indica una comunidad pequeña y una validacion independiente limitada.
- El limite de contexto efectivo es 27 648 tokens bajo el preset `chat-16gb`; las peticiones por encima devuelven HTTP 400 y el cliente debe gestionar el truncado.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo en semiprecision; no se aportan metricas de degradacion de calidad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/qwen3-14b-q4_k_m-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/Qwen3-14B-GGUF
- Commit fijado del checkpoint: `af3732ec4e23a1dfff21a0479cd3545ace763e38`
- Informe interactivo y benchmarks en vivo: https://lemoncream.paniclab.org/
- Repositorio de scripts y metodologia (Lemonade Server v2): https://github.com/kawlyn/rx9070xt-loom-models
- Instalacion del runtime Loom: `pip install "hrx-loom[hf]==0.3.0"`
