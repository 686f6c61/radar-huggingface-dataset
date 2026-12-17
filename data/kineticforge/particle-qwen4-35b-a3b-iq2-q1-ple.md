# kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE

## Resumen

Particle-Qwen4-35B-A3B-IQ2-Q1-PLE es una cuantización GGUF agresiva del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario kineticforge. Se trata de una variante de mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y 3.000 millones activos por token, comprimida hasta un tamaño de descarga de 17,97 GB mediante una tabla de embeddings de reemplazo de 2,88 GB combinada con el cuerpo del modelo en cuantización IQ2/IQ1.

El objetivo declarado es reducir el espacio en disco un 49 % respecto a la cuantización pública Q4_K_M (35,18 GB) manteniendo un uso máximo de VRAM de aproximadamente 17 GiB en una RTX 5090 con contexto de 65.536 tokens, lo que permite ejecutar un modelo de 35B en GPUs de consumo de gama alta. El autor reporta resultados de GPQA Diamond, MMLU-Pro, LiveCodeBench Lite e IFEval que igualan o superan ligeramente a Q4 en algunas tareas, con la advertencia de que las diferencias en subconjuntos de 50 preguntas son inciertas.

La relevancia actual radica en que demuestra que técnicas de reemplazo de tabla de embeddings (PLE) combinadas con cuantización de muy baja precisión pueden hacer viable la inferencia local de modelos MoE grandes en hardware de consumo, a costa de una mayor tasa de respuestas que agotan el límite de tokens en tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 35B nominales (20.480.458.752 en metadatos del Hub) |
| Parametros activos | 3B (según el nombre A3B del modelo base) |
| Longitud de contexto | 65.536 tokens (configurado en los benchmarks del autor) |
| Tipos de cuantizacion | GGUF IQ2_M / IQ1 con tabla de embeddings PLE (Q1) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Esta versión cuantizada no ha sido reentrenada: es una conversión de pesos del checkpoint BF16 original (113,65 GB en safetensors) a GGUF mediante llama.cpp, con una tabla de embeddings de reemplazo de 2,88 GB que sustituye la tabla original por una versión de muy baja precisión (Q1).

La innovación técnica principal es el enfoque PLE (Particle Low-bit Embeddings): en lugar de cuantizar uniformemente todos los pesos, se separa la tabla de embeddings y se sustituye por una versión comprimida, mientras el cuerpo del modelo se cuantiza a IQ2_M. Esto permite reducir el tamaño total a 17,97 GB sin degradar tanto el rendimiento como una cuantización uniforme IQ1_S. El autor reporta que la decodificación alcanza 197,8 tok/s en RTX 5090, ligeramente por encima de los 192,8 tok/s de Q4_K_M, aunque con mayor número de tokens generados en tareas de razonamiento (277.572 frente a 216.656 en LiveCodeBench Lite).

No se dispone de información sobre datos de entrenamiento, composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y chat multi-turno con contexto largo (hasta 65.536 tokens configurados).
- Razonamiento con modo de pensamiento extendido (etiquetas think), con un presupuesto de hasta 10.000 tokens en los benchmarks del autor.
- Generación de código en Python, evaluada con LiveCodeBench Lite.
- Resolución de problemas de matemáticas y ciencias, evaluada con GPQA Diamond y MMLU-Pro.
- Seguimiento de instrucciones estrictas, evaluado con IFEval (40/50 en el conjunto de prueba del autor).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento extendido sugiere capacidad para cadenas de pensamiento largas.

## Casos de uso

