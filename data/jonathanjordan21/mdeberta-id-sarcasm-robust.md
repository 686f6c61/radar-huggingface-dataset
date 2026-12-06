# jonathanjordan21/mdeberta-id-sarcasm-robust

## Resumen

mdeberta-id-sarcasm-robust es un modelo de clasificación de texto en indonesio especializado en la detección de sarcasmo, desarrollado por el usuario jonathanjordan21 y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo jonathanjordan21/mdeberta-v3-base-indonesian-sarcasm, que a su vez deriva de la arquitectura DeBERTa-v2 de Microsoft. El modelo resuelve una tarea binaria: clasificar un texto como sarcástico o no sarcástico, con especial énfasis en contenido procedente de Reddit en indonesio.

El modelo cuenta con 278.810.882 parámetros y un repositorio de 1,1 GB en formato safetensors. Su relevancia radica en que aborda un problema lingüístico poco cubierto: el sarcasmo en indonesio, un idioma con más de 200 millones de hablantes y escasa representación en modelos de clasificación especializados. El ajuste se ha realizado sobre el dataset jonathanjordan21/reddit-id-sarcasm-enriched, con un entrenamiento de 5 épocas y una tasa de aprendizaje de 1,5e-05.

La model card declara métricas de evaluación notables: una precisión (accuracy) de 0,9281 y un Macro F1 de 0,9035 en el conjunto de evaluación. Sin embargo, la información sobre composición del dataset, datos de entrenamiento y limitaciones es muy escasa, ya que la model card fue generada automáticamente por el Trainer de Hugging Face y no ha sido completada manualmente por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder) |
| Parametros totales | 278.810.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DeBERTa-v3-base admite hasta 512 tokens, pero no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via transformers) |
| Idiomas soportados | indonesio (presumible por el nombre y el dataset; no declarado explicitamente) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DeBERTa-v2, un transformer encoder con atención desacoplada (disentangled attention) que separa las representaciones de contenido y posición. El modelo base es jonathanjordan21/mdeberta-v3-base-indonesian-sarcasm, que a su vez parece derivar de una variante multilingüe de DeBERTa-v3 adaptada al indonesio. El ajuste fino se ha realizado sobre el dataset jonathanjordan21/reddit-id-sarcasm-enriched, aunque la model card no detalla el número de tokens ni la composición exacta del dataset.

El entrenamiento se llevó a cabo con los siguientes hiperparámetros: learning rate de 1,5e-05, batch size de entrenamiento de 16, batch size de evaluación de 32, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler linear, 5 épocas y precisión mixta nativa (AMP). Se registran tres épocas en la tabla de resultados, con una pérdida de validación que aumenta de 0,2266 en la época 1 a 0,4212 en la época 3, lo que sugiere un posible sobreajuste a partir de la segunda época. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa, al tratarse de un modelo de clasificación y no de generación.

## Capacidades

- Clasificación binaria de texto: distingue entre contenido sarcástico y no sarcástico.
- Detección de sarcasmo en indonesio, orientada a texto informal de redes sociales (Reddit).
- Inferencia de embeddings de texto mediante el encoder subyacente, utilizable para tareas downstream.
- Compatible con la pipeline text-classification de transformers.
- Soporte para Text Embeddings Inference (TEI) y endpoints compatibles, según los tags del repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo discriminativo, no generativo).
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües no declaradas; el modelo está especializado en indonesio.

## Casos de uso

