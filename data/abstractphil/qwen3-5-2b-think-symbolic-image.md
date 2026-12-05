# AbstractPhil/qwen3.5-2b-think-symbolic-image

## Resumen

Lucia 2B v1.2 es un adaptador LoRA sobre el modelo multimodal Qwen3.5-2B, desarrollado por AbstractPhil. Su propósito es especializar al modelo base en la tarea de leer imágenes fotográficas mediante un razonamiento simbólico estructurado: genera una cadena de pensamientos en lenguaje natural con pasos nombrados (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say), seguida de formulaciones concretas (caption, prompt, tags, crítica) y de preguntas con sus respuestas clasificadas como hecho de la imagen, deducción de la cadena o desconocido.

La versión 1.2 reproduce a escala 2B la receta de Lucia 4B v1.2: se entrenó con 91.138 filas (frente a las 20.836 de la versión 1), en una sola pasada de 10.137 pasos, e incorpora un segundo objetivo que mantiene las respuestas del adaptador cerca de las del modelo base en peticiones ordinarias. El adaptador se distribuye con licencia Apache 2.0 y está pensado para inferencia en inglés con decodificación greedy y sin system prompt.

El modelo es relevante porque demuestra que un adaptador pequeño (0,3 GB de repositorio) puede imponer una estructura de razonamiento interpretable y verificable sobre un VLM de 2B parámetros, con pasos auditables y preguntas etiquetadas por su grado de certeza, lo que facilita su uso en pipelines donde se requiere trazabilidad de las descripciones generadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen3.5-2B (image-text-to-text) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-2B tiene 2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen3.5-2B) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un modelo vision-language de 2B parámetros que procesa imagen y texto. El adaptador LoRA se entrena para producir una salida estructurada en líneas: primero una cadena de pensamientos con pasos nombrados de un vocabulario fijo de 16 operaciones (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say), luego las formulaciones (caption, prompt, tags, crítica por profundidad) y finalmente preguntas con respuesta y justificación etiquetada como `[record]`, `[chain]` o `[unknown]`. La longitud de la cadena varía según la profundidad solicitada: 1-2 pensamientos para una mirada rápida, 3-5 para una mirada cercana y 6-10 para una mirada larga.

El entrenamiento usó 91.138 filas provenientes del dataset thought-symbolic-image-recaptioned (release 5), compuesto por lecturas de fotografías DOCCI y COCO 2017, imágenes de la National Gallery of Art y especificaciones dibujadas, generadas por modelos de OpenAI, Google y DeepSeek y filtradas por revisión ciega. Se excluyeron 3.718 filas de COCO 2017 con otras licencias, 609 filas de imágenes reservadas para evaluación y 16 filas sin imagen disponible. El entrenamiento se realizó en una sola pasada (10.137 pasos) e incorporó un segundo objetivo que ancla las elecciones de siguiente token del adaptador a las del modelo base en peticiones ordinarias, de modo que el adaptador solo altera el comportamiento cuando se solicita una lectura de imagen. Ninguna fila de entrenamiento fue escrita por modelos Claude ni por modelos del proyecto entrenados con filas de Claude.

## Capacidades

- Generación de descripciones estructuradas de imágenes fotográficas con cadena de pensamientos explícita y pasos nombrados.
- Producción de caption, prompt de generación, etiquetas (tags) y crítica de la imagen con distintos niveles de profundidad.
- Formulación de preguntas sobre la imagen con respuesta y clasificación de la certeza (`[record]`, `[chain]`, `[unknown]`).
- Razonamiento visual multi-paso con operaciones simbólicas definidas (conteo, relación espacial, forma, luz, color, estado de ánimo, intención, narrativa, comparación, cambio, verificación).
- Capacidad de nombrar texto legible en la imagen cuando se le pregunta directamente por la rotulación (0,93 de acierto frente a 0,88 del modelo base en el conjunto de evaluación).
- Conversación multi-turno en inglés (pipeline image-text-to-text, tag conversational).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes autónomos ni de razonamiento multi-paso fuera del formato de lectura aprendido.

## Casos de uso

