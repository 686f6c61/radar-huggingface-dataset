# dsq163/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es una versión cuantizada a FP8 del modelo Qwen4-35B-A3B, un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen y publicado en el Hub por el usuario dsq163. Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), y un Mixture of Experts (MoE) con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido. El modelo tiene 35.000 millones de parámetros en el lenguaje, con 3.000 millones activos, y añade 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo de Multi-Token Prediction (MTP).

La relevancia de esta ficha radica en dos aspectos: por un lado, la arquitectura Qwen4 está diseñada para contextos nativos de 1.048.576 tokens con un coste de caché drásticamente reducido; por otro, esta variante FP8 reduce el tamaño del repositorio a 60,2 GB, lo que facilita el despliegue en infraestructura propia con motores como vLLM, SGLang o TokenSpeed. El modelo está orientado a tareas agénticas de largo alcance y a la generación de código y contenido visual, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión y módulo MTP |
| Parametros totales | 35B en el lenguaje + 20B en embeddings n-gram + 2B en MTP (56.823.261.843 parámetros totales según metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza de 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimensión de cabeza de 256, dimensión de RoPE de 64 y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es de 2048, con un vocabulario de 248.320 tokens (con padding) y un embedding n-gram de 10.000.000 de bigramas y trigramas en la capa 2.

El MoE cuenta con 256 expertos de dimensión intermedia 512, activando 8 enrutados más 1 compartido. Incluye un Gated Residual de 4 ramas con rango de cuello de botella de 256. El módulo MTP tiene 1 capa entrenada con multi-steps; según la model card, se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin cambiar los pesos principales. El entrenamiento combina pre-entrenamiento y post-entrenamiento, aunque no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La arquitectura busca eficiencia en secuencias largas mediante la reducción del footprint de caché y la mejora de la calidad sin coste extra de cómputo o memoria gracias a los embeddings n-gram.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Comprensión de imágenes (pipeline image-text-to-text) mediante encoder de visión.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo alcance: ejecución sostenida de tareas multi-paso y uso de herramientas.
- Soporte de tool calling y function calling (implícito en el enfoque agéntico y en la mención a herramientas integradas en la API oficial).
- Modo de razonamiento con niveles de esfuerzo (thinking) y etiquetas think, con pensamiento más conciso y niveles mejor separados según la model card.
- Multilingüismo: no se detallan los idiomas soportados.
- Decodificación especulativa mediante el módulo MTP para acelerar la generación.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.048.576 tokens, manteniendo el historial completo sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- Agentes autónomos de largo horizonte: tareas que requieren múltiples rondas de interacción y uso de herramientas, como investigación web, automatización de flujos de trabajo o gestión de incidencias.
- Desarrollo frontend y creativo: generación de interfaces, componentes y prototipos visuales aprovechando la capacidad de visión y de código.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales técnicos con gráficos, donde el contexto largo y la visión permiten procesar el documento completo en una sola pasada.
- Asistente de conocimiento profesional: flujos de trabajo de conocimiento (Work360) como redacción técnica, análisis de datos o soporte a decisiones, con menor número de rondas de interacción.
- Despliegue local autoalojado: la variante FP8 de 60,2 GB permite servir el modelo en infraestructura propia con vLLM, SGLang o TokenSpeed para cargas de producción.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) que no es legible en el texto proporcionado. Los benchmarks mencionados en las notas al pie son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (Mercor leaderboard), Work360 (benchmark propio) y ChartoGraphy. No se han publicado los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 60,2 GB, por lo que se necesita al menos ~64 GB de VRAM para cargar los pesos completos en FP8; con cuantizaciones adicionales (no detalladas) el requisito sería menor.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, encajan GPUs de 80 GB como A100 o H100 para carga completa en FP8.
- Cabe en consumer GPU: no en una sola GPU de consumo de 24 GB con los pesos FP8 completos; requeriría cuantización adicional o reparto entre varias GPU.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto throughput). No se menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (este) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face (dsq163) |
| Qwen4-35B-A3B (base) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-Max | No disponible | No disponible | No disponible | Blog de Qwen |

No se dispone de datos de rendimiento numérico para comparar con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible.
- Riesgo de alucinación: no se cuantifica; como modelo generativo de lenguaje, es aplicable el riesgo habitual.
- Limitaciones de contexto o idioma: el contexto es de 1.048.576 tokens, pero los idiomas soportados no están especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveat de producción: la model card recomienda usar las versiones más recientes de los frameworks de inferencia, ya que la eficiencia y el throughput varían significativamente entre ellos.
- El repositorio es una cuantización de terceros (dsq163) del modelo base Qwen/Qwen4-35B-A3B; la calidad y compatibilidad dependen de la conversión FP8.
- El módulo MTP se actualizó el 7 de diciembre de 2026; según la model card, los pesos principales no cambiaron, pero conviene verificar la versión en producción.
- No se han publicado resultados numéricos de benchmarks en el texto disponible, solo referencias a gráficos e informes externos.

## Enlaces

- Hugging Face: https://huggingface.co/dsq163/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
