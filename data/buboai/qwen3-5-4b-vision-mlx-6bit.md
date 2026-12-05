# BuboAI/qwen3.5-4b-vision-mlx-6bit

## Resumen

BuboAI/qwen3.5-4b-vision-mlx-6bit es una conversión cuantizada a 6 bits del modelo multimodal Qwen/Qwen3.5-4B, empaquetada en formato MLX para su ejecución en hardware Apple Silicon, tanto en macOS como en iOS. El autor de la conversión es BuboAI, mientras que el modelo base procede del equipo Qwen. El objetivo es hacer viable un modelo visión-lenguaje de 4.539 millones de parámetros en dispositivos Apple con memoria unificada limitada, reduciendo el peso del repositorio a 4,11 GB mediante cuantización afín de 6 bits con grupo de tamaño 64.

El modelo resuelve el problema de desplegar inferencia multimodal (image-text-to-text) en entornos Apple sin depender de GPUs dedicadas, apoyándose en la librería MLX y en el ecosistema mlx-vlm. Resulta relevante porque permite ejecutar tareas de descripción de imágenes, respuesta a preguntas visuales y conversación multimodal directamente en Mac y dispositivos iOS, con una ventana de contexto gestionada dinámicamente en tiempo de ejecución mediante caché KV configurable (2K, 4K, 8K o 16K o más).

La ficha se basa exclusivamente en los metadatos y la model card publicados; no se dispone de información detallada sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Caché KV dinámica en tiempo de ejecución: 2K / 4K / 8K / 16K+ |
| Tipos de cuantizacion | 6 bits afín (affine), group_size=64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización MLX |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo multimodal de tipo visión-lenguaje (pipeline image-text-to-text) derivado de Qwen/Qwen3.5-4B, con 4.539 millones de parámetros totales. No se especifican en la model card los detalles de la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, codificador visual ni estrategia de fusión multimodal). Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable de esta publicación no reside en el entrenamiento, sino en la conversión: se aplica cuantización afín de 6 bits con group_size=64 sobre los pesos originales y se empaqueta en formato MLX para aprovechar la memoria unificada de los chips Apple. La gestión de contexto se realiza mediante una caché KV dinámica configurable en tiempo de ejecución (2K, 4K, 8K, 16K o más), lo que permite ajustar el consumo de memoria según la tarea.

## Capacidades

- Generación de texto conversacional en un contexto multimodal.
- Comprensión de imágenes y texto combinados (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y diálogo sobre contenido visual.
- Conversación multi-turno con gestión dinámica de contexto mediante caché KV.
- Ejecución en Apple Silicon (macOS e iOS) a través de MLX y mlx-vlm.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en macOS: integración en una aplicación de escritorio que reciba capturas de pantalla o fotos y genere descripciones o respuestas en lenguaje natural, aprovechando la cuantización de 6 bits para mantener un consumo de memoria contenido en equipos con memoria unificada.
- Aplicaciones iOS de accesibilidad: un modelo de 4,11 GB puede empaquetarse en apps que describan el entorno a partir de la cámara del dispositivo, ofreciendo narración visual a personas con discapacidad visual.
- Procesamiento local de documentos escaneados: extracción de información de facturas, tickets o formularios a partir de imágenes, con la ventaja de que los datos no salen del dispositivo.
- Chatbot multimodal de atención al cliente en Mac: gestión de conversaciones multi-turno donde el usuario adjunta imágenes de productos o errores, con contexto configurable hasta 16K o más para hilos largos.
- Etiquetado y catalogación de imágenes en flujos de trabajo creativos: generación automática de descripciones y metadatos para bibliotecas fotográficas locales, ejecutándose en el propio Mac del usuario.
- Prototipado e investigación en visión-lenguaje: evaluación rápida de un VLM de 4B en hardware Apple sin necesidad de GPUs dedicadas, útil para experimentar con prompts y estrategias de cuantización.
- Asistente educativo sobre imágenes: explicación de diagramas, gráficos o figuras científicas en aplicaciones de estudio para iPad o Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,11 GB en cuantización de 6 bits; la inferencia requiere memoria adicional para la caché KV, que crece según la longitud de contexto configurada (2K, 4K, 8K, 16K+).
- Hardware objetivo: chips Apple Silicon (series M1, M2, M3, M4 y posteriores) en macOS, y dispositivos iOS compatibles con MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el formato MLX está orientado a Apple Silicon.
- Cabe en equipos consumer Apple: sí, en Macs con memoria unificada suficiente (se recomienda al menos 8 GB, preferiblemente 16 GB para contextos largos).
- Opciones de despliegue: MLX y mlx-vlm en macOS e iOS; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/qwen3.5-4b-vision-mlx-6bit | 4.539 M | 2K–16K+ (caché dinámica) | MLX safetensors (6 bits) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4.539 M (aprox.) | No disponible | safetensors (precisión original) | Apache 2.0 | Hugging Face |
| Otras conversiones MLX del mismo modelo base | No disponible | No disponible | MLX | Apache 2.0 | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Al ser una conversión cuantizada a 6 bits, puede existir una degradación de precisión respecto al modelo base en tareas sensibles, aunque el impacto suele ser moderado en este nivel de cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje; las descripciones de imágenes pueden contener detalles inventados.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos de los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.5-4B, que conviene revisar.
- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Dependencia del ecosistema MLX: no es directamente utilizable en GPUs NVIDIA ni en frameworks como vLLM o TGI sin conversión adicional.
- El rendimiento y la latencia dependen del chip Apple y de la memoria unificada disponible; contextos largos incrementan el consumo de memoria de la caché KV.
- El repositorio no registra descargas ni valoraciones, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-mlx-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
