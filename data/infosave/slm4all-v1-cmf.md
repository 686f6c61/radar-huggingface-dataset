# infosave/SLM4ALL-v1-cmf

## Resumen

SLM4ALL-v1-cmf es la distribucion cuantizada del modelo SLM4ALL-v1, un modelo de chat en ingles de 135 millones de parametros desarrollado por SLM4ALL para uso local y en dispositivos edge. El repositorio, publicado por el usuario infosave, empaqueta los pesos en dos ficheros independientes en formato CMF (Cortiq Model Format) listos para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning.

La relevancia de esta publicacion radica en su enfoque de despliegue: el modelo completo cabe en menos de 150 MB, se ejecuta integramente en GPU (Metal, CUDA o Vulkan) o integramente en CPU, y expone una API HTTP compatible con OpenAI mediante `cortiq serve`. Con 135M de parametros y cuantizacion de 8 y 4 bits, esta pensado para entornos con recursos muy limitados donde no es viable cargar un modelo de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 135M de parametros; detalles no especificados) |
| Parametros totales | 135 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los benchmarks de rendimiento llegan hasta prompts de 7 000 tokens) |
| Tipos de cuantizacion | 8 bits (`q8_2f`) y 4 bits con GPTQ y embeddings en 8 bits (`q4tp`) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format), dos ficheros: `SLM4ALL-v1-q8_2f.cmf` (145 MB) y `SLM4ALL-v1-q4tp.cmf` (87 MB) |

## Arquitectura y entrenamiento

El modelo base SLM4ALL-v1 es un modelo de chat en ingles de 135M de parametros. La informacion disponible no detalla la arquitectura interna (tipo de transformer, atencion, normalizacion ni datos de entrenamiento: numero de tokens, composicion del dataset o si hubo RLHF o DPO). Tampoco se especifica la longitud de contexto oficial, aunque los benchmarks de rendimiento del repositorio evaluan prompts de hasta 7 000 tokens.

La innovacion tecnica de esta distribucion es el formato CMF y el motor cortiq: dos ficheros autonomos que se ejecutan sin Python ni framework de ML. La variante `q4tp` aplica cuantizacion GPTQ a 4 bits manteniendo los embeddings en 8 bits. Segun la model card, los pesos originales obtienen una perplejidad de 15.85 en WikiText-2 (4 096 tokens), frente a 15.96 de la version `q8_2f` y 17.29 de la version `q4tp`.

## Capacidades

- Generacion de texto y chat en ingles con plantilla de chat propia.
- Responde preguntas factuales sencillas (capitales, simbolos quimicos, datos basicos).
- Resumen de texto corto en una frase.
- Generacion de codigo basico (por ejemplo, funciones Python simples).
- Ejecucion en GPU completa (Metal en macOS, CUDA en NVIDIA, Vulkan o DX12 en otros) o en CPU completa.
- Servidor HTTP compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) con streaming y dashboard web.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistente local de preguntas y respuestas: el modelo cabe en 87-145 MB y funciona en CPU o GPU de un portatil, lo que permite responder consultas factuales sencillas sin conexion a internet ni servicios en la nube.
- Clasificacion y resumen de texto corto en pipelines edge: con prompts de hasta 512 tokens el primer token llega en 62 ms (Metal) o 187 ms (CPU), adecuado para resumir notas o tickets en dispositivos con poca memoria.
- Generacion de codigo auxiliar en editores o scripts: produce funciones Python basicas; puede integrarse en herramientas locales de autocompletado sin dependencias de Python.
- Servidor de chat interno en una red local: `cortiq serve` expone una API compatible con OpenAI, de modo que cualquier cliente OpenAI existente puede apuntar a `base_url="http://127.0.0.1:8080/v1"` sin cambios de codigo.
- Prototipado de aplicaciones de IA en entornos sin GPU: la version CPU del motor cortiq permite desarrollar y probar integraciones LLM en maquinas modestas.
- Despliegue en dispositivos con restricciones de memoria: la variante Turbo-cmf (referenciada en la model card) permite conversaciones largas en CPU con una cantidad fija de RAM, util para sistemas embebidos o contenedores pequenos.
- Evaluacion educativa de motores de inferencia: el formato CMF y el motor Rust permiten estudiar cuantizacion y ejecucion de modelos sin la complejidad de stacks como PyTorch.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (4 096 tokens):

