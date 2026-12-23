# fermentedDairy/gemma-4-31B-it-GGUF-text-only-mtp

## Resumen

`fermentedDairy/gemma-4-31B-it-GGUF-text-only-mtp` es una cuantización en formato GGUF del modelo `google/gemma-4-31B-it`, publicada por el usuario fermentedDairy y generada con la herramienta Unsloth. Se trata de una variante "text-only" (sin el codificador de visión) y con soporte MTP (Multi-Token Prediction), pensada para ejecutar el modelo de 31B parámetros en entornos de inferencia local con llama.cpp y derivados, reduciendo el peso en disco y memoria respecto al checkpoint original.

El modelo base, Gemma 4 31B Dense, es un transformer denso de 30,7B parámetros desarrollado por Google DeepMind, con 60 capas, ventana de contexto de 256K tokens, vocabulario de 262K tokens y soporte multimodal texto-imagen (el codificador de visión, de unos 550M de parámetros, se ha excluido en esta cuantización). Incorpora razonamiento con modos de pensamiento configurables, soporte nativo de rol `system` y function calling, lo que lo hace relevante para flujos agénticos y de generación de código.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 31B en hardware de consumo o servidores modestos mediante cuantización GGUF, a costa de renunciar a las capacidades de visión del modelo original y de depender de una publicación de terceros no oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global) y p-RoPE |
| Parámetros totales | 30.697.345.596 (30,7B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (modelo base); no confirmado en esta cuantización |
| Tipos de cuantización | GGUF (Unsloth Dynamic 2.0; niveles concretos no disponibles) |
| Idiomas soportados | Más de 140 idiomas según el modelo base; no disponibles en los metadatos del repo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Ventana deslizante | 1024 tokens (modelo base 31B) |
| Vocabulario | 262K tokens |
| Capas | 60 (modelo base 31B) |
| Modalidades | Solo texto en esta cuantización (el base soporta texto e imagen) |
| Tamaño del repositorio | 464,5 GB |
| Pipeline declarado | image-text-to-text |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B Dense emplea un transformer denso de 60 capas con un mecanismo de atención híbrido que intercala atención local de ventana deslizante (1024 tokens) con atención global, garantizando que la última capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El vocabulario es de 262K tokens y el contexto alcanza 256K tokens.

Esta cuantización concreta es una conversión a GGUF realizada con Unsloth Dynamic 2.0, con soporte de imatrix y de MTP (Multi-Token Prediction), una técnica de decodificación especulativa que permite predecir varios tokens por paso para acelerar la generación. La variante es "text-only": se ha eliminado el codificador de visión (~550M parámetros en el modelo base) para reducir el tamaño y simplificar el despliegue en llama.cpp. No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Generación de código y matemáticas, con mejoras declaradas en benchmarks de coding y capacidades agénticas.
- Soporte nativo de function calling / tool calling.
- Soporte de agentes y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas según el modelo base.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Decodificación especulativa mediante MTP (Multi-Token Prediction) en esta cuantización.
- Sin capacidades de visión en esta variante text-only (el modelo base sí las tiene).
- Sin capacidades de audio (no presentes en el modelo base de 31B).

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD mediante tool calling y function calling, generando parches y explicaciones con un contexto de hasta 256K tokens para repositorios grandes.
- Agentes autónomos multi-paso: con soporte nativo de rol `system`, function calling y razonamiento configurable, es adecuado para orquestar tareas encadenadas (búsqueda, ejecución de herramientas, verificación de resultados).
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo, manteniendo el historial de la sesión sin truncar en la mayoría de casos reales.
- Análisis y resumen de documentos extensos: la ventana de 256K tokens permite procesar informes, contratos o libros completos en una sola pasada, con la cuantización GGUF facilitando el despliegue en servidores modestos.
- Generación de código en producción: la decodificación MTP reduce la latencia de generación, lo que ayuda en tareas interactivas de autocompletado y revisión de código.
- Razonamiento matemático y resolución de problemas: el modo de pensamiento configurable permite activar cadenas de razonamiento más largas para problemas complejos y desactivarlas para respuestas rápidas.
- Despliegue en estaciones de trabajo y servidores con GPU de gama media: al ser GGUF text-only, se puede ejecutar con llama.cpp u Ollama en equipos con 24-48 GB de VRAM según cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; para un modelo denso de 30,7B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-20 GB de VRAM, las de 8 bits unos 32-34 GB y las de 16 bits unos 62 GB. Estos valores son estimaciones generales, no datos publicados para esta cuantización concreta.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas; RTX 4090 (24 GB) para cuantizaciones de 4 bits con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantizaciones de 4 bits y contextos moderados; en GPUs de 16 GB solo con cuantizaciones muy agresivas y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Unsloth Studio y servidores compatibles con GGUF; el repo está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; el soporte MTP está orientado a reducir la latencia de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B Dense (base) | 30,7B | 256K | Texto, imagen | Apache 2.0 | Hugging Face (Google) |
| Esta cuantización (text-only MTP) | 30,7B | 256K (no confirmado) | Texto | Apache 2.0 | Hugging Face (tercero) |
| Gemma 4 26B A4B (MoE) | 26B totales / 4B activos | 256K | Texto, imagen | Apache 2.0 | Hugging Face (Google) |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (Google) |

La comparativa con modelos de otros fabricantes (por ejemplo, familias Llama o Qwen de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Esta cuantización elimina el codificador de visión: no puede procesar imágenes aunque el pipeline declarado sea `image-text-to-text`.
- Es una publicación de terceros (fermentedDairy) no oficial de Google; conviene verificar la integridad de los ficheros GGUF antes de usarlos en producción.
- El repositorio ocupa 464,5 GB, lo que sugiere que contiene múltiples niveles de cuantización; la descarga completa es costosa en disco y ancho de banda.
- Los metadatos de idiomas no están disponibles en el repo; el soporte multilingüe se hereda del modelo base pero no está verificado para esta cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base enlaza a la licencia de Gemma 4 de Google; conviene revisar ambas condiciones.
- El soporte MTP depende de que el runtime de llama.cpp utilizado lo implemente correctamente; versiones antiguas pueden no aprovecharlo o presentar problemas de compatibilidad.
- No hay descargas ni likes registrados, por lo que no existe validación comunitaria de la calidad de la cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fermentedDairy/gemma-4-31B-it-GGUF-text-only-mtp
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Guía de Unsloth para ejecutar Gemma 4: https://docs.unsloth.ai/models/gemma-4
- Benchmarks de cuantización Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guía de MTP de Unsloth: https://unsloth.ai/docs/models/mtp
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Documentación de Gemma 4 de Google: https://ai.google.dev/gemma/docs/core
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- GitHub de Google Gemma: https://github.com/google-gemma
