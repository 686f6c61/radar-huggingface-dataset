# bamnlp/emotionhub-xlmr-base-contarga-reader

## Resumen

ContArgA (reader) es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado bajo el paraguas del proyecto emotionanalysis.de. Se construye mediante fine-tuning del modelo base FacebookAI/xlm-roberta-base sobre el corpus ContArgA, un conjunto de datos anotado en el marco del Contextualized Argument Appraisal Framework (Greschner, Weber y Klinger, 2026). El modelo asigna una probabilidad independiente a cada una de ocho emociones (anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust) mediante una activación sigmoide sobre los logits, aplicando después umbrales ajustados por etiqueta para decidir la predicción final.

El modelo está pensado para el análisis emocional de textos en inglés, con especial orientación al estudio de la expresión emocional en contextos argumentativos. Su tamaño (278 millones de parámetros) y su arquitectura encoder-only lo sitúan en la categoría de clasificadores ligeros, aptos para despliegue en CPU o GPU de gama media y para procesar lotes grandes de texto con baja latencia.

Es relevante ahora porque cubre una tarea específica (detección multietiqueta de emociones con umbrales calibrados por clase) que los modelos generativos generalistas abordan de forma menos fiable y más costosa. La licencia CC BY 4.0 facilita su uso comercial con atribución, y el formato safetensors en float16 reduce el peso del repositorio a 0,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de tipo RoBERTa multilingüe con 278 millones de parámetros, y le añade una cabeza de clasificación lineal con ocho salidas, una por emoción. La inferencia aplica una sigmoide sobre los logits para obtener una probabilidad independiente por etiqueta, lo que permite la asignación multietiqueta (varias emociones pueden activarse en un mismo texto). La decisión final combina umbrales ajustados por emoción (anger 0,20; disgust 0,35; fear 0,25; joy 0,35; sadness 0,35; surprise 0,20; shame_guilt 0,25; trust 0,20) con una regla de respaldo: si ninguna etiqueta supera su umbral, se predice la más probable.

El fine-tuning se realizó sobre el corpus ContArgA (reader), descrito en Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus" (LREC). La model card indica que el entrenamiento se ejecutó con la semilla 13 y reporta un macro-F1 de validación de 0,507. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de este tipo).

## Capacidades

- Clasificación multietiqueta de emociones en textos en inglés: asigna probabilidad independiente a anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust.
- Umbrales calibrados por emoción, ajustables mediante el fichero card.json del repositorio.
- Regla de respaldo que garantiza al menos una etiqueta predicha por texto.
- Procesamiento por lotes con padding y truncamiento configurables (ejemplo oficial con max_length=256).
- Integración con la librería transformers (AutoModelForSequenceClassification y AutoTokenizer).
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, razonamiento multi-paso, agentes, visión ni audio: es un clasificador encoder-only.
- Capacidad multilingüe limitada al inglés según la model card, pese a que el modelo base XLM-RoBERTa es multilingüe.

## Casos de uso

- Análisis de opiniones y reseñas: clasificar lotes de comentarios de usuarios para detectar emociones dominantes (por ejemplo, frustración o confianza) y priorizar la atención al cliente según la carga emocional detectada.
- Moderación de comunidades: filtrar mensajes con alta probabilidad de anger o disgust en foros y secciones de comentarios para revisión humana, aprovechando la salida probabilística para graduar la severidad.
- Investigación en análisis del discurso: etiquetar corpus argumentativos con las ocho emociones del marco ContArgA para estudios sobre persuasión y appraisal, ya que el modelo se entrenó específicamente sobre ese tipo de datos.
- Monitorización de reputación de marca: procesar menciones en redes y prensa para cuantificar la proporción de emociones positivas (joy, trust) frente a negativas (fear, sadness) a lo largo del tiempo.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales débiles sobre grandes volúmenes de texto en inglés que sirvan como señal auxiliar en pipelines de anotación o destilación.
- Análisis de encuestas abiertas: clasificar respuestas de texto libre en estudios de mercado o investigación social, agregando las probabilidades por emoción para obtener métricas comparables entre segmentos.
- Detección de riesgo en atención al usuario: marcar conversaciones con presencia simultánea de fear y shame_guilt para escalado a equipos especializados, gracias a la naturaleza multietiqueta del modelo.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es el macro-F1 de validación sobre el corpus ContArgA (reader).

| Metrica | Valor |
|---|---|
| Macro-F1 (validación, ContArgA reader) | 0,507 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 para los pesos; en la práctica, 1-2 GB con activaciones y batch pequeño.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para desarrollo, cualquier GPU con al menos 4 GB.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (según tags), y exportación a ONNX o cuantización a int8 para CPU si se requiere.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados numéricos de modelos comparables, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-contarga-reader | 278 M | 512 | Clasificación multietiqueta de emociones (8 clases) | CC BY 4.0 |
| FacebookAI/xlm-roberta-base (base) | 278 M | 512 | Modelo de representación general | MIT |
| Clasificadores de emociones basados en RoBERTa (familia go_emotions) | ~125-355 M | 512 | Clasificación multietiqueta de emociones | variable |

No disponible: comparación de rendimiento (macro-F1) frente a alternativas, al no publicarse cifras comparables en la información disponible.

## Limitaciones y advertencias

- El macro-F1 de validación es 0,507, un valor moderado que indica margen de error considerable en la clasificación; no debe usarse como única señal en decisiones críticas.
- Entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está garantizado pese al origen multilingüe del modelo base.
- Los umbrales por emoción están ajustados para el corpus ContArgA y pueden no transferirse bien a dominios distintos (redes sociales, atención al cliente, texto literario).
- Riesgo de sesgo derivado del corpus de entrenamiento: las emociones se anotan en contextos argumentativos, lo que puede infrarepresentar expresiones emocionales de otros registros.
- La regla de respaldo fuerza siempre al menos una etiqueta, lo que puede producir falsos positivos en textos neutros.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los trabajos de los corpus de entrenamiento según indica la model card.
- El repositorio tiene un volumen de descargas muy bajo (2) y ninguna validación externa, por lo que conviene evaluarlo en el dominio objetivo antes de producción.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Referencia del corpus: Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus", LREC (sin URL disponible en la información proporcionada).
