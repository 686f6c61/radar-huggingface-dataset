# Elena1868/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es la versión cuantizada en FP8 del modelo Qwen4-35B-A3B, publicado en el Hub de Hugging Face por el usuario Elena1868 bajo licencia Apache 2.0. Se trata de una adaptación de pesos del modelo base Qwen/Qwen4-35B-A3B en formato Transformers, orientada a facilitar el despliegue en plataformas de inferencia compatibles con FP8 como vLLM, SGLang o TokenSpeed. El pipeline declarado es image-text-to-text, por lo que el modelo incorpora codificador de visión y admite entradas multimodales.

El modelo base pertenece a la serie Qwen4 de Qwen, una arquitectura híbrida que combina atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con una mezcla de expertos (MoE) de 256 expertos y 8 activados más uno compartido. El LM declara 35.000 millones de parámetros con unos 3.000 millones activados, más 20.000 millones correspondientes a embeddings n-gram y 2.000 millones de un módulo de Multi-Token Prediction (MTP). La longitud de contexto nativa es de 1.048.576 tokens.

La relevancia de esta ficha radica en que se trata de una cuantización FP8 de un modelo de nueva generación orientado a aplicaciones agénticas de larga duración, con ventana de contexto de un millón de tokens y eficiencia de caché mejorada por la atención lineal. No obstante, el repositorio acaba de crearse (0 descargas, 0 likes) y no incluye datos propios de benchmarks ni información sobre idiomas soportados en sus metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Qwen Sparse Attention + MoE; MTP de 1 capa |
| Parámetros totales | 35B (LM) + 20B embeddings n-gram + 2B MTP; metadatos del Hub: 56.823.261.843 |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | FP8 (esta versión); no disponible la lista completa de cuantizaciones del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina tres mecanismos principales. Primero, un bloque Gated DeltaNet de atención lineal con 32 cabezas lineales para V y 16 para QK, dimensión de cabeza 128, que reduce la huella de la caché KV en secuencias largas. Segundo, un módulo de Qwen Sparse Attention con 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y una clave compartida, con presupuesto de 512 bloques (2.048 tokens). Tercero, una mezcla de expertos de 256 expertos, 8 enrutados y 1 compartido, con dimensión intermedia de experto de 512.

El layout de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas en total y dimensión oculta 2048. Además incorpora embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) para mejorar la calidad sin coste adicional de cómputo o memoria; un residual con puerta de 4 ramas y rango de cuello de botella 256; y un módulo MTP de 1 capa entrenado en múltiples pasos. Los metadatos indican una etapa de pre-entrenamiento y post-entrenamiento, pero no se detallan los datos de entrenamiento, número de tokens, composición del dataset ni si se empleó RLHF o DPO. La model card menciona una actualización del 7 de diciembre de 2026 que actualiza el módulo MTP para mejorar la velocidad de generación sin cambiar los pesos principales.

## Capacidades

- Generación de texto y razonamiento en un modelo causal con ventana de 1.048.576 tokens.
- Procesamiento multimodal image-text-to-text gracias al Vision Encoder integrado.
- Codificación y agentes de larga duración: la model card incide en flujos agénticos sostenidos y tareas de conocimiento profesional.
- Desarrollo de código con foco en entregables visuales y creativos: frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Eficiencia de tokens: menor número de rondas de interacción y modo de razonamiento más conciso y con niveles de esfuerzo separados (según la model card).
- Módulo MTP para decodificación acelerada.
- Compatibilidad de endpoints y despliegue en vLLM, SGLang y TokenSpeed.

## Casos de uso

- Agentes de larga duración: tareas que requieren mantener estado durante cientos de miles de tokens, como análisis de documentación extensa o seguimiento de proyectos, aprovechando la ventana nativa de 1.048.576 tokens.
- Atención al cliente multimodal: el pipeline image-text-to-text permite recibir capturas o imágenes junto al texto en conversaciones multi-turno con contexto largo.
- Generación de código asistida por visión: el modelo puede analizar maquetas o capturas y producir código de frontend o componentes UI.
- Automatización de flujos profesionales: la model card menciona benchmarks orientados a productividad industrial y workflows de conocimiento, lo que sitúa el modelo en tareas de automatización documental y operativa.
- Desarrollo de herramientas 3D y juegos: por su soporte multimodal y las capacidades señaladas en la model card, puede integrarse en pipelines de creación de contenido visual.
- Despliegue en producción con FP8: al ser una versión cuantizada compatible con vLLM, SGLang y TokenSpeed, encaja en entornos con GPU Hopper o Blackwell donde FP8 reduce el coste por token frente al BF16.
- Investigación sobre arquitecturas híbridas: útil para estudios sobre atención lineal, atención dispersa, MoE y embeddings n-gram en modelos de código abierto.

## Benchmarks y rendimiento

La model card enlaza una imagen con resultados de benchmarks del modelo base, pero no presenta los valores numéricos en texto. Los benchmarks mencionados en las notas de la imagen son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. No se han publicado resultados numéricos en la información disponible para esta ficha.

| Benchmark | Resultado Qwen4-35B-A3B | Comparativa |
|---|---|---|
| Terminal Bench 4.1 | no disponible (solo imagen en la model card) | no disponible |
| FrontierCode-AA 2.0 | no disponible | no disponible |
| AA-Briefcase v1.1 | no disponible | no disponible |
| AutomationBench-AA | no disponible | no disponible |
| APEX-Agents v1.1 | no disponible | no disponible |
| Work360 | no disponible | no disponible |
| ChartoGraphy | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en safetensors FP8, por lo que se requiere del orden de 60-70 GB de VRAM solo para pesos, más margen para caché KV y activaciones. La ventana de 1M tokens necesitará memoria adicional según el framework y el tamaño de lote.
- GPU recomendadas: NVIDIA H100/H200 o B200 para FP8 nativo y contextos largos; A100 no soporta FP8 nativo y requeriría conversión a BF16/FP16, con un requisito superior (unos 120 GB para pesos en BF16).
- GPU de consumo: no cabe en GPUs de consumo de 24-32 GB por el tamaño de pesos FP8 (60,2 GB). Sería necesario recurrir a descarga en CPU o a cuantizaciones adicionales no disponibles en esta ficha.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed (mencionados en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (esta versión) | 35B + 20B embedding + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face Elena1868 |
| Qwen4-35B-A3B (base) | 35B + 20B embedding + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face Qwen |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks numéricos ni de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- No se han publicado datos sobre idiomas soportados en los metadatos; conviene verificar antes de usar el modelo en producción multilingüe.
- No hay benchmarks numéricos accesibles en texto; la evaluación depende de la imagen enlazada en la model card del modelo base, no de la versión FP8.
- Al ser una cuantización FP8, pueden aparecer degradaciones de calidad frente al modelo base en tareas sensibles; la model card no cuantifica la pérdida.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 29 de diciembre de 2026; no hay evidencia comunitaria de validación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- La ventana de 1M tokens no implica que el modelo mantenga calidad en todo el rango; el mecanismo de atención dispersa tiene un presupuesto de 512 bloques o 2.048 tokens.
- No se detalla la composición de los datos de entrenamiento, por lo que no pueden evaluarse sesgos específicos.
- El uso de FP8 requiere hardware compatible (Hopper/Blackwell o posterior) para obtener el rendimiento esperado; en otras arquitecturas la inferencia será más lenta o inviable.
- Riesgo de alucinación estándar en modelos generativos de gran tamaño; no se ha publicado ninguna evaluación específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elena1868/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Descripción de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Mercor APEX Agents (leaderboard citado): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
