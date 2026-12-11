# bamnlp/emotionhub-xlmr-base-goodnewseveryone-experiencer

## Resumen

EmotionHub XLM-R Base (GoodNewsEveryone, variante experiencer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP, el grupo de investigación en procesamiento de lenguaje natural de la Universidad de Bamberg. Se trata de un ajuste fino (fine-tuning) del modelo base FacebookAI/xlm-roberta-base sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semánticos y percepción del lector. El modelo forma parte de la iniciativa EmotionHub, que unifica distintos corpus de emociones bajo un formato común y publica clasificadores reproducibles.

El modelo resuelve una tarea concreta: asignar una o varias de nueve etiquetas emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none) a un texto en inglés. A diferencia de los clasificadores de etiqueta única, aplica una sigmoide sobre los logits y compara cada probabilidad con un umbral ajustado por etiqueta, lo que permite detectar emociones coexistentes en un mismo titular. La variante "experiencer" se refiere a la anotación centrada en la persona que experimenta la emoción.

Con 278 millones de parámetros y pesos en float16, es un modelo compacto orientado a inferencia eficiente y a servir como componente de análisis emocional dentro de pipelines de NLP. Su relevancia actual reside en la transparencia metodológica: publica umbrales por etiqueta, semilla de entrenamiento y métricas de validación, algo poco habitual en clasificadores de emociones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-R base); la model card recomienda truncar a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none |
| Umbrales ajustados | anger 0.30, disgust 0.40, fear 0.35, joy 0.65, sadness 0.65, surprise 0.35, shame_guilt 0.40, trust 0.35, none 0.50 |
| Macro-F1 en validación | 0.425 |
| Semilla de entrenamiento | 13 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de XLM-RoBERTa base, un transformer encoder con 12 capas, atención multi-cabeza y embeddings multilingües preentrenados sobre corpus masivos. Sobre la representación del token de clasificación se añade una cabeza lineal con nueve salidas, entrenada con pérdida de entropía cruzada binaria independiente por etiqueta (equivalente a una regresión logística multi-etiqueta con activación sigmoide en inferencia). Los pesos se distribuyen en float16.

El entrenamiento se realizó sobre la partición "experiencer" del corpus GoodNewsEveryone, compuesto por titulares de noticias en inglés anotados con emociones y roles semánticos. La model card indica la semilla utilizada (13) pero no detalla el número de tokens, la composición exacta del dataset ni si hubo técnicas de regularización adicionales. Los umbrales por etiqueta se ajustaron presumiblemente sobre el conjunto de validación, ya que la métrica reportada (macro-F1 0.425) corresponde a validación. No se documenta el uso de RLHF ni de datos sintéticos.

## Capacidades

- Clasificación multi-etiqueta de emociones en texto inglés: devuelve una probabilidad independiente por cada una de las nueve etiquetas.
- Detección de emociones coexistentes: varias etiquetas pueden superar su umbral simultáneamente en un mismo texto.
- Fallback a la emoción más probable cuando ninguna supera su umbral, según la lógica de la model card.
- Procesamiento de lotes (batching) con padding y truncamiento mediante el tokenizador de XLM-R.
- Integración nativa con la librería transformers (`AutoModelForSequenceClassification`).
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste fino se realizó solo con datos en inglés y la model card declara únicamente en como idioma soportado.

## Casos de uso

- Análisis de sentimiento emocional en titulares de prensa: el modelo se entrenó exactamente sobre este dominio (GoodNewsEveryone), por lo que es adecuado para monitorizar la carga emocional de portadas y feeds de noticias, agregando las probabilidades por etiqueta a lo largo del tiempo.
- Moderación de contenido y detección de toxicidad emocional: identificar titulares o mensajes con alta probabilidad de anger, disgust o fear para revisión humana, usando los umbrales ajustados como criterio de derivación.
- Investigación en psicología y ciencias sociales: etiquetar corpus de textos en inglés con emociones para estudios cuantitativos, aprovechando que el modelo publica umbrales y métricas reproducibles.
- Enriquecimiento de pipelines de analítica de marca: clasificar menciones o reseñas cortas en inglés y combinar la salida multi-etiqueta con agregaciones por producto o campaña.
- Sistemas de alerta temprana en redes sociales: detectar mensajes con shame_guilt o fear en contextos de crisis, con la ventana de 256-512 tokens suficiente para publicaciones cortas.
- Componente de preprocesado en arquitecturas mayores: usar el clasificador como señal auxiliar (features emocionales) para alimentar modelos generativos o sistemas de recomendación de contenido.
- Etiquetado asistido de datasets: preanotar corpus en inglés con las nueve emociones y revisar manualmente solo los casos cercanos al umbral, reduciendo el coste de anotación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validación) | 0.425 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es el macro-F1 de validación, que refleja un rendimiento moderado y coherente con la dificultad de la anotación emocional multi-etiqueta sobre titulares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (278 M de parámetros) y alrededor de 1,1 GB en float32, sin contar activaciones; con lotes grandes y secuencias de 512 tokens, la VRAM puede subir a 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior funciona sin problemas. Para alto throughput, A100 o H100 permiten lotes muy grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (según las etiquetas del repo), endpoints compatibles, y exportación a ONNX o cuantización con las herramientas estándar de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por lote en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-goodnewseveryone-experiencer | 278 M | 512 tokens | Clasificación multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-xlmr-base (otras variantes del proyecto) | 278 M | 512 tokens | Clasificación de emociones sobre otros corpus unificados | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingüe (sin cabeza de clasificación) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de emociones (7 clases, etiqueta única) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento moderado: un macro-F1 de 0.425 en validación indica que el modelo comete errores sustanciales, especialmente en clases minoritarias como shame_guilt o trust.
- Entrenado solo con titulares de noticias en inglés: el dominio y el registro son estrechos; el rendimiento puede degradarse en textos largos, conversacionales o de otros géneros.
- Sesgos potenciales: al derivar del corpus GoodNewsEveryone, puede heredar sesgos de anotación y de la cobertura mediática de la época; no se documentan análisis de sesgo.
- Riesgo de falsos positivos y negativos por el uso de umbrales fijos: los umbrales están ajustados para un conjunto de validación concreto y pueden no transferirse a otros dominios.
- Idioma: la model card declara únicamente inglés; no debe asumirse buen rendimiento en castellano pese al preentrenamiento multilingüe del modelo base.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los papers de los corpus de entrenamiento según indica la model card.
- Sin garantías de calibración: las probabilidades de la sigmoide no están necesariamente calibradas; para decisiones críticas se recomienda revisión humana.
- Modelo de solo clasificación: no genera texto ni razona; no debe emplearse como sustituto de un LLM en tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-goodnewseveryone-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus GoodNewsEveryone (LREC 2020): https://aclanthology.org/2020.lrec-1.194/
- Datos en formato unificado: https://www.emotionanalysis.de/datasets/#goodnewseveryone@experiencer
- Portal del proyecto EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
