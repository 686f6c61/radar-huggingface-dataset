# kineticforge/Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF

## Resumen

Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF es una cuantizacion GGUF experimental de muy baja precision (IQ1_S) del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) publicado por Qwen. La variante la distribuye el usuario kineticforge bajo licencia Apache 2.0 y esta pensada para ejecutarse en Macs con 16 GB de memoria unificada mediante llama.cpp con Metal.

El archivo principal ocupa 12,63 GB, lo que supone un 64 % menos de espacio en disco que la cuantizacion UD-Q4_K_M de Unsloth (35,18 GB). El autor documenta que, en un Mac mini M4 de 16 GB, el modelo llega a 35 tokens/s en generacion calida con contexto de 2K y sin swap, y que un documento de 53K tokens tarda 224 segundos en cargarse y responderse, con 2,64 segundos en la siguiente respuesta si el documento queda en cache.

La relevancia practica es que permite ejecutar un MoE de 56.376.690.560 parametros totales en hardware consumer de gama media-alta, a costa de una perdida notable de precision en tareas de razonamiento y codigo: en GPQA Diamond obtiene 109/198 frente a 138/198 de una build IQ2, y en LiveCodeBench Python 27/50 frente a 41/50 de Q4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun los tags del repositorio |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo indica 35B-A3B, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo del autor; el modelo base admite mas, no disponible |
| Tipos de cuantizacion | IQ1_S con tabla de lookup Q1_PLE (formato binario propio, distinto del Unsloth IQ1_S) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint base BF16, 113,65 GB) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen4-35B-A3B, es un transformer de mezcla de expertos segun los tags del repositorio. La informacion proporcionada no detalla el numero de expertos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe la innovacion concreta de la arquitectura mas alla de la propia naturaleza MoE.

La cuantizacion de kineticforge introduce dos elementos propios: una tabla de lookup Q1_PLE en formato binario que se incrusta en el GGUF y una capa de embedding por token (`per_layer_token_embd`) que el autor recomienda mantener en CPU mediante `-ot per_layer_token_embd=CPU`. El autor menciona tambien una cabeza de prediccion multi-token (MTP) integrada que puede activarse con `--spec-type draft-mtp --spec-draft-n-max 3` en llama.cpp b12977, sin descarga adicional. Con esa opcion, en 50 tareas JSON cortas en un M4 de 16 GB, la generacion paso de 35,5 a 42,0 tokens/s y el tiempo total de peticion bajo de 131 a 118 segundos, con un incremento de memoria de 10,13 a 10,30 GiB y sin swap.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat Jinja (`--jinja`) y parametros de chat como `reasoning_effort` y `preserve_thinking`.
- Modo de razonamiento configurable mediante etiquetas think, con `reasoning_effort: high` en la configuracion recomendada.
- Razonamiento de tipo GPQA Diamond: 109/198 en la evaluacion del autor sobre las 198 preguntas.
- Generacion de codigo Python: 27/50 en LiveCodeBench Python con limite de 10.000 tokens de salida.
- MMLU-Pro: 38/50 en la evaluacion del autor con 50 preguntas y limite de 10.000 tokens.
- Prediccion multi-token opcional (MTP) para acelerar la decodificacion sin descarga adicional.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni uso como agente multi-paso.

## Casos de uso

- Chat local en Macs de 16 GB de memoria unificada: el modelo cabe en 12,63 GB de disco y el autor reporta 10,15 GiB de RSS pico en un M4 con 16K de contexto, sin swap, lo que permite ejecutarlo en equipos donde Q4 no entra.
- Consulta de documentos largos con cache de prompt: en el ejemplo del autor, un documento de 53K tokens se carga y responde en 224 segundos y la siguiente pregunta sobre el mismo documento tarda 2,64 segundos, lo que sirve para sesiones de preguntas y respuestas sobre un texto fijo.
- Generacion de JSON estructurado en tareas cortas: en 50 tareas JSON con decodificacion greedy y razonamiento desactivado, el modelo devolvio exactamente la estructura y valores solicitados en 31/50 casos, util para prototipos de extraccion de datos.
- Prototipado de pipelines de razonamiento en local: con `reasoning_effort: high` y 16K de contexto, sirve para experimentar con cadenas de razonamiento sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio publica resultados de GPQA Diamond, MMLU-Pro y LiveCodeBench para IQ1_S, IQ2_M y Q4_K_M, lo que lo convierte en una referencia para medir el impacto de la cuantizacion en un MoE de 56B.
- Despliegue en entornos con disco limitado: el ahorro de 8,64 GB frente a UD-IQ1_S y de 64 % frente a Q4 permite instalar el modelo en portatiles o mini-PC con almacenamiento reducido.
- Servidor local de chat via `llama-server` con endpoint HTTP en 127.0.0.1:8080, apto para integrarse en herramientas locales que consuman una API compatible con OpenAI.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las pruebas de MMLU-Pro y LiveCodeBench se hicieron en una RTX 5090 con 50 preguntas por tarea y limite de 10.000 tokens de salida, incluyendo razonamiento.

| Build | Descarga | Ahorro vs Q4 | MMLU-Pro | LiveCodeBench Python | Tiempo por solucion Python |
|---|---:|---:|---:|---:|---:|
| Particle IQ1_S (16 GB Macs) | 12,63 GB | 64 % | 38/50 | 27/50 | 35,43 s |
| Particle IQ2_M | 17,97 GB | 49 % | 36/50 | 34/50 | 25,59 s |
| Unsloth UD-Q4_K_M | 35,18 GB | — | 40/50 | 41/50 | 12,96 s |