| Variante | Perplejidad |
|---|---:|
| Pesos originales | 15.85 |
| `q8_2f` (8 bits) | 15.96 |
| `q4tp` (4 bits, GPTQ) | 17.29 |

Rendimiento en Apple M4 (MacBook Air, 24 GB, Metal, mediana de tres rondas, 192 tokens tras el prompt):

| Prompt (tokens) | Primer token, ms (`q8_2f`) | Primer token, ms (`q4tp`) | Decode, tok/s (`q8_2f`) | Decode, tok/s (`q4tp`) | Memoria pico, GB (`q8_2f`) | Memoria pico, GB (`q4tp`) |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 27 | 27 | 405 | 348 | 0.21 | 0.21 |
| 512 | 62 | 58 | 436 | 442 | 0.28 | 0.27 |
| 1 024 | 131 | 128 | 410 | 408 | 0.34 | 0.34 |
| 2 048 | 303 | 282 | 374 | 379 | 0.44 | 0.43 |
| 4 096 | 726 | 692 | 315 | 322 | 0.66 | 0.65 |
| 7 000 | 1 556 | 1 505 | 261 | 262 | 0.81 | 0.80 |

Rendimiento en CPU Apple M4 (`CMF_GPU=0`, mediana de tres rondas):

| Prompt (tokens) | Primer token, ms (`q8_2f`) | Primer token, ms (`q4tp`) | Decode, tok/s (`q8_2f`) | Decode, tok/s (`q4tp`) | Memoria pico, GB (`q8_2f`) | Memoria pico, GB (`q4tp`) |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 40 | 50 | 362 | 361 | 0.06 | 0.06 |
| 512 | 187 | 174 | 315 | 313 | 0.11 | 0.10 |
| 1 024 | 432 | 400 | 268 | 264 | 0.15 | 0.14 |
| 2 048 | 1 028 | 973 | 203 | 201 | 0.23 | 0.23 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 0.06-0.23 GB en CPU y 0.21-0.81 GB en GPU Metal para prompts de 64 a 7 000 tokens (memoria del proceso completo).
- GPU recomendadas: funciona en Apple M4 via Metal; soporta CUDA en NVIDIA y Vulkan o DX12 en otras GPU, aunque no se publican cifras de rendimiento para esas plataformas.
- Cabe en cualquier GPU consumer y en CPU: el fichero `q4tp` ocupa 87 MB y el `q8_2f` 145 MB.
- Opciones de despliegue: motor cortiq (CLI `cortiq run` y servidor `cortiq serve`), instalable con `cargo install cortiq-cli` (con `--features cuda` para NVIDIA). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Apple M4 con Metal, 405-436 tok/s de decodificacion y primer token en 27-62 ms para prompts de 64-512 tokens; en CPU, 313-362 tok/s y primer token en 40-187 ms en el mismo rango.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de 135M de parametros en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Modelo de 135M de parametros: el conocimiento factual y la coherencia en tareas complejas son limitados; la model card solo muestra respuestas correctas a preguntas muy basicas.
- Riesgo de alucinacion alto en preguntas fuera de su dominio, inherente a un modelo de este tamano.
- La longitud de contexto oficial no esta documentada; los benchmarks llegan a 7 000 tokens pero no se garantiza calidad en contextos largos.
- El servidor `cortiq serve` no comprueba API key por defecto y escucha en todas las interfaces salvo que se indique `--host 127.0.0.1`; riesgo de exposicion en red.
- Requiere el motor cortiq 0.9.41 o superior; las cifras de rendimiento corresponden a la version 0.9.42.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias.
- El formato CMF es especifico de cortiq; no es directamente compatible con ecosistemas como transformers, llama.cpp o vLLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/SLM4ALL-v1-cmf
- Modelo base: https://huggingface.co/slm4all/SLM4ALL-v1
- Variante Turbo: https://huggingface.co/infosave/SLM4ALL-v1-Turbo-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
