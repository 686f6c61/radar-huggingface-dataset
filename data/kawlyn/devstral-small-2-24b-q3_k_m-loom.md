# Kawlyn/devstral-small-2-24b-q3_k_m-loom

## Resumen
Kawlyn/devstral-small-2-24b-q3_k_m-loom es un paquete fuente para AMD Loom (`hrx-loom 0.3.0`) del checkpoint cuantizado `Devstral-Small-2-24B-Instruct-2512-Q3_K_M.gguf` de Unsloth, derivado del modelo Devstral Small 2 24B Instruct (diciembre de 2025) de Mistral AI, especializado en tareas de codigo. El repositorio no duplica los pesos: contiene un `model.json` y un `model.json.lock` que fijan el origen, los tamanos y los SHA-256 del GGUF upstream, mas programas `.loom` y un tokenizador empaquetado. `lemonade pull` o `loom-fetch` descargan los pesos automaticamente desde `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF`.

El objetivo es ejecutar un modelo de 24B parametros en una GPU de consumo AMD Radeon RX 9070 XT (arquitectura RDNA4, `gfx1201`, 16 GB de VRAM) con el preset `chat-16gb` (contexto de 14336 tokens, `rows=4`, prefill de 1024, maximo de 4096 tokens de salida). Su relevancia radica en que demuestra inferencia verificada en hardware fisico con un runtime nativo para AMD (Loom) y con integracion en Lemonade Server, incluyendo tool calling y streaming SSE. Frente a `llama.cpp` ROCm, reduce la carga en frio de 30,94 s a 4,08 s, aunque queda por detras en decode (32,8 frente a 41,7 tok/s) y prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, segun tags del repo); no se dan mas detalles en la informacion disponible |
| Parametros totales | 24B (segun el identificador `24B` y el nombre del modelo; no se indica desglose) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 14336 tokens con el preset `chat-16gb` de Loom; no se indica el maximo nativo del modelo |
| Tipos de cuantizacion | GGUF Q3_K_M (fichero de 11 474 619 552 bytes) |
| Idiomas soportados | No disponible |
| Licencia | MIT para los ficheros del paquete; los pesos upstream se rigen por terminos de Mistral y Apache-2.0 |
| Formato de pesos | GGUF (Q3_K_M) descargado de Unsloth; paquete `.loom` con `model.json`, `model.json.lock` y `tokenizer.json` |

Otros datos del paquete: ID base `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` en el commit `6e458b8add42681bfd023de5eab93637694aaf82`; SHA-256 del GGUF `53466aa3e486e6f0068c2593d12aeb15fb079c1dfe443ab922c468c39761bd16`; tokenizador de 8 155 450 bytes con SHA-256 `e71ef1633718337c7f56d6701ab35d1f74c411a03653e6f798c7034bda849fdf`; runtime `hrx-loom 0.3.0`; preset `chat-16gb` con banderas de servidor `--memory_bytes=15000000000`, `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`.

## Arquitectura y entrenamiento
El modelo upstream pertenece a la familia Mistral 3 y esta orientado a generacion de codigo (tags `coding` y `mistral3`). El repositorio no documenta la arquitectura interna (numero de capas, dimensiones, atencion deslizante o ventanas de contexto), ni el dataset de entrenamiento, ni si se aplico RLHF, DPO o aprendizaje por refuerzo. Tampoco se detalla el proceso de cuantizacion Q3_K_M mas alla de la identificacion del fichero GGUF de 11,47 GB.

La innovacion tecnica relevante esta en el runtime y no en el modelo: Loom empaqueta los kernels de ejecucion con un plan de memoria fijo, lo que permite la admision completa de contexto de 14336 tokens dentro de un limite de 15 GB de memoria. La validacion pasa 74 de 74 pruebas de kernel GPU (45 kernels cubiertos, incluido un arreglo `%chbase` en `gen_llm.py` para el bucle de chunks `t16`) y consigue paridad greedy exacta frente a `llama.cpp` ROCm `b12973` en la prueba `p9k` (9525 tokens, mas alla de 8192 de `attn_temp_scale`, 279 de 279 caracteres identicos) y prefijo exacto de 565 caracteres en `essay`. El propio autor senala que los matvec de la rama Q3_K son los fallback no-RDNA4 de la version inicial 0.3.0, lo que explica que decode y prefill queden por detras de ROCm.

