# Kawlyn/gpt-oss-20b-q4_k_m-loom

## Resumen

`gpt-oss-20b-q4_k_m-loom` es un paquete de origen para AMD Loom (`hrx-loom` 0.3.0) publicado por Kawlyn que empaqueta el checkpoint GGUF `gpt-oss-20b-Q4_K_M.gguf` de `unsloth/gpt-oss-20b-GGUF` en forma de programas `.loom` junto con una tarjeta `model.json`. No contiene pesos duplicados: fija el origen, los tamanos y los digests SHA-256 del fichero upstream y los descarga automaticamente mediante `lemonade pull` o `loom-fetch`.

El objetivo es ofrecer una via de despliegue optimizada y validada del modelo gpt-oss-20b en una GPU consumer AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB de VRAM), con un preset `chat-16gb` que fija 38 912 tokens de capacidad de contexto, `rows: 4`, capacidad de prefill de 1024 y `max_tokens` de 4096. Frente a `llama.cpp` ROCm `b12973`, el autor reporta reducciones de tiempo de carga (1,52 s frente a 8,52 s), TTFT mas bajo (55,7 ms frente a 114,4 ms) y mayor throughput de decodificacion y prefill.

El interes practico radica en que documenta un caso concreto de ejecucion local de un modelo de 20b en cuantizacion Q4_K_M sobre hardware AMD RDNA4, con benchmarks reproducibles, validacion end-to-end en Lemonade Server y scripts publicos, a diferencia de la mayoria de publicaciones que solo distribuyen pesos sin metodologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura interna; hereda la del checkpoint `gpt-oss-20b` de `unsloth/gpt-oss-20b-GGUF`) |
| Parametros totales | 20b, segun la denominacion del checkpoint `gpt-oss-20b` |
| Parametros activos | no disponible |
| Longitud de contexto | 38 912 tokens en el preset `chat-16gb` de Loom (capacidad de contexto configurada) |
| Tipos de cuantizacion | `Q4_K_M` (checkpoint `gpt-oss-20b-Q4_K_M.gguf`, 11 624 759 488 bytes) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los ficheros `.loom` del paquete; los pesos mantienen los terminos upstream Apache-2.0 |
| Formato de pesos | GGUF (descargado desde `unsloth/gpt-oss-20b-GGUF` @ `d449b42d93e1c2c7bda5312f5c25c8fb91dfa9b4`); el paquete usa `model.json` y `model.json.lock` |

Otros datos del paquete: libreria `hrx-loom`, pipeline `text-generation`, tamano de repo informado de 0,0 GB (sin pesos), tokenizer `tokenizer.json` de 13 281 179 bytes con SHA-256 `e805588a70b3db161db6b1b0a898e3c78d29b689355fac225dbc5636cce7bae2`.

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura del modelo, los datos de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO. Toda esa informacion corresponde al modelo upstream `gpt-oss-20b` y a su publicacion en `unsloth/gpt-oss-20b-GGUF`, que no se incluye en la informacion disponible. Lo unico verificable en esta ficha es que el paquete consume el checkpoint en cuantizacion `Q4_K_M` sin modificarlo: el autor indica explicitamente que los pesos no se duplican y que el digest SHA-256 del fichero principal esta bloqueado en `model.json.lock`.

La aportacion tecnica del paquete es de runtime, no de entrenamiento. Loom (`hrx-loom` 0.3.0) ejecuta el GGUF sobre AMD con un preset especifico para `gfx1201-16gb` y flags de servicio concretos: `--device=amdgpu://?completion_spin_ns=4294967295`, `--memory_bytes=15000000000`, `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`, con `--workers=8`. El autor documenta una nota de equivalencia: con prompts cortos la salida es identica (`Paris`), pero en prompts largos aparece un desplazamiento de 11 tokens atribuido al formateo de cabecera del sistema Harmony (fecha y fecha de corte) entre el controlador de Loom y el renderizador Jinja de `llama.cpp`.

## Capacidades

- Generacion de texto en ingles y otros idiomas: no hay lista de idiomas publicada, solo la validacion de respuestas cortas en pruebas de humo.
- Razonamiento con modo de pensamiento: el formato Harmony emite razonamiento antes del `content` final; el autor recomienda `reasoning_effort: "low"` y un `max_tokens` suficiente para respuestas agiles. La etiqueta think se gestiona de forma implicita en el renderizado del modelo.
- Llamada a herramientas: la validacion end-to-end de Lemonade Server incluye una llamada `get_weather` con `reasoning_effort: "low"` que pasa correctamente.
- Conversacion multi-turno: validada en Lemonade Server con una respuesta esperada `Teal.`.
- Streaming por SSE: validado con 57,1 ms de TTFT y 179,7 tok/s.
- Contexto largo: admite prompts de hasta 38 207 tokens con HTTP 200 en el preset `chat-16gb`; por encima del limite devuelve HTTP 400.
- Generacion de codigo: medida en benchmark (180,4 tok/s de decodificacion en tarea de codigo), aunque no se aportan resultados de calidad tipo HumanEval.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente local de chat sobre GPU consumer AMD: con 38 912 tokens de contexto y 55,7 ms de TTFT, el modelo cubre conversaciones multi-turno largas en una RX 9070 XT sin depender de servicios en la nube, manteniendo los datos en la maquina del usuario.
- Agente con llamada a herramientas en local: la validacion de `get_weather` confirma soporte de tool calling; sirve para prototipos de agentes que consultan APIs externas o funciones locales en un entorno de escritorio.
- Generacion de codigo asistida en IDE: la decodificacion de 180,4 tok/s en tarea de codigo permite autocompletado y explicacion de fragmentos con latencia interactiva, integrandolo via la API HTTP de `loom-serve` en `127.0.0.1:8080`.
- Evaluacion de rendimiento en hardware RDNA4: el paquete incluye scripts, metodologia y comparativa frente a `llama.cpp` ROCm `b12973`, por lo que es util como banco de pruebas reproducible para medir latencia, TTFT y throughput en una RX 9070 XT.
- Procesamiento de documentos largos offline: con admision validada de prompts de 38 207 tokens, permite resumir o extraer informacion de contratos, informes o historiales de conversacion completos en una sola pasada de prefill (5 170 tok/s a 1k y 7 506 tok/s a 8k).
- Integracion en Lemonade Server para aplicaciones de escritorio: un `lemonade pull Kawlyn/gpt-oss-20b-q4_k_m-loom` deja el modelo listo con streaming SSE y chat en frio, adecuado para asistentes embebidos en aplicaciones locales.
- Reproduccion de entornos de investigacion: al fijar repositorio, commit, tamanos y SHA-256, permite reproducir exactamente un experimento de inferencia con un modelo de 20b en cuantizacion Q4_K_M.

## Benchmarks y rendimiento

Resultados publicados por el autor en RX 9070 XT (`gfx1201`, 16 GB), mismos pesos, `temperature: 0` y `reasoning_effort: "low"`:

| Metrica | Loom (`chat-16gb`) | `llama.cpp` ROCm `b12973` | Loom vs `llama.cpp` |
|---|---:|---:|---:|
| Tiempo de carga | 1,52 s | 8,52 s | 5,61x mas rapido (-82,2 %) |
| TTFT en prompt corto | 55,7 ms | 114,4 ms | 2,05x menor (-51,3 %) |
| Decodificacion en ensayo (tok/s) | 180,9 | 98,2 | +84,2 % |
| Decodificacion en codigo (tok/s) | 180,4 | 123,1 | +46,5 % |
| Prefill a 1k (tok/s) | 5 170,7 | 1 841,2 | 2,81x mas rapido |
| Decodificacion / prefill a 2k | 166,8 / 5 390,1 | 90,0 / 2 704,3 | +85,3 % / 1,99x |
| Prefill a 8k (tok/s) | 7 506,2 | 3 762,9 | 1,99x mas rapido |
| Decodificacion / prefill a 8k | 153,0 / 7 540,0 | 125,1 / 6 036,6 | +22,3 % / 1,25x |

Validacion adicional: admision de contexto completo con `ctx=38912, rows=4` y prompt de 38 207 tokens con HTTP 200; por encima del limite, HTTP 400; recuperacion de cordura con respuesta `Paris`. En Lemonade Server: chat en frio (`Paris`), streaming SSE con 57,1 ms de TTFT y 179,7 tok/s, modo de pensamiento con respuesta `3`, llamada de herramienta `get_weather` y multi-turno con `Teal.`.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son de rendimiento de inferencia.

## Requisitos de hardware

- VRAM: el preset esta disenado para una GPU de 16 GB con `--memory_bytes=15000000000` (15 GB) y slabs de estado de 4 MiB y de pesos de 64 MiB. El fichero de pesos `Q4_K_M` ocupa 11 624 759 488 bytes (unos 10,8 GiB), por lo que debe caber en tarjetas de al menos 16 GB junto con las reservas de contexto y estado.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, arquitectura RDNA4, 16 GB de VRAM). No se documentan pruebas en otras GPU.
- GPU consumer: si, la RX 9070 XT; no hay datos de compatibilidad con GPU NVIDIA ni con otras AMD.
- Sistemas hibridos iGPU + dGPU: hay que verificar que el minor `/dev/dri/renderD*` corresponde a la RX 9070 XT antes de fijar `HAL_AMD_GPU_ASSIGNMENT`; se omite si la RX 9070 XT es la unica GPU AMD.
- Despliegue: Lemonade Server (`lemonade pull Kawlyn/gpt-oss-20b-q4_k_m-loom`) o Loom standalone (`pip install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve` con `--workers=8`). Tambien se compara contra `llama.cpp` ROCm `b12973`, aunque el paquete no es un artefacto de llama.cpp.
- Latencia y throughput: TTFT de 55,7 ms en prompt corto, 180,9 tok/s de decodificacion en ensayo, 5 170 tok/s de prefill a 1k y 7 506 tok/s a 8k en la RX 9070 XT.

## Comparativa con modelos similares

| Aspecto | `gpt-oss-20b-q4_k_m-loom` | `unsloth/gpt-oss-20b-GGUF` | `llama.cpp` ROCm `b12973` con el mismo GGUF |
|---|---|---|---|
| Contenido | Paquete `.loom` + `model.json` (sin pesos) | Pesos GGUF del modelo base | Runtime generico + pesos GGUF |
| Parametros | 20b | 20b | 20b |
| Contexto | 38 912 tokens en preset `chat-16gb` | no disponible | limitado por configuracion del usuario |
| Licencia | MIT (paquete); pesos Apache-2.0 | Apache-2.0 (segun el autor) | no disponible |
| Hardware objetivo | RX 9070 XT (`gfx1201`, 16 GB) | no especificado | no especificado |
| Rendimiento reportado | 1,52 s de carga, 55,7 ms TTFT, 180,9 tok/s | no disponible | 8,52 s de carga, 114,4 ms TTFT, 98,2 tok/s |

No se dispone de datos de otros modelos comparables de 20b en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin conexion a `unsloth/gpt-oss-20b-GGUF` en el commit `d449b42d93e1c2c7bda5312f5c25c8fb91dfa9b4`, `lemonade pull` o `loom-fetch` no pueden completar la descarga.
- El paquete esta validado unicamente en una RX 9070 XT; no hay datos de funcionamiento en otras GPU AMD ni NVIDIA.
- Diferencia de tokenizacion en prompts largos: 11 tokens de desplazamiento frente a `llama.cpp` por el formateo de la cabecera Harmony (fecha y fecha de corte), lo que puede alterar resultados en evaluaciones comparativas estrictas.
- El modelo siempre emite razonamiento antes del contenido final en el formato Harmony; sin `reasoning_effort: "low"` y un `max_tokens` suficiente, las respuestas podem ser lentas o truncadas.
- Limite duro de contexto en el preset: por encima de 38 912 tokens la peticion devuelve HTTP 400.
- No hay datos publicados sobre sesgos, tasas de alucinacion, cobertura idiomatica ni calidad en tareas de razonamiento o codigo.
- Licencias: los ficheros `.loom` son MIT, pero los pesos conservan los terminos Apache-2.0 del upstream; hay que respetar ambas condiciones en uso comercial o redistribucion.
- El paquete tiene 31 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- El modelo base esta cuantizado a `Q4_K_M`: existe perdida de precision frente a pesos de mayor bitwidth, no cuantificada en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Kawlyn/gpt-oss-20b-q4_k_m-loom
- Checkpoint base: https://huggingface.co/unsloth/gpt-oss-20b-GGUF (commit `d449b42d93e1c2c7bda5312f5c25c8fb91dfa9b4`)
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
- Repositorio con scripts y metodologia: https://github.com/kawlyn/rx9070xt-loom-models