- Catalogación de archivos fotográficos: el modelo genera descripciones estructuradas con campos separados (caption, tags, prompt) que se pueden indexar directamente en bases de datos de imágenes, aprovechando la consistencia del formato de salida.
- Accesibilidad y texto alternativo: producción de descripciones de imágenes para lectores de pantalla, con la ventaja de que la cadena de pensamientos permite auditar por qué se afirma cada detalle.
- Análisis de colecciones de arte: las lecturas de imágenes de la National Gallery of Art en el entrenamiento permiten usar el modelo para generar fichas descriptivas y críticas de obras pictóricas.
- Verificación de contenido visual en pipelines de moderación: las preguntas etiquetadas como `[record]` o `[unknown]` permiten distinguir entre hechos observados y deducciones, facilitando la revisión humana de las descripciones generadas.
- Generación de prompts para modelos de difusión: la línea `prompt` de cada lectura produce directamente un prompt de texto para generación de imágenes a partir de una foto de referencia.
- Extracción de texto en imágenes: cuando se le pregunta explícitamente por la rotulación, el modelo transcribe palabras visibles con una tasa de acierto comparable a la del modelo base, útil para indexar carteles o etiquetas.
- Investigación en interpretabilidad: la estructura de pasos nombrados y la clasificación de certeza hacen del modelo un banco de pruebas para estudiar razonamiento visual simbólico en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas cualitativas y comparativas internas:

| Métrica | Lucia 2B v1.2 | Qwen3.5-2B (base) |
|---|---|---|
| Peticiones ordinarias respondidas en formato de lectura (326 evaluadas) | 0 | No aplica (versión 1: 270) |
| Nombra una palabra visible en mirada cercana (245 imágenes sin nombres propios) | 57 | 160 |
| Nombra una palabra visible en mirada larga | 119 | No disponible |
| Acierto al nombrar rotulación preguntada directamente | 0,93 | 0,88 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,3 GB; el modelo base Qwen3.5-2B en bfloat16 requiere aproximadamente 4-5 GB, por lo que el conjunto completo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: sí, con cuantización de 8 bits o 4 bits del modelo base en GPUs de 8 GB o menos.
- Opciones de despliegue: transformers 5 o superior con peft 0.18 o superior (requisito explícito de la model card); el adaptador se puede fusionar con `merge_and_unload()` para servir con vLLM o TGI una vez convertido el modelo fusionado.
- Latencia y throughput estimados: no disponibles.
- Configuración de inferencia requerida: thinking desactivado, decodificación greedy, sin system prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lucia 2B v1.2 (este) | 2B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face | Especializado en lectura simbólica de imágenes en inglés |
| Lucia 4B v1.2 | 4B (base) + LoRA | No disponible | No disponible | Hugging Face | Misma receta a mayor escala; referencia directa del autor |
| Qwen3.5-2B | 2B | No disponible | No disponible | Hugging Face | Modelo base; descripción libre sin estructura de pasos |
| Lucia 2B v1 | 2B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face (tag `lucia-v1`) | Versión anterior con 20.836 filas y dos pasadas |

## Limitaciones y advertencias

- El adaptador solo está entrenado en inglés; las respuestas en otros idiomas no están garantizadas.
- Requiere seguir estrictamente el modo de inferencia indicado (thinking desactivado, greedy, sin system prompt); un system prompt no visto en entrenamiento provoca que el modelo sobreescriba el formato.
- La model card advierte de que el modelo puede nombrar palabras visibles en la imagen con menor frecuencia que el modelo base en miradas cercanas (57 de 245 frente a 160), aunque mejora en miradas largas y en preguntas directas sobre la rotulación.
- Riesgo de alucinación en los pasos de razonamiento: las etiquetas `[record]`, `[chain]` y `[unknown]` ayudan a distinguir hechos de deducciones, pero no eliminan la posibilidad de descripciones incorrectas.
- El modelo está especializado en fotografía y pintura; su rendimiento en otros dominios visuales (diagramas técnicos, capturas de pantalla) no está documentado.
- Los pesos del adaptador se distribuyen con licencia Apache 2.0, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse para uso comercial.
- El repositorio es un registro de investigación; la versión oficial se publica en AbstractPowered/lora-qwen3.5-2b-think-symbolic-image, por lo que conviene usar esa copia en producción.
- No se documentan evaluaciones de sesgo; al entrenarse con descripciones generadas por modelos de terceros, puede heredar sesgos de esos generadores.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- Versión oficial: https://huggingface.co/AbstractPowered/lora-qwen3.5-2b-think-symbolic-image
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo hermano 4B: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image
- Dataset de entrenamiento: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Dataset de captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Release 5 del dataset: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned/tree/cac40b93d7b063aafd0cb70d3c1b1a7a100562ef
- Imagen de ejemplo COCO 2017: https://cocodataset.org/#explore?id=376084
