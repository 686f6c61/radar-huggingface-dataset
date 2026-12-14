# Coeloyannisairesearch/Qwen4-35B-A3B-192E-11G-GGUF

## Resumen

Qwen4-35B-A3B-192E-11G-GGUF es una derivación cuantizada y modificada del modelo Qwen4-35B-A3B, publicada por el usuario Coeloyannisairesearch. Se trata de un archivo GGUF único pensado para su ejecución en llama.cpp, que conserva 192 de los 256 expertos enrutados del modelo base y mantiene la capa borrador MTP (multi-token prediction) integrada. Su principal atractivo es el bajo consumo de memoria: unos 11.030 MiB en pico con una ventana de contexto de 65.536 tokens y caché KV en q8_0, manteniendo la tabla de embeddings por capa (PLE) en CPU.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 48.116.926.336 parámetros totales según los metadatos del Hub, aunque el nombre comercial indica 35B totales y 3B activos, con 192 expertos enrutados en esta variante. Está publicado bajo licencia Apache-2.0 y orientado a generación de texto conversacional y razonamiento, con soporte multilingüe.

La relevancia de esta ficha radica en que permite ejecutar un MoE de gran tamaño en hardware de consumo (Apple Silicon de 24 GB en las pruebas del autor) con velocidades de 40,9 tok/s a 8k de contexto y 39,1 tok/s a 32k. No obstante, es una publicación con cero descargas y un único like en el momento de la consulta, y las capacidades de visión y decodificación especulativa no han sido verificadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa MTP y tabla PLE por capa |
| Parametros totales | 48.116.926.336 (metadatos Hub); nombre comercial 35B |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 65.536 tokens (probado con caché KV q8_0) |
| Tipos de cuantizacion | GGUF (variante 192E-11G; no se detalla el tipo exacto de quant, aparentemente ~1 bit por peso en el archivo de 20,9 GB) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `Qwen4-35B-A3B-192E-11G-YC.gguf`, 20.934.201.248 bytes) |

## Arquitectura y entrenamiento

El modelo es una derivación del Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos enrutados en el original, de los cuales esta variante conserva 192. Incluye una capa borrador MTP (multi-token prediction) integrada en el mismo archivo GGUF, lo que en teoría permite decodificación especulativa, aunque el autor indica que no la ha evaluado en esta build. También incorpora una tabla de embeddings por capa (PLE / n-gram) que puede mantenerse en CPU para liberar VRAM.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO en el modelo base. La model card no detalla el proceso de entrenamiento del original ni el de esta derivación; únicamente se indica que los pesos modificados combinan el núcleo de 192 expertos con el tensor PLE sin modificar procedente de `unsloth/Qwen4-35B-A3B-GGUF`. No se documentan innovaciones técnicas adicionales más allá de la mencionada capa MTP y la PLE.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking (con etiquetas think) y no-thinking, controlable mediante `--reasoning on/off` y `--reasoning-budget`.
- Razonamiento multi-paso y tareas de codificación, con benchmarks propios de HumanEval+ y pruebas de coding hard.
- Soporte de tool calling y function calling, evaluado con BFCL (Berkeley Function Calling Leaderboard) en modo paralelo no-live.
- Capacidades multilingües (inglés y multilingüe según los tags).
- Decodificación especulativa mediante la capa MTP integrada (no benchmarkeada en esta build).
- Visión: el autor menciona que existen archivos `mmproj` upstream para la arquitectura base, pero no se ha probado la entrada de imágenes en esta compilación.

## Casos de uso

- Asistente de código en local: con 65.536 tokens de contexto y soporte de tool calling, se puede integrar en un IDE o CLI para autocompletado, refactorización y generación de tests, ejecutándose en un Apple Silicon de 24 GB con ~40 tok/s.
- Atención al cliente automatizada: la ventana de contexto larga permite gestionar conversaciones multi-turno con historial extenso sin truncar, y el modo no-thinking reduce latencia para respuestas simples.
- Agente autónomo con llamadas a herramientas: el soporte BFCL paralelo (340,0 de media en dos semillas) lo hace adecuado para pipelines de agentes que encadenan varias funciones en paralelo.
- Razonamiento matemático y analítico: el modo thinking con presupuesto de razonamiento configurable permite tareas de varios pasos, aunque el rendimiento en MMLU-Pro (44 sobre 60) es moderado.
- Procesamiento de documentos largos: con 65k de contexto se pueden resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada.
- Despliegue en estaciones de trabajo sin GPU dedicada: al mantener la PLE en CPU y usar mmap, el modelo cabe en equipos con 24 GB de RAM unificada, lo que facilita prototipado y demos locales.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de recortar expertos (192 frente a 256) en calidad y memoria.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, ejecutados con llama.cpp b13002 en Apple Silicon de 24 GB, thinking on con presupuesto 2048, caché KV q8_0, PLE en CPU, muestreo con semilla y contexto de 32.768 tokens para precisión y 65.536 para memoria y velocidad.

