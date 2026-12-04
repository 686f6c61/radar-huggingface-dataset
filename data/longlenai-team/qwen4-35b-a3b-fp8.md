# longlenai-team/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es una versión cuantizada en FP8 del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje causal con codificador de visión, construido sobre una arquitectura híbrida que combina atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con una capa Mixture of Experts de 256 expertos. El modelo activa aproximadamente 3.000 millones de parámetros por token, lo que lo hace muy eficiente en inferencia pese a su tamaño total.

La relevancia de esta versión FP8 radica en que reduce el peso del repositorio a unos 60 GB, facilitando el despliegue en infraestructuras con memoria limitada y mejorando el throughput en motores de servicio como vLLM, SGLang o TokenSpeed. El modelo soporta de forma nativa un contexto de 1.048.576 tokens, lo que lo posiciona para aplicaciones agénticas de largo horizonte y flujos de trabajo profesionales que requieren ventanas de contexto extensas.

Esta ficha describe la versión cuantizada publicada por longlenai-team, que mantiene la licencia Apache 2.0 del modelo base y está pensada para inferencia en producción con transformers y motores dedicados. La model card original está en inglés y no proporciona datos de benchmarks numéricos en texto, solo una imagen de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE con Gated Residual |
| Parametros totales | 56.823.261.843 (según safetensors); 35B en el LM + 20B de n-gram embedding + 2B de MTP |
| Parametros activos | 3B activados por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (esta versión); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas con un patrón repetido 10 veces: tres bloques de Gated DeltaNet seguidas de un bloque de Qwen Sparse Attention, cada uno seguido de una capa MoE. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256 y un presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos, activando 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incorpora además Gated Residual con 4 ramas y rango de cuello de botella 256, n-gram embeddings de 10 millones de bigramas/trigramas en la capa 2, y una capa MTP (Multi-Token Prediction) entrenada con múltiples pasos.

El modelo se ha sometido a preentrenamiento y postentrenamiento, e incluye un codificador de visión que lo convierte en un modelo image-text-to-text. La arquitectura está optimizada para eficiencia en secuencias largas: la atención lineal reduce la huella de caché y acelera la inferencia, mientras que los n-gram embeddings mejoran la calidad sin coste adicional de cómputo o memoria. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Comprensión de imágenes y texto (pipeline image-text-to-text), incluyendo gráficos y documentos visuales.
- Generación de código, con especial énfasis en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, orientado a agentes y razonamiento multi-paso.
- Capacidades agénticas de largo horizonte para tareas sostenidas y entrega de trabajo prolongada.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por nivel de esfuerzo.
- Capacidades multilingües: no se detallan los idiomas soportados en la información disponible.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de trabajo sostenidas durante muchas interacciones gracias a su contexto nativo de 1.048.576 tokens, adecuado para flujos de trabajo profesionales que requieren memoria prolongada.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto extenso y tool calling para consultar sistemas internos, reduciendo rondas de interacción gracias a su eficiencia de tokens.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generación de frontend, revisión de código y tareas de desarrollo asistido.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, gráficos y documentos visuales junto con texto largo en una misma ventana.
- Automatización de flujos de trabajo de conocimiento: con benchmarks propios como Work360 y AutomationBench-AA, está orientado a tareas industriales y profesionales que requieren razonamiento multi-paso.
- Despliegue self-hosted eficiente: la versión FP8 y su arquitectura de atención lineal permiten servir el modelo en infraestructura propia con menor huella de memoria y mayor throughput en vLLM, SGLang o TokenSpeed.
- Investigación en agentes y evaluación de modelos: su contexto masivo y su soporte de MTP lo hacen útil para experimentos de razonamiento prolongado y decodificación especulativa.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) con referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no se proporcionan los valores numéricos en texto en la información disponible. Por tanto, no se presentan cifras concretas.

No se han publicado resultados de benchmarks en texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 60,2 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos en FP8; con cuantizaciones adicionales (GGUF, AWQ, etc.) podría reducirse, pero no se detallan en la información disponible.
- GPU recomendadas: para FP8 se requieren GPU con soporte de FP8, como H100, H200 o B200; en A100 sería necesario convertir o usar variantes compatibles.
- Cabe en consumer GPU: no en FP8 completo; serían necesarias cuantizaciones más agresivas no documentadas aquí. Una RTX 4090 con 24 GB no puede cargar los 60 GB del repositorio.
- Opciones de despliegue: transformers, vLLM, SGLang, TokenSpeed; la model card recomienda motores dedicados para producción y alto throughput.
- Latencia y throughput estimados: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos numéricos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo base Qwen4-35B-A3B es la alternativa directa sin cuantizar, y esta versión FP8 se posiciona frente a otras cuantizaciones del mismo modelo base en términos de compatibilidad con motores de servicio.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (este) | 56,8B (safetensors) | 3B | 1.048.576 | Apache 2.0 | safetensors FP8 |
| Qwen4-35B-A3B (base) | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | no disponible |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como modelo entrenado con datos web, es previsible que herede sesgos, pero no hay datos concretos.
- Riesgo de alucinación: no se cuantifica en la model card; debe evaluarse en el dominio de aplicación antes de producción.
- Limitaciones de contexto o idioma: el contexto es de 1.048.576 tokens, pero no se especifican los idiomas soportados ni su calidad relativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de los artefactos derivados.
- Caveat de producción: al ser una cuantización FP8, puede haber degradación de calidad respecto al modelo base; no se documenta la pérdida exacta. Además, el repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria disponible.
- La model card está en inglés y no incluye valores numéricos de benchmarks en texto, solo una imagen, lo que dificulta la verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/longlenai-team/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
