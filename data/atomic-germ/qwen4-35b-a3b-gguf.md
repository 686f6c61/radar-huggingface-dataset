# Atomic-Germ/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, publicado bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de tipo disperso, con 35.000 millones de parámetros en el modelo de lenguaje de los cuales solo se activan 3.000 millones por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones del módulo de predicción multi-token (MTP). El recuento total de parámetros almacenados en safetensors asciende a 56.376.690.560.

El modelo emplea una arquitectura híbrida que combina capas de atención lineal (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention), lo que le permite ofrecer una ventana de contexto nativa de 1.048.576 tokens con un coste de caché drásticamente reducido. Esta combinación está pensada para cargas de trabajo agénticas de largo horizonte, donde el modelo debe mantener el estado a lo largo de muchas interacciones y tareas encadenadas.

La relevancia de este lanzamiento radica en que traslada a la comunidad open source las técnicas de arquitectura y entrenamiento del modelo insignia Qwen4-Max, orientado a aplicaciones agénticas de larga duración. El repositorio analizado (Atomic-Germ/Qwen4-35B-A3B-GGUF) es una redistribución en formato GGUF de los pesos oficiales, con cuantizaciones generadas mediante imatrix, y está etiquetado como compatible con endpoints de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión y módulo MTP |
| Parámetros totales | 56.376.690.560 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parámetros activos | 3B en el LM (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | GGUF (cuantizaciones generadas con imatrix; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (original), GGUF (este repositorio), transformers |

## Arquitectura y entrenamiento

El modelo sigue un diseño de 40 capas con un patrón repetido de 10 bloques, cada uno compuesto por tres sub-bloques de Gated DeltaNet seguidos de MoE y un sub-bloque de Qwen Sparse Attention seguido de MoE. La dimensión oculta es de 2048. La atención lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimensión de cabeza 128. La atención dispersa emplea 16 cabezas de consulta y 2 de clave/valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. El modelo incorpora además un mecanismo de residual con compuertas de 4 ramas y rango de cuello de botella 256, y embeddings n-gram de 10 millones de entradas (bigramas y trigramas) en la capa 2, que mejoran la calidad sin coste adicional de cómputo ni memoria. El módulo MTP de una capa, entrenado con múltiples pasos, acelera la generación mediante decodificación especulativa. El vocabulario de entrada y salida es de 248.320 tokens (con padding).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo ha pasado por etapas de preentrenamiento y postentrenamiento, e incluye un encoder de visión, pero no ofrece detalles sobre el corpus multimodal.

## Capacidades

- Generación de texto y razonamiento de propósito general en modo conversacional.
- Comprensión de imágenes (pipeline image-text-to-text) gracias al encoder de visión integrado.
- Razonamiento multi-paso y ejecución de tareas agénticas de largo horizonte, con énfasis en flujos de trabajo profesionales.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Modo de pensamiento (etiquetas think) con niveles de esfuerzo configurables y separación clara entre ellos.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Capacidades multilingües: no se especifican los idiomas concretos en la información disponible.

## Casos de uso

- Asistentes de conocimiento de largo horizonte: el modelo puede mantener el estado de una tarea durante cientos de miles de tokens gracias a su contexto nativo de 1.048.576 tokens, lo que resulta adecuado para análisis de documentación extensa o investigación encadenada.
- Desarrollo frontend asistido: con soporte de tool calling y capacidades de código para entregables visuales, puede integrarse en editores y pipelines de CI/CD para generar y revisar componentes de interfaz.
- Automatización de flujos de trabajo profesionales: la model card cita benchmarks propios como Work360 y AutomationBench-AA, orientados a evaluar tareas industriales y profesionales sostenidas, lo que encaja con la automatización de procesos de negocio.
- Agentes de terminal y operaciones: el modelo se evalúa en Terminal Bench 4.1 y APEX-Agents v1.1, lo que sugiere uso en agentes que ejecutan comandos y resuelven tareas de sistema de forma autónoma.
- Análisis de imágenes en contexto conversacional: al ser image-text-to-text, puede emplearse para inspección de capturas, diagramas o documentación visual dentro de un diálogo multi-turno.
- Despliegue local autoalojado: la existencia de cuantizaciones GGUF con imatrix permite ejecutar el modelo en infraestructura propia, algo que la model card destaca como caso de uso creciente de la arquitectura Qwen4.
- Generación de código en producción: la integración con SGLang, vLLM y TokenSpeed facilita servir el modelo con alto throughput para asistentes de programación.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada.

No se han publicado resultados de benchmarks en formato numérico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 35B con 3B activos requiere cargar todos los pesos en memoria; en cuantización de 4 bits el peso ronda los 18-20 GB, pero las cifras exactas para este repositorio no se detallan.
- GPU recomendadas: no disponibles en la información. Por tamaño, cabría esperar despliegue en A100/H100 para producción y en GPUs de consumo de gama alta (RTX 4090 con 24 GB) para cuantizaciones bajas, aunque no se confirma.
- ¿Cabe en GPU de consumo? Probablemente en cuantizaciones de 4 bits o inferiores en GPUs con 24 GB o más, pero no hay confirmación oficial.
- Opciones de despliegue: transformers, vLLM, SGLang, TokenSpeed, y llama.cpp/Ollama por el formato GGUF. La model card recomienda SGLang, vLLM y TokenSpeed para producción.
- Latencia y throughput estimados: no disponibles. El módulo MTP y la atención híbrida están diseñados para mejorar la velocidad de generación y reducir la huella de caché, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Pesos abiertos (safetensors, GGUF) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | API / flagship |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica con modelos de la misma categoría.

## Limitaciones y advertencias

- No se detallan los sesgos conocidos del modelo en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se cuantifica en la model card.
- Idiomas soportados no especificados, lo que impide garantizar calidad multilingüe fuera del inglés y el chino.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar los términos de la API oficial de Qwen Cloud si se usa el servicio gestionado.
- El repositorio analizado es una redistribución de terceros (Atomic-Germ) con 0 descargas y 0 likes; no es el repositorio oficial, por lo que la integridad de las cuantizaciones GGUF no está garantizada por el equipo Qwen.
- El tamaño del repositorio (697,8 GB) refleja múltiples cuantizaciones; el usuario debe seleccionar el archivo adecuado a su hardware.
- El contexto de 1M tokens puede degradar la calidad en tareas de recuperación en posiciones intermedias; no se aportan datos al respecto.
- Los benchmarks publicados están en formato imagen y no verificables numéricamente en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atomic-Germ/Qwen4-35B-A3B-GGUF
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qw
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