| Modelo | Memoria pico @65k | Velocidad (8k / 32k) | Tool screen (150) | BFCL paralelo no-live (400, 2 semillas) | HumanEval+ (164) | Coding hard A (40) | Coding hard B (80) | MMLU-Pro (60) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-192E-11G (este repo) | 11.030 MiB | 40,9 / 39,1 tok/s | 114 | 340,0 (media) | 141 | 21 | 38 | 44 |
| Unsloth UD-IQ1_S (256E) | 11.213 MiB | 44,3 / 42,5 tok/s | 106 | 338,5 (media) | 134 | 13 | 35 | 49 |
| Jakevin 192E (@7e63d13) | 10.145 MiB | 43,5 / 41,4 tok/s | 80 | no disponible | 48/60 (slice) | no disponible | no disponible | no disponible |
| Unsloth UD-IQ1_M (referencia >12 GiB) | 12.267 MiB | 44,4 / 42,7 tok/s | 111 | 342,0 (media) | 53/60 (slice) | 19 | no disponible | 50 |
| Qwen3.5-9B (denso, referencia) | 11.170 MiB | ≈12 tok/s | 121 | 358 (1 semilla) | no disponible | 10 | no disponible | no disponible |

El autor señala que este modelo está a la par de UD-IQ1_S en BFCL paralelo de dos semillas (340,0 frente a 338,5, IC 95% [−9, +12]) y en la prueba de coding hard B emparejada.

## Requisitos de hardware

- VRAM/RAM estimada: 11.030 MiB en pico con contexto de 65.536 y caché KV q8_0, manteniendo la PLE en CPU (0 VRAM para esa tabla).
- GPU recomendadas: el autor verificó en Apple Silicon con Metal (24 GB); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en equipos con 24 GB de memoria unificada (Apple Silicon) según las pruebas del autor; no hay datos para RTX 4090 (24 GB) ni GPUs inferiores.
- Opciones de despliegue: llama.cpp b13002 o superior (llama-server, llama-cli), con soporte de Qwen4 MoE; no se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 40,9 tok/s a 8k y 39,1 tok/s a 32k en Apple Silicon de 24 GB; 7,5 s por caso en la prueba de tool screen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria @65k | BFCL paralelo | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-192E-11G (este repo) | 48,1B totales / 3B activos (192E) | 65.536 | 11.030 MiB | 340,0 | Apache-2.0 | GGUF en HF |
| Unsloth UD-IQ1_S (256E) | 35B / 3B activos (256E) | no disponible | 11.213 MiB | 338,5 | Apache-2.0 | GGUF en HF |
| Jakevin 192E | 35B / 3B activos (192E) | no disponible | 10.145 MiB | no disponible | Apache-2.0 | GGUF en HF |
| Qwen3.5-9B (denso) | 9B | no disponible | 11.170 MiB | 358 (1 semilla) | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo derivado y modificado: recorta 64 de los 256 expertos del original, lo que puede degradar calidad en dominios poco representados; el MMLU-Pro de 44 frente a 50 del UD-IQ1_M sugiere cierta pérdida.
- Publicación con cero descargas y un solo like: no hay validación comunitaria ni auditoría independiente de los pesos.
- La decodificación especulativa con MTP y la entrada de visión no han sido benchmarkeadas en esta build; su funcionamiento no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: los tags indican inglés y multilingüe, pero no se detalla la cobertura real por idioma ni la calidad en castellano.
- Licencia Apache-2.0 permite uso comercial, pero el autor incluye un aviso de derivación (§4(b)) que obliga a mantener las atribuciones correspondientes.
- Requiere llama.cpp b13002 o superior; versiones anteriores no cargarán el archivo.
- El tamaño del repo (20,9 GB) y el formato GGUF único limitan su uso en pipelines que esperan safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/Coeloyannisairesearch/Qwen4-35B-A3B-192E-11G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia del tensor PLE: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
