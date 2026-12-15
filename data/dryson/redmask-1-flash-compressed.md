# dryson/redmask-1-flash-compressed

## Resumen

`dryson/redmask-1-flash-compressed` es un repositorio de pesos en formato Hugging Face Transformers publicado por el usuario `dryson` el 15 de diciembre de 2026, con licencia Apache 2.0 y pipeline declarado `image-text-to-text`. Los metadatos del Hub indican 9.971.592.048 parámetros en los pesos (aproximadamente 10.000 millones) y un tamaño de repositorio de 19,9 GB, lo que sugiere pesos almacenados en precisión reducida respecto al total de parámetros del modelo de referencia.

La model card incluida en el repositorio describe **Qwen4-35B-A3B**, un modelo causal de lenguaje con codificador de visión de la familia Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos por token (más 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en el módulo MTP). La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa MoE de 256 expertos, con una ventana de contexto nativa de 1.048.576 tokens.

El interés de este repositorio concreto radica en que parece ser una versión comprimida o recortada de los pesos de Qwen4-35B-A3B (el sufijo `compressed` y el recuento de parámetros de los metadatos, muy inferior a los 35B del modelo descrito, apuntan a una reducción de precisión o a un subconjunto), aunque el autor no documenta el procedimiento de compresión. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), capas MoE, embeddings n-gram y módulo MTP; codificador de visión para entrada image-text-to-text |
| Parametros totales | 35B según la model card de Qwen4-35B-A3B; 9.971.592.048 según los metadatos del Hub para este repositorio |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors; no se documenta el esquema de cuantización) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es un transformer causal con diseño híbrido de atención: 40 capas organizadas como 10 bloques de `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave/valor con dimensión 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. La dimensión oculta es 2048, el vocabulario de 248.320 tokens (con padding) y se añaden 10.000.000 de embeddings n-gram (bigramas y trigramas) en la capa 2, además de un módulo MTP de una capa entrenado con múltiples pasos para decodificación especulativa.

El modelo se ha entrenado en dos fases, preentrenamiento y postentrenamiento, según la model card. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La model card menciona que el módulo MTP se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin cambiar los pesos del modelo principal. Este repositorio concreto no documenta qué transformación se ha aplicado a los pesos originales para pasar de 35B a ~10B parámetros.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con niveles de esfuerzo separados, según la model card.
- Comprensión de imagen y texto, con pipeline `image-text-to-text` y codificador de visión integrado.
- Capacidades de agente de largo horizonte: la model card destaca mejoras en tareas sostenidas de varios pasos y en flujos de trabajo profesionales.
- Generación de código, con énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos.
- Razonamiento matemático y resolución de problemas: no se detalla de forma explícita, pero se infiere del perfil de la familia Qwen4.
- Soporte de tool calling y function calling: la model card menciona herramientas integradas en el servicio gestionado Qwen Cloud, pero no detalla el formato de llamada a herramientas en el modelo abierto.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Decodificación especulativa mediante el módulo MTP de una capa.
- Contexto extenso de hasta 1.048.576 tokens, con menor huella de caché gracias a la atención lineal.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener el historial completo de un cliente sin truncar y reducir la necesidad de resúmenes intermedios.
- Generación de código en producción: la combinación de tool calling y contexto largo permite integrarlo en pipelines de CI/CD para revisar diffs completos de repositorios, generar pruebas y aplicar parches con varias iteraciones de razonamiento.
- Agentes de largo horizonte para tareas de conocimiento: la model card lo orienta a flujos de trabajo profesionales sostenidos (investigación, redacción de informes, automatización de procesos), donde la ventana de 1M tokens y el modo thinking con niveles de esfuerzo permiten controlar el coste por tarea.
- Análisis de documentos extensos con imágenes: al ser un modelo image-text-to-text, puede procesar informes con gráficos, capturas de pantalla o diagramas junto con el texto, útil en auditoría documental y extracción de datos de PDF escaneados.
- Desarrollo frontend y prototipado visual: la model card destaca mejoras en código para entregables visuales y creativos, por lo que encaja en asistentes de IDE que generan componentes a partir de descripciones o capturas.
- Modelado 3D y desarrollo de videojuegos asistido: el modelo puede razonar sobre scripts y herramientas de software profesional, con la ventaja de un contexto largo para mantener el estado de un proyecto completo.
- Despliegue autoalojado con requisitos moderados: al activar solo 3B parámetros por token y almacenar los pesos en ~19,9 GB, es viable en infraestructura local con una o dos GPU de gama alta, a diferencia de modelos densos de 35B.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) en la que se citan Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, con notas sobre la fuente de cada puntuación (Artificial Analysis, Mercor, benchmark propio Work360). Sin embargo, los valores numéricos no están disponibles en el texto proporcionado, ya que solo aparecen en la imagen enlazada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del repositorio ocupan 19,9 GB, por lo que se necesita al menos ~20 GB de VRAM para cargarlos en memoria sin cuantización adicional. Con cuantización a 8 bits se podría reducir a ~10-12 GB, y a 4 bits a ~6-8 GB, aunque el repositorio no documenta esquemas de cuantización soportados.
- GPU recomendadas: para el modelo completo en precisión de almacenamiento, una RTX 4090 (24 GB) o una A6000 (48 GB) son suficientes; para producción con lotes grandes y contexto de 1M tokens, se recomiendan A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con los pesos tal cual, y en GPUs de 16 GB si se aplica cuantización adicional no documentada.
- Opciones de despliegue: la model card menciona compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, y recomienda SGLang, vLLM y TokenSpeed para producción. No se menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dryson/redmask-1-flash-compressed | 9,97B (metadatos Hub) | No disponible | 1.048.576 (según model card de Qwen4-35B-A3B) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (referencia) | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Qwen Cloud |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos mencionados en la model card, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada. El repositorio analizado parece ser una variante comprimida de Qwen4-35B-A3B, pero no se documenta la relación exacta entre ambos.

## Limitaciones y advertencias

- El repositorio no documenta el procedimiento de compresión aplicado a los pesos: se desconoce si la reducción de 35B a ~10B parámetros implica poda, cuantización agresiva o eliminación de componentes (por ejemplo, el codificador de visión o los embeddings n-gram), lo que afecta directamente a la fiabilidad en producción.
- La model card describe Qwen4-35B-A3B, no el modelo comprimido: las capacidades, benchmarks y requisitos declarados pueden no corresponder al artefacto real de este repositorio.
- No hay información sobre sesgos conocidos, riesgo de alucinación ni evaluación de seguridad del modelo comprimido.
- El campo de idiomas del Hub está vacío: no se puede confirmar el soporte multilingüe real.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un artefacto derivado sin documentación de linaje, conviene verificar la procedencia de los pesos antes de usarlo en producción.
- No hay descargas ni likes registrados, lo que sugiere que el repositorio no ha sido validado por la comunidad.
- El contexto de 1M tokens es una característica declarada de la arquitectura Qwen4, pero no se ha verificado en este repositorio concreto; además, el uso de contexto tan largo incrementa el consumo de memoria y la latencia.
- La model card menciona herramientas integradas solo en el servicio Qwen Cloud, no en el modelo abierto: no se debe asumir tool calling nativo sin verificar la configuración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dryson/redmask-1-flash-compressed
- Qwen Cloud (servicio gestionado mencionado): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard de APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
