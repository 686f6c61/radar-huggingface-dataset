# Kawlyn/qwen3.8-27b-q3_k_s-loom

## Resumen

Kawlyn/qwen3.8-27b-q3_k_s-loom es un paquete de codigo fuente para AMD Loom (`hrx-loom 0.3.0`) que empaqueta el checkpoint GGUF `Qwen3.8-27B-Q3_K_S.gguf` de bartowski, verificado en una AMD Radeon RX 9070 XT (`gfx1201`, 16 GB de VRAM). No incluye los pesos: el repositorio contiene programas `.loom`, una tarjeta `model.json` y ficheros de bloqueo con orígenes, tamanos y hashes SHA-256 fijados al commit `87410e7b9a5c21e6ca70c0c9cc5237de909fe621` de `bartowski/Qwen3.8-27B-GGUF`.

El modelo base es un Qwen3.8 de 27.000 millones de parametros con arquitectura hibrida que combina capas Gated DeltaNet con atencion, segun las etiquetas del repositorio. Su proposito es ofrecer una ruta de despliegue alternativa a llama.cpp ROCm en GPU RDNA4, con carga en frio mas rapida (2,60 s frente a 7,43 s) y TTFT menor en prompts de codigo, a costa de una velocidad de decodificacion y prefill inferior en el preset de 12.288 tokens de contexto.

