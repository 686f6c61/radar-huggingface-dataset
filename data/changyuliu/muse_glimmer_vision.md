# ChangyuLiu/muse_glimmer_vision

## Resumen

Muse Glimmer Vision es un codificador de percepción visual independiente (vision encoder) extraído del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por meta-models y redistribuido por ChangyuLiu en Hugging Face. Se trata de un ViT-G/14 con 50 capas, 1536 dimensiones ocultas y 1.852.639.744 parámetros, que se carga en Transformers como `MuseGlimmerVisionModel` y cuya salida aplica un pixel shuffle 2 × 2 original para producir tokens de forma `(num_merged_tokens, 6144)`.

El modelo resuelve la extracción de características de imagen (pipeline `image-feature-extraction`) de forma aislada, sin necesidad de cargar el modelo de lenguaje de 30B del que proviene. Incluye además, en un archivo separado (`projector.safetensors`), el adaptador de visión y la proyección al espacio del modelo de lenguaje, con 69.206.016 parámetros adicionales que producen tokens de 6656 dimensiones, seguidos de una normalización RMS no paramétrica final.

Su relevancia radica en que permite reutilizar el encoder visual de un modelo multimodal grande en pipelines de visión por computador, búsqueda multimodal o sistemas de recuperación de imagen, con un coste de memoria muy inferior al del modelo completo. Está publicado bajo licencia Apache 2.0, con una política de uso aguas arriba adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-G/14 (vision transformer), 50 capas, 1536 dimensiones ocultas, pixel shuffle 2 × 2 |
| Parametros totales | 1.852.639.744 (encoder visual); 69.206.016 adicionales en `projector.safetensors` (adaptador + proyección) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con política de uso aguas arriba en `USAGE_POLICY.md`) |
| Formato de pesos | safetensors (BF16); `projector.safetensors` separado |

## Arquitectura y entrenamiento

El modelo es un vision transformer ViT-G/14 de 50 capas con dimensión oculta de 1536 y 1.852.639.744 parámetros. La salida del encoder aplica el pixel shuffle 2 × 2 original, de modo que el número de tokens se reduce por un factor de 4 y la dimensión por token se multiplica por 4, dando lugar a tensores de forma `(num_merged_tokens, 6144)`. El adaptador de visión (`MuseGlimmerVisionAdapter`) y la proyección lineal al espacio de texto (`vision_projection`, sin sesgo) se distribuyen por separado en `projector.safetensors`, con 69.206.016 parámetros en total, y producen tokens de 6656 dimensiones. Tras la proyección se aplica una normalización RMS no paramétrica (`MuseGlimmerRMSNorm` con `with_scale=False`).

El modelo se obtiene por extracción del encoder visual del modelo base `meta-models/Muse-Glimmer-1.5-30B`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de entrenamiento específicas. La información disponible tampoco documenta técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Extracción de características de imagen: genera representaciones densas por token visual con forma `(num_merged_tokens, 6144)` a partir de imágenes RGB.
- Proyección al espacio multimodal: mediante `projector.safetensors` produce tokens de 6656 dimensiones compatibles con el modelo de lenguaje de Muse Glimmer 1.5 30B.
- Procesamiento de imágenes con rejilla variable: la API acepta `grid_thw` junto con `pixel_values`, lo que permite manejar resoluciones y relaciones de aspecto variables.
- Integración nativa con Transformers: se carga con `AutoImageProcessor` y `AutoModel`, y expone la clase `MuseGlimmerVisionModel`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse en la infraestructura de Inference Endpoints de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, audio ni modo de razonamiento extendido (thinking), ya que el artefacto es únicamente un encoder visual.

## Casos de uso

