# JohnPatrick1/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Forma parte de la serie abierta Qwen4 y se posiciona como un modelo de inferencia eficiente: declara 35B parámetros en el modelo de lenguaje con solo 3B activados por token, a los que se suman 20B de embeddings n-gram y 2B del módulo de predicción multi-token (MTP).

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un layout híbrido de 40 capas, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Incorpora además embeddings n-gram (bigramas y trigramas) para mejorar la calidad sin coste adicional de cómputo o memoria.

El modelo está orientado a tareas agénticas de largo horizonte, generación de código y flujos profesionales de conocimiento. Se distribuye con licencia Apache 2.0 y es compatible con transformers, vLLM, SGLang y TokenSpeed. El repositorio de Hugging Face (JohnPatrick1/Qwen4-35B-A3B) es un espejo de la publicación oficial, con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE |
| Parametros totales | 35B en el LM + 20B n-gram embedding + 2B MTP (56.823.261.843 en safetensors) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout oculto de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave/valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida) con presupuesto de 512 bloques o 2.048 tokens. La dimensión oculta es 2048 y el vocabulario de salida es 248.320 (con padding).

La capa MoE contiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256, además de un módulo MTP de una capa entrenado con múltiples pasos para acelerar la generación. Los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) mejoran la calidad sin sobrecoste de cómputo. El modelo se ha sometido a preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo de pensamiento (thinking) claramente diferenciados y más concisos.
- Comprensión de imágenes mediante codificador visual (pipeline image-text-to-text).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte y razonamiento multi-paso.
- Soporte de tool calling y function calling (integrado en el servicio Qwen Cloud con herramientas oficiales).
- Ventana de contexto de 1M tokens para tareas de documentación extensa y agentes persistentes.
- Capacidades multilingües: no especificadas en la información disponible.
- Modo de predicción multi-token (MTP) para acelerar la decodificación.

## Casos de uso

- Agentes autónomos de larga duración: con 1M tokens de contexto y capacidades de razonamiento multi-paso, puede mantener estado de tareas prolongadas y encadenar tool calls sin perder el hilo.
- Generación de código en producción: su soporte de tool calling y su orientación a frontend, 3D y game dev lo hacen adecuado para pipelines asistidos por agentes que editan y validan código.
- Análisis de repositorios completos: la ventana de 1M tokens permite cargar bases de código extensas para revisión, refactorización o documentación.
- Automatización de flujos profesionales de conocimiento: benchmarks propios como Work360 apuntan a tareas industriales y profesionales con entregables sostenidos.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer información de capturas, diagramas o PDFs renderizados junto con su contexto textual.
- Asistencia en CAD y herramientas profesionales: la model card menciona explícitamente modelado 3D y software profesional, útil para asistentes dentro de aplicaciones de diseño.
- Despliegue self-hosted eficiente: con 3B parámetros activos y arquitectura de atención híbrida, es viable en infraestructura propia con motores como vLLM o SGLang.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) sin tabla de cifras textuales. Menciona las siguientes evaluaciones, pero no proporciona los valores numéricos en el texto disponible:

| Benchmark | Fuente | Resultado |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | no disponible (solo imagen) |
| FrontierCode-AA 2.0 | Artificial Analysis | no disponible (solo imagen) |
| AA-Briefcase v1.1 | Artificial Analysis | no disponible (solo imagen) |
| AutomationBench-AA | Artificial Analysis | no disponible (solo imagen) |
| APEX-Agents v1.1 | Mercor leaderboard | no disponible (solo imagen) |
| Work360 | Benchmark interno | no disponible (solo imagen) |
| ChartoGraphy | Benchmark interno | no disponible (solo imagen) |

No se han publicado resultados numéricos de benchmarks en la información textual disponible; las cifras solo aparecen en la imagen referenciada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 113,7 GB en safetensors (incluye embeddings n-gram y MTP). En precisión completa no cabe en GPU de consumo; con cuantización de 4 bits podría reducirse a aproximadamente 30-40 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para servir el modelo sin cuantizar; múltiples GPU para despliegues de alta concurrencia.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) solo con cuantización agresiva y offloading, dado el tamaño total; no confirmado.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed (recomendados para producción); llama.cpp y Ollama no se mencionan en la model card.
- Latencia y throughput: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen (flagship, ultra-sparse) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Comunidad |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas de otros fabricantes; la comparativa se limita a otros modelos de la familia Qwen4 mencionados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; como modelo generativo es susceptible de producir contenido incorrecto, especialmente en tareas de largo horizonte.
- Idiomas soportados: no especificados, lo que impide garantizar cobertura multilingüe más allá del inglés y el chino habituales en la familia Qwen.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos de Qwen Cloud si se usa el servicio gestionado.
- El repositorio de Hugging Face es un espejo con 0 descargas y 0 likes; no es la publicación oficial, por lo que se recomienda verificar la integridad de los pesos frente al repo oficial de Qwen.
- Las cifras de benchmarks solo están en imagen, sin tabla textual verificable.
- El módulo MTP se ha actualizado para acelerar la generación; la model card afirma que los pesos principales no cambian, pero conviene validar la calidad en producción.
- El tamaño total del repo (113,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/JohnPatrick1/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qw
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
