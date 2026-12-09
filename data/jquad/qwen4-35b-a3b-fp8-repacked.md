# jquad/Qwen4-35B-A3B-FP8-repacked

## Resumen

Qwen4-35B-A3B-FP8-repacked es una copia reempaquetada del modelo Qwen4-35B-A3B-FP8 publicado por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje causal con codificador de visión, cuantizado en FP8, que combina una arquitectura híbrida de atención lineal y atención dispersa con un mezclador de expertos (MoE) de 256 expertos. Según la model card, el modelo tiene 35.000 millones de parámetros con 3.000 millones activos por token, más 20.000 millones de parámetros en embeddings n-gram y 2.000 millones adicionales en el módulo de predicción multi-token (MTP).

El reempaquetado de jquad no modifica los pesos: únicamente divide los safetensors en fragmentos de aproximadamente 1,9 GB para facilitar el almacenamiento, la transferencia y la subida. El repositorio sincroniza con el commit `96ea0a8503` del modelo original (8 de diciembre de 2026), que incluye pesos MTP actualizados.

La relevancia de este modelo radica en su contexto nativo de 1.048.576 tokens, su enfoque en tareas agénticas de largo horizonte y su eficiencia de inferencia gracias a la atención lineal Gated DeltaNet combinada con atención dispersa. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 35B en el LM + 20B en embeddings n-gram + 2B en MTP (56.823.261.843 según safetensors) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (el repositorio es una versión cuantizada FP8 del modelo original) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (fragmentados en shards de ~1,9 GB) |

## Arquitectura y entrenamiento

La arquitectura Qwen4 combina capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) y capas de Qwen Sparse Attention (16 cabezas para Q, 2 para KV, dimensión 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de consulta y 1 compartida, presupuesto de 512 bloques o 2048 tokens). El layout es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas en total, dimensión oculta de 2048 y embedding de tokens de 248.320 (con padding).

El MoE tiene 256 expertos con 8 enrutados más 1 compartido activados por token, y dimensión intermedia de experto de 512. Incorpora además un módulo de residual con compuerta de 4 ramas y rango de cuello de botella 256, embeddings n-gram de 10 millones de bigramas/trigramas en la capa 2, y un módulo MTP de 1 capa entrenado con múltiples pasos para acelerar la generación. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, pero indica que el modelo pasó por preentrenamiento y postentrenamiento. No se especifica si se usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con énfasis en tareas agénticas sostenidas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador de visión.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling (compatible con vLLM, SGLang, TokenSpeed y Transformers).
- Capacidades agénticas multi-paso con contexto de hasta 1M de tokens.
- Modo de razonamiento con niveles de esfuerzo (thinking) y etiquetas think, según la model card.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno muy largas gracias a su ventana de 1M de tokens, manteniendo el contexto de toda la interacción sin truncamientos.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- Agentes autónomos de largo horizonte: tareas que requieren decenas o cientos de pasos, como investigación web, gestión de incidencias o automatización de flujos de trabajo, se benefician de la eficiencia de caché de la atención lineal.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto largo, puede procesar informes, contratos o manuales con gráficos y tablas en una sola pasada.
- Desarrollo frontend y creativo: generación de interfaces, componentes y prototipos 3D o de videojuegos, con soporte para herramientas profesionales.
- Asistente de conocimiento profesional: la model card menciona Work360 como benchmark interno de flujos industriales y profesionales, lo que sugiere uso en tareas de conocimiento especializado.
- Procesamiento de vídeo o imágenes en lote: el pipeline image-text-to-text permite descripción, extracción de información y respuesta a preguntas sobre imágenes.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el repositorio ocupa 62,1 GB, por lo que se necesitan al menos 64 GB de VRAM para cargar los pesos completos en FP8.
- GPU recomendadas: H100 (80 GB), A100 (80 GB), o múltiples GPU con agregación de memoria. Para el modelo completo en FP8 se requiere una GPU de 80 GB o dos de 48 GB.
- Cabe en GPU de consumo: no en una sola unidad; se necesitarían varias RTX 4090 (24 GB) o RTX 5090 para repartir los pesos, o bien cuantizaciones adicionales no incluidas en este repositorio.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput: no disponibles. El módulo MTP actualizado (commit del 7 de diciembre de 2026) está diseñado para mejorar la velocidad de generación, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-repacked | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (original) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | No disponible | No disponible | No disponible | API / blog de Qwen |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. El modelo original y el reempaquetado comparten pesos y arquitectura; la única diferencia es la fragmentación de los safetensors.

## Limitaciones y advertencias

- El repositorio es una copia reempaquetada no oficial; la responsabilidad del mantenimiento recae en jquad, no en el equipo Qwen.
- Los pesos están en FP8, lo que puede introducir una ligera pérdida de calidad frente a la versión en precisión completa, aunque la model card no cuantifica esta diferencia.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fiabilidad factual en la información disponible.
- La lista de idiomas soportados no está disponible, lo que impide garantizar un rendimiento multilingüe uniforme.
- El contexto de 1M de tokens puede degradar la calidad en los extremos de la ventana; no se han publicado evaluaciones de rendimiento por posición.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original y de los componentes de visión.
- El tamaño del repositorio (62,1 GB) y los requisitos de VRAM limitan su despliegue a infraestructura con GPU de alta capacidad.

## Enlaces

- Repositorio del reempaquetado: https://huggingface.co/jquad/Qwen4-35B-A3B-FP8-repacked
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit de sincronización: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/commit/96ea0a8503
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Leaderboard de APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Artificial Analysis: https://artificialanalysis.ai/
