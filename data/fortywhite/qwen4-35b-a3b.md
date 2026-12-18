# fortywhite/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en el Hub de Hugging Face bajo el identificador `fortywhite/Qwen4-35B-A3B`, con licencia Apache 2.0 y pipeline `image-text-to-text`. La model card lo presenta como parte de la serie abierta Qwen4, construida sobre la arquitectura homónima que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos con 8 enrutados y 1 compartido activos por token.

El modelo declara 35.000 millones de parámetros totales con 3.000 millones activos, más 20.000 millones adicionales en un módulo de embeddings de n-gramas y 2.000 millones en un módulo de predicción multi-token (MTP). El contexto nativo declarado es de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo orientados a tareas agénticas de largo horizonte. Los metadatos del Hub indican 56.823.261.843 parámetros totales en los pesos y un repositorio de 113,7 GB.

Su relevancia actual radica en la combinación de eficiencia computacional (solo 3B de parámetros activos por token) con un contexto de un millón de tokens, algo poco habitual en modelos abiertos de este rango de tamaño. La model card menciona además mejoras en eficiencia de tokens en modo de razonamiento y capacidades reforzadas para desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 35B (más 20B de n-gram embedding y 2B de MTP); 56.823.261.843 según metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un híbrido de 40 capas con un layout de 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La atención lineal Gated DeltaNet emplea 32 cabezas para V y 16 para QK con dimensión de cabeza 128; la atención dispersa Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimensión de cabeza 256, dimensión de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos con 8 enrutados y 1 compartido activos, con dimensión intermedia de experto 512. La dimensión oculta es 2048 y el vocabulario es de 248.320 tokens (con padding). El módulo de embeddings de n-gramas añade 10 millones de bigramas y trigramas en la capa 2, y el módulo MTP consta de 1 capa entrenada con múltiples pasos. La residua con compuerta (Gated Residual) tiene 4 ramas y rango de cuello de botella 256.

El proceso de entrenamiento declarado es pre-entrenamiento más post-entrenamiento, sin detalle público sobre número de tokens, composición del dataset ni uso de RLHF o DPO. La model card menciona que el módulo MTP se actualizó el 2026/12/07 para mejorar la velocidad de generación sin modificar los pesos del modelo principal. La innovación técnica destacada es el diseño híbrido de atención que reduce la huella de caché y acelera la inferencia en secuencias largas, habilitando el contexto de un millón de tokens de forma nativa, junto con los embeddings de n-gramas que mejoran la calidad sin coste extra de cómputo ni memoria.

## Capacidades

- Generación de texto y razonamiento, con niveles de esfuerzo de razonamiento diferenciados según la model card.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con un vision encoder integrado.
- Capacidades agénticas de largo horizonte: la model card destaca mejoras en tareas que requieren entrega sostenida de tareas de trabajo profesional.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens en modo de razonamiento: menos rondas de interacción y razonamiento más conciso.
- Compatibilidad con frameworks de servicio: Transformers, vLLM, SGLang y TokenSpeed.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el contexto nativo de 1.048.576 tokens permite gestionar conversaciones multi-turno muy largas con historial completo sin truncamiento, manteniendo coherencia en sesiones extensas.
- Generación de código en producción: puede integrarse en pipelines de CI/CD y entornos de desarrollo con herramientas profesionales, dado su enfoque declarado en frontend, modelado 3D y videojuegos.
- Agentes autónomos de largo horizonte: la arquitectura está optimizada para tareas agénticas sostenidas, con presupuesto de atención dispersa de 2048 tokens que controla el coste en contextos largos.
- Análisis de documentos extensos: con un millón de tokens de contexto, es adecuado para procesar manuales, contratos o bases de código completas en una sola pasada.
- Comprensión de imágenes y documentos escaneados: el vision encoder permite extraer información de capturas, diagramas o documentos visuales junto con texto.
- Despliegue autoalojado con coste controlado: al activar solo 3B de parámetros por token, es viable en infraestructura propia con vLLM o SGLang para cargas de producción de alto rendimiento.
- Asistente de productividad profesional: orientado a flujos de trabajo de conocimiento con entregas sostenidas, según la model card.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el repositorio de pesos ocupa 113,7 GB en safetensors, lo que implica que en precisión completa se requiere hardware de varios aceleradores; con cuantización a 4 bits el peso base de 35B rondaría los 18-20 GB, pero no hay datos confirmados.
- GPU recomendadas: no disponible en la información proporcionada. La model card recomienda SGLang, vLLM y TokenSpeed para producción, lo que sugiere despliegue en GPUs de centro de datos (A100, H100) aunque no se especifica.
- Cabe en consumer GPU: no disponible; con 3B de parámetros activos y cuantización agresiva podría ser viable en GPUs de consumo de gama alta, pero no hay confirmación.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed; también está disponible como servicio gestionado en Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B | 1.048.576 | Apache 2.0 | Hub de Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud / blog Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

La model card menciona Qwen4-Max como el modelo insignia de la serie Qwen4, ultra-disperso y orientado a aplicaciones agénticas de largo horizonte, y Qwen3.8-Flash-Next como un modelo previo de la familia. No se dispone de datos de parámetros, contexto ni licencia de esos modelos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como modelo de lenguaje generativo, existe riesgo inherente de alucinación, especialmente en tareas de razonamiento largo.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto es de 1.048.576 tokens nativos, pero no se documenta el rendimiento efectivo en el extremo de esa ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del servicio Qwen Cloud si se usa la API gestionada.
- Caveats para producción: la model card advierte que la eficiencia de inferencia y el throughput varían significativamente entre frameworks y recomienda usar las versiones más recientes de SGLang, vLLM o TokenSpeed. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor (`fortywhite`) no es el equipo oficial de Qwen, por lo que conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El módulo MTP se actualizó el 2026/12/07; la model card indica que los pesos principales no cambian y la calidad de salida no debería verse afectada, pero es un cambio reciente.

## Enlaces

- Hugging Face: https://huggingface.co/fortywhite/Qwen4-35B-A3B
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
