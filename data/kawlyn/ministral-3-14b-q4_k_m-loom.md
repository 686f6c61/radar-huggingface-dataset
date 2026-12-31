# Kawlyn/ministral-3-14b-q4_k_m-loom

## Resumen

`Kawlyn/ministral-3-14b-q4_k_m-loom` es un paquete de ejecución para AMD Loom (`hrx-loom 0.3.0`) que adapta el checkpoint GGUF oficial `mistralai/Ministral-3-14B-Instruct-2512-GGUF` (cuantización Q4_K_M, 8.239.593.024 bytes) a la AMD Radeon RX 9070 XT (`gfx1201`, 16 GB de VRAM, arquitectura RDNA4). Se trata, por tanto, de una distribución de inferencia optimizada y no de un modelo nuevo ni de un fine-tuning: el repositorio contiene programas `.loom` y tarjetas `model.json`/`model.json.lock` que fijan origen, tamaños y hashes SHA-256 del checkpoint y del tokenizador, sin duplicar los pesos.

Su relevancia radica en que habilita la arquitectura `mistral3` completa sobre GPUs AMD RDNA4 mediante el runtime Loom, integrado con Lemonade Server. Implementa RoPE intercalado (`norm`), escalado YaRN (`factor=16.0`, `orig_ctx=16384`) y `attention.temperature_scale=0.1`, y expone un controlador (`mistral3.loom`) que gestiona las etiquetas de chat y de tool calling propias de Mistral (`[SYSTEM_PROMPT]`, `[AVAILABLE_TOOLS]`, `[INST]`, `[TOOL_CALLS]`, `[TOOL_RESULTS]`).

