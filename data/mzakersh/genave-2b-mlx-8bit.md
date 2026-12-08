# mzakersh/Genave-2B-MLX-8bit

## Resumen

Genave-2B-MLX-8bit es una versión cuantizada a 8 bits del modelo Genave-2B, un ajuste fino de Gemma 2 2B IT desarrollado por Neural Intelligence Labs y distribuido en Hugging Face por el usuario mzakersh. Su propósito es la edición de texto en persa: reescribir pasajes burocráticos o recargados hacia un registro de "فارسی سره" contemporáneo y legible, preservando el significado, el tono, los nombres propios, las citas, los identificadores y las cifras. Si un fragmento ya es adecuado, el modelo lo devuelve sin cambios.

La relevancia de este artefacto es doble. Por un lado, demuestra un caso de uso muy específico (copyediting monolingüe en farsi) sobre una base pequeña de 2.614.341.888 parámetros, lo que lo hace desplegable en hardware modesto. Por otro, la publicación incluye una evaluación comparativa entre los pesos completos y la versión MLX de 8 bits, con revisión ciega de 80 pasajes sintéticos, algo poco habitual en cuantizaciones de este tamaño.

Técnicamente se trata de un transformer decoder-only de la familia Gemma 2, con cuantización afín de 8 bits y grupos de 64, empaquetado en formato MLX (safetensors) para ejecución en Apple Silicon mediante mlx-lm. El repositorio ocupa 2,8 GB y el archivo de pesos 2,78 GB, frente a los 5,23 GB del checkpoint completo. La licencia es la de Gemma, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), ajuste fino sobre Gemma 2 2B IT |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | afín de 8 bits con grupos de 64 (MLX); tensores de normalización en FP32 |
| Idiomas soportados | persa (fa) |
| Licencia | Gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | safetensors (MLX), 2,78 GB de pesos, 2,8 GB de repositorio |

## Arquitectura y entrenamiento

El modelo parte de Gemma 2 2B IT, un transformer decoder-only de Google con atención y FFN estándar para esa escala, y fue ajustado por Neural Intelligence Labs para la tarea de edición de texto persa. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El único dato sobre datos es la referencia al dataset mzakersh/Farsi-Sare, que da nombre a la tarea y al estilo objetivo (فارسی سره).

La innovación técnica de esta publicación concreta no está en la arquitectura, sino en el proceso de cuantización y su validación. Se aplica cuantización afín de 8 bits con grupos de 64 sobre los pesos, manteniendo en FP32 los tensores de normalización, el tokenizer y la plantilla de chat. La model card indica que, para reproducir la política de evaluación, los tensores de normalización deben convertirse al dtype de activación; en entornos con Unsloth Zoo instalado se consigue llamando a `set_mlx_norm_output_cast_to_input_dtype(True, model)` antes de la generación. La evaluación se realizó con MLX 0.32.5 y MLX-LM 0.32.2 sobre Apple Silicon.

## Capacidades

- Edición y reescritura de texto en persa hacia un registro contemporáneo y claro (فارسی سره), preservando el significado.
- Conservación explícita de entidades protegidas: nombres, identificadores, citas textuales, números, fechas y montos.
- Detección de pasajes ya adecuados: el modelo puede devolver el texto de entrada sin modificaciones (28 de 32 pasajes idóneos copiados exactamente en la evaluación).
- Generación de texto conversacional con plantilla de chat (pipeline text-generation).
- Ejecución local en Apple Silicon mediante mlx-lm.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento extendido.
- Capacidad multilingüe limitada al persa según la metadata del modelo.

## Casos de uso

- Edición editorial de prensa en farsi: el modelo reescribe notas administrativas o traducciones literales hacia un persa más natural, manteniendo cifras y citas intactas, lo que reduce el trabajo de corrección manual en redacciones.
- Normalización de comunicaciones institucionales: comunicados, circulares y avisos internos redactados en registro burocrático pueden pasarse por el modelo para obtener una versión legible sin alterar fechas, importes ni nombres de departamentos.
- Localización de documentación técnica al persa: tras una traducción automática, el modelo actúa como segunda pasada de estilo, eliminando calcos y construcciones forzadas antes de publicar.
- Preparación de contenido para interfaces de usuario: microcopy, mensajes de error y textos de ayuda en aplicaciones persas pueden reescribirse para mayor claridad, dado el bajo coste de inferencia de un modelo de 2B.
- Limpieza de corpus para entrenamiento: al conservar números e identificadores, puede usarse para homogeneizar el registro de textos crudos antes de incorporarlos a un dataset mayor.
- Asistencia a correctores humanos: integrado en un editor con plantilla de chat, ofrece una propuesta de reescritura que el revisor acepta o descarta, aprovechando que el modelo devuelve el original cuando ya es adecuado.
- Despliegue en portátiles Apple: al estar en formato MLX de 8 bits y 2,78 GB, permite edición de texto en local sin GPU dedicada, útil para periodistas o traductores que trabajan con material sensible.

