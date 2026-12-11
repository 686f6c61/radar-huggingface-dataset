# hermitdave/Qwen4-35B-A3B-RCO-7.5bpw

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo Mixture-of-Experts (MoE) de la serie Qwen4, disenado para inferencia eficiente y aplicaciones agénticas de largo horizonte. El modelo combina 35.000 millones de parámetros en el language model (con 3.000 millones activados por token) más 20.000 millones en embeddings n-gram y 2.000 millones en un módulo MTP (Multi-Token Prediction), lo que resulta en 57.331.821.203 parámetros totales según los safetensors del repositorio.

La arquitectura Qwen4 introduce un híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), junto con embeddings n-gram de bigramas y trigramas en la capa 2. Esto permite una ventana de contexto nativa de 1.048.576 tokens con una huella de caché drásticamente reducida y una inferencia más rápida en secuencias largas. El modelo está orientado a tareas de productividad sostenida, agentes multi-paso y generación de código para entregables visuales y creativos.

Este repositorio concreto, publicado por el usuario hermitdave bajo el identificador `Qwen4-35B-A3B-RCO-7.5bpw`, es una cuantización de 4 bits (7,5 bits por peso según la nomenclatura del autor) del modelo original, empaquetada en formato safetensors y compatible con transformers, vLLM, SGLang y TokenSpeed. La licencia es Apache 2.0. Es relevante ahora porque permite desplegar un modelo de contexto de un millón de tokens y capacidades multimodales en infraestructura propia con requisitos de memoria reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention; MoE con 256 expertos; embeddings n-gram; módulo MTP |
| Parametros totales | 57.331.821.203 (35B language model + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | 4-bit (7,5 bpw en este repositorio); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas con un layout de `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE 64 y una estructura de indexer MQA con 4 cabezas de query y 1 cabeza de key compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el embedding de tokens es de 248.320 (con padding).

El componente MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido por token, con dimensión intermedia de experto de 512. Incorpora un Gated Residual con 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (10.000.000 de bigramas/trigramas en la capa 2) mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de 1 capa, entrenado con múltiples pasos, acelera la generación. El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el número de tokens ni la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento y niveles de esfuerzo configurables.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y entrega de resultados a lo largo de múltiples rondas de interacción.
- Soporte de tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Procesamiento de contextos de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda.
- Capacidades multilingües: no disponible en detalle.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 1.048.576 tokens, manteniendo coherencia en interacciones prolongadas sin truncar el contexto.
- Análisis de documentos extensos: procesamiento de contratos, informes o expedientes completos en una sola pasada, con razonamiento sobre el documento íntegro y extracción de conclusiones.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automatizada, con un coste de inferencia reducido al activar solo 3B parámetros por token.
- Agentes autónomos de productividad: ejecución de flujos de trabajo multi-paso (investigación, redacción, verificación) con entrega sostenida de resultados, aprovechando las capacidades agénticas de largo horizonte del modelo.
- Desarrollo frontend y creativo: generación de interfaces, componentes de UI y prototipos visuales a partir de descripciones o capturas de pantalla, gracias a su codificador de visión y capacidad de código.
- Asistente de investigación multimodal: análisis conjunto de texto e imágenes (gráficos, tablas, diagramas) en contextos de un millón de tokens para revisión de literatura o análisis de datos.
- Despliegue local autoalojado: al ser una cuantización de 4 bits compatible con vLLM, SGLang y TokenSpeed, permite servir el modelo en infraestructura propia con menor huella de memoria que el modelo original.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) pero no proporciona los valores numéricos en texto. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 58,1 GB en cuantización de 4 bits (7,5 bpw); se requiere al menos esa cantidad de memoria más overhead para KV cache y activaciones, por lo que se recomienda un mínimo de 64-80 GB de VRAM.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU para mayor throughput; el modelo original sin cuantizar requeriría sustancialmente más memoria.
- Cabe en consumer GPU: no en GPUs de consumo individuales de 24 GB (RTX 4090); podría requerir múltiples GPUs de consumo o configuraciones con offloading.
- Opciones de despliegue: transformers, vLLM, SGLang, TokenSpeed (recomendados para producción y alto throughput).
- Latencia y throughput estimados: no disponible; la arquitectura híbrida de atención lineal y dispersa reduce la huella de caché y acelera la inferencia en secuencias largas, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo) | 57,3B (35B LM + 20B n-gram + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | safetensors 4-bit |
| Qwen4-35B-A3B (original) | 57,3B | 3B | 1.048.576 | Apache 2.0 | safetensors |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento numérico de alternativas en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; los modelos de lenguaje pueden reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de fiabilidad factual en la información disponible.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 1.048.576 tokens, el rendimiento efectivo en contextos extremos puede degradarse; los idiomas soportados no están detallados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución con atribución; no obstante, esta es una cuantización de la comunidad (hermitdave) y no un artefacto oficial de Qwen, por lo que la calidad de la cuantización no está garantizada por el desarrollador original.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una publicación reciente sin validación comunitaria; se recomienda verificar la integridad de los pesos y la fidelidad de la cuantización antes de desplegar en producción.
- El modelo base requiere frameworks actualizados (vLLM, SGLang, TokenSpeed) para un rendimiento óptimo; versiones antiguas pueden no soportar la arquitectura Qwen4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-7.5bpw
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