- Inferencia local de un modelo de 35B en GPU de consumo: con 17 GiB de VRAM máxima en RTX 5090 y 17,97 GB de descarga, es adecuado para desarrolladores que quieren ejecutar un MoE grande en una única GPU sin recurrir a servidores. La reducción del 49 % frente a Q4 permite almacenar varias versiones en disco.
- Razonamiento científico y técnico offline: el modelo obtiene 148/198 (74,7 %) en GPQA Diamond, igualando a Q4_K_M con la mitad de espacio. Útil para entornos sin conexión donde se necesita consultoría técnica con razonamiento extendido.
- Generación de código en entornos con recursos limitados: con 40/50 en LiveCodeBench Lite Python (frente a 45/50 de Q4), es viable para autocompletado y generación de scripts en estaciones de trabajo con una sola GPU de 24 GB o menos.
- Evaluación de instrucciones y prompts en pipelines de CI: con 40/50 en IFEval, puede usarse como modelo de referencia para validar que prompts de sistema se cumplen antes de desplegar en producción.
- Chat de contexto largo: la ventana de 65.536 tokens permite procesar documentos extensos, informes o bases de código completas en una sola pasada, útil para resumen y extracción de información.
- Prototipado de agentes con razonamiento multi-paso: el modo de pensamiento con presupuesto de 10.000 tokens permite cadenas de razonamiento largas, adecuado para experimentación con agentes antes de migrar a un modelo de mayor precisión.
- Educación e investigación: al ser Apache 2.0 y caber en hardware de consumo, es adecuado para laboratorios y estudiantes que necesitan experimentar con un MoE de 35B sin infraestructura de datacenter.

## Benchmarks y rendimiento

Los datos provienen de los benchmarks publicados por el autor en la model card, ejecutados en una RTX 5090 con llama.cpp b12977, contexto de 65.536 tokens, caché KV FP16, Flash Attention y sin caché de prompts.

GPQA Diamond (198 preguntas, presupuesto de 10.000 tokens):

| Build | Disco | Correctas | Fallos | Límite alcanzado | Decode tok/s | Segundos por correcta |
|---|---:|---:|---:|---:|---:|---:|
| Particle Mac IQ1_S | 12,63 GB | 109 (55,1 %) | 23 | 66 | 204,7 | 45,1 |
| Particle Swift IQ2_XXS | 14,76 GB | 138 (69,7 %) | 23 | 37 | 199,9 | 26,3 |
| Particle IQ2_M | 17,97 GB | 148 (74,7 %) | 9 | 41 | 197,8 | 24,3 |
| Unsloth UD-IQ1_S | 21,27 GB | 106 (53,5 %) | 23 | 69 | 206,2 | 49,0 |
| Unsloth UD-Q4_K_M | 35,18 GB | 148 (74,7 %) | 17 | 33 | 192,8 | 22,6 |

MMLU-Pro y LiveCodeBench Lite (32.768 tokens de salida):

| Build | MMLU-Pro | Segundos por correcta | LiveCodeBench Lite Python | Aciertos en 60 s | Segundos por acierto |
|---|---:|---:|---:|---:|---:|
| Unsloth UD-Q4_K_M (35,18 GB) | 45/50 | 4,77 | 45/50 | 43 | 25,8 |
| Particle IQ2 (17,97 GB) | 46/50 | 4,00 | 40/50 | 40 | 36,3 |
| Bonsai 2.5 27B (7,67 GB) | 44/50 | 32,65 | 43/50 | 34 | 104,1 |

MMLU-Pro y LiveCodeBench (10.000 tokens de salida):

| Build | Descarga | Ahorro vs Q4 | MMLU-Pro | LiveCodeBench Python | Tiempo por acierto |
|---|---:|---:|---:|---:|---:|
| Particle IQ1_S | 12,63 GB | 64 % | 38/50 | 27/50 | 35,43 s |
| Particle IQ2_M | 17,97 GB | 49 % | 36/50 | 34/50 | 25,59 s |
| Unsloth UD-Q4_K_M | 35,18 GB | — | 40/50 | 41/50 | 12,96 s |

Pruebas adicionales en conjuntos distintos:

| Tarea (mismas preguntas por fila) | Particle | Q4 público | Otra cuantización pública |
|---|---:|---:|---:|
| MMLU-Pro, muestra A | 38/50 | 39/50 | IQ2_M 40/50 |
| MMLU-Pro, muestra B | 46/50 | 42/50 | IQ1_S 44/50 |
| IFEval, 50 prompts estrictos | 40/50 | 38/50 | IQ1_S 39/50 |
| LiveCodeBench, 50 problemas Python | 25/50 | 27/50 | IQ1_S 22/50 |