- Moderación de comunidades en línea: el modelo puede clasificar automáticamente comentarios de foros y redes en indonesio para detectar sarcasmo y priorizar la revisión humana en contextos donde el tono irónico puede derivar en conflicto o malentendidos. Su accuracy de 0,9281 lo hace adecuado como primer filtro.
- Análisis de sentimiento avanzado: en pipelines de análisis de opinión sobre productos o marcas, el sarcasmo invierte la polaridad del sentimiento; este modelo permite etiquetar previamente los textos sarcásticos para que el analizador de sentimiento los trate de forma diferenciada.
- Investigación en lingüística computacional: útil para estudios sobre ironía y sarcasmo en indonesio, un fenómeno poco estudiado y con escasos recursos anotados; el modelo sirve como baseline o herramienta de anotación asistida.
- Enriquecimiento de datasets: el modelo puede etiquetar grandes volúmenes de texto de Reddit en indonesio para construir corpus aumentados de sarcasmo, dado su bajo coste de inferencia (278M de parámetros).
- Detección de toxicidad contextual: el sarcasmo a menudo acompaña a comentarios pasivo-agresivos; integrar este clasificador en un sistema de moderación permite reducir falsos negativos en la detección de toxicidad.
- Análisis de reputación de marca en redes sociales: las empresas que monitorizan menciones en indonesio pueden usar el modelo para separar críticas genuinas de comentarios irónicos que, mal interpretados, distorsionan las métricas de satisfacción.
- Filtrado de datos para entrenamiento de LLMs: al preparar corpus en indonesio para ajuste de modelos generativos, este clasificador permite eliminar o etiquetar ejemplos sarcásticos que podrían introducir ruido en tareas de instrucción.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (conjunto de evaluación) son los siguientes:

| Metrica | Valor |
|---|---|
| Loss | 0,4212 |
| Accuracy | 0,9281 |
| Macro F1 | 0,9035 |
| Sarcasm Precision | 0,8636 |
| Sarcasm Recall | 0,8462 |
| Sarcasm F1 | 0,8548 |
| Non Sarcasm F1 | 0,9522 |

Evolución por épocas según la tabla de entrenamiento:

| Epoca | Validation Loss | Accuracy | Macro F1 | Sarcasm F1 | Non Sarcasm F1 |
|---|---|---|---|---|---|
| 1.0 | 0,2266 | 0,9271 | 0,9038 | 0,8566 | 0,9511 |
| 2.0 | 0,3107 | 0,9260 | 0,9036 | 0,8571 | 0,9501 |
| 3.0 | 0,4212 | 0,9281 | 0,9035 | 0,8548 | 0,9522 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de clasificación y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB (278M parámetros × 4 bytes).
- VRAM estimada en fp16: aproximadamente 560 MB; en int8: aproximadamente 280 MB.
- Cabe holgadamente en cualquier GPU consumer: GTX 1060 6GB, RTX 3060, RTX 4090, así como en CPU para inferencia por lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir múltiples peticiones concurrentes con TEI.
- Opciones de despliegue: transformers (pipeline text-classification), Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face, y exportación a ONNX para optimización.
- Latencia estimada: en GPU moderna, del orden de milisegundos por muestra en batch; en CPU, decenas de milisegundos por muestra. No se dispone de cifras oficiales de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jonathanjordan21/mdeberta-id-sarcasm-robust | 278,8M | no disponible | Clasificacion de sarcasmo (indonesio) | MIT | Hugging Face |
| jonathanjordan21/mdeberta-v3-base-indonesian-sarcasm | no disponible | no disponible | Clasificacion de sarcasmo (indonesio) | no disponible | Hugging Face |
| mDeBERTa-v3-base multilingue (Microsoft) | ~278M | 512 tokens | Clasificacion/generacion de representaciones | MIT | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de métricas.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta la composición del dataset, el número de tokens de entrenamiento ni el proceso de anotación; la reproducibilidad es limitada.
- El aumento de la pérdida de validación entre épocas (0,2266 a 0,4212) sugiere sobreajuste; las métricas de accuracy se mantienen estables, pero la calibración de probabilidades puede verse afectada.
- El modelo está especializado en indonesio y en texto de Reddit; su rendimiento en otros dominios (prensa, literatura, conversación oral) o en otros idiomas no está validado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente con sarcasmo sutil o dependiente de contexto cultural.
- Sesgos potenciales derivados del dataset de Reddit: sobrerrepresentación de ciertos registros, temas y demografía de usuarios de la plataforma.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- El número de descargas (85) y la ausencia de likes indican que el modelo no ha sido ampliamente validado por la comunidad.
- No se declaran idiomas soportados oficialmente, lo que puede inducir a error si se utiliza con texto en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonathanjordan21/mdeberta-id-sarcasm-robust
- Modelo base: https://huggingface.co/jonathanjordan21/mdeberta-v3-base-indonesian-sarcasm
- Dataset de entrenamiento: https://huggingface.co/datasets/jonathanjordan21/reddit-id-sarcasm-enriched