Es relevante porque documenta de forma reproducible una integracion funcional de un modelo de 27B cuantizado en Q3_K_S dentro de los 16 GB de VRAM de una GPU consumer RDNA4, cubriendo tests de kernels, paridad greedy con llama.cpp, pruebas de admision a contexto completo y un extremo a extremo con Lemonade Server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (Gated DeltaNet + atencion) segun etiquetas del repositorio; detalle completo no disponible |
| Parametros totales | 27B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 12288 tokens en el preset `chat-16gb` |
| Tipos de cuantizacion | Q3_K_S (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los ficheros `.loom`; los pesos quedan bajo los terminos upstream de Qwen / Apache-2.0 segun la model card |
| Formato de pesos | GGUF (no duplicado en el repo; descargado desde `bartowski/Qwen3.8-27B-GGUF`) |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Fichero de pesos | `Qwen3.8-27B-Q3_K_S.gguf` (12.739.884.768 bytes) |
| SHA-256 pesos | `ce7c28f98d4ae29dfa2cdb4377d436f2e9bcd9c96aa4e7efc9db203994b1dc46` |
| Tokenizer | `tokenizer.json` (9.833.560 bytes) |
| SHA-256 tokenizer | `ee20a0ca8532087074711e292a9c7d12f8ef1229676e8259260187f93286b29d` |
| Libreria | `hrx-loom` 0.3.0 |
| Pipeline | text-generation |
| Preset | `chat-16gb`: `context_capacity=12288`, `rows=1`, `prefill_capacity=512`, `max_tokens=4096` |

## Arquitectura y entrenamiento

El repositorio describe el modelo base como hibrido con capas Gated DeltaNet, una arquitectura de estado que combina mecanismos recurrentes con atencion. No se detalla en la informacion disponible la composicion de capas, el numero de cabezas, el regimen de entrenamiento ni si hubo RLHF, DPO u otras fases de alineamiento.

Lo que si se documenta es el proceso de adaptacion: el paquete `.loom` compila kernels para `gfx1201` (RDNA4) y se valido con 91 de 91 tests de kernel GPU superados, cubriendo 72 kernels, incluidas las capas hibridas Gated DeltaNet. La paridad greedy frente a llama.cpp ROCm `b12973` es exacta en `short` (5/5 tokens), exacta en el caso `code` (1027/1027 caracteres) y coincide en prefijos de 901, 688 y 513 caracteres en `essay`, `2k` y `8k` respectivamente.

## Capacidades

- Generacion de texto en un solo turno y multirrondo, validada con Lemonade Server E2E (cold chat, SSE stream y una conversacion multirrondo con respuesta `Teal`).
- Modo de razonamiento conmutable: la tarjeta menciona `"chat_template_kwargs": {"enable_thinking": false}` para respuestas directas mas rapidas y una prueba de think toggle con `reasoning_len=286` reducido a 3. El modelo base hace uso de etiquetas think.
- Tool calling: se valida una llamada a la herramienta `get_weather` en la prueba E2E.
- Streaming por SSE a traves de Lemonade Server, con un rendimiento medido de 25,0 tok/s.
- Capacidad de manejar prompts de hasta 12.288 tokens en el preset `chat-16gb`, con prefill de 512 tokens.
- Generacion de codigo y ensayos evaluada por los casos de benchmark `short`, `essay`, `code`, `1k_pp`, `2k_dec`, `8k_pp` y `8k_dec`.
- Idiomas: no disponible.

## Casos de uso

- Inferencia local en estacion de trabajo Linux con RX 9070 XT: el preset `chat-16gb` admite contexto completo de 12.288 tokens dentro de `--memory_bytes=15000000000`, lo que permite conversaciones largas sin salir de los 16 GB de VRAM.
- Asistente de codigo en local: el caso `code` muestra el mejor TTFT del paquete (113,9 ms frente a 444,3 ms de llama.cpp ROCm) y paridad exacta en 1027 caracteres, lo que resulta adecuado para autocompletado y edicion asistida en editor.
- Servicio de chat con tool calling: la validacion de `get_weather` y de la conversacion multirrondo permite integrar el modelo como backend en un servidor Lemonade con herramientas externas.
- Procesado de documentos con contexto largo: los casos `8k_pp` y `8k_dec` demuestran que el preset soporta entradas de 8.000 tokens; util para resumen y Q&A de documentos tecnicos medianos.
- Despliegue en entornos con restricciones de licencia permisivas: el paquete `.loom` es MIT y los pesos upstream se rigen por Qwen/Apache-2.0, lo que simplifica su inclusion en productos internos.
- Comparacion y desarrollo de kernels RDNA4: el repositorio documenta 91 tests de kernel y paridad greedy frente a llama.cpp, lo que sirve como base para desarrolladores que ajustan kernels en `hrx-loom`.
- Servidor HTTP local multiworker: la configuracion de arranque usa `--listen=127.0.0.1:8080 --workers=8`, adecuada para un pequeno cluster de usuarios internos en una sola GPU.

## Benchmarks y rendimiento

Resultados comparativos frente a llama.cpp ROCm `b12973` en la RX 9070 XT:

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 427,1 | 483,5 | 24,8 | 27,3 | 56,2 | 49,6 |
| `essay` | 427,9 | 437,3 | 24,8 | 35,1 | 72,5 | 70,9 |
| `code` | 113,9 | 444,3 | 24,7 | 35,4 | 324,7 | 83,3 |
| `1k_pp` | 1559,5 | 1267,8 | 24,6 | 35,2 | 656,6 | 807,7 |
| `2k_dec` | 3116,1 | 2096,3 | 24,4 | 35,1 | 653,4 | 971,2 |
| `8k_pp` | 11632,9 | 6942,1 | 23,9 | 33,9 | 689,8 | 1155,8 |
| `8k_dec` | 11633,2 | 6657,7 | 23,9 | 34,2 | 691,0 | 1207,3 |

Resumen del rendimiento reportado:

- Tiempo de carga en frio: 2,6 s (Loom) frente a 7,43 s (llama.cpp ROCm `b12973`), 2,86 veces mas rapido.
- TTFT en `code`: 113,9 ms frente a 444,3 ms, 3,9 veces menor.
- Decodificacion: 23,9-24,8 tok/s en Loom frente a 27,3-35,4 tok/s en llama.cpp; el paquete usa matvecs de respaldo no-RDNA4 del arranque de Loom v0.3.0 para `q3_k`.
- Prefill: 656,6-691,0 tok/s en Loom frente a 807,7-1207,3 tok/s en llama.cpp en contextos de 1k a 8k.
- Lemonade Server: streaming SSE a 25,0 tok/s.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Radeon RX 9070 XT, arquitectura `gfx1201` (RDNA4), 16 GB de VRAM.
- Presupuesto de memoria configurado: `--memory_bytes=15000000000` (15 GB), con `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`.
- Los pesos GGUF Q3_K_S ocupan 12.739.884.768 bytes (aproximadamente 11,86 GiB), por lo que el modelo no cabe en GPU consumer de 8 GB o 12 GB con este contexto y preset.
- En consumer GPU cabe en tarjetas de 16 GB o superiores; no hay datos para GPUs NVIDIA ni para otras RDNA4 en la informacion disponible.
- Opciones de despliegue documentadas: `hrx-loom` 0.3.0 (`loom-fetch` + `loom-serve`) y Lemonade Server (`lemonade pull Kawlyn/qwen3.8-27b-q3_k_s-loom`). No se documentan vLLM, llama.cpp ni Ollama para este paquete.
- En sistemas hibridos con iGPU y dGPU AMD hay que fijar `HAL_AMD_GPU_ASSIGNMENT=linux_device:226:128` (o el minor de render correspondiente); omitirlo si la RX 9070 XT es la unica GPU AMD.
- Latencia y throughput estimados: 24-25 tok/s de decodificacion, 691 tok/s de prefill en contexto de 8k, TTFT de 114 a 11.633 ms segun el caso.
- Admision de contexto completo (`ctx=12288`, `rows=1`, `prefill=512`) validada dentro de `--memory_bytes=15000000000`, con respuesta HTTP 400 al superar el limite y recuperacion posterior correcta.

## Comparativa con modelos similares

No se dispone de especificaciones de modelos comparables (tamano, contexto, licencia) en la informacion proporcionada para construir una tabla completa. La unica comparacion documentada es de implementacion, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm `b12973` |
|---|---|---|
| Carga en frio | 2,60 s | 7,43 s |
| TTFT en `code` | 113,9 ms | 444,3 ms |
| TTFT en `8k_pp` | 11632,9 ms | 6942,1 ms |
| Decodificacion | 23,9-24,8 tok/s | 27,3-35,4 tok/s |
| Prefill (8k) | 691,0 tok/s | 1207,3 tok/s |
| Paridad greedy | Exacta en `short` y `code` | Referencia |

## Limitaciones y advertencias

- No es un modelo nuevo ni un finetune: es un paquete de ejecucion construido sobre el checkpoint GGUF de bartowski; el rendimiento semantico y los sesgos dependen del modelo Qwen3.8-27B subyacente.
- Los pesos no se alojan en el repositorio; la ejecucion requiere acceso a `bartowski/Qwen3.8-27B-GGUF` en el commit fijado, y los terminos de los pesos son los upstream (Qwen/Apache-2.0), distintos de la licencia MIT de los ficheros `.loom`.
- La cuantizacion Q3_K_S es agresiva (1.759.985.664 bytes para 27B), por lo que se espera degradacion de calidad respecto a cuantizaciones mayores; no se publica evaluacion de calidad en la informacion disponible.
- Decodificacion y prefill son mas lentos que llama.cpp ROCm (`q3_k` usa matvecs de respaldo no-RDNA4 de Loom v0.3.0); con contextos largos el TTFT de este paquete es aproximadamente 1,7 veces mayor que el de llama.cpp.
- El preset `chat-16gb` limita el contexto a 12.288 tokens y el prefill a 512; superar el limite de memoria devuelve HTTP 400.
- El paquete esta validado solo para RX 9070 XT (`gfx1201`, RDNA4); no hay validacion en otras GPUs documentada.
- Riesgo de alucinacion generico de los modelos de lenguaje: no se ha publicado ninguna evaluacion de factibilidad o calibracion en la informacion disponible.
- Idiomas soportados por el modelo: no disponibles en la informacion proporcionada.
- Cero descargas y cero likes en el repositorio; creado el 2026-12-24, sin historial de mantenimiento.
- La paridad con llama.cpp se verifico en prefijos parciales (901, 688 y 513 caracteres) en contextos largos, no en la salida completa.
- En sistemas con iGPU AMD adicional es imprescindible seleccionar el dispositivo correcto antes de ejecutar `loom-serve`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/qwen3.8-27b-q3_k_s-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Libreria `hrx-loom` 0.3.0: `pip install "hrx-loom[hf]==0.3.0"`
- Paper, blog, repositorio de codigo o demo adicionales: no disponibles en la informacion proporcionada.
