# bamnlp/emotionhub-xlmr-base-full-x-envent-experiencer

## Resumen

El modelo `bamnlp/emotionhub-xlmr-base-full-x-envent-experiencer` es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del encoder multilingüe FacebookAI/xlm-roberta-base sobre el corpus x-enVENT, un conjunto de descripciones de eventos anotadas con emociones y valoraciones (appraisals) desde la perspectiva del experimentador, es decir, la persona que vive la emoción.

El modelo resuelve una tarea concreta: dado un texto corto en inglés, asignar una o varias de las trece etiquetas emocionales definidas en el corpus (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, anticipation, hope, other, pride). A diferencia de los clasificadores de emoción de una sola etiqueta, aquí cada emoción tiene su propia probabilidad independiente, calculada mediante sigmoide, y se activa si supera un umbral afinado específicamente para cada categoría.

Su relevancia es de nicho pero clara: ofrece una cabecera de clasificación lista para usar sobre un corpus académico concreto, con umbrales calibrados y pesos en float16, lo que facilita integrarlo en pipelines de análisis emocional de textos en inglés. No es un modelo generativo ni un LLM: es un encoder de 278 millones de parámetros con una cabeza de clasificación, pensado para inferencia rápida y económica en tareas de etiquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 278.053.645 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens (el límite técnico de XLM-RoBERTa base es 512) |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, anticipation, hope, other, pride (13) |
| Umbrales por etiqueta | anger 0.35, disgust 0.50, fear 0.30, joy 0.35, sadness 0.40, surprise 0.25, shame_guilt 0.35, trust 0.15, none 0.25, anticipation 0.50, hope 0.20, other 0.50, pride 0.50 |
| Macro-F1 de validación | 0.334 |
| Tamano del repositorio | 0.6 GB |
| Descargas | 26 |
| Fecha de creación | 2026-11-24 |
| Última actualización | 2026-12-06 |

## Arquitectura y entrenamiento

La arquitectura es la de XLM-RoBERTa base: un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con vocabulario SentencePiece multilingüe. Sobre la representación del token de clasificación se añade una cabeza lineal con 13 salidas, una por emoción, y la función de pérdida implícita es de tipo multi-etiqueta (sigmoide por logit en lugar de softmax), de modo que varias emociones pueden activarse simultáneamente para un mismo texto.

El ajuste fino se realizó sobre el corpus x-enVENT en su variante de experimentador, según la referencia de Troiano, Oberländer, Wegge y Klinger (2022), con datos en formato unificado del proyecto emotionanalysis.de. La model card indica que el entrenamiento se ejecutó con la semilla 13 y que los pesos se publican en float16. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un encoder de clasificación). La innovación destacable es la calibración de umbrales por etiqueta, que permite ajustar el equilibrio entre precisión y exhaustividad de forma independiente para cada emoción.

## Capacidades

- Clasificación multi-etiqueta de emociones en textos cortos en inglés, con una probabilidad independiente por cada una de las 13 etiquetas.
- Activación de múltiples emociones simultáneas mediante umbrales afinados por etiqueta y regla de respaldo (si ninguna supera su umbral, se devuelve la más probable).
- Detección de texto sin carga emocional relevante mediante la etiqueta `none`.
- Distinción de matices afectivos finos: `shame_guilt`, `pride`, `hope`, `trust` y `anticipation` además de las emociones básicas.
- Inferencia por lotes con tokenización con padding y truncado (el ejemplo oficial usa `max_length=256`).
- Compatibilidad con `text-embeddings-inference` y con endpoints compatibles según las etiquetas del repositorio.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Moderación y análisis de sentimiento fino en foros y redes: clasificar comentarios en inglés para detectar emociones como `anger` o `disgust` y priorizar revisiones humanas, aprovechando la salida multi-etiqueta para no perder matices.
- Análisis de reseñas de producto: separar reseñas con `joy` y `trust` de aquellas con `disgust` o `sadness`, y usar `pride` o `hope` para segmentar testimonios de clientes con expectativas positivas.
- Investigación en psicolingüística: etiquetar corpus de descripciones de eventos con las 13 categorías del proyecto emotionanalysis.de, manteniendo coherencia con el esquema del corpus x-enVENT y sus umbrales publicados.
- Monitorización de atención al cliente: procesar transcripciones o correos en inglés para detectar `anger` o `shame_guilt` y enrutar los casos a agentes especializados, con coste de inferencia bajo al ser un encoder de 278 M de parámetros.
- Análisis de contenido editorial y medios: medir la carga emocional de titulares y párrafos para estudios de framing, usando `fear`, `hope` y `anticipation` como indicadores de tono.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales débiles (weak labels) sobre grandes volúmenes de texto en inglés antes de una anotación humana, gracias al throughput alto de un encoder pequeño.
- Filtrado previo en pipelines de moderación de comunidades: descartar o marcar mensajes con alta probabilidad de `anger` o `disgust` antes de pasarlos a modelos generativos más caros.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validación (x-enVENT, experimentador) | 0.334 |

No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que además no aplican a un clasificador de emociones. El único dato de rendimiento disponible es el macro-F1 de validación de 0.334, que debe interpretarse en el contexto de una tarea multi-etiqueta con 13 clases y umbrales ajustados, donde un valor de esta magnitud es habitual.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en float16 (tamaño del repositorio) y en torno a 1.1 GB en float32; el modelo completo en float16 ocupa unos 556 MB.
- Cabe holgadamente en cualquier GPU de consumo: GTX 1650, RTX 3060, RTX 4090, así como en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir por lotes; para uso individual basta una RTX 3060 o superior.
- Opciones de despliegue: `transformers` (referencia oficial), `text-embeddings-inference` (etiqueta del repositorio), endpoints compatibles, y exportación a ONNX para optimización. No se documentan despliegues con vLLM, llama.cpp u Ollama, que no son adecuados para este tipo de encoder.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia de milisegundos por lote en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-x-envent-experiencer | 278 M | hasta 512 tokens (no confirmado en card) | Clasificación multi-etiqueta de 13 emociones (inglés) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base sin cabeza de clasificación | MIT | Hugging Face |
| bamnlp (otros modelos de la familia emotionhub) | no disponible | no disponible | Clasificación de emociones con distintos corpus y cabeceras | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento de los modelos comparables para establecer una comparación cuantitativa. La comparación con xlm-roberta-base es estructural (mismo backbone), no de rendimiento en la tarea.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en otros idiomas pese a partir de un backbone multilingüe.
- El macro-F1 de validación es de 0.334, lo que indica un rendimiento moderado; no debe usarse como único criterio en decisiones sensibles sin revisión humana.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente con textos ambiguos o irónicos.
- Los umbrales están afinados para el corpus x-enVENT y pueden no transferirse bien a otros dominios (redes sociales, atención al cliente, literatura).
- La etiqueta `none` y la regla de respaldo (devolver siempre la emoción más probable) pueden forzar una emoción en textos neutros si se usa mal el pipeline.
- Sesgos: no se documentan análisis de sesgo por género, origen o edad; al entrenarse sobre un corpus académico concreto, puede reflejar los sesgos de anotación de dicho corpus.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento indicados en la model card.
- El modelo se publicó con muy pocas descargas (26) y sin likes, por lo que su validación por la comunidad es aún limitada.
- La fecha de creación y actualización del repositorio (noviembre y diciembre de 2026) debe verificarse antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-x-envent-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets del proyecto (incluye x-enVENT): https://www.emotionanalysis.de/datasets/#x-envent@experiencer
- Paper del corpus x-enVENT (Troiano et al., 2022, LREC): https://aclanthology.org/2022.lrec-1.146/
