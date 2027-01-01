# JMNI-Labs/Qwen4-35B-A3B-FP4-Superalloy

## Resumen

Qwen4-35B-A3B-FP4-Superalloy es un checkpoint multimodal (entrada de texto e imagen, salida de texto) publicado por JMNI-Labs sobre el modelo base `nvidia/Qwen4-35B-A3B-FP4-Local`. Es un derivado empaquetado y firmado de forma nativa para Apple Silicon con Metal 4 mediante el runtime Superalloy, orientado a Mac Studio M5 Ultra de 96 GB o mas y a equipos con 64 GB de memoria unificada. El objetivo del proyecto es ofrecer inferencia local de un MoE de gran tamano en macOS 27.x sin re-cuantizacion con perdida, conservando la precision mixta nativa del checkpoint.

El modelo mantiene una arquitectura MoE con un backbone de 35B parametros, 56,8B parametros totales incluyendo las tablas de embeddings residentes y 3B parametros activos. Soporta una ventana de contexto de 1.048.576 tokens, vision nativa de hasta 64 imagenes por peticion y decodificacion especulativa integrada en el runtime, con concurrencia declarada de hasta C=32. La licencia es Apache 2.0.

Su relevancia actual es practica: el autor publica mediciones detalladas de rendimiento en un Mac Studio M5 Ultra con 0,00 MB de crecimiento de swap, lo que permite evaluar si el modelo cabe y a que velocidad sirve en hardware de escritorio con memoria unificada, un escenario historicamente limitado para MoE de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer Mixture-of-Experts con encoder de vision), empaquetado nativo para Apple Silicon / Metal 4 |
| Parametros totales | 56,8B (incluye tablas de embeddings de tokens residentes); backbone de 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (1M); capacidad de KV en memoria de 4.859.712 tokens con `--memory-limit 86G` |
| Tipos de cuantizacion | FP4 (expertos QAD y tablas de embeddings residentes), 8-bit nativo (proyecciones densas, atencion y head), encoder de vision en precision mixta nativa; etiqueta 8-bit en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano total del repositorio: 34,5 GB; huella en ejecucion: 32,07 GiB) |

## Arquitectura y entrenamiento

El modelo es un derivado del checkpoint `nvidia/Qwen4-35B-A3B-FP4-Local`, una arquitectura MoE con 3B parametros activos sobre un backbone de 35B y 1M de contexto. JMNI-Labs lo redistribuye como paquete "superalloy" firmado para el stack Metal 4 de Apple, sin re-cuantizacion con perdida: se preserva la precision mixta nativa del checkpoint original, con expertos y tablas de embeddings en FP4 (QAD) y proyecciones densas, de atencion y head en 8 bits, mas un encoder de vision en precision mixta.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni sobre innovaciones de atencion del modelo base. Si se documenta una innovacion a nivel de runtime: decoding especulativo adaptativo con tokens de draft (`--mtp-draft-tokens 7`, `--mtp-adaptive-verification`), desactivable con `--mtp-draft-tokens 0`.

El autor declara fidelidad del checkpoint frente a referencias: perplejidad en hold-out de 1,780 frente a 1,791 del modelo de referencia en 8 bits (-0,60%), similitud coseno por capa superior a 0,999 frente a referencia FP64 en las 40 capas, y similitud coseno de 0,9999 en el encoder de vision. No se especifica el entrenamiento adicional aplicado, si lo hubiera.

## Capacidades

- Generacion de texto en dominios de prosa, STEM, negocio y codigo (HTML5, Rust, Python verificados por el autor).
- Razonamiento y matematicas: el autor reporta 4/4 en evaluaciones de math, coding y tool calling.
- Vision multimodal: hasta 64 imagenes por peticion en formatos JPEG, PNG, WebP, GIF, BMP, TIFF, ICO, QOI, PNM, HEIC, HEIF y AVIF; entrada `image_url` con data URIs sobre `/v1/chat/completions`.
- Tool calling y function calling: smoke test de roundtrip de tool call superado; compatible con APIs OpenAI Chat/Completions (JSON y SSE), Anthropic Messages, `count_tokens` y Responses API.
- Salidas estructuradas con JSON Schema y soporte de stop sequences.
- Contexto largo: 1M tokens declarados, con pruebas de needle-in-a-haystack de 512 a 128K (18/18 superadas) y cache de prefijo caliente con ramificacion multi-turno.
- Decodificacion especulativa adaptativa integrada en el runtime.
- Concurrencia hasta C=32 peticiones activas con recuperacion de KV tras cancelacion en mitad de stream.
- Codificacion UTF-8 multibyte verificada.

