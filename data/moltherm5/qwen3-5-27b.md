# moltherm5/Qwen3.5-27B

## Resumen

Qwen3.5-27B es un modelo de lenguaje multimodal de tipo causal con codificador de visión, desarrollado por el equipo Qwen (Alibaba). Se distribuye en este repositorio de Hugging Face bajo el identificador `moltherm5/Qwen3.5-27B`, con licencia Apache 2.0 y pesos en formato safetensors para la librería Transformers. El modelo resuelve tareas de generación de texto e imagen-texto-a-texto en un único backbone, con 27.000 millones de parámetros y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens.

La relevancia de este lanzamiento reside en su arquitectura híbrida: combina capas de atención lineal Gated DeltaNet con capas de atención completa "gated attention", lo que reduce el coste computacional en contextos largos respecto a un transformer denso equivalente. Además, el modelo se entrenó con fusión temprana de tokens multimodales, lo que según la model card le permite igualar a Qwen3 en texto y superar a los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual.

El modelo está pensado para despliegues que requieren contexto muy largo (hasta un millón de tokens) y entrada multimodal, con soporte declarado de 201 idiomas y dialectos. El repositorio ocupa 10,6 GB, lo que corresponde a pesos en precisión reducida (aproximadamente 16 bits para 27B parámetros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida Gated DeltaNet (atención lineal) + Gated Attention; capas FFN con dimensión intermedia 17.408 |
| Parametros totales | 27B |
| Parametros activos | No aplica (no es MoE según la model card; la arquitectura se describe como híbrida lineal/atención con FFN denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | No disponible (solo se indica compatibilidad con Transformers, vLLM, SGLang y KTransformers; no se listan formatos cuantizados en el repositorio) |
| Idiomas soportados | 201 idiomas y dialectos según la model card; no se detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería Transformers) |

## Arquitectura y entrenamiento

El modelo tiene 64 capas organizadas en 16 bloques de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. Las capas Gated DeltaNet usan 48 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Las capas Gated Attention usan 24 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. La dimensión oculta es 5120 y el vocabulario (padded) es de 248.320 tokens. El modelo incorpora MTP (multi-token prediction) entrenado con múltiples pasos, lo que habilita decodificación especulativa.

El entrenamiento se dividió en pre-entrenamiento y post-entrenamiento. La model card menciona fusión temprana sobre tokens multimodales, escalado de RL en entornos con millones de agentes y una infraestructura de RL asíncrona; no se especifica el número de tokens de entrenamiento ni la composición del dataset. El repositorio incluye una referencia a `Qwen/Qwen3.6-27B` como versión más reciente (`new_version`).

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 262.144 tokens nativos (hasta 1.010.000 extendidos).
- Comprensión de imagen y tareas image-text-to-text (pipeline declarado: `image-text-to-text`).
- Razonamiento, código y matemáticas, según los benchmarks publicados en la model card.
- Soporte para agentes y escenarios multi-paso, respaldado por el entrenamiento con RL en entornos multi-agente.
- Capacidad multilingüe declarada de 201 idiomas y dialectos.
- MTP entrenado, que permite decodificación especulativa para reducir latencia.
- Compatibilidad declarada con Transformers, vLLM, SGLang y KTransformers.
- Etiquetas `conversational` y `endpoints_compatible` en los metadatos del repositorio.

## Casos de uso

- **Análisis de documentos largos con imágenes**: el modelo puede procesar informes de cientos de miles de tokens junto con figuras o capturas, usando la ventana nativa de 262.144 tokens o su extensión hasta un millón de tokens para resúmenes y extracción estructurada.
- **Agentes de automatización con tool calling en pipelines**: el entrenamiento con RL en entornos multi-agente y la compatibilidad con vLLM/SGLang permiten desplegar el modelo como planificador de acciones en flujos de trabajo con múltiples herramientas.
- **Generación y revisión de código en CI/CD**: el modelo puede integrarse como revisor de pull requests y generador de parches, aprovechando su rendimiento en benchmarks de razonamiento y código y la decodificación especulativa vía MTP para reducir latencia.
- **Atención al cliente multilingüe**: con 201 idiomas declarados y contexto largo, puede gestionar conversaciones multi-turno con historial extenso y documentación de soporte adjunta.
- **Comprensión visual para accesibilidad**: transcripción y descripción de imágenes y diagramas en pipelines de generación de texto alternativo, usando el codificador de visión integrado.
- **Procesamiento de corpus legales o científicos**: indexación y consulta sobre volúmenes de texto que superan la ventana estándar de 128K tokens, con extensión a un millón de tokens para análisis de contratos o artículos completos.
- **Asistentes de análisis de datos con entrada mixta**: interpretación de gráficas y tablas junto a preguntas en lenguaje natural, útil en herramientas de business intelligence.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados de lenguaje (parcialmente truncada en la información disponible). Los valores recuperados son:

| Benchmark | GPT-5-mini 2025-08-07 | GPT-OSS-120B | Qwen3-235B-A22B | Qwen3.5-122B-A10B | Qwen3.5-27B | Qwen3.5-35B-A3B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 83,7 | 80,8 | 84,4 | 86,7 | 86,1 | 85,3 |
| MMLU-Redux | 93,7 | 91,0 | 93,8 | 94,0 | 9 (truncado) | no disponible |

El resto de la tabla de benchmarks (HumanEval, GSM8K y otras categorías) no está disponible en la información proporcionada. Los resultados completos están referenciados en la imagen de la model card y en el blog de Qwen3.5.

## Requisitos de hardware

- **VRAM estimada en inferencia**: con pesos en 16 bits (10,6 GB de repo), se requieren del orden de 20-24 GB de VRAM para cargar el modelo completo más caché KV; la cifra exacta no está publicada.
- **GPU recomendadas**: el modelo está pensado para GPUs de centro de datos (A100 40/80 GB, H100) en despliegues con contexto muy largo; en GPUs de consumo, una RTX 4090 (24 GB) puede cargar los pesos en 16 bits con margen ajustado.
- **GPU de consumo**: cabe en RTX 4090 y en GPUs con 24 GB o más si se usa cuantización; no hay datos oficiales de cuantización publicados en este repositorio, aunque la compatibilidad con KTransformers sugiere ejecución con cuantización en CPU/GPU híbrida.
- **Opciones de despliegue**: Transformers, vLLM, SGLang y KTransformers (declarados explícitamente en la model card); llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- **Latencia y throughput**: no disponible; el MTP entrenado para decodificación especulativa sugiere reducción de latencia, pero no hay cifras publicadas en el material disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B | 27B | 262.144 nativos (1.010.000 extensible) | 86,1 | Apache 2.0 | Hugging Face (`moltherm5/Qwen3.5-27B`) |
| Qwen3.5-35B-A3B | 35B totales, 3B activos (MoE) | No disponible | 85,3 | Apache 2.0 | Hugging Face (repositorio de Qwen) |
| Qwen3-235B-A22B | 235B totales, 22B activos (MoE) | No disponible | 84,4 | Apache 2.0 (según Qwen) | Hugging Face |
| GPT-OSS-120B | 120B (MoE) | No disponible | 80,8 | No disponible | No disponible |
| GPT-5-mini 2025-08-07 | No disponible | No disponible | 83,7 | Propietaria | API de OpenAI |

## Limitaciones y advertencias

- **Repositorio no oficial**: el identificador es `moltherm5/Qwen3.5-27B`, con 0 descargas y 0 likes en el momento de la consulta. La model card apunta a la licencia oficial en `Qwen/Qwen3.5-27B` y a `Qwen/Qwen3.6-27B` como versión más reciente, por lo que conviene verificar trazabilidad y procedencia antes de uso en producción.
- **Datos de entrenamiento no publicados**: no se conoce el volumen de tokens ni la composición del dataset, lo que dificulta evaluar sesgos y cobertura idiomática real (201 idiomas declarados sin lista ni evaluación por idioma).
- **Riesgo de alucinación**: como modelo generativo multimodal, puede producir contenido plausible pero incorrecto, especialmente en tareas visuales y contextos muy largos; no se han publicado tasas de alucinación.
- **Benchmarks incompletos**: la información disponible solo expone dos filas de la tabla de lenguaje; no hay evaluación de visión, código, matemáticas ni agentes en los datos accesibles.
- **Cuantizaciones no documentadas**: no se listan formatos GGUF ni cuantizaciones oficiales en este repositorio, lo que limita despliegues en GPUs de consumo sin herramientas de terceros.
- **Extensión de contexto**: alcanzar un millón de tokens requiere configuración específica y aumenta el consumo de memoria y la latencia; no se especifican técnicas de interpolación de RoPE para esa extensión.
- **Licencia**: Apache 2.0 permite uso comercial con atribución, pero la model card remite a un `LICENSE` en el repositorio oficial de Qwen; verificar los términos antes de redistribuir.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/moltherm5/Qwen3.5-27B
- Licencia oficial referenciada: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
- Versión más reciente indicada en la model card: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Imagen de benchmarks (model card): https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3.5/Figures/qwen3.5_middle_size_score.png
- Logo Qwen3.5 (model card): https://qianwen-res.oss-cn-beijing.aliyuncs.com/logo_qwen3.5.png
