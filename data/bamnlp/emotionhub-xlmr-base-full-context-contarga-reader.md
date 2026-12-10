# bamnlp/emotionhub-xlmr-base-full-context-contarga-reader

## Resumen

El modelo `emotionhub-xlmr-base-full-context-contarga-reader` es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado en Hugging Face. Se construye mediante fine-tuning de `FacebookAI/xlm-roberta-base` sobre el corpus ContArgA, un conjunto de datos en el que se anotan las emociones y valoraciones que experimenta el receptor de un argumento. Su propósito es predecir, dado un texto que describe un argumento en un marco fijo, qué emociones (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief) es probable que sienta la persona receptora.

El modelo tiene 278 millones de parámetros (arquitectura transformer encoder de XLM-RoBERTa base), pesos en float16 y un tamaño de repositorio de 0,6 GB. Se distribuye bajo licencia CC BY 4.0 y está pensado exclusivamente para textos en inglés que sigan una plantilla de entrada muy concreta: un hablante, un tema, la postura y familiaridad del receptor y el argumento en sí. No es un modelo generativo ni un chatbot: es un clasificador que devuelve una probabilidad por emoción.

Es relevante en el ámbito de la investigación en análisis de emociones y argumentación, ya que aborda la tarea poco habitual de predecir la reacción emocional del receptor de un argumento, no la del emisor. No obstante, su rendimiento es modesto (macro-F1 de 0,249 en validación) y su uso está restringido al marco de entrada para el que fue entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) para clasificación de secuencias |
| Parámetros totales | 278.051.338 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens (max_length usado en el ejemplo de inferencia; el modelo base admite hasta 512) |
| Tipos de cuantización | no disponible (pesos publicados en float16; admite cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tarea | Clasificación multi-etiqueta de emociones |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief |
| Umbrales ajustados | anger 0.20, disgust 0.25, fear 0.45, joy 0.30, sadness 0.35, surprise 0.10, shame_guilt 0.45, trust 0.35, pride 0.35, relief 0.10 |
| Macro-F1 (validación) | 0.249 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/xlm-roberta-base`, un transformer encoder multilingüe con 278 millones de parámetros y vocabulario SentencePiece. Sobre la representación del token de clasificación se aplica una cabeza lineal que produce un logit por cada una de las diez emociones. La función de activación es sigmoide, lo que permite que cada emoción se prediga de forma independiente (clasificación multi-etiqueta), a diferencia de softmax, que forzaría una única clase.

El entrenamiento se realizó sobre el corpus ContArgA (Greschner, Weber y Klinger, 2026, LREC), en su variante "reader" y con contexto completo, usando la semilla 13. El corpus anota las emociones y valoraciones del receptor de un argumento en un marco textual fijo. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un clasificador). Los pesos se publican en float16. La innovación principal no es arquitectónica sino de dominio: el modelo está especializado en predecir la reacción emocional del receptor de un argumento, una tarea poco cubierta por clasificadores de emoción genéricos.

## Capacidades

- Clasificación multi-etiqueta de diez emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief.
- Predicción de emociones del receptor de un argumento (no del emisor), condicionada por la postura y familiaridad del receptor.
- Salida de una probabilidad independiente por emoción mediante sigmoide sobre los logits.
- Aplicación de umbrales ajustados por etiqueta (definidos en `card.json`) para decidir qué emociones se predicen; si ninguna supera su umbral, se devuelve la más probable.
- Procesamiento de lotes de textos con tokenización y truncado a 256 tokens.
- Soporte de integración con `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`) y con `text-embeddings-inference` / endpoints compatibles.
- No soporta tool calling, function calling, agentes, multi-step reasoning, visión, audio ni modo de razonamiento (etiquetas think); es un clasificador puro.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el fine-tuning y la evaluación se realizan solo en inglés.

## Casos de uso

- Investigación en análisis de emociones y argumentación: el modelo permite estudiar cómo distintos tipos de argumentos, temas y receptores (postura y familiaridad) modulan la emoción esperada del receptor, sirviendo como baseline reproducible en experimentos académicos.
- Análisis de debates y discursos: dado un argumento formateado en la plantilla, se puede estimar la reacción emocional probable de una audiencia caracterizada por su postura y familiaridad con el tema, útil en estudios de comunicación política.
- Evaluación de mensajes persuasivos: en marketing o comunicación pública, se puede usar para comparar la carga emocional esperada de distintas formulaciones de un mismo argumento antes de publicarlo.
- Sistemas de moderación asistida: como señal auxiliar para detectar argumentos con alta probabilidad de generar emociones negativas (anger, disgust, fear) en comunidades online, siempre dentro del marco de entrada.
- Enriquecimiento de datasets de argumentación: etiquetado automático de emociones del receptor en corpus de argumentos en inglés, para su posterior análisis estadístico o entrenamiento de otros modelos.
- Investigación en psicología cognitiva computacional: modelar la relación entre familiaridad con un tema, postura previa y emoción elicitada, como componente de simulaciones de recepción de argumentos.
- Docencia y demostraciones: ejemplo didáctico de clasificación multi-etiqueta con umbrales ajustados por clase y marco de entrada fijo, integrable en cuadernos de Jupyter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es el macro-F1 en validación, que se recoge en la tabla siguiente:

| Métrica | Valor |
|---|---|
| Macro-F1 (validación) | 0.249 |

No se dispone de comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks, ya que no son aplicables a esta tarea de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0,6 GB de pesos más overhead de activaciones; en la práctica, menos de 1,5 GB para lotes pequeños con max_length 256.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son más que suficientes. También funciona en CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (endpoints compatibles), integración con `huggingface_hub` para descargar `card.json`; también es posible exportarlo a ONNX o cuantizarlo con las herramientas estándar de transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base `FacebookAI/xlm-roberta-base` (278 M de parámetros, licencia MIT) es el punto de partida, pero no es un clasificador de emociones. Existen otros clasificadores de emoción basados en RoBERTa o XLM-R en Hugging Face, pero no se aportan datos de rendimiento que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-context-contarga-reader | 278 M | 256 tokens (uso) | Clasificación multi-etiqueta de emociones del receptor | CC BY 4.0 |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingüe (no clasificador) | MIT |
| Otros clasificadores de emoción | no disponible | no disponible | Clasificación de emociones | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: macro-F1 de 0,249 en validación, lo que indica una capacidad predictiva limitada y un riesgo alto de errores en producción.
- Marco de entrada rígido: el modelo solo debe aplicarse a textos que sigan exactamente la plantilla `{speaker} brings up an argument...`; usarlo con texto libre produce predicciones no fiables.
- Idioma: entrenado y evaluado solo en inglés; aunque el modelo base es multilingüe, no hay garantías de comportamiento en otros idiomas.
- Clasificación multi-etiqueta con umbrales ajustados manualmente: los umbrales por emoción están calibrados sobre el conjunto de validación y pueden no generalizar a otros dominios.
- Riesgo de sesgos: al entrenarse sobre un corpus académico concreto, puede reflejar sesgos de anotación y de composición del corpus ContArgA (tipos de hablantes, temas y posturas representados).
- No es un modelo generativo: no produce texto, no razona y no admite tool calling; cualquier expectativa de uso como chatbot o agente es inadecuada.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los papers de los corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- Fecha de creación futura (2026-11-24) en los metadatos: conviene verificar la vigencia y posibles actualizaciones del repositorio antes de usarlo en producción.
- Sin datos de benchmarks estándar ni de latencia/throughput: la evaluación en producción requiere una validación propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-context-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Emotion analysis (Universidad de Bamberg): https://www.emotionanalysis.de/
- Dataset Context-ContArgA (reader): https://www.emotionanalysis.de/datasets/#context-contarga@reader
- Paper del corpus: Greschner, Weber, Klinger (2026). Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus. LREC. https://aclanthology.org/2026.lrec-main.659/
