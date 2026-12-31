# Kawlyn/qwen3.8-27b-q3_k_s-loom

## Resumen
`Kawlyn/qwen3.8-27b-q3_k_s-loom` es un paquete de despliegue para el runtime AMD Loom (`hrx-loom 0.3.0`) que empaqueta el checkpoint GGUF cuantizado en `Q3_K_S` de Qwen3.8-27B, publicado por `bartowski/Qwen3.8-27B-GGUF`. No duplica los pesos: el repositorio contiene programas `.loom` y una tarjeta `model.json` que fija el origen, tamano y hash SHA-256 del GGUF, y el propio runtime lo descarga. El objetivo es ejecutar un modelo de 27.000 millones de parametros en una GPU de consumo AMD Radeon RX 9070 XT (16 GB de VRAM, arquitectura RDNA4, `gfx1201`) sin depender del stack ROCm.

El modelo subyacente es de tipo híbrido y emplea capas Gated DeltaNet junto con capas de atencion clasicas, segun las etiquetas y la validacion del paquete. La cuantizacion `Q3_K_S` ocupa 12.739.884.768 bytes (unos 11,87 GiB), un tamano que permite cargar el modelo completo en 16 GB con margen para contexto y slabs de estado. El preset `chat-16gb` limita la capacidad de contexto a 12.288 tokens con `prefill_capacity` de 512 y `max_tokens` de 4.096.

El interes practico esta en los numeros reportados frente a `llama.cpp` ROCm `b12973` sobre el mismo hardware: carga en frio de 2,60 s frente a 7,43 s (2,86x mas rapido) y un TTFT en el caso `code` de 113,9 ms frente a 444,3 ms (3,9x menor). A cambio, la decodificacion es mas lenta (24,8 frente a 35,4 tok/s) porque `q3_k` usa matvecs de respaldo no especificos para RDNA4 en Loom 0.3.0. El paquete incluye el tokenizador y pruebas de paridad greedy con `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (etiquetas del repositorio: `hybrid`, `gated-deltanet`); detalles de capas y dimensiones no disponibles |
| Parametros totales | 27B (segun nombre del checkpoint base); distribucion exacta no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 12.288 tokens en el preset `chat-16gb` (capacidad maxima del modelo base no disponible) |
| Tipos de cuantizacion | `Q3_K_S` (GGUF), 12.739.884.768 bytes |
| Idiomas soportados | No disponible |
| Licencia | MIT para los archivos del paquete `.loom`; los pesos del modelo base quedan sujetos a los terminos de Qwen y Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3.8-27B-Q3_K_S.gguf`) mas `tokenizer.json` y tarjeta `model.json`/`model.json.lock` con SHA-256 |
| Hardware objetivo | AMD Radeon RX 9070 XT, `gfx1201`, RDNA4, 16 GB VRAM |
| Runtime | AMD Loom `hrx-loom 0.3.0`, `loom-fetch` y `loom-serve`; tambien via Lemonade Server (`lemonade pull`) |
| Preset servido | `chat-16gb`: `context_capacity: 12288`, `rows: 1`, `prefill_capacity: 512`, `max_tokens: 4096` |

## Arquitectura y entrenamiento
El checkpoint base Qwen3.8-27B es un modelo hibrido en el que parte de las capas son bloques Gated DeltaNet, un mecanismo de atencion lineal con compuerta y decaimiento tipo delta, y el resto corresponden a atencion clasica. El paquete de Kawlyn cubre explicitamente los kernels de esas capas: de las 91 pruebas de kernel GPU, 72/72 kernels quedaron cubiertos, incluidos los de las capas Gated DeltaNet hibridas. No se especifican en la informacion disponible el numero de capas, la dimension de los estados recurrentes ni la ventana efectiva de atencion.

