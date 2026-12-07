# Holycit7/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es una versión cuantizada en FP8 del modelo Qwen4-35B-A3B, publicado por el usuario Holycit7 en Hugging Face. Se trata de un modelo de lenguaje causal con codificador de visión, desarrollado originalmente por el equipo Qwen (Alibaba), que combina una arquitectura híbrida de atención lineal y atención dispersa con un diseño de mezcla de expertos (MoE). El repositorio contiene únicamente los pesos cuantizados y los ficheros de configuración en formato Transformers, no el modelo original.

El modelo base activa solo 3.000 millones de parámetros de un total de 35.000 millones (más 20.000 millones de embeddings n-gram y 2.000 millones de MTP), lo que lo hace especialmente adecuado para inferencia eficiente en entornos autoalojados. Su ventana de contexto nativa alcanza 1.048.576 tokens, gracias a una arquitectura que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas.

La relevancia de esta ficha radica en que se trata de una cuantización comunitaria (0 descargas, 1 like en el momento de la consulta) de un modelo de frontera orientado a tareas agénticas de largo horizonte, codificación visual y creativa, y flujos de trabajo profesionales. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 56.823.261.843 (según safetensors); 35B en el LM + 20B en embeddings n-gram + 2B en MTP |
| Parametros activos | 3B activados (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (esta versión); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida compuesta por 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256, dimensión de RoPE 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding).

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, embeddings n-gram de 10 millones de entradas (bigramas/trigramas en la capa 2) y una capa MTP entrenada con múltiples pasos. El modelo ha pasado por preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La innovación principal es la combinación de atención lineal y dispersa que reduce la caché y acelera la inferencia en secuencias largas, junto con los embeddings n-gram que mejoran la calidad sin coste adicional de cómputo o memoria.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Codificación y desarrollo de software, incluyendo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Soporte de tool calling y function calling para integración con APIs y herramientas externas.
- Capacidades agénticas multi-paso para tareas sostenidas de larga duración.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamientos más concisos por ronda.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de la conversación sin truncamientos.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores.
- Desarrollo frontend y creativo: adecuado para generar interfaces, modelado 3D y prototipos de videojuegos con herramientas profesionales, gracias a sus capacidades de codificación visual.
- Agentes autónomos de largo horizonte: puede ejecutar tareas sostenidas de múltiples pasos con pocas rondas de interacción, reduciendo el coste total de finalización.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto de un millón de tokens, puede procesar informes, planos o capturas junto con texto largo.
- Asistente de conocimiento profesional: orientado a flujos de trabajo de industrias y profesiones, puede servir como asistente de trabajo con conocimiento profundo y entrega sostenida de tareas.
- Despliegue autoalojado eficiente: al activar solo 3B parámetros y estar cuantizado en FP8, es viable en infraestructura propia con GPUs de gama alta, reduciendo costes frente a modelos densos equivalentes.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) que cita puntuaciones de Artificial Analysis y del leaderboard de Mercor para Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos; con cuantizaciones adicionales no especificadas podría reducirse.
- GPU recomendadas: para FP8 se recomiendan GPUs con soporte nativo de FP8, como H100, H200 o A100 (con conversión). Para despliegues en FP8 en consumer GPU se requiere una RTX 4090 (24 GB) en configuraciones multi-GPU o cuantizaciones más agresivas no documentadas.
- Cabe en consumer GPU: no en una sola GPU de 24 GB con FP8 completo; sí en configuraciones multi-GPU o con cuantizaciones adicionales no especificadas.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed; también compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 | 56,8B (35B LM + 20B n-gram + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face (cuantización comunitaria) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | API oficial Qwen Cloud |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks numéricos ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- Cuantización comunitaria: al ser una versión FP8 publicada por un usuario independiente (Holycit7) y no por el equipo oficial de Qwen, puede presentar diferencias de calidad frente al modelo base original.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la model card.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto nativo es de 1.048.576 tokens, pero no se documenta el rendimiento en el límite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveat para producción: la model card recomienda encarecidamente usar SGLang, vLLM o TokenSpeed para cargas de alta concurrencia, y advierte que la eficiencia varía significativamente entre frameworks.
- El repositorio tiene 0 descargas y 1 like, lo que indica que es una publicación reciente y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Holycit7/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Overview Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