El autor advierte que las diferencias en subconjuntos de 50 preguntas son inciertas y que el intervalo de confianza emparejado del 95 % para la diferencia de precisión en GPQA fue de −4,5 a +4,5 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,0 GiB de pico en una RTX 5090 con contexto de 65.536 tokens, caché KV FP16 y Flash Attention.
- GPU recomendadas: RTX 5090 (medido por el autor). Cualquier GPU con 24 GB o más de VRAM debería poder ejecutarlo con contexto completo; con contexto reducido podría caber en GPUs de 16-20 GB.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y potencialmente en RTX 4090 (24 GB) con contexto reducido. No cabe en GPUs de 12 GB o menos con contexto largo.
- Opciones de despliegue: llama.cpp (versión b12977 o superior, con CUDA en Linux). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: 197,8 tok/s de decodificación en RTX 5090 para el build IQ2_M; 24,3 segundos por respuesta correcta en GPQA Diamond; 4,00 segundos por respuesta correcta en MMLU-Pro (32.768 tokens); 25,59 segundos por acierto en LiveCodeBench Python (10.000 tokens).
- Requiere descargar dos archivos: el cuerpo del modelo de 15,09 GB de Unsloth y la tabla de embeddings de reemplazo de 2,88 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Disco | GPQA Diamond | MMLU-Pro (10K) | Licencia |
|---|---|---|---:|---:|---:|---|
| Particle IQ2_M | 35B (3B activos) | 65.536 | 17,97 GB | 148/198 (74,7 %) | 36/50 | Apache 2.0 |
| Unsloth UD-Q4_K_M | 35B (3B activos) | 65.536 | 35,18 GB | 148/198 (74,7 %) | 40/50 | Apache 2.0 |
| Unsloth UD-IQ1_S | 35B (3B activos) | 65.536 | 21,27 GB | 106/198 (53,5 %) | no disponible | Apache 2.0 |
| Bonsai 2.5 27B | 27B | no disponible | 7,67 GB | no disponible | 44/50 (32K) | no disponible |

Frente a Q4_K_M, Particle IQ2_M ofrece el mismo rendimiento en GPQA Diamond con un 49 % menos de disco, pero pierde 4 puntos en MMLU-Pro con 10.000 tokens y 7 puntos en LiveCodeBench Python. Frente a IQ1_S de Unsloth, Particle IQ2_M es más pequeño (17,97 GB vs 21,27 GB) y mucho más preciso en GPQA (74,7 % vs 53,5 %). Frente a Bonsai 2.5 27B, Particle es más grande en disco pero obtiene mejores tiempos por acierto en MMLU-Pro (4,00 s vs 32,65 s) y LiveCodeBench (36,3 s vs 104,1 s).

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación. La cuantización agresiva IQ2/IQ1 puede degradar la fidelidad factual en comparación con Q4 o BF16.
- Límite de tokens en razonamiento: en GPQA Diamond, 41 de 198 respuestas agotaron el límite de 10.000 tokens (frente a 33 en Q4_K_M), lo que indica que la cuantización genera cadenas de razonamiento más largas y menos eficientes.
- Rendimiento inferior en código: en LiveCodeBench Lite Python obtiene 40/50 frente a 45/50 de Q4_K_M, con 277.572 tokens generados frente a 216.656. Para tareas de programación exigentes, Q4 es preferible.
- Diferencias estadísticamente inciertas: los benchmarks se basan en subconjuntos de 50 preguntas (excepto GPQA con 198). El autor reconoce que las diferencias pequeñas no son concluyentes.
- Idiomas soportados: no disponibles en la información proporcionada. No se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse antes de producción.
- Dependencia de dos archivos: requiere descargar el cuerpo de Unsloth (15,09 GB) y la tabla PLE (2,88 GB) por separado, lo que añade complejidad al despliegue.
- Contexto efectivo: aunque se configura 65.536 tokens, el uso real de VRAM depende de los ajustes del runtime y de otros programas en la GPU.
- Sin soporte verificado de tool calling ni agentes: no hay información que confirme estas capacidades en esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint BF16 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Cuantización Q4_K_M de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q4_K_M
- Variante Particle Mac IQ1_S: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF
- Variante Particle Swift IQ2_XXS: https://huggingface.co/kineticforge/Particle-Swift-Qwen4-35B-A3B-IQ2_XXS-Q1-GGUF
- Métodos y resultados de benchmarks: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF#reasoning-on-an-rtx-5090
- Prompt y scoring de GPQA de OpenAI: https://github.com/openai/simple-evals/blob/652c89d0ca9df547706735883097e9537d40dc47/gpqa_eval.py
