# bamnlp/emotionhub-xlmr-base-full-ssec-not-specified

## Resumen

EmotionHub XLM-R Base Full SSEC (not-specified) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP, el grupo de investigación en procesamiento de lenguaje natural de la Universidad de Bamberg, dentro del proyecto emotionanalysis.de. El modelo se construye mediante fine-tuning del encoder multilingüe FacebookAI/xlm-roberta-base sobre el corpus SSEC (Schuff et al., 2017), un conjunto de anotación de emociones finas sobre un corpus de detección de postura y sentimiento. Su función es asignar, para un texto de entrada en inglés, una probabilidad independiente a cada una de nueve categorías emocionales (anger, disgust, fear, joy, sadness, surprise, trust, none y anticipation) mediante una cabeza de clasificación con activación sigmoide.

La relevancia de este modelo radica en su enfoque multi-etiqueta con umbrales calibrados por clase: en lugar de forzar una única emoción dominante, permite que un mismo texto active varias emociones simultáneamente cuando superan su umbral específico (por ejemplo, anger 0.60, fear 0.75, sadness 0.90). Esto lo hace útil para análisis de sentimiento fino, monitorización de opinión y moderación de contenido donde las emociones mixtas son frecuentes.

Se trata de un modelo compacto de 278 millones de parámetros, con pesos en float16, licencia CC BY 4.0 y un rendimiento de validación de macro-F1 de 0.559. Es un artefacto de investigación con un número muy reducido de descargas, pensado para su integración en pipelines de clasificación de texto mediante la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multi-etiqueta |
| Parámetros totales | 278.050.569 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa base); la model card usa truncamiento a 256 tokens |
| Tipos de cuantización | Pesos publicados en float16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (transformers) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation |
| Umbrales por clase | anger 0.60, disgust 0.45, fear 0.75, joy 0.70, sadness 0.90, surprise 0.90, trust 0.75, none 0.20, anticipation 0.65 |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer de 12 capas y 278 millones de parámetros entrenado originalmente sobre datos multilingües. Sobre esta base se añade una cabeza de clasificación de secuencias con una salida por etiqueta y activación sigmoide, lo que configura un esquema multi-etiqueta en el que cada emoción se predice de forma independiente. Los pesos se publican en float16.

El fine-tuning se realizó sobre el corpus SSEC (not-specified) descrito en Schuff, Barnes, Mohme, Padó y Klinger (2017), "Annotation, Modelling and Analysis of Fine-Grained Emotions on a Stance and Sentiment Detection Corpus" (WASSA). Las etiquetas corresponden a la unión de las emociones compartidas del proyecto emotionanalysis.de y las etiquetas propias del corpus sin equivalente en el conjunto compartido. La model card indica un entrenamiento con semilla 13 y reporta un macro-F1 de validación de 0.559. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de este tipo).

La innovación operativa del modelo es el uso de umbrales ajustados por clase, almacenados en el fichero card.json del repositorio, en lugar de un umbral único global. Si ninguna emoción supera su umbral, el pipeline devuelve la emoción más probable, garantizando siempre al menos una predicción.

## Capacidades

- Clasificación de emociones multi-etiqueta en inglés con probabilidad independiente por etiqueta.
- Predicción con umbrales calibrados por clase, lo que permite capturar emociones mixtas en un mismo texto.
- Etiqueta de reserva "none" para textos sin carga emocional clara, con umbral bajo (0.20).
- Integración nativa con transformers mediante AutoModelForSequenceClassification y AutoTokenizer.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- Procesamiento por lotes con padding y truncamiento (la model card emplea max_length de 256).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Análisis de sentimiento fino en reseñas de producto: el modelo permite detectar combinaciones como joy + anticipation o anger + disgust en una misma reseña, algo que un clasificador de sentimiento positivo/negativo no captura.
- Monitorización de opinión en redes sociales: procesar lotes de publicaciones en inglés y agregar la distribución de emociones por tema o periodo temporal para detectar picos de fear o anger.
- Moderación de contenido y detección de toxicidad emocional: usar la probabilidad de anger o disgust como señal auxiliar en un pipeline de revisión, combinada con otros clasificadores.
- Atención al cliente: clasificar tickets o mensajes entrantes por emoción para priorizar casos con sadness o anger elevados y enrutarlos a agentes especializados.
- Investigación en psicología y ciencias sociales: anotar corpus en inglés con emociones finas de forma automática y reproducible, usando los umbrales documentados para garantizar consistencia metodológica.
- Análisis de encuestas abiertas: procesar respuestas de texto libre y obtener un perfil emocional agregado por segmento de usuarios.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales débiles (weak labels) sobre grandes volúmenes de texto en inglés como paso previo a un etiquetado humano.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Validación macro-F1 | 0.559 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un clasificador y no de un modelo generativo. Tampoco se proporcionan comparaciones con otros clasificadores de emociones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 y alrededor de 1,1 GB en float32 para los pesos; el consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en tarjetas consumer como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe holgadamente en GPU consumer e incluso puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face; también es viable exportarlo a ONNX para inferencia optimizada.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-ssec-not-specified | 278 M | 512 tokens | Clasificación multi-etiqueta de 9 emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Encoder multilingüe base (sin cabeza de emoción) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de 7 emociones (en) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto, tarea y licencia.

## Limitaciones y advertencias

- El macro-F1 de validación es 0.559, un valor moderado que indica margen de error considerable en la clasificación.
- El modelo solo soporta inglés; no debe aplicarse a textos en otros idiomas aunque el encoder base sea multilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la asignación de emociones, especialmente en textos ambiguos o irónicos.
- Los umbrales están ajustados al corpus SSEC y pueden no transferirse bien a otros dominios; se recomienda recalibrarlos con datos propios.
- El corpus de entrenamiento (SSEC) proviene de un contexto específico de detección de postura y sentimiento, lo que puede introducir sesgos de dominio.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero la model card exige citar los papers de los corpus de entrenamiento.
- El modelo tiene un número muy reducido de descargas y likes, por lo que no cuenta con validación comunitaria extensa.
- No se documentan sesgos demográficos ni análisis de equidad en la información disponible.
- El truncamiento a 256 tokens en el ejemplo de la model card implica que textos más largos pierden información si no se ajusta el parámetro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-ssec-not-specified
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus SSEC: Schuff, Barnes, Mohme, Padó, Klinger (2017). Annotation, Modelling and Analysis of Fine-Grained Emotions on a Stance and Sentiment Detection Corpus. WASSA.
