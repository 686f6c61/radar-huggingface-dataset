# bamnlp/emotionhub-xlmr-base-context-contarga-reader

## Resumen

Context-ContArgA (reader) es un clasificador multietiqueta de emociones desarrollado por BamNLP (Universidad de Bamberg) y publicado en el ecosistema emotionanalysis.de. Se construye mediante fine-tuning del encoder multilingüe FacebookAI/xlm-roberta-base sobre el corpus ContArgA, un conjunto de argumentos contextualizados en el que se modelan las emociones y valoraciones que un receptor experimenta al recibir un argumento de otra persona. El modelo no clasifica texto libre: solo opera sobre textos encajados en una plantilla fija que describe hablante, tema, postura y familiaridad del receptor.

Con 278 millones de parámetros y pesos en float16, es un modelo compacto orientado a inferencia ligera. Su salida es multi-etiqueta: una probabilidad por cada una de ocho emociones (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) tras aplicar una sigmoide sobre los logits, con umbrales ajustados por clase. Si ninguna emoción supera su umbral, se devuelve la más probable.

Es relevante en el contexto de la investigación en análisis emocional computacional y en el estudio de la recepción de argumentos, ya que formaliza un marco de evaluación contextualizado (Contextualized Argument Appraisal Framework) y publica los pesos junto con los umbrales en un fichero card.json. Su ámbito es limitado y experimental: solo inglés, un único dominio de plantilla y un rendimiento moderado en validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer de tipo RoBERTa entrenado de forma multilingüe, al que se añade una cabeza de clasificación con activación sigmoide para predicción multietiqueta. Los pesos se distribuyen en float16 y el repositorio ocupa aproximadamente 0,6 GB. La inferencia se realiza con AutoModelForSequenceClassification y AutoTokenizer de transformers, aplicando truncamiento a 256 tokens en el ejemplo oficial.

El entrenamiento se llevó a cabo sobre el corpus ContArgA (Greschner, Weber y Klinger, 2026, LREC), en el marco del Contextualized Argument Appraisal Framework. La model card indica una semilla de entrenamiento (seed 13) y un macro-F1 de validación de 0,277. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores. Los umbrales por emoción están ajustados y se publican en card.json: anger 0,20; disgust 0,40; fear 0,65; joy 0,30; sadness 0,20; surprise 0,15; shame_guilt 0,20; trust 0,25.

## Capacidades

- Clasificación multietiqueta de emociones sobre textos en una plantilla fija: devuelve una probabilidad por emoción y aplica umbrales ajustados por clase.
- Etiquetas soportadas: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust.
- Predicción de la emoción más probable cuando ninguna supera su umbral, garantizando siempre al menos una etiqueta.
- Modelado del receptor de un argumento a partir de metadatos estructurados (hablante, tema, postura, familiaridad).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al inglés, pese a partir de un encoder multilingüe.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de recepción de argumentos en investigación: el modelo permite estimar qué emociones experimenta un receptor ante un argumento concreto, siempre que el texto se introduzca en la plantilla fija, lo que facilita estudios controlados sobre persuasión y appraisal.
- Evaluación de campañas de comunicación: dado un mensaje y un perfil de audiencia descrito en la plantilla, se puede estimar la respuesta emocional esperada y comparar variantes de encuadre.
- Moderación y análisis de foros: para textos que encajen en el marco (por ejemplo, discusiones sobre un tema con postura declarada), el modelo puede etiquetar la carga emocional predominante del receptor.
- Investigación en psicología social computacional: permite cuantificar diferencias emocionales según familiaridad y postura del receptor, integrando el modelo en pipelines de análisis estadístico.
- Docencia y experimentación con modelos de emoción: al ser compacto y con licencia CC BY 4.0, sirve como base para prácticas y réplicas en entornos académicos.
- Filtrado previo en sistemas de análisis de opinión: puede actuar como señal auxiliar en pipelines que ya dispongan de la estructura de plantilla, aportando una capa emocional sobre la argumentación.
- Validación de hipótesis en corpus anotados: útil para comparar las predicciones del modelo con anotaciones humanas de emoción en el marco ContArgA.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Validación macro-F1 (ContArgA) | 0,277 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0,6 GB de pesos más memoria de activaciones; en la práctica cabe en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para lotes pequeños; también A100/H100 si se integra en un servicio a gran escala.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (referencia oficial), Text Embeddings Inference (el tag text-embeddings-inference y endpoints_compatible indica compatibilidad con endpoints), así como despliegues estándar de Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-context-contarga-reader | 278 M | no disponible (truncado a 256 en el ejemplo) | Clasificación multietiqueta de emociones en plantilla fija | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Encoder base multilingüe (fine-tuneable) | MIT | Hugging Face |
| Modelos de emoción tipo GoEmotions (fine-tunes de RoBERTa) | ~125-355 M | 512 tokens | Clasificación multietiqueta de emociones en texto libre | variable (MIT/Apache en la mayoría) | Hugging Face |

La comparación con fine-tunes de emoción sobre texto libre es solo orientativa: este modelo está restringido a una plantilla concreta y no es intercambiable con clasificadores de emoción genéricos. No se dispone de comparaciones de rendimiento publicadas entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Restricción de entrada estricta: el modelo solo debe aplicarse a textos en la plantilla fija; usarlo con texto libre produce predicciones no fiables.
- Rendimiento moderado: macro-F1 de validación de 0,277, lo que indica dificultad para discriminar emociones en el corpus de entrenamiento.
- Solo inglés: aunque el encoder base es multilingüe, el fine-tuning se limita al inglés.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre un corpus académico concreto, puede heredar sesgos de anotación y de composición del corpus.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar emociones con confianza no calibrada fuera de su dominio.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los papers de los corpus de entrenamiento según indica la model card.
- Uso en producción: los umbrales están ajustados a un conjunto de validación concreto; conviene recalibrarlos si se aplica a una distribución distinta.
- Advertencia de despliegue: el ejemplo oficial aplica truncamiento a 256 tokens; textos más largos pueden perder información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-context-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- emotionanalysis.de: https://www.emotionanalysis.de/
- Referencia del corpus: Greschner, Weber, Klinger (2026). Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus. LREC.
