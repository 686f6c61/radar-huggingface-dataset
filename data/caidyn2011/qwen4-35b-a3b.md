# Caidyn2011/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts publicado por Caidyn2011 en Hugging Face, con etiqueta de arquitectura `qwen4_moe` y licencia Apache 2.0. Combina un modelo de lenguaje de 35B de parámetros con solo 3B activos por token, más 20B de parámetros de n-gram embedding y 2B de un módulo Multi-Token Prediction (MTP), lo que da un total de 56.823.261.843 parámetros almacenados.

Resuelve el problema de desplegar capacidades de razonamiento y agentes de largo horizonte en infraestructura propia: su arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) reduce el coste de caché y permite una ventana de contexto nativa de 1.048.576 tokens. Es relevante ahora porque la serie Qwen4 open se presenta como la continuación de Qwen4-Max, orientada a aplicaciones agénticas de larga duración, generación de código para entregables visuales (frontend, 3D, videojuegos) y eficiencia de tokens en cada turno de interacción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con MoE, atención lineal (Gated DeltaNet) + atención dispersa (Qwen Sparse Attention) y encoder de visión |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativa |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers); repo de 113,7 GB |

## Arquitectura y entrenamiento

El modelo es un LM causal con encoder de visión, entrenado en dos fases: pre-entrenamiento y post-entrenamiento (los detalles de los datos de entrenamiento, número de tokens y si hubo RLHF o DPO no se indican en la información disponible). El LM tiene dimensión oculta de 2048, 40 capas y un layout de 10 bloques, cada uno compuesto por 3 submódulos (Gated DeltaNet → MoE) seguidos de 1 submódulo (Qwen Sparse Attention → MoE). El Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza de 128; la Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza de 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta, 1 cabeza de clave compartida y dimensión 128, con un presupuesto de 512 bloques (2048 tokens).

La capa MoE dispone de 256 expertos, con 8 enrutados más 1 compartido activados por token, y dimensión intermedia de 512 por experto. El módulo de embeddings n-gram incluye 10.000.000 de bigramas y trigramas en la capa 2 y un vocabulario de 248.320 tokens (con padding). El residual con puerta usa 4 ramas y rango de cuello de botella 256. El módulo MTP tiene 1 capa y fue entrenado con multi-steps; el autor indica una actualización del 7 de diciembre de 2026 que mejora la velocidad de generación sin modificar los pesos principales. La combinación de atención lineal y dispersa reduce el consumo de caché en secuencias largas, y los n-gram embeddings mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con niveles de esfuerzo separados y razonamiento más conciso.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con evaluación en tareas de cartografía (ChartoGraphy).
- Generación de código, incluyendo código para frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: múltiples rondas de interacción, tareas sostenidas y flujos de trabajo profesionales (evaluados en benchmarks como Terminal Bench 4.1, FrontierCode-AA 2.0, AutomationBench-AA, APEX-Agents v1.1 y Work360).
- Soporte de tool calling y function calling: la versión servida en Qwen Cloud incluye herramientas oficiales integradas; el uso de herramientas en local depende del framework de inferencia.
- Ejecución multi-paso y agentes con decodificación especulativa mediante el módulo MTP.
- Idiomas soportados: no disponible.
- Capacidad de visión nativa mediante encoder de visión; no consta soporte de audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener el historial completo de un cliente sin truncar información. Está pensado para flujos de trabajo largos y con tool calling para consultar pedidos o sistemas internos.
- Agentes de automatización de escritorio y terminal: con TUI/CLI y herramientas, el modelo puede encadenar pasos para resolver tareas como gestión de tickets, revisión de logs o ejecución de scripts, gracias a sus capacidades agénticas de largo horizonte y al bajo coste por token.
- Generación de código en producción: al soportar tool calling y encajar en SGLang, vLLM o TokenSpeed, puede integrarse en pipelines de CI/CD para generar parches, tests o documentación, con menor consumo de tokens en cada iteración.
- Desarrollo de frontend, 3D y juegos: el modelo genera entregables creativos y visuales con herramientas profesionales, lo que es útil para prototipado rápido de interfaces o activos 3D en estudios pequeños que no tienen acceso a APIs privadas.
- Procesamiento de documentos visuales de gran extensión: el encoder de visión y la ventana de 1M tokens permiten procesar informes extensos escaneados, planos o gráficos y responder preguntas en una sola pasada, útil para análisis técnico o legal.
- Investigación sobre arquitecturas eficientes: al ser open weights con Apache 2.0 y arquitectura híbrida documentada, sirve como base para investigar atención lineal, atención dispersa y n-gram embeddings en entornos académicos con pocos recursos.
- Razonamiento asistido con modo thinking: para análisis de decisiones o depuración de problemas complejos, el modelo separa niveles de esfuerzo y reduce la verbosidad del razonamiento, ideal en pipelines donde la latencia importa.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card incluye una imagen de resultados (Qwen4-35B-A3B Benchmark Results) y referencia a benchmarks de terceros como Artificial Analysis, Mercor y el benchmark interno Work360, pero los valores concretos no se han proporcionado en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio de pesos ocupa 113,7 GB en safetensors; en cuantización de 4 bits (si estuviera disponible) podría caber en torno a 30 GB, pero no se confirman tipos de cuantización publicados.
- GPU recomendadas: no disponible en la información proporcionada. La arquitectura con 3B activos y atención lineal reduce el consumo por token, pero los 35B de pesos LM más 20B de n-gram embedding suponen un tamaño de memoria no trivial.
- ¿Cabe en GPU de consumo? No disponible; no hay datos confirmados sobre versiones cuantizadas para RTX 4090 o similares.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. También es compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia varía entre frameworks y recomienda versiones recientes para un rendimiento óptimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B LM (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Pesos abiertos en Hugging Face; API en Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | API/preview (no indicado) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para comparar rendimiento numérico o parámetros con Qwen4-Max ni con otras alternativas de la misma categoría; los datos disponibles son los anteriores.

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos conocidos; como modelo preentrenado sobre datos no especificados, puede heredar sesgos de corpus, pero no se han facilitado detalles.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas factuales conviene combinar con recuperación y validación.
- Idiomas: los idiomas soportados figuran como no disponibles, por lo que el rendimiento multilingüe no está garantizado ni documentado.
- Licencia: Apache 2.0 permite uso comercial con atribución; no obstante, confirmar los términos de Qwen Cloud si se usa la API oficial.
- Repositorio con 0 descargas y 0 likes: es un artefacto recién creado (fecha de creación 2027-01-02), sin validación de la comunidad; conviene verificar la integridad de los pesos y los hashes antes de usarlo en producción.
- Tamaño del repo de 113,7 GB: requiere almacenamiento suficiente y descarga completa de safetensors.
- Eficiencia de inferencia dependiente del framework; el autor recomienda las versiones más recientes de SGLang, vLLM o TokenSpeed para producción.
- No se describen tipos de cuantización publicados (GGUF, AWQ, etc.), así que el despliegue en dispositivos con poca memoria no está documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Caidyn2011/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Documentación de SGLang (cookbook Qwen4-35B-A3B): https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
