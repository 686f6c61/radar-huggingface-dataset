# mzakersh/NIL-Parsi-Sare-2B-MLX-8bit

## Resumen

NIL-Parsi-Sare-2B-MLX-8bit es una compilación cuantizada del modelo Genave 2B, un ajuste fino de Gemma 2 2B IT desarrollado por Neural Intelligence Labs (publicado bajo el usuario mzakersh) para la edición y reescritura de texto en persa. Su propósito es convertir prosa administrativa o recargada en persa contemporáneo y legible (فارسی سره), preservando el significado, el tono, los nombres propios, las citas, los números y los identificadores. Puede devolver un pasaje sin cambios si ya cumple con ese registro.

Esta versión concreta emplea cuantización afín de 8 bits con grupos de 64 sobre los pesos del checkpoint completo, reduciendo el archivo de pesos de 5,23 GB a 2,78 GB. Conserva las tensiones de normalización en FP32, el tokenizador y la plantilla de chat del modelo original. Está empaquetada en formato MLX, por lo que su ejecución está orientada a Apple Silicon mediante la librería `mlx-lm`.

El modelo cuenta con 2.614.341.888 parámetros y una ventana de contexto no especificada en la información disponible. Es relevante porque aborda una tarea lingüística muy específica (normalización estilística del persa) con un modelo pequeño que cabe en equipos de consumo y con una evaluación comparativa frente a los pesos completos que documenta la degradación introducida por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, ajuste fino de Gemma 2 2B IT) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afín con grupos de 64 (pesos); tensores de normalización en FP32 |
| Idiomas soportados | Persa (fa) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 2 2B IT, un transformer decoder-only denso de aproximadamente 2.600 millones de parámetros. Sobre esa base, Neural Intelligence Labs realizó un ajuste fino supervisado orientado a la tarea de copyediting en persa, empleando el dataset `mzakersh/Farsi-Sare`. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica de esta publicación no reside en la arquitectura, sino en el proceso de cuantización: se aplica cuantización afín de 8 bits con tamaño de grupo 64, manteniendo en FP32 las tensiones de normalización, el tokenizador y la plantilla de chat. La model card indica que, para reproducir exactamente la política de evaluación, es necesario convertir la salida de normalización al dtype de activación (comportamiento de Unsloth Zoo, invocable mediante `set_mlx_norm_output_cast_to_input_dtype(True, model)`). El ajuste fino original se realizó sobre Gemma 2 2B IT y la cuantización se aplicó después.

## Capacidades

- Reescritura y edición de texto en persa: transforma prosa burocrática o recargada en persa contemporáneo y fluido.
- Preservación de entidades: mantiene nombres propios, identificadores, citas, números, fechas y cantidades monetarias.
- Preservación de significado y tono: la evaluación reporta 72/80 pasajes con significado preservado.
- Detección de texto ya adecuado: devuelve sin cambios pasajes que ya cumplen el registro objetivo (28/32 en la evaluación).
- Generación de texto conversacional: pipeline `text-generation` con plantilla de chat.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al persa según los metadatos del modelo.

## Casos de uso

- Normalización de documentación administrativa: reescribir circulares, avisos y comunicados oficiales en persa hacia un registro contemporáneo y legible, conservando fechas, importes y referencias normativas.
- Edición editorial de artículos: pulir borradores periodísticos o académicos en persa eliminando construcciones arcaicas o ampulosas sin alterar citas textuales.
- Localización de interfaz y microcopy: adaptar mensajes de producto, notificaciones y textos de ayuda a un persa natural y directo, manteniendo identificadores técnicos intactos.
- Preprocesado para pipelines de NLP: normalizar estilísticamente corpus persas antes de tareas posteriores de análisis, indexación o entrenamiento.
- Asistencia a traductores: como paso de post-edición sobre traducciones al persa que suenan rígidas o calcadas de otra lengua.
- Revisión de correspondencia corporativa: reescribir correos y comunicaciones internas para hacerlas más claras y directas, preservando nombres de personas y departamentos.
- Filtrado de texto ya correcto: integrarlo en un pipeline que decida si un pasaje requiere edición o puede publicarse tal cual, gracias a su comportamiento de copia exacta en pasajes ya adecuados.