La utilidad inmediata es para desarrolladores que quieran ejecutar un modelo de 14B en cuantización Q4_K_M en una única GPU de consumo AMD con 16 GB, con un preset (`chat-16gb`) que admite 32.768 tokens de contexto, `max_tokens: 4096` y `prefill_capacity: 1024`. El paquete `.loom` se distribuye bajo licencia MIT, mientras que los pesos upstream están sujetos a los términos de Mistral y Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral3` (transformer; implementada mediante el controlador `mistral3.loom`, con RoPE intercalado y escalado YaRN `factor=16.0`, `orig_ctx=16384`) |
| Parametros totales | 14B (según el nombre del checkpoint `Ministral-3-14B-Instruct-2512-Q4_K_M.gguf`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el preset `chat-16gb`; `orig_ctx=16384` como contexto original con escalado YaRN `factor=16.0` |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado: `8.239.593.024` B, SHA-256 `824e0f33…cc613`) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los archivos `.loom`; los pesos upstream se rigen por los términos de Mistral y Apache-2.0 |
| Formato de pesos | GGUF (descargados desde el repositorio upstream pinneado); el paquete Loom usa `model.json` y `model.json.lock` con SHA-256 |

## Arquitectura y entrenamiento

La arquitectura de referencia es `mistral3`, implementada en este paquete por el controlador `mistral3.loom` sobre el runtime `hrx-loom 0.3.0`. El paquete no entrena ni modifica los pesos: carga el checkpoint `Ministral-3-14B-Instruct-2512-Q4_K_M.gguf` sin alteraciones desde `mistralai/Ministral-3-14B-Instruct-2512-GGUF`, fijado al commit `74fac473c43357d7fb2671713608183cc72496d0`. El tokenizador proviene de `mistralai/Ministral-3-14B-Instruct-2512` (commit `d5c22c88d8d86ab6a1eb7a0a804720a111810dee`) y se empaqueta como `tokenizer.json` (`8.155.450` B, SHA-256 `e71ef163…49fdf`).

Las innovaciones técnicas de la implementación se concentran en el soporte de inferencia en GPU AMD RDNA4: RoPE intercalado con normalización, extensión de contexto mediante YaRN con factor 16 sobre una ventana original de 16.384 tokens, y una escala de temperatura de atención de 0,1 aplicada como `Q *= log(floor(pos / 16384) + 1) * 0.1 + 1` para atenuar la degradación más allá del umbral de 16.384 tokens. Se validaron 77 de 77 tests unitarios de kernels en `gfx1201`, cubriendo 47 de 47 kernels lanzados, incluidos `qk_rope` y `qk_rope_attn_temp`. La paridad codiciosa con `llama.cpp` ROCm `b12973` con prompt de sistema emparejado fue exacta: 608/608 caracteres en el prompt `essay` (`pt=21`) y 463/463 en `p17k` (`pt=17525`, por encima del umbral de atención).

No se proporciona información en la documentación disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Mistral (`[SYSTEM_PROMPT]`, `[INST]`).
- Tool calling / function calling mediante las etiquetas `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]<name>[ARGS]<json>` y `[TOOL_RESULTS]`; validado con la herramienta `get_weather` en Lemonade Server.
- Razonamiento de múltiples pasos y gestión de ventanas largas: se admitió un prompt de 32.458 tokens con HTTP 200 y el preset soporta `context_capacity: 32768`, `rows: 4` (cuatro secuencias concurrentes) y `prefill_capacity: 1024`.
- Procesamiento de contextos superiores a 16.384 tokens gracias al escalado YaRN y a la escala de temperatura de atención; verificado con un prompt `p17k` de 17.525 tokens.
- Streaming de respuestas mediante Server-Sent Events (medido en 30,5 ms de TTFT y 66,6 tok/s).
- Generación de código: en las pruebas de decodificación con tipo de tarea de código se midió 66,0 tok/s.
- Capacidades multilingües: no disponible.
- No se requiere conmutador de modo «thinking»; la model card indica explícitamente que no hace falta.

## Casos de uso

- Atención al cliente automatizada con conversaciones largas: el preset `chat-16gb` soporta 32.768 tokens de contexto con `rows: 4`, lo que permite atender hasta cuatro sesiones concurrentes manteniendo el historial completo y gestionar herramientas internas (consulta de pedidos, estado de envíos) mediante el tool calling nativo de Mistral.
- Asistentes de código en local sobre GPU de consumo: con 66,0 tok/s de decodificación en tareas de código y 3.904,5 tok/s de prefill a 1k, un desarrollador puede integrar el modelo en un editor o CLI sobre una RX 9070 XT sin depender de servicios en la nube.
- Agentes de múltiples pasos con encadenamiento de herramientas: el formato `[TOOL_CALLS]<name>[ARGS]<json>` y `[TOOL_RESULTS]` permite a un orquestador inyectar definiciones de herramienta y procesar resultados de forma iterativa, validado en Lemonade Server con la herramienta `get_weather`.
- Despliegue en estaciones de trabajo con GPU AMD RDNA4: el paquete evita la compilación manual de kernels y se instala con `lemonade pull Kawlyn/ministral-3-14b-q4_k_m-loom` o con `loom-fetch` y `loom-serve`, lo que constituye una vía reproducible con hashes verificados.
- Resumen y análisis de documentos largos de hasta 32.000 tokens: la admisión a contexto completo (prompt de 32.458 tokens con HTTP 200) y la precisión exacta medida en `p17k` hacen viable el resumen de contratos o informes de decenas de miles de tokens en una única GPU.
- Inferencia concurrente en producción local: el parámetro `rows: 4` admite cuatro flujos paralelos, adecuado para aplicaciones de batch o servidores internos de bajo volumen, con `max_tokens: 4096` por respuesta.
- Evaluación comparativa de runtimes AMD: el paquete incluye metodología y datos reproducibles frente a `llama.cpp` ROCm `b12973`, útil en equipos de infraestructura que decidan entre `loom-serve` y `llama.cpp`.

## Benchmarks y rendimiento

Los datos disponibles son benchmarks del runtime (comparación de `loom-serve` frente a `llama.cpp` ROCm `b12973` en RX 9070 XT), no de evaluación de capacidades del modelo (no hay MMLU, HumanEval ni GSM8K en la información proporcionada).

| Metrica | Loom (`chat-16gb`) | `llama.cpp` ROCm `b12973` | Diferencia |
| :--- | ---: | ---: | ---: |
| Tiempo de carga | 2,03 s | 4,67 s | 2,30× más rápido (−56,5 %) |
| TTFT corto | 25,7 ms | 46,5 ms | 1,81× menor (−44,7 %) |
| Decodificación en ensayo (tok/s) | 66,1 | 55,5 | +19,1 % |
| Decodificación en código (tok/s) | 66,0 | 55,7 | +18,5 % |
| Prefill a 1k (tok/s) | 3.904,5 (TTFT 260 ms) | 3.793,8 (TTFT 408 ms) | TTFT 1,57× menor |
| Decodificación / prefill a 2k | 61,4 / 3.905,3 | 53,7 / 2.778,4 | +14,3 % / 1,41× |
| Prefill a 8k (tok/s) | 3.465,4 | 2.516,1 | 1,38× más rápido |
| Decodificación / prefill a 8k | 55,6 / 3.895,7 | 49,2 / 2.260,5 | +13,0 % / 1,72× |

Nota de la fuente: `llama.cpp` anteponía el prompt de sistema Jinja por defecto de 533 tokens (cacheado entre prompts cortos), lo que infla el prefill corto en tok/s respecto al TTFT bruto. En Lemonade Server, el flujo SSE midió 30,5 ms de TTFT y 66,6 tok/s.

## Requisitos de hardware

- VRAM: el pack está diseñado para los 16 GB de la RX 9070 XT (`gfx1201`); el flag de servicio usa `--memory_bytes=15000000000` (14,0 GiB) con `state_slab_bytes=4mib` y `weight_slab_bytes=64mib`. Con Q4_K_M el peso principal es de 8,24 GB, por lo que quedaría margen holgado en GPUs de 12 GB, aunque la única configuración validada y documentada es la de 16 GB.
- GPU recomendadas: AMD Radeon RX 9070 XT (gfx1201, RDNA4, 16 GB). No hay soporte documentado para NVIDIA ni para otras series AMD.
- Cabe en GPU de consumo: sí, en la RX 9070 XT; la documentación también hace referencia a un escenario multi-GPU e iGPU (página de comparativa), pero sin detalle de configuración válida.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/ministral-3-14b-q4_k_m-loom`) y `loom-serve` independiente (puerto 8080, `--workers=8`). El GGUF subyacente puede ejecutarse además con `llama.cpp` ROCm, tal y como constata la comparativa.
- Latencia y throughput: 25,7 ms de TTFT corto, 66,1 tok/s en decodificación de ensayo, 3.904,5 tok/s en prefill a 1k, 3.465,4 tok/s a 8k y 61,4 tok/s de decodificación a 2k.
- Consideración de sistema: en equipos híbridos (iGPU + dGPU) hay que fijar `HAL_AMD_GPU_ASSIGNMENT` al `/dev/dri/renderD*` correspondiente a la RX 9070 XT; si solo existe una GPU AMD, la variable se omite.

## Comparativa con modelos similares

| Criterio | Ministral-3-14B-Instruct-2512 (Q4_K_M vía Loom) | Qwen2.5-14B-Instruct (GGUF Q4_K_M) | llama-3.1-8B-Instruct (GGUF Q4_K_M) |
|---|---|---|---|
| Parametros | 14B | 14B | 8B |
| Contexto | 32.768 tokens (preset `chat-16gb`) | no disponible en la fuente | no disponible en la fuente |
| Cuantizacion | Q4_K_M (8,24 GB) | Q4_K_M | Q4_K_M |
| Runtimes soportados | `loom-serve`, Lemonade Server, `llama.cpp` ROCm | `llama.cpp`, vLLM, Ollama | `llama.cpp`, vLLM, Ollama |
| Tool calling | Sí (etiquetas Mistral `[TOOL_CALLS]`, validado con `get_weather`) | no disponible en la fuente | no disponible en la fuente |
| Licencia | MIT (archivos `.loom`); pesos con términos de Mistral y Apache-2.0 | no disponible en la fuente | no disponible en la fuente |
| Benchmarks | Rendimiento de runtime: 66,1 tok/s y 3.904,5 tok/s de prefill a 1k | no disponible en la fuente | no disponible en la fuente |

Los modelos de la columna de comparación son alternativas conocidas del mismo orden de tamaño y cuantización, pero la información proporcionada no incluye datos de benchmarks ni de licencias para ellos; no se dispone de una comparativa de calidad del modelo.

## Limitaciones y advertencias

- Sesgos: no hay datos publicados sobre sesgos en la información disponible; el modelo base de Mistral puede reflejar sesgos de su corpus de entrenamiento.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fidelidad para esta versión.
- Idiomas: la lista de idiomas soportados figura como «no disponible» en la ficha de Hugging Face, por lo que no hay confirmación explícita de capacidades multilingües.
- Licencia de pesos: aunque el paquete `.loom` es MIT, los pesos upstream se rigen por los términos de Mistral y Apache-2.0; antes de usos comerciales hay que verificar esos términos, que no se detallan en la model card disponible.
- Alcance de validación: las pruebas (77/77 kernels, paridad de texto exacta, TTFT y prefill) se refieren a una única configuración (RX 9070 XT, `chat-16gb`, `hrx-loom 0.3.0`); no hay evidencia de rendimiento estable en otras GPUs AMD o en Windows.
- Contexto máximo: por encima de 16.384 tokens se aplica una escala de temperatura de atención diseñada para mitigar la degradación; la validación en torno a 17,5k y 32,4k tokens es puntual (dos prompts), no una evaluación amplia de calidad a contexto largo.
- Dependencia de versión: el paquete requiere `hrx-loom==0.3.0`; las versiones de lemonade, ROCm y drivers deben coincidir con la configuración validada y un cambio de una de ellas puede invalidar los números reportados.
- Estado y soporte del proyecto: el repositorio tiene 34 descargas y 0 «likes», sin upstream consolidado, lo que implica un servicio de mantenimiento limitado.
- Concurrencia: `rows: 4` es un límite de flujo; no se informa de la latencia degradada cuando las cuatro filas están activas, solo de las métricas con una secuencia.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Kawlyn/ministral-3-14b-q4_k_m-loom
- Checkpoint GGUF base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-GGUF (commit `74fac473c43357d7fb2671713608183cc72496d0`)
- Repositorio del tokenizador: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512 (commit `d5c22c88d8d86ab6a1eb7a0a804720a111810dee`)
- Dashboard interactivo de benchmarks en RX 9070 XT: https://kawlyn.github.io/rx9070xt-loom-models/
- Comparativa multi-GPU e iGPU: https://kawlyn.github.io/rx9070xt-loom-models/multi-gpu.html
- Repositorio GitHub con scripts y metodología: https://github.com/kawlyn/rx9070xt-loom-models
