# Javier-grau/clasificador-muchocine-beto

## Resumen

clasificador-muchocine-beto es un modelo de clasificación de texto en español desarrollado por el usuario Javier-grau. Se trata de un fine-tuning de BETO (dccuchile/bert-base-spanish-wwm-cased), el modelo BERT preentrenado en español del grupo DCC de la Universidad de Chile, ajustado sobre el dataset `rubrix/frases_muchocine` para predecir la valoración de una reseña cinematográfica en una escala de una a cinco estrellas.

El modelo resuelve una tarea concreta de análisis de sentimiento granular: no se limita a positivo/negativo, sino que asigna una de cinco categorías ordinales (LABEL_0 a LABEL_4) correspondientes a la puntuación de la reseña. El entrenamiento se realizó sobre la columna `review_summary` (el titular o resumen de la reseña), no sobre el cuerpo completo del texto, lo que condiciona su uso en producción.

Con 109.854.725 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto que puede ejecutarse en CPU y en GPUs de consumo. Su relevancia es limitada: se trata de un experimento académico o de portafolio con 18 descargas y sin licencia declarada, por lo que no está pensado como componente de producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base spanish wwm cased |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BETO base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español (implícito por el modelo base y el dataset; no declarado formalmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `dccuchile/bert-base-spanish-wwm-cased` (BETO), un transformer encoder de tipo BERT con enmascaramiento de palabras completas (whole word masking) y casing preservado, preentrenado en español. Sobre esa base se añadió una cabeza de clasificación con 5 etiquetas y se realizó un fine-tuning supervisado sobre el dataset `rubrix/frases_muchocine`.

Los hiperparámetros declarados son 3 épocas con `batch_size=64` y una partición 80/20 entre entrenamiento y evaluación. La columna utilizada es `review_summary`, es decir, el titular de la reseña. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo técnicas de regularización adicionales, RLHF o DPO (no aplicables en un clasificador de este tipo). Tampoco se detalla la semilla, la tasa de aprendizaje ni el hardware empleado.

## Capacidades

- Clasificación de texto en español en 5 clases ordinales correspondientes a valoraciones de 1 a 5 estrellas.
- Análisis de sentimiento granular sobre titulares o resúmenes de reseñas cinematográficas.
- Inferencia rápida en CPU gracias a su tamaño compacto (aproximadamente 110 millones de parámetros).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al español; no se declaran otros idiomas.
- No es un modelo generativo: no produce texto, solo etiquetas y puntuaciones de confianza.

## Casos de uso

- Clasificación de titulares de reseñas cinematográficas: el modelo asigna directamente una etiqueta de 1 a 5 estrellas a un titular, lo que permite agregar valoraciones de forma automática en un portal de cine o en un sistema de recomendación.
- Moderación y triaje de opiniones: en una plataforma de reseñas, se puede usar para prefiltrar titulares con valoración muy baja o muy alta y priorizar la revisión humana de los casos intermedios.
- Enriquecimiento de datasets: para investigadores que necesiten etiquetar automáticamente grandes volúmenes de titulares de reseñas en español y construir corpus anotados con una escala ordinal.
- Análisis de tendencias de opinión: agregando las predicciones por película o por periodo temporal se pueden detectar cambios en la percepción del público, siempre que se valide la calibración del modelo.
- Prototipado rápido de pipelines de NLP: al ser un modelo pequeño y desplegable con `transformers`, sirve como baseline en experimentos de clasificación de sentimiento antes de invertir en modelos mayores.
- Filtrado previo en sistemas de recomendación: la etiqueta predicha puede alimentar una señal adicional de sentimiento en un motor de recomendación de contenido audiovisual.
- Docencia y experimentación con BETO: útil como ejemplo de fine-tuning de un modelo español en un dataset público, para cursos o talleres de NLP.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de evaluación interna sobre la partición del 20 % del dataset:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0089 |
| Accuracy (evaluacion) | 0,9989 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la información disponible. La accuracy de 0,9989 debe interpretarse con cautela: corresponde a la partición de evaluación del propio dataset y no a una validación externa; un valor tan alto sugiere posible solapamiento o una tarea relativamente sencilla sobre titulares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB (110 M de parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en fp16: aproximadamente 0,22 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas.
- Ejecutable en CPU con latencias de milisegundos por muestra para textos cortos.
- Opciones de despliegue: `transformers` (pipeline de text-classification), ONNX Runtime, TorchScript, y servidores de inferencia compatibles con modelos BERT (Triton, TGI en modo encoder).
- Throughput estimado: no disponible en la información proporcionada; en una GPU moderna se esperan cientos o miles de inferencias por segundo con batching, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine-beto | 109,9 M | no disponible | Clasificacion 5 clases (español) | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 109,9 M | 512 tokens | Modelo base, requiere fine-tuning | no disponible en la informacion | Hugging Face |
| robertuito (pysentimiento) | ~110 M | 128 tokens | Analisis de sentimiento en español (positivo/negativo/neutro) | no disponible en la informacion | Hugging Face |
| maria (plan TL) | ~110 M | 512 tokens | Modelo base español, requiere fine-tuning | no disponible en la informacion | Hugging Face |

La comparación directa es limitada: los modelos base (BETO, MARIA, robertuito) no realizan la misma tarea sin fine-tuning, y robertuito emplea una escala de sentimiento distinta (3 clases frente a 5). No se dispone de datos de rendimiento comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente sobre la columna `review_summary` (titular), no sobre el cuerpo completo de la reseña; su uso sobre textos largos puede degradar el rendimiento.
- La accuracy de 0,9989 procede de una partición interna del dataset y no de una validación independiente; existe riesgo de sobreajuste o de fuga de datos.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; se recomienda contactar con el autor antes de usarlo en producción.
- No se documentan sesgos conocidos, pero al derivar de BETO hereda los sesgos presentes en los corpus de preentrenamiento en español.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí de predicciones erróneas con alta confianza en textos ambiguos o fuera de dominio.
- El modelo solo maneja español y solo titulares de temática cinematográfica; su generalización a otros dominios no está validada.
- Sin pipeline declarado en Hugging Face ni métricas de calibración publicadas.
- El repositorio tiene 18 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.
- No se especifican los idiomas soportados formalmente ni la longitud máxima de entrada; se asume la de BETO (512 tokens) pero no está confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Javier-grau/clasificador-muchocine-beto
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/rubrix/frases_muchocine
