# FishySean/crossfire-pairer

## Resumen

crossfire-pairer (v2) es un modelo de clasificación de texto de tipo NLI (inferencia en lenguaje natural) desarrollado por FishySean como componente del motor de verificación de hechos Crossfire. Su tarea es la comparación por pares de afirmaciones: dadas dos afirmaciones procedentes de fuentes distintas que responden a la misma pregunta, el modelo decide entre cuatro etiquetas (agree, contradict, same_question_different_scope y unrelated). Está afinado a partir de MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7, un modelo de la familia DeBERTa-v3 con 278.812.420 parámetros.

El modelo es relevante porque aborda un paso concreto y crítico en los pipelines de fact-checking: determinar si dos fuentes coinciden, se contradicen o simplemente hablan de ámbitos distintos. A diferencia de los LLM generativos, es un clasificador compacto (1,1 GB en el repositorio) pensado para integrarse como adaptador dentro de Crossfire, con la posibilidad de enmascarar la clase unrelated en inferencia, ya que por construcción las afirmaciones comparadas responden a la misma pregunta.

La versión v2 amplía el conjunto de entrenamiento de 335 a 474 pares de afirmaciones y congela un conjunto de test de 89 pares, con una macro-F1 de 0,55 en el modelo publicado y una precisión del 81% sobre el test congelado. La licencia es MIT tanto para los pesos como para el modelo base. El modelo está etiquetado para inglés y chino (en, zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, afinado desde mDeBERTa-v3-base-xnli-multilingual-nli-2mil7) |
| Parametros totales | 278.812.420 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura DeBERTa-v3 (transformer encoder con atención disentangled y embedding de posiciones relativas), heredada del checkpoint MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7, que a su vez está afinado para NLI multilingüe. Sobre esa base, FishySean realizó un fine-tuning de clasificación de 4 clases (agree, contradict, same_question_different_scope, unrelated) para la tarea de emparejamiento de afirmaciones.

Los datos de entrenamiento de v2 consisten en 474 pares de afirmaciones (frente a 335 en v1), extraídos de preguntas reales de verificación de páginas web. La división train/val/test se hace por pregunta para evitar fugas de información, y el conjunto de test (89 pares pertenecientes a 5 preguntas) está congelado. Se aplicó aumento de datos mediante el intercambio de las afirmaciones A/B en los pares de entrenamiento (excepto cuando el texto era idéntico). Las etiquetas fueron generadas por Claude Sonnet, por lo que reflejan el criterio de ese modelo y no una verdad objetiva. La selección del checkpoint final se hizo únicamente por pérdida ponderada en validación; el modelo publicado corresponde al seed 43, dentro de una búsqueda de 43 semillas. El repositorio fija la revisión 2f8d20c46d994b023a098362dcaed7750f2ef2a0.

## Capacidades

- Clasificación de pares de afirmaciones en cuatro categorías: agree, contradict, same_question_different_scope y unrelated.
- Inferencia de relación semántica (NLI) entre dos textos cortos que responden a la misma pregunta.
- Soporte de enmascaramiento de la clase unrelated en inferencia (logit a -inf), pensado para el contexto de Crossfire donde esa categoría no debería aparecer.
- Manejo de metadatos de fecha de publicación asociados a cada afirmación (parámetros published_date_a y published_date_b en la codificación de entrada).
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- No soporta tool calling, function calling, agentes, visión, audio ni modos de razonamiento extendido; es un clasificador, no un modelo generativo.

## Casos de uso