## Capacidades
- Generacion de texto y generacion de codigo, con orientacion clara a tareas de programacion.
- Tool calling / function calling: validado con una llamada `get_weather` resuelta en 0,74 s en Lemonade Server.
- Conversaciones multi-turno: validado en la prueba end-to-end de Lemonade (`Teal.` como respuesta en la segunda vuelta).
- Streaming de respuestas mediante Server-Sent Events (SSE) a 32,2 tok/s.
- Contexto largo en GPU de 16 GB: 14336 tokens soportados por el preset, con admitida verificada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y modo de razonamiento explicito: no disponibles. La model card indica que no se necesita conmutador de modo thinking.

## Casos de uso
- Asistente de programacion local en estacion de trabajo con RX 9070 XT: el modelo cabe en 16 GB en Q3_K_M con contexto de 14336 tokens, suficiente para ficheros y diffs de tamano medio sin enviar codigo a la nube.
- Autocompletado y refactorizacion en IDE mediante API local: `loom-serve` expone un servidor HTTP en `127.0.0.1:8080` con 8 workers, integrable con extensiones que consuman una API compatible de texto.
- Revision de codigo con llamadas a herramientas: el soporte de tool calling verificado (0,74 s por llamada) permite encadenar consultas a repositorio, linter o base de datos desde un agente.
- Generacion de tests y documentacion en lote: el throughput de decode de ~32 tok/s y prefill de ~940 tok/s con entradas de 1k a 2k hacen viable el procesado por lotes de ficheros pequenos.
- Demo y evaluacion en entornos con GPU AMD: el benchmark reproducible contra `llama.cpp` ROCm y la carga en frio de 4,08 s facilitan experimentar con modelos de 24B en hardware RDNA4.
- Chatbot tecnico de soporte a desarrolladores: conversaciones multi-turno con historial largo gracias al contexto de 14336 tokens y streaming SSE para respuestas percibidas como inmediatas (TTFT de 135,3 ms en el caso `short`).

## Benchmarks y rendimiento
Benchmarks del runtime en RX 9070 XT (`gfx1201-16gb`), preset `chat-16gb`, frente a `llama.cpp` ROCm `b12973` con el mismo checkpoint Q3_K_M:

| Caso | TTFT Loom (ms) | TTFT llama.cpp (ms) | Decode Loom (tok/s) | Decode llama.cpp (tok/s) | Prefill Loom (tok/s) | Prefill llama.cpp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 135,3 | 56,8 | 33,2 | 40,5 | 110,9 | 9984,6 |
| `essay` | 253,9 | 58,4 | 32,5 | 41,6 | 86,6 | 9829,4 |
| `code` | 257,0 | 62,7 | 32,8 | 41,7 | 112,8 | 9266,3 |
| `1k_pp` | 1081,4 | 693,9 | 32,3 | 41,1 | 938,6 | 2258,2 |
| `2k_dec` | 2148,0 | 1500,9 | 31,4 | 40,4 | 943,2 | 1717,7 |
| `8k_pp` | 9100,2 | 5395,7 | 28,9 | 37,8 | 880,8 | 1587,7 |
| `8k_dec` | 8301,9 | 5196,6 | 29,5 | 37,9 | 967,0 | 1651,1 |