## Casos de uso

- Asistente de codigo en local para desarrolladores en macOS: el modelo completa tareas de generacion de codigo (HTML5, Rust, Python) a 326-437 tok/s con decodificacion especulativa en C=1, lo que permite usarlo como copiloto interactivo sin salida a la nube.
- Analisis de documentos extensos: con 1M de contexto y 4,86M tokens de KV residentes, es adecuado para ingerir repositorios, contratos o expedientes completos y hacer preguntas con verificacion de needle en 512-128K tokens.
- Servidor multimodal interno: hasta 64 imagenes por peticion sobre una API compatible con OpenAI permite clasificar, describir o extraer datos de lotes de imagenes (capturas, escaneos, fotos de producto) desde una aplicacion propia.
- Atencion al cliente automatizada en multi-turno: los 1M tokens de ventana y la cache de prefijo caliente (TTFT de 58,2 ms con prefijo calido en 4K frente a 610,1 ms en frio) facilitan conversaciones largas con contexto reutilizado.
- Agente con tool calling y salidas estructuradas: el roundtrip de tool call y el JSON Schema validados permiten orquestar agentes de varios pasos que invocan APIs y devuelven respuestas parseables.
- Inferencia multi-usuario en un solo Mac Studio: con concurrencia C=16 y C=32 el runtime sostiene 1.028-1.381 tok/s agregados con ITL p95 de 21-24 ms, suficiente para servir a un equipo pequeno desde una unica maquina.
- Procesamiento por lotes de evaluacion o anotacion: el throughput agregado en C=8-C=32 (680-1.381 tok/s) resulta util para clasificacion, resumen o anotacion masiva de textos e imagenes sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Rendimiento declarado por el autor en Mac Studio M5 Ultra de 96 GB con `--memory-limit 86G` y 0,00 MB de swap. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras siguientes son de inferencia, no de calidad de tarea.

| Carga de trabajo | Throughput medio | Mediana 1s | Pico 1s | Salida |
|---|---:|---:|---:|---|
| HTML5 Tetris (1024 tok, T=0.0) | 436,7 tok/s | 432,5 tok/s | 438,9 tok/s | Codigo completo |
| Rust Dijkstra (1024 tok, T=0.0) | 326,4 tok/s | 327,1 tok/s | 327,1 tok/s | Codigo completo |
| Python LRU Cache O(1) (1024 tok, T=0.0) | 347,5 tok/s | 355,2 tok/s | 372,4 tok/s | Codigo completo |
| HTML5+WebAudio Tetris (3 semillas, 9,8K-10,6K tok, T=0.0) | 344,6 tok/s | 342,9 tok/s | 397,9 tok/s | 3/3 validos |
| HTML5+WebAudio Tetris (3 semillas, 9,8K-10,2K tok, T=0.6) | 333,4 tok/s | 327,9 tok/s | 418,0 tok/s | 3/3 validos |

| Concurrencia | Throughput agregado | Por peticion | ITL p95 |
|---|---:|---:|---:|
| C=1 | 178,7-239,2 tok/s | 178,7-239,2 tok/s | 14,9-15,2 ms |
| C=2 | 251,4-331,5 tok/s | 127,4-181,3 tok/s | 18,0-18,2 ms |
| C=4 | 414,1-492,6 tok/s | 107,8-126,4 tok/s | 25,0-25,3 ms |
| C=8 | 679,9-789,0 tok/s | 88,2-104,9 tok/s | 24,3-24,5 ms |
| C=16 | 1.027,9-1.093,1 tok/s | 65,6-70,9 tok/s | 23,8-24,1 ms |
| C=32 | 1.323,7-1.381,0 tok/s | 43,0-43,8 tok/s | 21,4-21,8 ms |