- Verificación de hechos automatizada: el modelo se usa como paso de comparación entre dos afirmaciones extraídas de fuentes distintas para decidir si coinciden, se contradicen o tratan ámbitos distintos, integrándose en el motor Crossfire mediante el adaptador PAIRER=nli.
- Agregación de fuentes en pipelines de noticias: dadas varias fuentes que cubren la misma pregunta, el modelo permite agrupar las que son compatibles (agree) y aislar las contradictorias para revisión humana.
- Detección de contradicciones entre documentos: en bases de conocimiento o wikis internas, comparar pares de afirmaciones para señalar inconsistencias entre versiones de un mismo hecho.
- Moderación de contenido factual: clasificar pares de afirmaciones generadas por usuarios frente a una fuente de referencia para marcar discrepancias antes de su publicación.
- Enriquecimiento de sistemas RAG: tras recuperar fragmentos de varias fuentes, usar el clasificador para etiquetar la relación entre ellos y priorizar la evidencia consistente o señalar conflictos al usuario.
- Evaluación de calidad de resúmenes: comparar afirmaciones del resumen con las del documento original para detectar contradicciones o cambios de alcance (scope).
- Investigación en NLI aplicada: servir como checkpoint de referencia para experimentos de clasificación de pares de afirmaciones en inglés y chino con licencia MIT.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test congelado (89 pares, con enmascaramiento de unrelated activado):

| Metrica | Valor |
|---|---|
| Macro-F1 medio de tres semillas | 0,59 ± 0,06 |
| Precision media de tres semillas | 81% |
| Macro-F1 del modelo publicado (seed 43) | 0,55 |
| Precision del modelo publicado (seed 43) | 81% |
| Macro-F1 de v1 (tres semillas, referencia) | 0,60 ± 0,06 |
| Precision de v1 (referencia) | 78% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 278 millones de parámetros, la inferencia en fp32 requiere aproximadamente 1,1 GB de pesos; en fp16 alrededor de 0,6 GB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior funciona sin problema. Para lotes grandes, A100 o H100 aportan mayor throughput pero no son necesarias.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (librería nativa), text-embeddings-inference (etiqueta presente en el repositorio), endpoints compatibles según los tags del modelo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crossfire-pairer (v2) | 278,8 M | no disponible | Clasificación NLI de pares de afirmaciones (4 clases) | MIT | Hugging Face (FishySean) |
| MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 | ~278 M | no disponible | NLI multilingüe (3 clases: entailment, neutral, contradiction) | MIT | Hugging Face |
| crossfire-pairer (v1) | no disponible | no disponible | Igual que v2, con 335 pares de entrenamiento | MIT | Hugging Face (FishySean) |

El modelo base multilingüe de MoritzLaurer ofrece NLI genérico en muchas lenguas, mientras que crossfire-pairer está especializado en la tarea de comparación de afirmaciones con una cuarta clase (scope) y enmascaramiento de unrelated. La comparación con otros clasificadores NLI especializados en fact-checking no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo publicado (seed 43) obtuvo una macro-F1 de 0,55 en test, inferior a la del seed 42 de la misma ronda (0,68); la selección se hizo solo por pérdida de validación.
- La clase same_question_different_scope tiene una recall débil según la propia model card.
- Las confidencias no están calibradas: una probabilidad alta no implica que la predicción sea correcta.
- Las etiquetas de entrenamiento fueron generadas por Claude Sonnet y reflejan el criterio de ese modelo, no una verdad objetiva; conviene evaluar su adecuación al caso de uso y a las condiciones de uso de dicho modelo.
- El conjunto de test es pequeño (89 pares, 5 preguntas), por lo que las métricas tienen alta varianza.
- Idiomas soportados limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- La clase unrelated se enmascara por defecto en inferencia; si se desactiva el enmascaramiento, el comportamiento puede diferir del reportado.
- Licencia MIT, lo que permite uso comercial, pero el modelo base y los datos de etiquetado deben revisarse por separado.
- Es un clasificador, no un generador: no produce texto, no razona de forma multi-paso ni soporta tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FishySean/crossfire-pairer
- Modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7
- Repositorio de código de entrenamiento: FishySean/Crossfire (carpeta training/)
- Registros de evaluación citados en la model card: notes/iteration-2.md, notes/iter2-mask-eval.json
- Revisión de pesos fijada: 2f8d20c46d994b023a098362dcaed7750f2ef2a0