## Benchmarks y rendimiento

La model card incluye una evaluación comparativa entre los pesos completos y la versión MLX de 8 bits sobre 80 pasajes sintéticos en persa, con decodificación greedy, prompts idénticos y revisión ciega por pares. Los resultados son los siguientes:

| Medida | Pesos completos | MLX 8 bits |
|---|---:|---:|
| Significado preservado | 73/80 | 72/80 |
| Cambios de significado con consecuencias | 6/80 | 7/80 |
| Ediciones útiles que preservan el significado | 17/48 | 18/48 |
| Pasajes idóneos copiados exactamente | 28/32 | 28/32 |
| Texto protegido anotado preservado | 62/62 | 62/62 |

Las salidas fueron textualmente idénticas en 74 de los 80 pasajes tras recortar espacios. La única regresión de significado en la comparación por pares afectó a una comprobación de compatibilidad previa a la instalación, y fue confirmada por revisión ciega independiente de las seis salidas que cambiaron. No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Pesos en formato MLX de 8 bits: 2,78 GB en disco; el repositorio completo ocupa 2,8 GB.
- VRAM/unified memory estimada para inferencia: en torno a 3-4 GB considerando pesos, caché KV y overhead del runtime; no se especifica cifra oficial.
- Hardware objetivo: Apple Silicon (Mac con memoria unificada). La evaluación se realizó en un Mac; no se documentan resultados en GPU NVIDIA ni en CPU x86.
- Cabe en equipos consumer Apple con 8 GB o más de memoria unificada, siempre que el sistema operativo y el runtime MLX estén actualizados.
- Despliegue mediante mlx-lm (versiones de referencia: MLX 0.32.5, MLX-LM 0.32.2). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card señala que el rendimiento en teléfono y la fiabilidad sobre persa natural no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genave-2B-MLX-8bit | 2,61 B | no disponible | Edición de texto en persa, 8 bits MLX | Gemma | Hugging Face |
| Genave-2B (pesos completos) | 2,61 B | no disponible | Edición de texto en persa, FP | Gemma | Hugging Face, checkpoint fijado |
| Gemma 2 2B IT | 2,61 B | no disponible en esta ficha | Modelo generalista multilingüe | Gemma | Hugging Face, Google |

La comparación con alternativas de la misma categoría (correctores o editores en persa de tamaño similar) no está disponible en la información proporcionada. Frente a Gemma 2 2B IT, la diferencia es el ajuste fino específico y la cuantización validada; frente al checkpoint completo de Genave-2B, la diferencia es el formato MLX y el tamaño (2,78 GB frente a 5,23 GB) con una degradación mínima medida.

## Limitaciones y advertencias

- La evaluación se realizó sobre 80 pasajes sintéticos; no hay medición sobre persa natural ni sobre dominios reales, por lo que la generalización es incierta.
- Se observó una regresión de significado respecto a los pesos completos (7/80 frente a 6/80) y una tasa no desdeñable de cambios de significado con consecuencias (6-7 de cada 80 pasajes).
- El modelo puede introducir cambios semánticos sutiles al reescribir; requiere revisión humana en contextos legales, médicos o financieros.
- Capacidad monolingüe en persa: no debe esperarse buen rendimiento en otros idiomas.
- La licencia Gemma impone condiciones de uso, incluida la Prohibited Use Policy; es necesario revisar los términos antes de un uso comercial y conservar el aviso de modificación que acompaña a los pesos.
- Solo se documenta ejecución en Apple Silicon con MLX; no hay soporte verificado para GPU NVIDIA, CPU x86 ni otros runtimes.
- El rendimiento en dispositivos móviles no está medido.
- No se documentan sesgos específicos, pero al derivar de Gemma 2 2B IT hereda los sesgos del modelo base y de los datos de ajuste, no descritos.
- Riesgo de alucinación no cuantificado; en tareas de reescritura el riesgo principal es la alteración de contenido protegido, mitigada parcialmente por los resultados de la evaluación (62/62 en texto protegido anotado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzakersh/Genave-2B-MLX-8bit
- Modelo base (pesos completos): https://huggingface.co/mzakersh/Genave-2B
- Checkpoint completo fijado: https://huggingface.co/mzakersh/Genave-2B/tree/d65adf9cc72e899a28b07842121706e18990a7b5
- Dataset Farsi-Sare: https://huggingface.co/datasets/mzakersh/Farsi-Sare
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy
