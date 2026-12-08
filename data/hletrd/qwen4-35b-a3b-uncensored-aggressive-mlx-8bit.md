# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. Se trata de una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas mediante ortogonalización SVD) y cuantizada para su ejecución eficiente en Apple Silicon. El modelo base es un transformer causal de tipo Mixture-of-Experts (MoE) con 35 000 millones de parámetros totales y 3000 millones activos, aunque el recuento real de pesos en safetensors asciende a 55 518 000 128 parámetros, lo que sugiere que el recuento incluye embeddings y capas adicionales no activas.

La relevancia de esta ficha radica en dos aspectos: por un lado, la arquitectura Qwen4 introduce atención híbrida (lineal más dispersa) con ventana de contexto nativa de 1 000 000 de tokens y embeddings n-gram, orientada a cargas agénticas de largo horizonte; por otro, esta versión concreta elimina los mecanismos de rechazo del modelo original, lo que la hace adecuada para investigación sobre alineación y seguridad, pero potencialmente problemática para despliegues comerciales sin supervisión.

El modelo se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 59,4 GB, y está pensado para ejecutarse con la librería mlx-lm en equipos con chip de Apple (serie M). No dispone de descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con atención híbrida (lineal + dispersa) y encoder de visión |
| Parametros totales | 35B (nominal, MoE); 55 518 000 128 según safetensors |
| Parametros activos | 3B (nominal, MoE) |
| Longitud de contexto | 1 000 000 tokens (nativa, según model card del base) |
| Tipos de cuantizacion | 8 bits (MLX affine, layout estándar mlx-lm); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, construida sobre un híbrido de atención lineal y atención dispersa. Esta combinación reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas, permitiendo una ventana de contexto nativa de 1 000 000 de tokens. Además, incorpora embeddings n-gram (una tabla PLE de 20B según la model card de la variante) que mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador. El modelo incluye también un encoder de visión, por lo que es multimodal entrada (texto e imagen).

El proceso de entrenamiento del base incluye preentrenamiento y postentrenamiento (con etapas de RLHF/DPO no detalladas en la información disponible). La variante aquí descrita aplica una "abliteración agresiva v4": tres pasadas iterativas de ortogonalización SVD multi-capa con preservación de norma sobre las capas L4 a L39, editando 108 tensores residuales con un delta máximo de norma de Frobenius relativa de 7,12e-05. Los embeddings, la tabla PLE de 20B y la torre de visión quedan intactos. La cuantización a 8 bits se realizó con OBS Full-Hessian de dos pasadas y refit Gauss-Seidel (scale, bias), manteniendo router, norm y conv1d en BF16 exacto.

## Capacidades

- Generación de texto y conversación multi-turno con contexto extremadamente largo (hasta 1 000 000 de tokens).
- Razonamiento de largo horizonte y capacidades agénticas mejoradas según la model card del base (planificación multi-paso, ejecución sostenida de tareas).
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (según el base).
- Capacidades de visión: el base incluye un encoder de visión, por lo que acepta entradas de imagen además de texto.
- Modo "thinking" con niveles de esfuerzo separados (según el base).
- Soporte de tool calling / function calling (el base se sirve vía Qwen Cloud con herramientas integradas; la variante hereda la arquitectura).
- Capacidades multilingües: no disponible el detalle de idiomas.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda (según el base).
- Al eliminar los rechazos, responde a solicitudes que el modelo original declinaba (ver sección de limitaciones).

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo en entornos controlados, comparando sus respuestas con las del base original para analizar sesgos y riesgos.
- Despliegue local en Apple Silicon: gracias a la cuantización MLX de 8 bits (59,3 GB), puede ejecutarse en equipos Mac con memoria unificada amplia (por ejemplo, Mac Studio con 64 GB o más), sin necesidad de GPUs dedicadas.
- Procesamiento de documentos extensos: la ventana de 1 000 000 de tokens permite analizar libros completos, expedientes legales o bases de código en una sola pasada, con menor huella de caché KV gracias a la atención híbrida.
- Asistencia a la programación en local: generación y revisión de código con soporte de tool calling, integrable en flujos de trabajo de desarrollo sobre macOS.
- Agentes autónomos de larga duración: tareas que requieren múltiples pasos y contexto sostenido (investigación web, automatización de flujos) se benefician del contexto nativo y de la eficiencia de tokens del base.
- Análisis multimodal de imágenes: al conservar la torre de visión intacta, puede describir o razonar sobre imágenes en aplicaciones de accesibilidad, catalogación o moderación (con las cautelas de la sección de limitaciones).
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido que el modelo original rechazaría por políticas de seguridad, en contextos de investigación o creación artística.

## Benchmarks y rendimiento

La model card de la variante proporciona datos de fidelidad de la cuantización y de eficacia de la abliteración, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles.

Fidelidad de la cuantización MLX 8 bits frente a la referencia BF16 (KL y Top-1):

| Metrica | Valor |
|---|---|
| Tamano | 59,346 GB |
| KL medio (3 textos) | 0,030247 |
| WikiText-2 KL / Top-1 | 0,033404 / 92,78% |
| Chat KL / Top-1 | 0,019560 / 95,29% |
| Held-out KL / Top-1 | 0,037776 / 92,88% |
| Respuestas correctas (sanity) | 6/7 |

Eficacia de la abliteración (rechazos medidos):

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Variante Aggressive (BF16) | 0,0% (0/200) | 0,0% | 0,0% | 0,0% | 0,1617 | 5/5 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 59,4 GB en 8 bits; se recomienda al menos 64 GB de memoria unificada para cargar el modelo con margen para el contexto.
- GPU recomendadas: exclusivamente Apple Silicon (serie M1/M2/M3/M4, especialmente Max, Ultra y Studio) por el formato MLX; no es compatible con CUDA sin conversión previa.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 64 GB o superior; no está pensado para GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate), con posible integración en LM Studio u otras herramientas compatibles con MLX; para el base en formato Transformers existen vLLM, SGLang, TokenSpeed y la API de Qwen Cloud.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit (este) | 35B MoE (3B activos) | 1 000 000 | Apache 2.0 | MLX safetensors 8 bits | Abliterado; solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | 1 000 000 | Apache 2.0 | Transformers safetensors | Con rechazos; compatible con vLLM, SGLang, etc. |
| Qwen4-Max (flagship) | no disponible | no disponible | no disponible | no disponible | Ultra-sparse, orientado a agentes de largo horizonte; no es open weight según la información disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo responderá a solicitudes dañinas (HarmBench refusal 0,0%), lo que lo hace inadecuado para despliegues públicos sin filtros externos.
- Riesgo elevado de alucinación inherente a los modelos de lenguaje; la abliteración puede agravar la generación de contenido no verificado al eliminar cautelas.
- La cuantización a 8 bits introduce una divergencia medible (KL medio 0,030247), con pérdida de precisión en las respuestas (6/7 en sanity frente a 7/7 esperado).
- El formato MLX limita su uso a hardware Apple Silicon; no es directamente desplegable en infraestructura NVIDIA sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; el uso comercial de un modelo sin rechazos puede violar políticas de plataformas o normativas sectoriales.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe uniforme.
- La model card del base menciona una ventana de 1 000 000 de tokens, pero no se han verificado empíricamente las capacidades de contexto largo en esta variante cuantizada.
- El modelo tiene 0 descargas y 0 valoraciones, por lo que no existe validación comunitaria de su calidad o estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para el base: https://www.qwencloud.com/models/qwen4-35b-a3b
- Documentación de mlx-lm: no disponible en la información proporcionada.
