# Luminous-Labs/Vexis-Sigma-train

## Resumen

Vexis-Sigma-train es un repositorio publicado por Luminous-Labs en Hugging Face cuyo contenido corresponde, según su model card, a los pesos y ficheros de configuración de un modelo multimodal de tipo image-text-to-text basado en la arquitectura Qwen4. El modelo se presenta como Qwen4-35B-A3B: un modelo de lenguaje causal con codificador de visión, 35 000 millones de parámetros totales y 3000 millones activados por token, lo que lo sitúa en la categoría de modelos de mezcla de expertos (MoE) dispersos.

La relevancia técnica del modelo reside en su arquitectura híbrida de atención lineal y atención dispersa, que reduce el coste de caché y permite una ventana de contexto nativa de 1 048 576 tokens. Incorpora además embeddings de n-gramas (bigramas y trigramas en la capa 2) y un módulo de predicción multi-token (MTP) de una capa, orientado a acelerar la generación sin alterar los pesos principales.

El repositorio tiene un tamaño de 23 GB, licencia Apache 2.0 y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. No se han publicado métricas de descargas ni de valoración, y la información sobre idiomas soportados no está disponible en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 35B (más 20B de embeddings de n-gramas y 2B del módulo MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1 048 576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers; repositorio de 23 GB) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de 40 capas con dimensión oculta de 2048 y un patrón de disposición que repite 10 veces el bloque compuesto por tres capas de Gated DeltaNet seguidas de una capa de Qwen Sparse Attention, cada una acompañada de su bloque MoE. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La atención dispersa usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atención es de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 enrutados más 1 compartido activados por token y dimensión intermedia de experto de 512. El modelo incorpora además un residual con puertas de 4 ramas y rango de cuello de botella 256, un vocabulario de 248 320 tokens (con padding) y un módulo MTP de una capa entrenado con múltiples pasos. Según la model card, el módulo MTP se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin modificar los pesos principales. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general en un modelo causal con codificador de visión.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), incluyendo tareas de gráficos y documentos visuales.
- Razonamiento de largo horizonte orientado a agentes, con soporte declarado para flujos de trabajo multi-paso sostenidos.
- Generación de código, con énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Modo de pensamiento (thinking) con niveles de esfuerzo diferenciados y razonamiento más conciso por ronda.
- Eficiencia de tokens mejorada: menos rondas de interacción y menor coste por tarea completada.
- Compatibilidad con motores de servicio de producción (vLLM, SGLang, TokenSpeed) y con la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la model card menciona herramientas integradas oficiales en el servicio en la nube.

## Casos de uso

- Agentes de largo horizonte: el modelo puede mantener una tarea de trabajo durante muchas interacciones gracias a su ventana de 1 048 576 tokens y a su arquitectura de caché reducida, adecuada para asistentes que acumulan historial extenso sin degradación de coste.
- Análisis de documentos extensos con imágenes: informes, planos o capturas de pantalla combinados con texto largo se procesan en una sola pasada, lo que resulta útil en auditoría documental y extracción de datos.
- Desarrollo frontend asistido: la model card destaca capacidades de código para entregables visuales y creativos, por lo que encaja en pipelines de generación de interfaces y revisión de código con contexto de repositorio amplio.
- Automatización de flujos de trabajo profesionales: el benchmark interno Work360 apunta a evaluación en flujos industriales y profesionales, lo que sugiere uso en automatización de tareas administrativas y de conocimiento.
- Despliegue autoalojado en producción: con 3B parámetros activos y compatibilidad con SGLang, vLLM y TokenSpeed, es viable servirlo en infraestructura propia con throughput alto y coste controlado.
- Asistencia multimodal en atención al cliente: conversaciones multi-turno con capturas o imágenes adjuntas, aprovechando el codificador de visión y el contexto largo para mantener el hilo completo.
- Modelado 3D y desarrollo de juegos: la model card menciona soporte para software y herramientas profesionales en estos dominios, útil para generación de scripts y assets asistidos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numéricos en texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (fuente: Mercor) y Work360 (benchmark interno). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 35B parámetros totales, los pesos en precisión completa superan los 70 GB; el repositorio de 23 GB sugiere pesos ya cuantizados o en un formato compacto, pero no se especifica el esquema.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 35B con 3B activos requiere al menos una GPU con 24-48 GB de VRAM para pesos en baja precisión, aunque esta estimación no está confirmada en la información proporcionada.
- Cabe en GPU de consumo: no confirmado. La activación de solo 3B parámetros reduce el coste de cómputo, pero el peso total de 35B condiciona la memoria necesaria.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed y la API gestionada Qwen Cloud.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vexis-Sigma-train (Qwen4-35B-A3B) | 35B / 3B | 1 048 576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio pertenece a Luminous-Labs pero la model card describe el modelo como Qwen4-35B-A3B; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- No se detallan los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- No se especifican los datos de entrenamiento ni si se aplicaron técnicas de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y riesgo de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el comportamiento del modelo.
- El contexto nativo de 1 048 576 tokens es elevado; aun así, la calidad en ventanas extremas no está cuantificada en la información disponible.
- Los benchmarks se presentan solo como imagen sin valores numéricos, lo que impide verificar los resultados de forma independiente.
- El módulo MTP se actualizó tras la publicación inicial; deben usarse versiones recientes de los frameworks para evitar incompatibilidades.

## Enlaces

- Hugging Face: https://huggingface.co/Luminous-Labs/Vexis-Sigma-train
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