- Búsqueda y recuperación de imágenes: usar los embeddings de 6144 dimensiones como representación global o por región para indexar un catálogo de imágenes y recuperar las más similares mediante similitud coseno, aprovechando que el encoder funciona de forma aislada sin cargar el LLM de 30B.
- Sistemas de visión-lenguaje modulares: combinar el encoder con el `projector.safetensors` para alimentar los tokens de 6656 dimensiones a un modelo de lenguaje propio o a Muse Glimmer 1.5 30B, permitiendo sustituir el LLM sin reentrenar la parte visual.
- Clasificación y etiquetado de imágenes a escala: extraer características una sola vez y entrenar cabezas ligeras (regresión logística, MLP) para detección de contenido, moderación o categorización, reduciendo el coste frente a ejecutar un modelo multimodal completo.
- Análisis de documentos y capturas de pantalla: procesar imágenes con `grid_thw` para preservar la relación de aspecto y obtener representaciones por parche útiles en tareas de comprensión de documentos.
- Generación aumentada por recuperación multimodal (RAG visual): indexar imágenes de producto o documentación técnica y recuperar fragmentos visuales relevantes para aumentar las respuestas de un sistema de preguntas y respuestas.
- Preprocesado en pipelines de datos: generar embeddings offline de grandes volúmenes de imágenes para deduplicación, clustering o detección de near-duplicates antes de entrenar otros modelos.
- Investigación en representaciones visuales: utilizar el encoder como extractor congelado para estudiar transferencia de características, probing lineal o comparativas de encoders ViT-G/14.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del encoder en BF16 ocupan aproximadamente 3,7 GB (1.852.639.744 parámetros × 2 bytes); el repositorio completo mide 3,8 GB. Sumando `projector.safetensors` (69.206.016 parámetros, unos 0,14 GB en BF16), el total ronda los 3,9 GB de pesos, más la memoria de activaciones, que depende del número de tokens visuales y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en BF16 con lotes pequeños; para lotes grandes o imágenes de alta resolución se recomiendan GPU de 24 GB o superiores (RTX 4090, L40S, A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090). En tarjetas de 6 GB sería necesario reducir el tamaño de lote o la resolución.
- Opciones de despliegue: Transformers con PyTorch (uso documentado en la model card), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`) y servidores compatibles con la API de Transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer Vision (este modelo) | 1.852.639.744 (encoder) + 69.206.016 (proyector) | no disponible (imagen con rejilla variable) | no disponible | Apache 2.0 + política de uso | Hugging Face, Transformers |
| Muse Glimmer 1.5 30B (modelo base) | 30B (aproximado por el nombre; no verificado) | no disponible | no disponible | no disponible | Hugging Face |
| Otros encoders ViT-G/14 de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas con alternativas concretas. La única referencia directa es el modelo base `meta-models/Muse-Glimmer-1.5-30B`, del que este encoder se extrae y del que se diferencia por excluir el componente de lenguaje.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser un encoder extraído de un modelo multimodal grande, puede heredar sesgos de los datos de entrenamiento del modelo base, pero no hay información al respecto.
- Riesgo de alucinación: no aplica directamente, ya que el modelo no genera texto; el riesgo se traslada al sistema que consuma los embeddings.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni límites de resolución o número de tokens visuales; el uso de `grid_thw` sugiere que la resolución es variable, pero no se especifican máximos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a una política de uso aguas arriba (`USAGE_POLICY.md`) que debe revisarse antes de desplegar en producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en producción ni validación comunitaria. El recuento de parámetros figura como no verificado en los metadatos de Hugging Face. La salida del encoder (6144 dimensiones) no es directamente compatible con el espacio de texto hasta aplicar el adaptador y la proyección de `projector.safetensors` y la normalización RMS final.
- Dependencia de código interno: el ejemplo de uso importa `MuseGlimmerConfig`, `MuseGlimmerRMSNorm` y `MuseGlimmerVisionAdapter` desde `transformers.models.muse_glimmer`, lo que exige una versión de Transformers que incluya ese módulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChangyuLiu/muse_glimmer_vision
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia: https://huggingface.co/ChangyuLiu/muse_glimmer_vision/blob/main/LICENSE
- Política de uso: https://huggingface.co/ChangyuLiu/muse_glimmer_vision/blob/main/USAGE_POLICY.md
