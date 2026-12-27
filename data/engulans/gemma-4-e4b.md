# enGulans/gemma-4-E4B

## Resumen
Gemma 4 E4B es un modelo multimodal de la familia Gemma 4 desarrollada por Google DeepMind, redistribuido en el Hub bajo el usuario enGulans (ID `enGulans/gemma-4-E4B`). Este repositorio aloja la variante E4B, la segunda más pequeña de la familia, orientada a ejecución local en portátiles, móviles y dispositivos de borde. El modelo acepta entradas de texto, imagen y audio, y genera texto, con un contexto máximo de 128K tokens y soporte multilingüe de más de 140 idiomas.

Se trata de un transformer decoder-only con embeddings por capa (PLE) que elevan el total de parámetros a 8.000 millones, aunque su recuento "efectivo" es de aproximadamente 4,5B (según la model card del autor). Incluye un encoder de visión de ~150M y un encoder de audio de ~300M. La familia Gemma 4 introduce modos de razonamiento configurables, soporte nativo del rol `system` y function calling integrado, mejorando el rendimiento en tareas de código y agentes.

Es relevante por su combinación de multimodalidad completa (audio incluido), ventana de 128K y licencia Apache 2.0, con la intención de democratizar el acceso a modelos de razonamiento multimodal desplegables en hardware de consumo. No obstante, el repositorio presenta 0 descargas y 0 likes en el momento de la consulta, y la propia model card contiene una referencia a licencia (`ai.google.dev/gemma/docs/gemma_4_license`) que conviene revisar: Gemma históricamente ha usado una licencia propia, no Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida (sliding window local + global), embeddings por capa (PLE), encoders dedicados de vision y audio |
| Parametros totales | 7.996.156.490 (~8,0B segun metadatos del Hub; ~4,5B efectivos y 8B con embeddings segun la model card) |
| Parametros activos | No aplica (modelo denso; la variante MoE es 26B A4B) |
| Longitud de contexto | 128K tokens (sliding window de 512 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas segun la model card; lista detallada no disponible |
| Licencia | Apache 2.0 declarada en el Hub; la model card enlaza a la licencia propia de Gemma (`ai.google.dev/gemma/docs/gemma_4_license`) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer de tipo decoder-only con atención híbrida: intercala capas de atención local de ventana deslizante (512 tokens en la variante E4B) con capas de atención global completa, asegurando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. Las capas son 42, el vocabulario es de 262K tokens y la variante E4B incorpora Per-Layer Embeddings (PLE): pequeñas tablas de embeddings por capa que se consultan en lugar de añadir profundidad, lo que explica la diferencia entre parámetros efectivos (~4,5B) y totales (~8B). Se acompaña de un encoder de visión de ~150M y otro de audio de ~300M.

Los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card menciona que la familia ofrece variantes preentrenadas y ajustadas por instrucciones, con modos de razonamiento configurables y soporte nativo del rol `system`. La variante 12B "Unified" de la familia elimina los encoders y proyecta directamente parches de imagen y ondas de audio con capas lineales, pero eso no aplica a E4B, que sí usa encoders dedicados.

## Capacidades
- Generación de texto con modo de razonamiento ("thinking mode") configurable.
- Comprensión de imagen con soporte de relación de aspecto y resolución variables.
- Comprensión de audio nativa (transcripción y razonamiento sobre audio), exclusiva de E2B, E4B y 12B en la familia.
- Comprensión de vídeo (mencionada como capacidad multimodal extendida de la familia; aplicabilidad a E4B no detallada).
- Soporte multilingüe en más de 140 idiomas.
- Function calling y tool calling nativos.
- Soporte para flujos agénticos y razonamiento en varios pasos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Tareas de código, matemáticas y razonamiento declaradas como objetivo de diseño.

## Casos de uso
- Asistente local multimodal en portátiles: con ~4,5B parámetros efectivos y contexto de 128K, puede actuar como asistente de escritorio que busca sobre documentos, conversa con historial largo y responde a preguntas sobre imágenes o audio, sin depender de la nube.
- Análisis de reuniones: uso del encoder de audio (~300M) para transcribir y razonar sobre audio, combinado con el razonamiento de texto para generar actas y resúmenes con contexto largo de hasta 128K tokens.
- Atención al cliente con function calling: integración de los modos de razonamiento y del tool calling nativos para desencadenar consultas a sistemas internos (pedidos, tickets) en conversaciones multi-turno que aprovechan el rol `system` para controlar el comportamiento.
- Automatización de agentes locales: al ser desplegable en dispositivos de borde, sirve para agentes que ejecutan acciones sobre archivos, navegación o scripts en entornos sin conexión.
- Generación de código asistida en IDE: función de completado, explicación y refactorización con contexto largo (128K) que permite incluir varios archivos en la ventana.
- Accesibilidad: descripción de imágenes y audio en tiempo real en dispositivos móviles gracias a la multimodalidad nativa y al tamaño reducido.
- Análisis documental con OCR semántico: extracción y razonamiento sobre texto e imágenes de documentos en múltiples idiomas (más de 140).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~16 GB en precisión bf16/fp16 para los ~8B parámetros totales (el repositorio ocupa 16,0 GB); en cuantización de 8 bits ~8 GB; en 4 bits ~4-5 GB (estimación basada en el tamaño del modelo, no en datos públicos de la model card).
- GPU recomendadas: A100/H100 para servir en producción con contexto alto; RTX 4090/A6000 para desarrollo local; el modelo cabe en GPUs de consumo de gama alta (RTX 4080/4090) en cuantización y en hardware Apple Silicon de gama alta.
- Cabe en GPU de consumo: sí, en cuantización 4-8 bits (no disponible la tabla oficial de cuantizaciones para esta variante).
- Despliegue: transformers (librería declarada), y presumiblemente vLLM, llama.cpp, Ollama y TGI para formatos compatibles; no confirmado en la información disponible para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B (este) | ~4,5B efectivos / ~8B totales | 128K | Texto, imagen, audio | Apache 2.0 (Hub) / licencia Gemma enlazada | Hub (0 descargas al consultar) |
| Gemma 4 E2B | 2,3B efectivos / 5,1B totales | 128K | Texto, imagen, audio | Apache 2.0 | Familia oficial en HF |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Familia oficial en HF |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Apache 2.0 | Familia oficial en HF |

Comparación directa con modelos rivales (Qwen, Llama, etc.): no disponible en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación inherente a modelos generativos de esta escala; la model card no publica tasas específicas.
- Sesgos: no se han documentado sesgos concretos en la información disponible.
- Cobertura lingüística declarada para más de 140 idiomas, pero sin evaluación pública de calidad por idioma.
- Ambigüedad en la licencia: el campo del Hub declara Apache 2.0, mientras que la model card enlaza la licencia de Gemma. Conviene revisar antes de uso comercial en producción.
- Repositorio no verificado: 0 descargas y 0 likes; el mantenimiento por parte de `enGulans` (nombre distinto de Google) plantea dudas sobre su procedencia oficial frente al repositorio canónico de Google.
- Los pesoss están en ~16 GB; desplegar en bf16 requiere GPUs de gama alta o cuantización externa, cuya disponibilidad para esta variante no está documentada.
- Capacidades de vídeo y detalles de cuantización no confirmados específicamente para E4B.

## Enlaces
- Hugging Face: https://huggingface.co/enGulans/gemma-4-E4B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página del modelo en DeepMind: https://deepmind.google/models/gemma/