Otros resultados: carga en frio de 4,08 s frente a 30,94 s (7,6 veces mas rapida); admitida de contexto completo en `ctx=14336, rows=4, prefill=1024` dentro de 15 GB de memoria, con rechazo HTTP 400 al superar el limite y recuperacion satisfactoria; streaming SSE a 32,2 tok/s en Lemonade Server. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM: el preset esta calibrado para 16 GB (RX 9070 XT), con limite de memoria de 15 000 000 000 bytes (`--memory_bytes`) y slabs de estado de 4 MiB y de pesos de 64 MiB. El fichero GGUF Q3_K_M ocupa 11,47 GB, por lo que la huella total con contexto de 14336 tokens y KV cache queda dentro de esos 15 GB.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB). El paquete esta pensado para esa unica tarjeta; no se documenta compatibilidad con otras GPU AMD, NVIDIA o Apple Silicon.
- Sistemas hibridos: en equipos con iGPU y dGPU hay que fijar `HAL_AMD_GPU_ASSIGNMENT=linux_device:226:128` al nodo `/dev/dri/renderD*` de la RX 9070 XT; con una sola GPU AMD se omite.
- Despliegue: `hrx-loom 0.3.0` con `loom-fetch` y `loom-serve` (servidor en `127.0.0.1:8080`, `--workers=8`), o Lemonade Server mediante `lemonade pull`. No se menciona soporte con vLLM, Ollama o TGI para este paquete, aunque el GGUF subyacente es de Unsloth y podria usarse con runtimes GGUF estandar.
- Rendimiento esperado: decode de 28,9 a 33,2 tok/s y prefill de 86,6 a 967 tok/s segun longitud de entrada; TTFT de 135,3 ms en entradas cortas y de 9,1 s con 8k tokens de prefill.
- Latencia de carga: 4,08 s en frio bajo Loom.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RX 9070 XT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devstral Small 2 24B Q3_K_M (este paquete, Loom 0.3.0) | 24B | 14336 (preset Loom) | Decode 32,8 tok/s, prefill 967 tok/s (8k), TTFT 135,3 ms (short) | MIT en el paquete; pesos con terminos Mistral y Apache-2.0 | Hugging Face, Lemonade, Loom |
| Devstral Small 2 24B Q3_K_M con `llama.cpp` ROCm `b12973` | 24B | No especificado en la informacion | Decode 41,7 tok/s, prefill 1651 tok/s (8k), TTFT 56,8 ms (short) | Igual que el anterior | Igual que el anterior |
| Otros modelos de codigo de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa disponible se limita al mismo checkpoint ejecutado con dos runtimes. No hay datos en la informacion proporcionada que permitan comparar con otras familias de modelos de codigo.

## Limitaciones y advertencias
- El paquete esta especializado en una GPU concreta (RX 9070 XT, `gfx1201`); no hay evidencia de funcionamiento fuera de RDNA4 ni en NVIDIA.
- Los matvec Q3_K usados son fallback no-RDNA4 de Loom 0.3.0: decode y prefill son entre un 20 % y un 35 % mas lentos que `llama.cpp` ROCm, aunque la carga en frio sea 7,6 veces mas rapida.
- La cuantizacion Q3_K_M degrada la calidad respecto a Q4/Q5 o al modelo en precision nativa; no se han publicado metricas de calidad del modelo para esta cuantizacion.
- Riesgo de alucinacion en generacion de codigo y documentacion, como en cualquier LLM; no hay evaluacion de benchmarks academicos que lo acote.
- No se especifican los idiomas soportados ni las limitaciones linguisticas; la ficha de Hugging Face marca los idiomas como no disponibles.
- Licencia: los ficheros `.loom` son MIT, pero los pesos upstream estan sujetos a los terminos de Mistral y Apache-2.0, que deben revisarse antes de uso comercial.
- El repo no contiene los pesos: sin acceso a `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` en el commit fijado, el paquete no es utilizable.
- No se aporta informacion sobre entrenamiento, sesgos conocidos ni seguridad; el repositorio tiene 32 descargas y 0 likes, por lo que la validacion comunitaria es muy limitada.
- En sistemas con doble GPU hay que configurar correctamente `HAL_AMD_GPU_ASSIGNMENT` o el servidor puede cargar en el dispositivo equivocado.

## Enlaces
- Hugging Face: https://huggingface.co/Kawlyn/devstral-small-2-24b-q3_k_m-loom
- Checkpoint upstream: https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF
- Panel interactivo de rendimiento en RX 9070 XT: https://kawlyn.github.io/rx9070xt-loom-models/
- Comparativa multi-GPU e iGPU: https://kawlyn.github.io/rx9070xt-loom-models/multi-gpu.html
- Repositorio GitHub con scripts y metodologia: https://github.com/kawlyn/rx9070xt-loom-models
