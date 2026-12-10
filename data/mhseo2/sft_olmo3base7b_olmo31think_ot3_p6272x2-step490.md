# mhseo2/sft_olmo3base7b_olmo31think_ot3_p6272x2-step490

## Resumen

`sft_olmo3base7b_olmo31think_ot3_p6272x2-step490` es un ajuste fino supervisado (SFT) del modelo base Olmo-3-1025-7B, desarrollado por el usuario mhseo2. El objetivo es transferir capacidad de razonamiento matemático desde un modelo mayor, Olmo-3.1-32B-Think de AllenAI, hacia un modelo de 7.298 millones de parámetros mediante destilación de trazas de razonamiento. El resultado es un checkpoint intermedio (paso 490 de un total de 15 épocas) especializado en problemas de matemáticas de competición.

La relevancia de este modelo es doble: por un lado, demuestra que es posible destilar razonamiento matemático de un modelo de 32B a uno de 7B con un presupuesto de datos relativamente modesto (12.544 muestras, unos 225 millones de tokens). Por otro, se publica con licencia Apache 2.0 y pesos en safetensors, lo que facilita su uso e inspección. No obstante, se trata de un checkpoint de investigación con solo 6 descargas y sin pipeline declarado, por lo que debe tratarse como material experimental más que como un modelo listo para producción.

El modelo se entrenó sobre el conjunto de prompts matemáticos OpenThoughts3, filtrando las trayectorias generadas por el profesor para garantizar que terminan correctamente, cierran una única etiqueta think y enmarcan la respuesta final en un bloque boxed. Los resultados de evaluación en AIME 2025, AIME 2026 y HMMT Feb 2025 sitúan al modelo en un rango de precisión media moderado para su tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Olmo 3, según modelo base) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (límite usado en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible en la model card; pesos en safetensors (float16/BF16 presumiblemente) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards) + tokenizer.json, merges.txt, vocab.json |

## Arquitectura y entrenamiento

El modelo parte de Olmo-3-1025-7B, un transformer decoder-only de 7.298 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con trazas de razonamiento generadas por Olmo-3.1-32B-Think sobre prompts matemáticos de OpenThoughts3. El brazo de datos `p6272x2` contiene 6.272 prompts con 2 trayectorias cada uno, lo que suma 12.544 muestras y aproximadamente 225 millones de tokens. Solo se conservaron las trayectorias que cumplían criterios estrictos: terminación correcta, cierre único de la etiqueta think, respuesta enmarcada en un bloque boxed después de dicha etiqueta y longitud máxima de 32.768 tokens. Además, se aplicó descontaminación de n-gramas (10-gramas) contra AIME 2025, AIME 2026 y HMMT Feb 2025 para evitar filtraciones de los conjuntos de evaluación.

El entrenamiento usó batch de 256, learning rate de 8e-5 con decaimiento coseno hasta 4e-5, warmup del 3 %, weight decay de 0.01 y 49 pasos por época. El checkpoint publicado corresponde al paso 490, es decir, la época 10 de 15. Se ejecutó en BSC MareNostrum 5 con 2 nodos de 4 H100 cada uno, usando FSDP y Ulysses sequence parallelism con grado 2. El código de entrenamiento pertenece al árbol `mopdRL` (commit f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4, paquete bsc-olmo-base-opd-2026-10-26). No se menciona RLHF ni DPO en la información disponible; el proceso es exclusivamente SFT por destilación.

## Capacidades

- Generación de texto y razonamiento matemático de competición, con trazas de razonamiento explícitas delimitadas por etiquetas think.
- Resolución de problemas tipo AIME y HMMT, con formato de respuesta en bloque boxed.
- Razonamiento multi-paso encadenado dentro de la ventana de 32.768 tokens.
- Capacidad de continuar el estilo de razonamiento del profesor (Olmo-3.1-32B-Think) gracias a la destilación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: sí, mediante etiquetas think y cierre de razonamiento antes de la respuesta final.
- Visión y audio: no disponible.

## Casos de uso

- Evaluación de destilación de razonamiento: usar el modelo como referencia para medir cuánto razonamiento matemático de un profesor de 32B se transfiere a un alumno de 7B con 12.544 muestras, comparando curvas de precisión en AIME y HMMT.
- Generación de soluciones paso a paso para problemas de matemáticas de competición: el modelo produce trazas con etiquetas think y respuesta enmarcada, lo que facilita el parseo automático en pipelines de corrección.
- Investigación en formatos de razonamiento: analizar la tasa de cumplimiento del formato (cierre único de think, bloque boxed) en distintos prompts y temperaturas, dado que el entrenamiento impuso esas restricciones.
- Fine-tuning posterior con RL: el checkpoint puede servir como inicialización para experimentos de RL sobre matemáticas, al estar ya alineado con el formato de respuesta esperado.
- Benchmarking de robustez ante contaminación: al estar descontaminado contra AIME 2025/2026 y HMMT Feb 2025, es útil para estudiar generalización en problemas matemáticos no vistos.
- Reproducción de experimentos de SFT a escala media: el autor documenta hiperparámetros, hardware y brazo de datos, lo que permite replicar el entrenamiento en clústeres con 8 H100.
- Estudio de eficiencia de datos: comparar el paso 490 (época 10 de 15) con checkpoints anteriores o posteriores para analizar saturación o sobreajuste en la destilación.

## Benchmarks y rendimiento

Evaluación mean@8 con temperatura 0.6, top_p 0.95, prompt de 768 tokens y respuesta de 32.768 tokens, scorer math_verify, plantilla de chat del alumno, ejecutada en NVIDIA B200 con float16.

| Benchmark | mean@8 (%) |
|---|---|
| AIME 2025 | 42.50 |
| AIME 2026 | 46.67 |
| HMMT Feb 2025 | 27.92 |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16/BF16: en torno a 14-15 GB solo para pesos, más overhead de activaciones y caché KV para contexto de 32.768 tokens; se recomienda al menos 24-32 GB para contexto completo.
- GPU recomendadas: H100 (usada en entrenamiento), B200 (usada en evaluación), A100 40/80 GB para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización a 8 bits o menor y contexto reducido; en float16 completo puede quedar justo con contexto largo.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; el formato nativo es safetensors con plantilla de chat incluida.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AIME 2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (paso 490) | 7.298 M | 32.768 | 42.50 (mean@8) | Apache 2.0 | Hugging Face, 6 descargas |
| Olmo-3-1025-7B (base) | ~7.300 M | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face |
| Olmo-3.1-32B-Think (profesor) | ~32.000 M | no disponible | no disponible | no disponible | Hugging Face (AllenAI) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 490 de 15 épocas): no es el modelo final del entrenamiento y puede presentar un rendimiento inferior al de checkpoints posteriores.
- Especializado en matemáticas: el ajuste SFT sobre OpenThoughts3 puede degradar capacidades generales del modelo base en otras tareas.
- Riesgo de alucinación en razonamientos matemáticos: aunque el formato está forzado, las trazas pueden contener pasos incorrectos que conduzcan a respuestas erróneas.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe; el entrenamiento se centró en prompts matemáticos.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo, toxicidad o seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de destilación pueden tener condiciones adicionales no detalladas en la model card.
- Sin pipeline declarado ni métricas de latencia/throughput: requiere validación propia antes de usarlo en producción.
- Muy pocas descargas (6) y sin likes: escasa validación comunitaria; conviene verificar los hashes SHA256 publicados antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhseo2/sft_olmo3base7b_olmo31think_ot3_p6272x2-step490
- Modelo base: https://huggingface.co/mhseo2/Olmo-3-1025-7B-opd
- Modelo profesor (referencia en la model card): https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Conjunto de prompts (referencia en la model card): https://huggingface.co/datasets/allenai/OpenThoughts3
- Código de entrenamiento: árbol `mopdRL`, commit f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4 (no se proporciona URL directa en la información disponible).
