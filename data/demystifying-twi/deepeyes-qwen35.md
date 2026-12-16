# demystifying-twi/deepeyes-qwen35

## Resumen

DeepEyes-Qwen3.5 es un modelo multimodal derivado de Qwen/Qwen3.5-9B, publicado por el usuario demystifying-twi en Hugging Face bajo licencia Apache 2.0. El modelo se presenta como un fine-tune con entrenamiento por refuerzo (RL) orientado a tareas de razonamiento visual, a juzgar por las etiquetas `deepeyes`, `multimodal` y `rl` de su repositorio. Con aproximadamente 9.000 millones de parámetros, se posiciona en la categoría de modelos multimodales de tamaño medio, pensados para despliegue en una sola GPU de gama alta.

El interés principal radica en que combina la base Qwen3.5-9B con un pipeline de RL que busca mejorar el razonamiento sobre imágenes, un ámbito donde los modelos de 9B suelen tener margen de mejora frente a alternativas de mayor tamaño. El repositorio ocupa 94,1 GB, lo que sugiere la presencia de múltiples checkpoints o pesos en varios formatos junto con el modelo base.

No obstante, la información pública disponible es muy limitada: no hay pipeline declarado, no se especifican idiomas, no consta documentación técnica en la model card y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-9B (detalles de vision no disponibles) |
| Parametros totales | Aproximadamente 9.000 millones (según modelo base Qwen3.5-9B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo con safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 94,1 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parámetros. Las etiquetas del repositorio indican `multimodal` y `rl`, lo que apunta a una adaptación con capacidades de visión y a un entrenamiento posterior mediante refuerzo, presumiblemente para mejorar el razonamiento sobre contenido visual (el nombre "deepeyes" sugiere esta orientación). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como DPO o GRPO.

Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, ventanas deslizantes, etc.). El tamaño del repositorio (94,1 GB) es sensiblemente mayor que el de un único checkpoint de 9B en fp16 (aproximadamente 18 GB), lo que sugiere la inclusión de múltiples variantes de pesos, checkpoints intermedios o componentes adicionales del pipeline multimodal.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen3.5-9B.
- Capacidades multimodales (procesamiento de imágenes junto con texto), según la etiqueta `multimodal`.
- Razonamiento visual reforzado mediante RL, presumiblemente orientado a tareas de tipo DeepEyes (análisis detallado de imágenes).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el entrenamiento con RL sugiere cierta capacidad de razonamiento iterativo, pero no está documentado.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos e imágenes técnicas: el modelo puede recibir una captura de un diagrama o una tabla escaneada y generar explicaciones textuales, aprovechando la base Qwen3.5-9B para el razonamiento y la componente multimodal para la entrada visual.
- Asistencia en inspección visual de calidad: en un pipeline de fabricación, el modelo podría analizar fotos de productos y emitir descripciones o clasificaciones de defectos, integrándose vía API si se sirve con vLLM o TGI.
- Generación de descripciones accesibles: a partir de imágenes, producir texto alternativo detallado para plataformas de accesibilidad, usando el razonamiento reforzado para no limitarse a etiquetas superficiales.
- Preguntas y respuestas sobre gráficos y figuras: en un contexto educativo o de investigación, el modelo puede responder preguntas sobre gráficos científicos o diagramas, aprovechando la ventana de contexto del modelo base (longitud exacta no confirmada).
- Prototipado de agentes visuales: con acceso restringido y licencia Apache 2.0, es adecuado para experimentación en investigación sobre razonamiento visual con RL, siempre que se acepten las condiciones de acceso.
- Extracción de información de capturas de pantalla: en tareas de automatización de interfaz, el modelo podría interpretar pantallas y generar acciones textuales, aunque el soporte de tool calling no está confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-20 GB en fp16/bf16 para un modelo de 9B; alrededor de 10-12 GB en cuantización de 8 bits; aproximadamente 5-7 GB en cuantización de 4 bits (estimaciones basadas en el tamaño del modelo base, no confirmadas para esta variante multimodal).
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para fp16; GPUs con 12-16 GB podrían servir en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF (no confirmadas en el repo); el acceso restringido puede complicar la descarga automatizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepEyes-Qwen3.5 (este) | ~9B | No disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen3.5-9B (base) | ~9B | No disponible | Apache 2.0 | Público en Hugging Face |
| Qwen2.5-VL-7B | ~7B | 32K (referencia) | Apache 2.0 | Público |
| InternVL2.5-8B | ~8B | No disponible | Apache 2.0 (verificar) | Público |

La comparativa se limita a modelos de tamaño similar con capacidades multimodales; los datos de rendimiento de DeepEyes-Qwen3.5 no están disponibles, por lo que no es posible establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede bloquear descargas automatizadas en CI/CD o pipelines de producción.
- Ausencia de documentación técnica: no hay model card con detalles de entrenamiento, datos, evaluación ni idiomas, lo que dificulta la reproducibilidad y la evaluación de riesgos.
- Riesgo de alucinación: como todo modelo generativo de 9B, puede inventar detalles en descripciones visuales; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, no documentados en esta ficha.
- Limitaciones de contexto e idioma: no se especifican; se desconocen los idiomas soportados y la ventana de contexto efectiva.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated y la falta de documentación añaden incertidumbre sobre el uso en producción.
- Tamaño del repositorio (94,1 GB): implica requisitos de almacenamiento considerables y posiblemente múltiples checkpoints; conviene inspeccionar el contenido antes de descargar.
- Sin benchmarks: no hay evidencia publicada de que el fine-tune con RL mejore efectivamente al modelo base en tareas visuales.

## Enlaces

- Hugging Face: https://huggingface.co/demystifying-twi/deepeyes-qwen35
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