GPQA Diamond (198 preguntas): Particle IQ1_S 109/198; Particle Swift 138/198 (con 2,13 GB mas de disco).

Rendimiento en Mac mini M4 de 16 GB con el GGUF original de Unsloth IQ1_S (21,27 GB), contexto 2K y decodificacion greedy:

| Metrica | llama.cpp b12977 (Metal) | MLX Node 0.0.33 |
|---|---:|---:|
| Primera pasada por tres prompts (sin arranque) | 3,41 s | 10,10 s |
| Respuesta calida a la misma pregunta de ordenacion | 0,94 s | 1,79 s |
| Generacion calida en explicacion de dos frases | 35,0 tok/s | 17,7 tok/s |
| RSS pico muestreado | 9,54 GiB | 5,66 GiB |
| Incremento de swap | Ninguno | Ninguno |

Prueba de contexto largo en el build de 12,63 GB: peticion de 10.245 tokens en 40,85 segundos (37,81 s de procesado de entrada); seguimiento de 10.377 tokens con reutilizacion de 10.346 tokens en 2,20 segundos (0,31 s de procesado). Arranque del servidor: 7,17 segundos. RSS pico: 10,15 GiB, sin swap.

## Requisitos de hardware

- VRAM/memoria estimada: 12,63 GB en disco para el GGUF; RSS pico medido de 10,15 GiB en un M4 de 16 GB con 16K de contexto y de 11,38 GiB con el documento de 53K tokens.
- GPU recomendadas: Apple Silicon con 16 GB de memoria unificada (M4 Mac mini probado por el autor); RTX 5090 para las pruebas de MMLU-Pro y LiveCodeBench. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en Macs de 16 GB; en GPUs NVIDIA consumer no hay datos en la informacion disponible.
- Opciones de despliegue: llama.cpp b12977 con Metal (`llama-server`), LM Studio. El autor indica que puede ejecutarse directamente con llama.cpp o LM Studio.
- Latencia y throughput: 35,0 tokens/s en generacion calida (2K de contexto, greedy); 42,0 tokens/s con la cabeza MTP activada en tareas JSON cortas; 2,20 segundos para un seguimiento de 10K tokens con cache de prompt.
- Recomendacion del autor: dejar el servidor en marcha entre preguntas; para codigo Python, usar IQ2 o Q4 si caben.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Particle IQ1_S (este) | 56,4B totales (MoE 35B-A3B) | GGUF IQ1_S + Q1_PLE | 12,63 GB | Apache 2.0 | GPQA 109/198; MMLU-Pro 38/50; LiveCodeBench 27/50 |
| Particle IQ2_M | 56,4B totales (MoE 35B-A3B) | GGUF IQ2_M + Q1_PLE | 17,97 GB | Apache 2.0 | MMLU-Pro 36/50; LiveCodeBench 34/50 |
| Particle Swift | no disponible | GGUF | 14,76 GB (12,63 + 2,13) | Apache 2.0 | GPQA 138/198 |
| Unsloth UD-Q4_K_M | 56,4B totales (MoE 35B-A3B) | GGUF Q4_K_M | 35,18 GB | Apache 2.0 | MMLU-Pro 40/50; LiveCodeBench 41/50 |
| Qwen4-35B-A3B BF16 | 56,4B totales (MoE 35B-A3B) | safetensors | 113,65 GB | Apache 2.0 | no evaluado por el autor en estas pruebas |

## Limitaciones y advertencias

- La cuantizacion IQ1_S degrada de forma apreciable el razonamiento y el codigo: en LiveCodeBench Python pierde 14 puntos frente a Q4 (27/50 frente a 41/50) y el tiempo por solucion se triplica (35,43 s frente a 12,96 s).
- En MMLU-Pro con limite de 10.000 tokens, el build IQ1_S agoto el limite en 15 de 50 problemas, frente a 3 en Q4, lo que indica respuestas incompletas frecuentes.
- El propio autor recomienda usar IQ2 o Q4 para codigo Python si el espacio lo permite; esta build esta pensada para entornos con disco ajustado.
- El formato de tabla de lookup Q1_PLE es distinto del Unsloth IQ1_S, por lo que los tiempos comparativos publicados corresponden al GGUF original de Unsloth, no a este archivo.
- Requiere llama.cpp b12977 o posterior con Metal para el funcionamiento documentado; versiones anteriores pueden no soportar el formato.
- El RSS pico de proceso no contabiliza asignaciones de GPU ni memoria respaldada por fichero, por lo que el consumo real de memoria unificada puede ser mayor.
- Los benchmarks se basan en subconjuntos de 50 preguntas con una generacion por pregunta; el autor advierte que las diferencias pequenas de razonamiento son inciertas.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- El modelo es experimental y el autor indica que conviene mantener el servidor en marcha entre preguntas para amortizar la carga de documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF
- Build para Macs de 16 GB: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF
- GGUF de la build para Mac: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF/resolve/main/Particle-Qwen4-35B-A3B-BinaryPLE-IQ1_S.gguf
- Script de ejecucion: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF/raw/main/run-mac.sh
- Build IQ2_M: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Unsloth UD-Q4_K_M: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q4_K_M
- Checkpoint BF16 base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
