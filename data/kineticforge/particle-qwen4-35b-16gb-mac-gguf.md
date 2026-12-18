# kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF

## Resumen

Particle-Qwen4-35B-16GB-Mac-GGUF es una cuantizacion extrema en formato GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 56.376.690.560 parametros totales, publicada por el usuario kineticforge bajo licencia Apache 2.0. El objetivo del autor es ofrecer una version de 12,63 GB que quepa y funcione en Macs con 16 GB de memoria unificada (probado en un M4 Mac mini con llama.cpp y Metal), ahorrando un 64% de disco frente a la cuantizacion UD-Q4_K_M de Unsloth (35,18 GB).

La pieza tecnica distintiva es el uso de una tabla de lookup binaria (BinaryPLE) embebida en el propio GGUF, junto con cuantizacion IQ1_S e imatrix. El autor reporta que el modelo carga y responde en ese hardware con un pico de RSS de proceso de 10,15-11,38 GiB sin incremento de swap, y que soporta multi-token prediction (MTP) opcional mediante un cabezal draft integrado en llama.cpp b12977.

Es relevante ahora porque demuestra que un MoE de ~56B parametros puede ejecutarse en hardware consumer de 16 GB con calidad degradada pero util para tareas de razonamiento y conversacion, a costa de una caida notable en generacion de codigo Python y mayor tiempo por respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 16.384 tokens en la configuracion probada (-c 16384); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ1_S con imatrix y tabla de lookup binaria (BinaryPLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (12,63 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 56.376.690.560 parametros totales segun los metadatos del Hub. No se dispone de informacion sobre el numero de expertos, los parametros activos por token, el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion: el autor aplica IQ1_S con una tabla de lookup binaria (BinaryPLE) embebida en el GGUF, lo que reduce el tamano a 12,63 GB frente a los 21,27 GB de la cuantizacion IQ1_S original de Unsloth. Ademas, con llama.cpp b12977 se puede activar un cabezal de multi-token prediction (MTP) integrado mediante `--spec-type draft-mtp --spec-draft-n-max 3`, sin descarga adicional. El autor indica que mantiene la decodificacion estandar como opcion por defecto.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (probado con peticiones de hasta 10.377 tokens y reutilizacion de cache de 10.346 tokens).
- Razonamiento con modo thinking configurable (`reasoning_effort: high`, `preserve_thinking: true` en la plantilla de chat).
- Generacion de codigo, con rendimiento degradado respecto a cuantizaciones mayores (27/50 en LiveCodeBench Python frente a 41/50 en Q4).
- Tareas de conocimiento general y cientifico (MMLU-Pro 38/50, GPQA Diamond 109/198).
- Generacion de salidas estructuradas tipo JSON (31/50 tareas JSON exactas con decodificacion greedy y reasoning desactivado).
- Multi-token prediction opcional como mecanismo de aceleracion de decodificacion.
- Compatibilidad con llama.cpp y LM Studio; endpoints compatibles segun las etiquetas del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en el Hub).

## Casos de uso

- Chat local en Mac de 16 GB: el modelo cabe en memoria unificada con un pico de RSS de proceso de 10,15-11,38 GiB sin swap, lo que permite ejecutar un asistente conversacional en un M4 Mac mini con llama-server y Metal.
- Analisis de documentos largos con cache de contexto: en una prueba con 10.245 tokens de entrada, el autor reporto 40,85 s de primera peticion (37,81 s procesando entrada) y 2,20 s en la peticion de seguimiento reutilizando 10.346 tokens de cache. Adecuado para flujos de pregunta-respuesta sobre un mismo documento manteniendo el servidor encendido.
- Razonamiento cientifico de uso general: con 109/198 en GPQA Diamond, puede emplearse como asistente de consulta tecnica en entornos donde el espacio en disco es la restriccion principal y no se requiere precision maxima.
- Generacion de JSON estructurado en pipelines ligeros: el autor reporto 31/50 tareas JSON exactas, por lo que puede usarse en extraccion de campos o clasificacion con validacion posterior, asumiendo que en ocasiones envuelve listas en objetos.
- Aceleracion de decodificacion con MTP: activando `--spec-type draft-mtp --spec-draft-n-max 3` el autor midio un aumento de 35,5 a 42,0 tokens/s en 50 tareas JSON cortas, util para servidores locales con requisitos de latencia moderados.
- Prototipado e investigacion de cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de IQ1_S + BinaryPLE en calidad frente a Q4, con scripts y comandos publicados por el autor.
- No recomendado para generacion de codigo Python en produccion: el propio autor indica que para programacion en Python se elija Particle IQ2 o Q4 si caben, dado que el build de 12,63 GB alcanzo el limite de 10.000 tokens de salida en 15 problemas frente a 3 en Q4.

## Benchmarks y rendimiento

Resultados publicados por el autor (subconjuntos de 50 preguntas por tarea, limite de 10.000 tokens de salida incluyendo razonamiento, misma RTX 5090):

| Build de Qwen4 35B | Descarga | Ahorro vs Q4 | MMLU-Pro | LiveCodeBench Python | Tiempo por solucion Python |
|---|---:|---:|---:|---:|---:|
| Particle IQ1_S (este modelo) | 12,63 GB | 64% | 38/50 | 27/50 | 35,43 s |
| Particle IQ2_M | 17,97 GB | 49% | 36/50 | 34/50 | 25,59 s |
| Unsloth UD-Q4_K_M | 35,18 GB | — | 40/50 | 41/50 | 12,96 s |

Resultados adicionales:

| Benchmark | Particle IQ1_S | Particle Swift | Unsloth UD-Q4_K_M |
|---|---:|---:|---:|
| GPQA Diamond (198 preguntas) | 109/198 | 138/198 | no disponible |

Rendimiento en 16 GB M4 Mac mini (llama.cpp b12977 con Metal, contexto 2K, decodificacion greedy):

| Metrica | Valor |
|---|---|
| Primera pasada por tres prompts (sin arranque) | 3,41 s |
| Respuesta caliente a pregunta de ordenacion | 0,94 s |
| Generacion caliente (explicacion de dos frases) | 35,0 tokens/s |
| Pico de RSS de proceso | 9,54 GiB |
| Incremento de swap | ninguno |

Con MTP activado (50 tareas JSON cortas, contexto 16K, limite 256 tokens, reasoning off):

| Metrica | Decodificacion estandar | Con MTP |
|---|---:|---:|
| Tokens/s | 35,5 | 42,0 |
| Tiempo total de peticion | 131 s | 118 s |
| Pico de RSS de proceso | 10,13 GiB | 10,30 GiB |
| Incremento de swap | ninguno | ninguno |

Comparativa de runtimes sobre el IQ1_S original de Unsloth de 21,27 GB (M4 16 GB):

| Metrica | llama.cpp b12977 (Metal) | MLX Node 0.0.33 |
|---|---:|---:|
| Primera pasada por tres prompts | 3,41 s | 10,10 s |
| Respuesta caliente (ordenacion) | 0,94 s | 1,79 s |
| Generacion caliente (dos frases) | 35,0 tokens/s | 17,7 tokens/s |
| Pico de RSS de proceso | 9,54 GiB | 5,66 GiB |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 12,63 GB en disco; el autor midio un pico de RSS de proceso de 9,54-11,38 GiB en un M4 Mac mini de 16 GB de memoria unificada, sin incremento de swap.
- GPU recomendadas: el autor probo en Apple M4 con Metal (llama.cpp b12977) y en una RTX 5090 para los benchmarks de calidad. No se proporcionan datos de otras GPU.
- Cabe en GPU consumer: si, en Macs con 16 GB de memoria unificada. No hay datos para GPUs consumer de NVIDIA en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (build b12977 con Metal, `llama-server`), LM Studio. El autor recomienda `-ngl 99 -c 16384 --fit on --fit-target 2048 -ot per_layer_token_embd=CPU --lazy-mode on --cache-ram 0 --no-context-shift -np 1 -t 4 -tb 4 -fa on -b 512 -ub 256`.
- Latencia y throughput estimados: 35,0 tokens/s en generacion caliente (2K de contexto, greedy) y 42,0 tokens/s con MTP en tareas JSON cortas; primera peticion de 10.245 tokens en 40,85 s (37,81 s de procesamiento de entrada) y seguimiento de 10.377 tokens en 2,20 s reutilizando cache; arranque del servidor en 7,17 s.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | MMLU-Pro (subconjunto) | LiveCodeBench Python (subconjunto) | Licencia | Tamano en disco |
|---|---|---:|---:|---:|---|---:|
| Particle IQ1_S (este modelo) | 56.376.690.560 | hasta 16.384 en configuracion probada | 38/50 | 27/50 | Apache 2.0 | 12,63 GB |
| Particle IQ2_M (mismo autor) | 56.376.690.560 | no disponible | 36/50 | 34/50 | Apache 2.0 | 17,97 GB |
| Unsloth UD-Q4_K_M (Qwen4-35B-A3B) | 56.376.690.560 | no disponible | 40/50 | 41/50 | Apache 2.0 | 35,18 GB |
| Checkpoint BF16 original (Qwen/Qwen4-35B-A3B) | 56.376.690.560 | no disponible | no medido por el autor | no medido por el autor | Apache 2.0 | 113,65 GB en safetensors |

## Limitaciones y advertencias

- Degradacion de calidad notable en codigo: LiveCodeBench Python cae a 27/50 frente a 41/50 en Q4, y el modelo alcanzo el limite de 10.000 tokens de salida en 15 de 50 problemas. El propio autor desaconseja este build para programacion en Python si caben IQ2 o Q4.
- Cuantizacion IQ1_S: es una precision muy baja; los resultados de MMLU-Pro (38/50) y GPQA (109/198) muestran una brecha frente a cuantizaciones mayores, aunque el autor senala que las diferencias pequenas de razonamiento son inciertas con subconjuntos de 50 preguntas y una generacion por pregunta.
- Salidas estructuradas imperfectas: en las pruebas JSON el modelo devolvio la estructura exacta en 31/50 tareas; por ejemplo, en ocasiones envuelve una lista solicitada dentro de un objeto. Requiere validacion posterior en produccion.
- Riesgo de alucinacion: no se han publicado tasas especificas de alucinacion; al ser una cuantizacion de 1 bit, el riesgo esperado es mayor que en el modelo base, aunque no hay medicion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponibles en los metadatos del Hub ni en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado (su licencia no se detalla en la informacion proporcionada).
- Caveat de medicion: el autor advierte que el RSS de proceso puede no capturar asignaciones de GPU ni memoria respaldada por ficheros, y que las pruebas de runtime comparan solo dos formas de ejecutar GGUF, sin medicion de un build MLX en safetensors.
- Caveat de contexto: el contexto de 16K se probo con `-c 16384`; el contexto nativo del modelo base no se especifica. El autor indica que para documentos largos hay que ajustar `-c`.
- Dependencia de version: los comandos y el rendimiento reportado corresponden a llama.cpp b12977; versiones distintas pueden comportarse de forma diferente.
- Etiquetas think: el autor usa `reasoning_effort: high` y `preserve_thinking: true` en la plantilla de chat; el comportamiento con razonamiento activado no se midio en las pruebas de MTP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF
- Fichero GGUF: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF/resolve/main/Particle-Qwen4-35B-A3B-BinaryPLE-IQ1_S.gguf
- Script de arranque: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF/raw/main/run-mac.sh
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint BF16 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Particle IQ2_M: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Unsloth UD-Q4_K_M: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q4_K_M
- Release de llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
