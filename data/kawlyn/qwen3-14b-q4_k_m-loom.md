# Kawlyn/qwen3-14b-q4_k_m-loom

## Resumen

Kawlyn/qwen3-14b-q4_k_m-loom es un paquete de origen para AMD Loom (`hrx-loom 0.3.0`) que empaqueta el checkpoint cuantizado Qwen3-14B en formato Q4_K_M y lo adapta, con un preset especifico, a la GPU AMD Radeon RX 9070 XT (`gfx1201`, 16 GB de VRAM, arquitectura RDNA4). No contiene pesos nuevos: el repositorio incluye programas `.loom` y una tarjeta `model.json` con las referencias fijadas por SHA-256 al GGUF original de `ggml-org/Qwen3-14B-GGUF`.

El modelo subyacente es Qwen3-14B, un transformer denso de 14 mil millones de parametros con soporte de modo de razonamiento (etiquetas think) y plantilla de chat propia. El paquete aporta un preset de servicio (`chat-16gb`) con capacidad de contexto de 27 648 tokens, 4 filas de ejecucion, capacidad de prefill de 1024 y limite de 4096 tokens generados por peticion.

Su relevancia es practica: permite ejecutar Qwen3-14B en cuantizacion Q4_K_M sobre una GPU de consumo AMD de 16 GB con `loom-serve` o Lemonade Server, con mejoras medidas frente a `llama.cpp` ROCm b12973 en tiempos de carga (2,84x mas rapido), TTFT corto (2,30x menor) y throughput de prefill (1,45x-1,77x mayor), manteniendo paridad casi exacta en generacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B), ejecutado mediante runtime AMD Loom (hrx-loom) |
| Parametros totales | 14 mil millones (modelo base Qwen3-14B); el archivo GGUF Q4_K_M ocupa 9 001 753 376 bytes |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 27 648 tokens de capacidad en el preset `chat-16gb` (con `rows: 4`, `prefill_capacity: 1024`, `max_tokens: 4096`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT para el paquete `.loom`; los pesos mantienen los terminos upstream de Qwen3 (Apache-2.0 segun la model card del autor) |
| Formato de pesos | GGUF (`Qwen3-14B-Q4_K_M.gguf`) mas `tokenizer.json`; el paquete Loom incluye `.loom` y `model.json`/`model.json.lock` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-14B, un transformer causal de tipo denso con 14 000 millones de parametros y plantilla de chat que permite activar o desactivar el modo de razonamiento (etiquetas think). No se dispone de datos detallados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la informacion proporcionada.

El aporte tecnico de este repositorio es el empaquetado para AMD Loom: el preset `chat-16gb` define `context_capacity: 27648`, `rows: 4`, `prefill_capacity: 1024` y `max_tokens: 4096`, y se sirve con los flags `--device=amdgpu://?completion_spin_ns=4294967295 --memory_bytes=15000000000 --state_slab_bytes=4mib --weight_slab_bytes=64mib`. Los pesos se descargan automaticamente de `ggml-org/Qwen3-14B-GGUF` en el commit `af3732ec4e23a1dfff21a0479cd3545ace763e38` mediante `lemonade pull` o `loom-fetch`, con digestos SHA-256 fijados (por ejemplo, SHA-256 `5ff1fe7a07aebc8d090682d01b17cf268a1b4680c6477050ce75a600aecb9efb` para el GGUF).

## Capacidades

- Generacion de texto y razonamiento en modo think activable o desactivable (`enable_thinking`).
- Generacion de codigo (validada con paridad exacta de 1114/1114 caracteres frente a `llama.cpp` ROCm b12973 en modo greedy).
- Soporte de tool calling y function calling (validado con una llamada `get_weather` en Lemonade Server E2E).
- Conversaciones multi-turno (probado con turnos encadenados en Lemonade Server E2E).
- Streaming SSE compatible con la API `/v1/chat/completions` (49,1 ms de TTFT y 62,4 tok/s medidos en streaming).
- Gestion de prompts largos: se valido una peticion HTTP de 27 411 tokens con respuesta 200 OK y rechazo HTTP 400 al superar el limite.
- Capacidades multilingues: no detalladas en la informacion proporcionada.

## Casos de uso

- Asistente local con contexto largo: el preset admite hasta 27 648 tokens de contexto con prompts de 27 411 tokens verificados, lo que permite resumir documentos extensos o mantener hilos de conversacion largos en una sola GPU de 16 GB.
- Generacion de codigo asistida en entorno de desarrollo local: con 62,3 tok/s de decodificacion en codigo y paridad greedy exacta con llama.cpp, es adecuado para autocompletado y generacion de funciones sobre una RX 9070 XT.
- Agente con tool calling: soporta function calling con un endpoint compatible con `/v1/chat/completions`, util para automatizaciones que consultan APIs externas (validado con `get_weather`).
- Atencion al usuario local sin nube: conversaciones multi-turno con streaming SSE (49,1 ms TTFT) y latencia baja de carga (2,05 s), aptas para prototipos de soporte desplegados on-premise.
- Analisis de codigo con contexto muy amplio: la tasa de prefill de 3131,5 tok/s a 8 000 tokens permite indexar y analizar archivos o repositorios medianos dentro de una ventana de 27 648 tokens.
- Razonamiento desactivable para tareas de baja latencia: al pasar `enable_thinking: false` se reduce la longitud generada y se acelera la respuesta, util en clasificacion, extraccion o resumen rapido.
- Evaluacion y benchmarking en hardware AMD de consumo: el paquete fija version del runtime y SHA-256 de los pesos, lo que facilita pruebas reproducibles sobre RDNA4.

## Benchmarks y rendimiento

Resultados publicados por el autor, con los mismos pesos, `temperature: 0` y `enable_thinking: false`, en una RX 9070 XT:

| Metrica | Loom (`chat-16gb`) | `llama.cpp` ROCm b12973 | Diferencia |
|---|---:|---:|---:|
| Tiempo de carga | 2,05 s | 5,83 s | 2,84x mas rapido (-64,8 %) |
| TTFT corto | 47,3 ms | 109,0 ms | 2,30x menor (-56,6 %) |
| Decodificacion ensayo (tok/s) | 62,3 | 54,0 | +15,4 % |
| Decodificacion codigo (tok/s) | 62,3 | 55,3 | +12,7 % |
| Prefill 1k (tok/s) | 3650,6 | 2244,5 | 1,63x mas rapido |
| Decodificacion / prefill 2k | 57,8 / 3592,8 | 52,6 / 2145,5 | +9,9 % / 1,67x |
| Prefill 8k (tok/s) | 3131,5 | 2156,4 | 1,45x mas rapido |
| Decodificacion / prefill 8k | 52,3 / 3514,6 | 47,0 / 1982,2 | +11,3 % / 1,77x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB de VRAM en el preset validado (`memory_bytes=15000000000`, `weight_slab_bytes=64mib`, `state_slab_bytes=4mib`), con un archivo de pesos Q4_K_M de 9,0 GB.
- GPU recomendada: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB), unica combinacion verificada por el autor.
- Cabe en GPU de consumo con 16 GB de VRAM; no hay datos de funcionamiento en GPUs de 8 o 12 GB ni en NVIDIA.
- Opciones de despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`) y Lemonade Server (`lemonade pull Kawlyn/qwen3-14b-q4_k_m-loom`).
- Latencia y throughput estimados (RX 9070 XT): TTFT de 47,3 ms en prompts cortos, 62,3 tok/s de decodificacion, 3650,6 tok/s de prefill a 1k y 3131,5 tok/s a 8k.
- Requisitos adicionales: `HAL_AMD_GPU_ASSIGNMENT` debe configurarse en sistemas hibridos con iGPU AMD y dGPU (comprobar el nodo `/dev/dri/renderD*` correspondiente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/qwen3-14b-q4_k_m-loom | 14B | 27 648 tokens (preset) | AMD Loom (`.loom` + GGUF Q4_K_M) | MIT (paquete) / Apache-2.0 (pesos) | Hugging Face, via `loom-fetch`/`lemonade pull` |
| ggml-org/Qwen3-14B-GGUF | 14B | Segun configuracion de `llama.cpp` | GGUF | Apache-2.0 | Hugging Face, `llama.cpp` |
| `Qwen3-14B` ejecutado en `llama.cpp` ROCm b12973 | 14B | Segun configuracion | GGUF / ROCm | Apache-2.0 | Binario `llama.cpp` |

La diferencia frente a `llama.cpp` ROCm radica en el rendimiento medido (hasta 2,84x en carga y 1,77x en prefill a 8k), no en los pesos, que son identicos.

## Limitaciones y advertencias

- Solo se ha verificado en AMD Radeon RX 9070 XT (`gfx1201`, 16 GB). No hay validacion en otras GPUs AMD, NVIDIA ni CPU.
- Dependencia del runtime AMD Loom `0.3.0` y de flags HAL especificos de AMD; no es portable a vLLM, TGI u Ollama sin cambiar de paquete.
- El repositorio no duplica pesos: requiere descargar el GGUF de `ggml-org/Qwen3-14B-GGUF` en el commit fijado.
- Los pesos tienen SHA-256 fijados; si upstream cambia, hay que actualizar el lock.
- No se detallan idiomas soportados ni sesgos conocidos en la informacion proporcionada.
- El modelo base puede alucinar; los resultados de benchmarks son solo tecnicos y en greedy, sin evaluaciones de calidad estandar.
- La licencia MIT cubre solo los archivos `.loom`; el uso comercial de los pesos depende de los terminos upstream de Qwen3.
- El contexto maximo practico es de 27 648 tokens en este preset; los prompts superiores devuelven HTTP 400.
- En modo think activo, la latencia y la longitud de salida aumentan (validado con `reasoning_len=893`); para baja latencia usar `enable_thinking: false`.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/qwen3-14b-q4_k_m-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-14B-GGUF