| Contexto | Prefill en frio | TTFT | Decode en contexto profundo (C=1) |
|---|---:|---:|---:|
| 4K | 6.756 tok/s | 610,1 ms (prefijo calido: 58,2 ms) | - |
| 8K | 7.825 tok/s | 1,05 s | 265,4 tok/s |
| 16K | 8.118 tok/s | 2,02 s | - |
| 32K | 8.326 tok/s | 3,94 s | 201,6 tok/s |
| 64K | 8.212 tok/s | 7,99 s | 202,5 tok/s |
| 128K | 7.765 tok/s | 16,89 s | 122,4 tok/s |

Verificaciones adicionales: 20/20 en smoke de endpoints y protocolo, 18/18 needles de 512 a 128K, 4/4 en needle-checksum, 4/4 en math/coding/tool-calling/JSON, y 3 imagenes simultaneas procesadas en 199,5 ms.

## Requisitos de hardware

- Huella de pesos: 32,07 GiB totales; el limite de memoria recomendado es `--memory-limit 86G` en un Mac Studio M5 Ultra de 96 GB y `--memory-limit 52G` en Macs de 64 GB (M5 Pro/Max), donde el autor reporta KV en vivo de 1,6M o mas tokens.
- En 96 GB se recomienda elevar el limite de memoria cableada de GPU con `sudo sysctl iogpu.wired_limit_mb=90112`.
- GPU recomendadas: Apple M5 Ultra (Mac Studio, 96 GB o mas) y Apple M5 Pro/Max (64 GB, macOS 27.x). No hay datos de despliegue en GPU NVIDIA.
- No cabe en GPU de consumo NVIDIA en el formato entregado: el repositorio solo distribuye pesos safetensors para el runtime Superalloy en Apple Silicon.
- Despliegue: runtime Superalloy (`superalloy run`) con servidor compatible con OpenAI `/v1/chat/completions`, concurrencia configurable, cache de KV y decodificacion especulativa. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque de ~7,8 s; TTFT de 610,1 ms en 4K frio y 58,2 ms con prefijo calido; decode de 122-265 tok/s entre 128K y 8K de contexto; 1.324-1.381 tok/s agregados en C=32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JMNI-Labs/Qwen4-35B-A3B-FP4-Superalloy | 56,8B totales / 3B activos | 1.048.576 | 326-437 tok/s en C=1; 1.324-1.381 tok/s en C=32 (M5 Ultra) | Apache 2.0 | Hugging Face, runtime Superalloy |
| nvidia/Qwen4-35B-A3B-FP4-Local | 35B backbone / 3B activos | 1M (segun el derivado) | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos no disponibles para el resto de comparaciones: la informacion proporcionada solo describe el modelo base y las cifras de rendimiento del derivado, sin resultados de calidad de terceros.

## Limitaciones y advertencias

- Restriccion de plataforma fuerte: el checkpoint esta empaquetado y firmado para Apple Silicon y Metal 4 con el runtime Superalloy; no es portable a llama.cpp, vLLM, TGI ni Ollama segun la informacion disponible.
- Requiere macOS 27.x y una maquina con al menos 64 GB de memoria unificada; el repositorio ocupa 34,5 GB.
- El recuento de parametros no esta verificado por el pipeline de Hugging Face; las cifras de 35B, 56,8B y 3B activos son declaraciones del autor.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado: no se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de tasas de error factico.
- Las cifras de rendimiento son mediciones del autor en un unico tipo de hardware y configuracion (M5 Ultra, `--memory-limit 86G`), no replicadas de forma independiente.
- Vencimiento de contexto y degradacion en contexto profundo: el decode cae de 265,4 tok/s en 8K a 122,4 tok/s en 128K, y el TTFT crece hasta 16,89 s en frio a 128K.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `nvidia/Qwen4-35B-A3B-FP4-Local`, cuya licencia no se detalla en la informacion disponible.
- Popularidad minima: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-FP4-Superalloy
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Runtime Superalloy: https://superalloy.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
