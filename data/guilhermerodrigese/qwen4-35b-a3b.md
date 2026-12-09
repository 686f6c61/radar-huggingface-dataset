# Guilhermerodrigese/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el autor Guilhermerodrigese en Hugging Face bajo el identificador `Guilhermerodrigese/Qwen4-35B-A3B`. Según la model card, se trata de un modelo de la serie Qwen4 de arquitectura híbrida que combina atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) sobre una mezcla de expertos (MoE), con un total de 35B de parámetros y 3B activados por token, más 20B de embeddings n-gram y 2B del módulo MTP.

El modelo resuelve tareas de razonamiento de largo horizonte, agentes y generación multimodal (image-text-to-text), con una ventana de contexto nativa de 1.048.576 tokens. La arquitectura está optimizada para inferencia eficiente en secuencias largas, con reducción de la huella de caché y mayor velocidad de decodificación. Incluye un módulo de predicción multi-token (MTP) actualizado para acelerar la generación.

Es relevante ahora porque representa la llegada de la arquitectura Qwen4 a la comunidad open source, con licencia Apache 2.0 y compatibilidad con Transformers, vLLM, SGLang y TokenSpeed. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el peso real en safetensors (56.823.261.843 parámetros) difiere del recuento declarado en la model card, lo que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 56.823.261.843 (safetensors); la model card declara 35B + 20B n-gram + 2B MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) nativo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador de visión. El layout de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas en total, dimensión oculta de 2048 y embedding de tokens de 248.320 (con padding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones, un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, y un presupuesto de 512 bloques o 2048 tokens.

La MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Incluye un mecanismo de residual con compuerta de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria. El módulo MTP consta de 1 capa entrenada con múltiples pasos, actualizado el 2026/12/07 para acelerar la generación sin cambiar los pesos principales.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La model card menciona pre-entrenamiento y post-entrenamiento, y destaca mejoras en eficiencia de tokens y capacidades agénticas de largo horizonte.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, orientado a tareas de conocimiento y productividad.
- Generación y comprensión de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades multimodales image-text-to-text mediante codificador de visión.
- Razonamiento multi-paso y comportamiento agéntico sostenido en tareas largas.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda, con niveles de esfuerzo claramente separados.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Compatibilidad con tool calling y function calling a través de los frameworks de servicio (vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud con herramientas integradas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes autónomos de largo horizonte: el contexto de 1M tokens y la arquitectura de atención lineal permiten mantener el estado de tareas prolongadas con múltiples pasos e interacciones sin degradación severa de la caché.
- Asistente de productividad profesional: el modelo está entrenado para flujos de trabajo de conocimiento industrial y profesional (benchmark Work360), por lo que encaja en automatización de tareas de oficina y análisis documental extenso.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y refactorización, con despliegue en vLLM o SGLang.
- Desarrollo frontend y creativo: capacidades declaradas para frontend, modelado 3D y desarrollo de videojuegos con software profesional, útil en herramientas de generación de interfaces y assets.
- Procesamiento de documentos largos con visión: al ser image-text-to-text, puede extraer información de PDFs, capturas e imágenes junto con texto extenso en una sola ventana de 1M tokens.
- Automatización de atención al cliente multi-turno: la ventana de contexto larga y la eficiencia de tokens permiten gestionar conversaciones extensas con historial completo y menos rondas de aclaración.
- Análisis de repositorios completos: la ventana de 1M tokens permite ingerir bases de código grandes para búsqueda, explicación y generación de parches.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) y menciona las siguientes evaluaciones, pero no proporciona los valores numéricos en el texto disponible: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823.261.843 parámetros en safetensors y un repositorio de 113,7 GB, la inferencia en precisión completa requiere varios aceleradores; en cuantización de 4 bits podría estimarse en torno a 30-35 GB, pero es una estimación no confirmada.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio, se requieren GPUs de数据中心 (A100, H100, H200) o múltiples GPUs para servir el modelo sin cuantizar.
- ¿Cabe en GPU consumer? No disponible de forma confirmada; con cuantización agresiva podría ser posible en GPUs de 24-48 GB, pero no hay datos oficiales.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed y la API gestionada Qwen Cloud (modelo `qwen4-35b-a3b`).
- Latencia y throughput: no disponibles; la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma serie y Qwen3.8-Flash-Next como predecesor de la arquitectura, pero no incluye tablas comparativas con parámetros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio presenta 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-09), lo que sugiere que no ha sido validado por la comunidad.
- Existe una discrepancia entre los parámetros declarados en la model card (35B + 20B + 2B) y el recuento real de safetensors (56.823.261.843), que conviene verificar antes de usar el modelo en producción.
- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento, por lo que el comportamiento multilingüe es incierto.
- No se han publicado resultados numéricos de benchmarks en el texto disponible, solo referencias a evaluaciones en imagen.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una publicación de un autor individual bajo el nombre de la serie Qwen4, conviene confirmar la procedencia y los derechos de los pesos antes de un despliegue comercial.
- El contexto de 1M tokens, aunque nativo, puede implicar costes de memoria y latencia elevados en función del framework y del hardware.
- La model card está truncada en la información proporcionada, por lo que pueden faltar advertencias adicionales del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Guilhermerodrigese/Qwen4-35B-A3B
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
