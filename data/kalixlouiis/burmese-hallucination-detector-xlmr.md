# kalixlouiis/burmese-hallucination-detector-xlmr

## Resumen

El modelo `kalixlouiis/burmese-hallucination-detector-xlmr` es un clasificador de texto basado en la arquitectura XLM-RoBERTa, publicado en Hugging Face por el usuario kalixlouiis. Por su identificador y la etiqueta de pipeline (`text-classification`), está orientado a la detección de alucinaciones en textos en birmano, una tarea de verificación factual que consiste en determinar si una afirmación generada por un modelo de lenguaje está respaldada por una fuente o, por el contrario, es inventada.

El modelo cuenta con 278.045.186 parámetros totales (aproximadamente 278 millones), lo que lo sitúa en la categoría de modelos encoder de tamano medio, coherente con la familia XLM-RoBERTa base. El repositorio ocupa 1,1 GB y los pesos están en formato safetensors, listos para su uso con la librería `transformers`. La model card es la plantilla autogenerada por Hugging Face y no contiene información sustantiva sobre entrenamiento, datos, licencia ni evaluación.

La relevancia de este modelo radica en su especialización: la detección de alucinaciones en birmano es un nicho poco cubierto, ya que la mayoría de los detectores de alucinaciones se centran en inglés. Sin embargo, la ausencia de documentación, benchmarks y licencia explícita limita seriamente su evaluación y su uso en producción sin un análisis adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 278.045.186 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (por el nombre, orientado a birmano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es XLM-RoBERTa, un transformer encoder multilingüe basado en RoBERTa y entrenado con enmascaramiento de lenguaje sobre datos multilingües. El modelo base XLM-RoBERTa fue presentado en el paper arXiv:1910.09700 (Conneau et al., 2019), referencia que aparece en las etiquetas del repositorio. El modelo aquí descrito es un fine-tuning de esa arquitectura para una tarea de clasificación de texto, presumiblemente clasificación binaria de alucinación/no alucinación en birmano.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado más allá del fine-tuning estándar de clasificación. La model card no documenta hiperparámetros, régimen de precisión ni procedimiento de entrenamiento. Tampoco se indica si el modelo parte de `xlm-roberta-base` o de una variante distinta.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, por lo que el modelo devuelve etiquetas y puntuaciones de confianza para una entrada de texto.
- Detección de alucinaciones: por el nombre del modelo, está especializado en identificar afirmaciones no respaldadas o inventadas en textos en birmano.
- Procesamiento de texto en birmano: el identificador sugiere soporte para ese idioma, aunque no se confirma en la model card.
- Compatibilidad con text-embeddings-inference y endpoints: las etiquetas indican que puede desplegarse en infraestructura de Hugging Face (TEI, endpoints compatibles).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Verificación de respuestas de asistentes en birmano: integrar el modelo como filtro posterior a la generación para marcar respuestas potencialmente alucinadas antes de mostrarlas al usuario, usando la puntuación de clasificación como umbral de confianza.
- Moderación de contenido en plataformas birmanas: detectar afirmaciones inventadas en publicaciones o comentarios generados automáticamente, priorizando la revisión humana de los casos con alta puntuación de alucinación.
- Control de calidad en pipelines de RAG: evaluar si la respuesta generada está respaldada por los documentos recuperados, comparando el texto de salida con el contexto y clasificando la discrepancia.
- Auditoría de datasets sintéticos: filtrar ejemplos generados por modelos de lenguaje en birmano que contengan afirmaciones no verificables antes de usarlos para entrenamiento.
- Investigación en lingüística computacional birmana: servir como línea base para estudios sobre detección de alucinaciones en lenguas de bajos recursos.
- Evaluación de modelos generativos: usar el clasificador como métrica automática complementaria en la evaluación de la fidelidad factual de modelos que generan texto en birmano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 278 millones de parámetros, en fp32 se requieren aproximadamente 1,1 GB de pesos; en fp16, unos 560 MB; en int8, unos 280 MB. El repositorio ocupa 1,1 GB, coherente con pesos en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en fp16. Una NVIDIA T4, RTX 3060, RTX 4090 o A100 pueden ejecutar el modelo sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con 4 GB o más de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` con pipeline de clasificación, Text Embeddings Inference (TEI), endpoints de Hugging Face, y potencialmente ONNX Runtime para optimización en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un encoder de 278M, se espera un throughput alto en GPU (cientos a miles de secuencias por segundo por lote), pero no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kalixlouiis/burmese-hallucination-detector-xlmr | 278M | no disponible | Clasificación (detección de alucinaciones, birmano) | no disponible | Hugging Face |
| xlm-roberta-base | 278M | 512 tokens | Modelo base multilingüe | MIT | Hugging Face |
| mDeBERTa-v3-base | 278M | 512 tokens | Modelo base multilingüe | MIT | Hugging Face |
| Detectores de alucinaciones en inglés (p. ej., basados en NLI) | variable | variable | Clasificación | variable | Hugging Face |

No se dispone de benchmarks ni de comparaciones directas publicadas para este modelo frente a alternativas. La comparación se limita a la arquitectura y el tamano, no al rendimiento.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no documenta sesgos, datos de entrenamiento ni evaluación, por lo que no es posible conocer los sesgos del modelo.
- Riesgo de alucinación del propio clasificador: al ser un modelo de clasificación, puede producir falsos positivos y falsos negativos; no se han publicado métricas de precisión, recall ni F1.
- Limitación de contexto: si sigue la configuración estándar de XLM-RoBERTa, la ventana máxima es de 512 tokens, insuficiente para documentos largos sin truncado o segmentación.
- Idioma: aunque el nombre indica birmano, no se confirma en la model card; el rendimiento en otros idiomas es desconocido.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar al autor; se recomienda contactar con el publicador antes de usarlo en producción.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- Fecha de creación futura (2026-12-05) en los metadatos: posible inconsistencia que conviene verificar.
- No se documenta el proceso de entrenamiento, por lo que no se puede evaluar la calidad del fine-tuning ni la representatividad del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/kalixlouiis/burmese-hallucination-detector-xlmr
- Paper de XLM-RoBERTa (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental (ML CO2 Impact): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