No hay datos disponibles sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) o ajuste fino posterior. El repositorio de Kawlyn no entrena pesos; su aportacion es la compilacion del grafo a programas `.loom`, la fijacion de hashes del GGUF (`rep 87410e7b9a5c21e6ca70c0c9cc5237de909fe621`), el preset de memoria para 16 GB (`--memory_bytes=15000000000`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`) y la validacion de admision a contexto completo, incluida la respuesta HTTP 400 al exceder el limite de memoria.

## Capacidades
- Generacion de texto autoregresiva con plantilla de chat servida por `loom-serve` (HTTP en `127.0.0.1:8080`) y streaming mediante Server-Sent Events.
- Modo de razonamiento conmutable: `chat_template_kwargs: {"enable_thinking": false}` para respuestas directas; la prueba E2E reporta un `reasoning_len` de 286 caracteres al activarlo y 3 al desactivarlo.
- Tool calling / function calling: verificada la llamada `get_weather` de extremo a extremo en Lemonade Server.
- Conversacion multi-turno: probada en E2E con continuidad de estado (`Teal` como respuesta esperada).
- Procesamiento de contexto largo: admision validada hasta 12.288 tokens con `rows=1` y `prefill_capacity=512` dentro de 15 GB de memoria declarada.
- Razonamiento y generacion de codigo: el caso `code` produce una salida identica byte a byte a `llama.cpp` ROCm en 1.027 de 1.027 caracteres en modo greedy.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Vision y audio: no disponibles; el pipeline es `text-generation`.

## Casos de uso
- Asistente de programacion local en estacion de trabajo con GPU AMD: el preset `chat-16gb` permite mantener hasta 12.288 tokens de contexto de repositorio o conversacion, y el caso `code` muestra un TTFT de 113,9 ms, apto para completar y revisar codigo con iteraciones rapidas sin salir de la maquina.
- Atencion al cliente automatizada multi-turno: el modelo gestiona varios turnos con estado persistente y hasta 12.288 tokens de historial, con streaming SSE a 25,0 tok/s para respuestas percibidas como interactivas.
- Agentes con herramientas: el soporte de `get_weather` verificado en E2E y la conmutacion de modo think permiten orquestar flujos donde el modelo decide llamar a una API externa antes de responder.
- Analisis de documentos largos (contratos, informes, expedientes) de hasta unas 8.000-12.000 palabras: la admision a contexto completo esta validada y el prefill alcanza 689,8 tok/s en el caso `8k_pp`.
- Generacion de codigo en pipelines de integracion: al servir como endpoint HTTP compatible con chat completions, puede colocarse detras de scripts de CI que redacten descripciones de commits o mensajes de revision con coste marginal en hardware propio.
- Prototipado de investigacion en IA sobre RDNA4: el paquete incluye programas `.loom` editables, pruebas de paridad greedy y metodologia abierta en GitHub, lo que permite medir el efecto de cambios en kernels o presets frente a `llama.cpp` ROCm en el mismo equipo.
- Despliegue en entornos sin CUDA: al no requerir ROCm ni drivers propietarios, sirve para laboratorios con GPUs AMD de consumo unica o con iGPU y dGPU combinadas (hay comparativas publicadas de multi-GPU e iGPU).

## Benchmarks y rendimiento
Mediciones en RX 9070 XT (`gfx1201`, 16 GB) frente a `llama.cpp` ROCm `b12973` con el mismo GGUF `Q3_K_S`:

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 427,1 | 483,5 | 24,8 | 27,3 | 56,2 | 49,6 |
| `essay` | 427,9 | 437,3 | 24,8 | 35,1 | 72,5 | 70,9 |
| `code` | 113,9 | 444,3 | 24,7 | 35,4 | 324,7 | 83,3 |
| `1k_pp` | 1559,5 | 1267,8 | 24,6 | 35,2 | 656,6 | 807,7 |
| `2k_dec` | 3116,1 | 2096,3 | 24,4 | 35,1 | 653,4 | 971,2 |
| `8k_pp` | 11632,9 | 6942,1 | 23,9 | 33,9 | 689,8 | 1155,8 |
| `8k_dec` | 11633,2 | 6657,7 | 23,9 | 34,2 | 691,0 | 1207,3 |

Otros datos reportados por el autor:

| Metrica | Resultado |
|---|---|
| Carga en frio | 2,60 s (Loom) frente a 7,43 s (`llama.cpp` ROCm), 2,86x mas rapido |
| Pruebas de kernel GPU | 91/91 correctas; 72/72 kernels cubiertos |
| Paridad greedy `short` | Exacta, 5/5 |
| Paridad greedy `code` | Exacta, 1.027/1.027 caracteres |
| Paridad greedy `essay` | Prefijo de 901 caracteres |
| Paridad greedy `2k` | Prefijo de 688 caracteres |
| Paridad greedy `8k` | Prefijo de 513 caracteres |
| Streaming SSE (Lemonade) | 25,0 tok/s |

No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM ocupada por los pesos: 12.739.884.768 bytes (unos 11,87 GiB) para `Q3_K_S`; el preset reserva `--memory_bytes=15000000000` (unos 13,97 GiB) para pesos, estado y slabs.
- GPU objetivo: AMD Radeon RX 9070 XT, `gfx1201`, RDNA4, 16 GB de VRAM. Unica placa con datos de validacion fisica.
- Cabe en GPU de consumo: si, en RX 9070 XT de 16 GB. No hay datos para modelos con 12 GB o menos, donde el margen de 2-3 GB desapareceria con las slabs declaradas.
- Sistemas hibridos iGPU y dGPU: se debe fijar `HAL_AMD_GPU_ASSIGNMENT=linux_device:226:128` (verificando el minor `/dev/dri/renderD*`); omitirlo cuando solo hay una GPU AMD.
- Despliegue: `lemonade pull Kawlyn/qwen3.8-27b-q3_k_s-loom` (Lemonade Server, que gestiona la descarga del GGUF) o `pip install "hrx-loom[hf]==0.3.0"` con `loom-fetch` y `loom-serve --workers=8`.
- Latencia y throughput en esta configuracion: TTFT de 113,9 a 427,9 ms en casos cortos y de codigo; decodificacion estable entre 23,9 y 24,8 tok/s; prefill de 56,2 a 691,0 tok/s segun longitud; SSE medido en 25,0 tok/s.
- Requiere `loom-fetch` o `lemonade` con acceso a red para descargar los 12,7 GB de pesos la primera vez; no vienen en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto servido | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Kawlyn/qwen3.8-27b-q3_k_s-loom` | 27B (`Q3_K_S`) | 12.288 tokens (preset `chat-16gb`) | 24,8 tok/s dec; 691 tok/s pp a 8k; carga 2,60 s | MIT (paquete); Qwen/Apache-2.0 (pesos) | Paquete `.loom` + descarga del GGUF |
| `bartowski/Qwen3.8-27B-GGUF` con `Qwen3.8-27B-Q3_K_S.gguf` | 27B (`Q3_K_S`) | Limitado por el runtime; en `llama.cpp` ROCm `b12973` sirvio los casos hasta 8k | 35,4 tok/s dec; 1.207 tok/s pp a 8k; carga 7,43 s | Qwen/Apache-2.0 | GGUF generico, portable a cualquier runtime |
| `llama.cpp` ROCm `b12973` (runtime, no modelo) | N/A | Configurable; datos hasta 8k | Ver tabla de benchmarks | MIT (runtime) | Multiplataforma, requiere ROCm |
| Lemonade Server | N/A | Sirve el paquete `hrx-loom` | 25,0 tok/s SSE en la prueba E2E | No disponible en la informacion | `lemonade pull` |

En la misma categoria de 27B cuantizado en `Q3_K_S`, no hay datos disponibles de otros modelos Qwen de tercera generacion ni de alternativas como Llama o Gemma de 27B; no se dispone de cifras para comparar.

## Limitaciones y advertencias
- Decodificacion mas lenta que `llama.cpp` ROCm en todos los casos medidos (23,9-24,8 frente a 33,9-35,4 tok/s): la cuantizacion `Q3_K_S` usa matvecs de respaldo no especificos para RDNA4 en Loom 0.3.0. El prefill y el TTFT solo ganan en algunos casos; a 1k y 8k el prefill de `llama.cpp` es entre un 23 % y un 67 % mas rapido.
- Validacion limitada a una sola GPU (RX 9070 XT). No hay pruebas en otras tarjetas AMD, en NVIDIA ni en CPU, pese a existir una pagina de comparativa multi-GPU e iGPU.
- Contexto maximo de 12.288 tokens impuesto por el preset `chat-16gb`; al exceder el limite de memoria el servidor devuelve HTTP 400. La ventana nativa del modelo base no esta documentada.
- El repositorio no contiene pesos: la reproducibilidad depende de la disponibilidad del GGUF en `bartowski/Qwen3.8-27B-GGUF` en el commit fijado (`87410e7b...`). Si ese repositorio se retira, el paquete deja de ser desplegable salvo que se disponga del GGUF y del tokenizador con los SHA-256 indicados.
- Licencias mixtas: el paquete `.loom` es MIT, pero los pesos siguen bajo los terminos de Qwen y Apache-2.0. Antes de uso comercial hay que revisar la licencia del modelo base, no solo la del repositorio.
- Paridad con `llama.cpp` solo completa en `short` y `code`; en `essay`, `2k` y `8k` la coincidencia es un prefijo (901, 688 y 513 caracteres), lo que indica divergencias numericas acumuladas en el modo greedy.
- Modo think activado por defecto en la plantilla de chat: sin `enable_thinking: false` se consumen tokens en el bloque de razonamiento, y la salida puede superar los `max_tokens` de 4.096 del preset.
- Riesgo de alucinacion, sesgos y comportamiento multilingue no evaluados: no hay evaluaciones de seguridad, sesgo ni idiomas en la documentacion publicada.
- Con 29 descargas y 0 likes, el paquete es reciente (creado el 24 de diciembre de 2026) y la evidencia externa de uso en produccion es nula.
- Las pruebas de kernel y la admision a contexto completo se ejecutaron en hardware fisico del autor, pero no se publican scripts de reproduccion en el propio repositorio de Hugging Face; solo enlaces al repositorio de GitHub.

## Enlaces
- Hugging Face: https://huggingface.co/Kawlyn/qwen3.8-27b-q3_k_s-loom
- Checkpoint base: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Panel interactivo de RX 9070 XT: https://kawlyn.github.io/rx9070xt-loom-models/
- Comparativa multi-GPU e iGPU: https://kawlyn.github.io/rx9070xt-loom-models/multi-gpu.html
- Repositorio GitHub con scripts y metodologia: https://github.com/kawlyn/rx9070xt-loom-models
