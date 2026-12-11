# J1zzard/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado por el autor J1zzard en Hugging Face bajo licencia Apache 2.0. Se presenta como la generación más capaz de la familia Qwen de modelos abiertos hasta la fecha, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. Es un modelo denso de 27B parámetros, lo que lo sitúa en un rango de despliegue relativamente asequible frente a alternativas de mayor tamaño.

La arquitectura combina capas de atención lineal (Gated DeltaNet) con capas de atención completa (Gated Attention) en un patrón híbrido de 64 capas, e incorpora un codificador de visión para comprensión nativa de imágenes y vídeos. El contexto nativo es de 262.144 tokens, extensible hasta 1.000.000, y el modelo se entrenó con predicción multi-token (MTP). Incluye control flexible del modo de razonamiento, con parámetros como `reasoning_effort` y `preserve_thinking`.

Su relevancia actual radica en ofrecer capacidades multimodales y agénticas en un tamaño compacto y con licencia permisiva, lo que facilita su integración en pilas de desarrollo existentes y su despliegue en infraestructura propia. El repositorio contiene únicamente pesos y ficheros de configuración en formato Transformers, sin resultados de benchmarks visibles completos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión (Gated DeltaNet + Gated Attention) |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.000.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 64 capas con dimensión oculta de 5120 y un patrón de disposición de 16 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention, todas intercaladas con redes feed-forward de dimensión intermedia 17.408. Las capas de Gated DeltaNet usan 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128, mientras que las capas de Gated Attention emplean 24 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. El vocabulario (embedding y salida LM) es de 248.320 tokens con padding.

El entrenamiento consta de fases de pre-entrenamiento y post-entrenamiento, e incluye predicción multi-token (MTP) entrenada con múltiples pasos, lo que puede acelerar la decodificación. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La model card menciona mejoras en planificación autónoma y manejo de retroalimentación del entorno, así como un modo de razonamiento activado por defecto y ajustable mediante `reasoning_effort`.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento flexible (etiquetas think), activado por defecto y desactivable por petición.
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Programación y tareas de terminal agénticas (referenciado Terminal Bench 2.1 en la model card).
- Ejecución agéntica autónoma con planificación y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Control de profundidad de razonamiento mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Compatibilidad con arneses y herramientas de desarrollo populares para integración en pilas existentes.
- Capacidades multilingües: no disponible en detalle.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica y la mención de herramientas integradas en la versión alojada sugieren soporte.

## Casos de uso

- Asistencia en programación agéntica: el modelo puede operar en terminales y entornos de desarrollo para resolver tareas de codificación de varios pasos, apoyándose en su planificación autónoma y en el contexto largo de 262.144 tokens para mantener el estado de la tarea.
- Análisis de documentos técnicos y diagramas STEM: gracias a su codificador de visión, puede interpretar figuras, esquemas y documentos escaneados junto con texto, útil en investigación y educación técnica.
- Procesamiento de vídeo de larga duración: su soporte para vídeos de hasta una hora permite resumir, indexar o extraer información de grabaciones extensas en entornos de investigación o auditoría.
- Automatización de flujos de trabajo profesionales: con razonamiento multi-paso y control de esfuerzo, puede encadenar subtareas en pipelines de oficina, generación de informes o revisión de contratos.
- Investigación asistida: el contexto extensible hasta 1.000.000 de tokens facilita el análisis de corpus largos, revisiones bibliográficas o comparación de múltiples fuentes en una sola sesión.
- Despliegue en infraestructura propia: al ser un modelo denso de 27B con licencia Apache 2.0, es adecuado para entornos con requisitos de soberanía de datos que necesiten inferencia local sin depender de API externa.
- Integración en herramientas de desarrollo existentes: su compatibilidad con arneses populares permite incorporarlo a asistentes de IDE o pipelines de CI/CD para revisión y generación de código.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comparativos (Qwen3.8-27B frente a Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max) que comienza con la categoría "Coding" y la prueba "Agentic terminal coding — Terminal Bench 2.1 (Terminus)", pero los valores numéricos no están presentes en la información proporcionada (la tabla aparece truncada). Por tanto, no se pueden presentar cifras verificables.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 27B en precisión completa (BF16) se requerirían aproximadamente 56 GB solo para pesos, y el repositorio ocupa 55,6 GB, por lo que la cuantización es necesaria para GPUs de menor capacidad.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs de数据中心 como A100 80 GB o H100 para BF16, aunque no se confirma.
- ¿Cabe en GPU de consumo? No confirmado; con cuantización agresiva podría ser posible en GPUs de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: la model card indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card menciona explícitamente varios modelos de comparación, pero sin datos numéricos utilizables. Se ofrece una comparativa cualitativa basada únicamente en lo indicado:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B | 262.144 (ext. 1M) | Apache 2.0 | Pesos abiertos en HF |
| Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | 30B (por nombre) | no disponible | no disponible | no disponible |
| Opus4.6 Max | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de razonamiento largo.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens; la extensión a 1.000.000 puede degradar la calidad y no está garantizada. Los idiomas soportados no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de los componentes derivados y del codificador de visión.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una publicación reciente o de baja validación comunitaria; no hay resultados de benchmarks completos ni datos de cuantización oficiales. La versión alojada en Qwen Cloud con contexto de 1M y herramientas integradas está anunciada como "coming soon", por lo que las capacidades de producción pueden diferir de los pesos abiertos.
- El modo de pensamiento está activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/J1zzard/Qwen3.8-27B
- Qwen Cloud (modelo alojado): https://www.qwencloud.com/models/qwen3.8-27b
