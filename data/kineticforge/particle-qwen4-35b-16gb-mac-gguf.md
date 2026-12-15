# kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF

## Resumen

Particle Qwen4 35B 16GB Mac GGUF es una cuantizacion experimental en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kineticforge. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 56.376.690.560 parametros totales segun los metadatos del Hub, aunque la model card se refiere a el como "35B-A3B" (35.000 millones totales con 3.000 millones activos). La cuantizacion IQ1_S reduce el peso en disco a 12,63 GB, lo que permite ejecutarlo en Macs con 16 GB de memoria unificada mediante llama.cpp con backend Metal.

El objetivo concreto de esta publicacion es ofrecer una build que quepa en un M4 Mac mini de 16 GB ahorrando un 64 % de espacio frente a la version UD-Q4_K_M de Unsloth (35,18 GB). El autor documenta el compromiso: se pierde precision, especialmente en codigo Python, donde la build IQ1_S agota el limite de salida en 15 de 50 problemas frente a 3 en Q4. La licencia es Apache 2.0 y el repo ocupa 12,6 GB.

La relevancia actual radica en que demuestra una via practica para ejecutar modelos MoE de decenas de miles de millones de parametros en hardware de consumo con memoria muy limitada, a costa de una degradacion medible y documentada en tareas de razonamiento y generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE); modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); etiquetado como 35B-A3B en la model card |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base; no se detalla en la model card) |
| Longitud de contexto | 16.384 tokens por defecto en el script de ejecucion; 65.536 configurable (ventana completa no probada) |
| Tipos de cuantizacion | IQ1_S (12,63 GB, con tabla de lookup binaria PLE integrada); el autor referencia tambien IQ2_M (17,97 GB) y UD-Q4_K_M (35,18 GB) como builds alternativas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint original BF16 en safetensors ocupa 113,65 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. La model card no aporta detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion tecnica de esta publicacion concreta es la cuantizacion IQ1_S con tabla de lookup binaria para los embeddings por capa (PLE, per-layer embeddings). El autor indica que la build ahorra 8,64 GB en disco frente a la UD-IQ1_S de Unsloth y que usa un formato de lookup distinto al de la build original de 21,27 GB. El script de ejecucion emplea `-ot per_layer_token_embd=CPU` y `--lazy-mode on` para mantener los embeddings por capa en CPU y leerlos de forma perezosa, lo que reduce el pico de memoria del proceso. Tambien se documenta soporte opcional de prediccion multi-token integrada mediante `--spec-type draft-mtp --spec-draft-n-max 3`, que no requiere descarga adicional y eleva la generacion de 35,5 a 42,0 tokens/s en tareas JSON cortas sobre un M4 de 16 GB.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla Jinja y soporte de parametros de razonamiento (`reasoning_effort`, `preserve_thinking`).
- Razonamiento con modo de pensamiento configurable (etiquetas think), activable o desactivable por peticion.
- Generacion de codigo, evaluada en la model card con LiveCodeBench Python sobre un subconjunto de 50 problemas.
- Conocimiento general y razonamiento, evaluado con MMLU-Pro sobre 50 preguntas.
- Salida estructurada en JSON: en las pruebas del autor, 31 de 50 tareas JSON devolvieron exactamente la estructura solicitada.
- Procesamiento de documentos largos: se probo una consulta de aproximadamente 53.000 tokens y una ventana de 16.384 tokens con reutilizacion de cache.
- Decodificacion especulativa mediante cabeza draft integrada (multi-token prediction) en llama.cpp b12977.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en el repo.
- Vision y audio: no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en memoria unificada con un pico de proceso de 10,15 GiB y sin incremento de swap, lo que permite mantener un servidor llama-server en segundo plano entre preguntas. Es adecuado para consultas interactivas de un solo usuario.
- Analisis de documentos largos con cache de contexto: con `-c 65536` y unos 53.000 tokens de entrada, la primera respuesta tardo 224 segundos (incluyendo carga y procesamiento) y la siguiente 2,64 segundos reutilizando la cache. Sirve para preguntas repetidas sobre un mismo documento.
- Generacion de codigo Python en entornos con poco disco: aunque el autor recomienda IQ2 o Q4 si caben, la build IQ1_S resuelve 27 de 50 problemas de LiveCodeBench Python con un limite de 10.000 tokens, suficiente para prototipado y scripts auxiliares, no para produccion critica.
- Extraccion de datos estructurados en JSON: en 31 de 50 tareas JSON cortas devolvio exactamente la estructura pedida, con 42,0 tokens/s usando decodificacion especulativa. Util para pipelines ligeros de extraccion en local.
- Razonamiento con modo de pensamiento en tareas de clasificacion y respuesta corta: el script habilita `reasoning_effort: high` y `preserve_thinking: true`, adecuado para preguntas que requieren cadena de razonamiento en un portatil Apple Silicon.
- Evaluacion comparativa de cuantizaciones: el repo documenta tiempos y tasas de acierto frente a IQ2_M y UD-Q4_K_M en el mismo hardware, lo que lo convierte en una referencia practica para decidir que cuantizacion desplegar segun el presupuesto de disco y la tolerancia a errores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un subconjunto de 50 preguntas por tarea, con limite de 10.000 tokens incluyendo razonamiento, ejecutados en una RTX 5090:

| Build | Descarga | Ahorro vs Q4 | MMLU-Pro | LiveCodeBench Python | Tiempo por solucion Python |
|---|---:|---:|---:|---:|---:|
| Particle IQ1_S (esta build) | 12,63 GB | 64 % | 38/50 | 27/50 | 35,43 s |
| Particle IQ2_M | 17,97 GB | 49 % | 36/50 | 34/50 | 25,59 s |
| Unsloth UD-Q4_K_M | 35,18 GB | — | 40/50 | 41/50 | 12,96 s |

Rendimiento en Apple M4 Mac mini de 16 GB (llama.cpp b12977 con Metal, contexto 2K, decodificacion greedy):

| Metrica | Valor |
|---|---|
| Generacion en caliente (explicacion de dos frases) | 35,0 tokens/s |
| Pico de RSS del proceso | 9,54 GiB |
| Incremento de swap | ninguno |
| Generacion con decodificacion especulativa (50 tareas JSON) | 42,0 tokens/s (frente a 35,5 sin ella) |
| Tiempo total en 50 tareas JSON | 118 s con especulativa frente a 131 s sin ella |
| Primera peticion de 10.245 tokens | 40,85 s (37,81 s procesando entrada) |
| Seguimiento de 10.377 tokens con cache | 2,20 s (0,31 s procesando entrada) |

El autor advierte que estos resultados son subconjuntos con una generacion por pregunta y que las diferencias pequenas de razonamiento son inciertas.

## Requisitos de hardware

- VRAM o memoria unificada estimada: pico de proceso de 9,54 a 10,30 GiB en pruebas con contexto 2K y 16K; 11,38 GiB en la prueba de documento de 53K tokens. El archivo en disco pesa 12,63 GB.
- GPU recomendadas: Apple Silicon con Metal (probado en M4 Mac mini de 16 GB). Para comparativas de cuantizacion se uso una RTX 5090, aunque no se documenta el consumo de VRAM en esa GPU.
- Cabe en GPU de consumo: si, en Macs con 16 GB de memoria unificada. No hay datos de ejecucion en GPUs NVIDIA de consumo.
- Opciones de despliegue: llama.cpp b12977 con `llama-server` (build Metal), LM Studio. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 35,0 tokens/s en generacion caliente con contexto 2K; 42,0 tokens/s con decodificacion especulativa en tareas JSON cortas; arranque del servidor en 7,17 s.
- Nota: el script recomienda `-ngl 99 -c 16384 --fit on --fit-target 2048` y `--cache-ram 0` para ajustar el uso de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (subconjunto) | LiveCodeBench Python | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Particle Qwen4 35B IQ1_S (esta build) | 56.376.690.560 totales | 16.384 por defecto; 65.536 configurable | 38/50 | 27/50 | Apache 2.0 | GGUF, 12,63 GB |
| Particle Qwen4 35B IQ2_M | no disponible | no disponible | 36/50 | 34/50 | Apache 2.0 | GGUF, 17,97 GB |
| Unsloth UD-Q4_K_M (Qwen4-35B-A3B) | no disponible | no disponible | 40/50 | 41/50 | Apache 2.0 | GGUF, 35,18 GB |
| Qwen4-35B-A3B BF16 (original) | 56.376.690.560 totales | no disponible | no evaluado por el autor | no evaluado por el autor | Apache 2.0 | safetensors, 113,65 GB |

## Limitaciones y advertencias

- Degradacion clara en codigo Python: la build IQ1_S agota el limite de salida en 15 de 50 problemas frente a 3 en Q4, y resuelve 27/50 frente a 41/50. El autor recomienda IQ2 o Q4 para programacion en Python.
- Rendimiento inferior en MMLU-Pro (38/50) frente a Q4 (40/50); las diferencias pequenas son inciertas segun el propio autor.
- Cuantizacion extrema IQ1_S: la perdida de precision es intrinseca y puede afectar tareas no evaluadas.
- La ventana completa de 65.536 tokens no ha sido probada; solo se valido una consulta de unos 53.000 tokens.
- En tareas JSON, 19 de 50 respuestas no devolvieron exactamente la estructura solicitada (por ejemplo, envolviendo una lista en un objeto).
- Los benchmarks son subconjuntos de 50 preguntas con una generacion por pregunta, no evaluaciones completas.
- Los idiomas soportados no estan declarados; no hay garantia documentada de calidad multilingue.
- El RSS del proceso no captura asignaciones de GPU ni memoria mapeada desde archivos, por lo que el consumo real puede ser mayor.
- Requiere una version concreta de llama.cpp (b12977) y una tabla de lookup integrada; no es compatible con el formato de lookup de la build original de Unsloth.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar condiciones.
- Riesgo de alucinacion: no se documenta en la model card; es una limitacion general de los modelos de lenguaje y la cuantizacion agresiva puede acentuarla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF
- Archivo GGUF: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF/resolve/main/Particle-Qwen4-35B-A3B-BinaryPLE-IQ1_S.gguf
- Script de ejecucion: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF/raw/main/run-mac.sh
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint BF16 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Build alternativa Particle IQ2_M: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Build UD-Q4_K_M de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q4_K_M
- Release de llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