## Benchmarks y rendimiento

La model card incluye una evaluación comparativa entre los pesos completos y esta versión MLX de 8 bits, con idénticos prompts y decodificación greedy sobre 80 pasajes sintéticos en persa, evaluados a ciegas por revisores.

| Medida | Pesos completos | MLX 8 bits |
|---|---:|---:|
| Significado preservado | 73/80 | 72/80 |
| Cambios de significado con consecuencias | 6/80 | 7/80 |
| Ediciones útiles que preservan el significado | 17/48 | 18/48 |
| Pasajes adecuados copiados exactamente | 28/32 | 28/32 |
| Texto protegido anotado preservado | 62/62 | 62/62 |

Las salidas fueron textualmente idénticas en 74 de los 80 pasajes tras recortar espacios. La única regresión pareada de significado afectó a una comprobación de compatibilidad previa a la instalación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unificada estimada: el archivo de pesos ocupa 2,78 GB en 8 bits; en ejecución sobre Apple Silicon conviene reservar entre 4 y 6 GB de memoria unificada para pesos, caché KV y overhead.
- Plataforma objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX; la model card no reporta compatibilidad con CUDA.
- GPU de consumo: cabe holgadamente en equipos con 8 GB o más de memoria unificada; no se documenta ejecución en GPUs NVIDIA o AMD.
- Despliegue: `mlx-lm` (versión de referencia 0.32.2 con MLX 0.32.5). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación se realizó en un Mac con Apple Silicon; el rendimiento en telefonía y la fiabilidad sobre persa natural no se han medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NIL-Parsi-Sare-2B-MLX-8bit | 2,61 B | No disponible | Edición de persa, 8 bits MLX | Gemma | Hugging Face |
| Genave-2B (pesos completos) | 2,61 B | No disponible | Edición de persa, precisión completa | Gemma | Hugging Face |
| Gemma 2 2B IT (base) | 2,61 B | No disponible | Asistente general multilingüe | Gemma | Hugging Face |

La comparación con alternativas especializadas en edición de persa no está disponible en la información proporcionada. Frente a la base Gemma 2 2B IT, este modelo se distingue por el ajuste fino específico y por la cuantización, no por capacidades generales adicionales.

## Limitaciones y advertencias

- Evaluación limitada: solo 80 pasajes sintéticos; no se ha medido el rendimiento sobre persa natural ni en dispositivos móviles.
- Regresión por cuantización: se observó un cambio de significado con consecuencias adicional respecto a los pesos completos (7/80 frente a 6/80).
- Riesgo de alucinación y de alteración semántica: aunque el modelo prioriza preservar el significado, un 8,75 % de los pasajes evaluados sufrió cambios de significado relevantes.
- Idiomas: entrenado y evaluado únicamente en persa; no se garantiza un comportamiento correcto en otros idiomas.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar su uso con documentos largos.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use y a la Prohibited Use Policy; es necesario incluir el aviso de modificación que acompaña a los pesos.
- Plataforma: dependencia de MLX y Apple Silicon; no hay artefactos para CUDA ni para motores de inferencia habituales en servidores.
- Reproducibilidad: para igualar la evaluación hay que aplicar la conversión de salida de normalización al dtype de activación (Unsloth Zoo), lo que introduce una dependencia adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzakersh/NIL-Parsi-Sare-2B-MLX-8bit
- Modelo base (Genave-2B): https://huggingface.co/mzakersh/Genave-2B
- Checkpoint completo fijado: https://huggingface.co/mzakersh/Genave-2B/tree/d65adf9cc72e899a28b07842121706e18990a7b5
- Dataset Farsi-Sare: https://huggingface.co/datasets/mzakersh/Farsi-Sare
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy
