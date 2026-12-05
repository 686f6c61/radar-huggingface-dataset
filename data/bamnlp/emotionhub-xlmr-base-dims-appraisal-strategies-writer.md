# bamnlp/emotionhub-xlmr-base-dims-appraisal-strategies-writer

## Resumen

EmotionHub XLM-R base dims appraisal strategies writer es un modelo de clasificación de texto multietiqueta especializado en el análisis de emociones y valoraciones cognitivas (appraisals). Lo desarrolla el grupo bamnlp y se publica bajo el paraguas del proyecto emotionanalysis.de. Se construye mediante fine-tuning del encoder multilingüe FacebookAI/xlm-roberta-base sobre un único corpus anotado con estrategias de anotación de appraisal, descrito en el trabajo de Hofmann, Troiano y Klinger (2021) presentado en WASSA.

El modelo resuelve dos tareas complementarias sobre un mismo texto: por un lado clasifica seis categorías emocionales (anger, disgust, fear, joy, sadness y shame_guilt) mediante activación sigmoide y umbrales definidos en el fichero card.json; por otro, estima siete dimensiones de appraisal del esquema Smith-Ellsworth-7 (attention, certainty, effort, pleasant, responsibility, control y circumstance), algunas como probabilidad continua y otras como decisión sí/no.

Su relevancia es acotada pero específica: cubre el hueco de los modelos de appraisal cognitivo en alemán e inglés con una arquitectura ligera (278 millones de parámetros, encoder base) que puede ejecutarse en CPU o en GPU de gama baja. No es un modelo generativo ni un LLM conversacional, sino un clasificador de encoder pensado para integrarse en pipelines de análisis psicolingüístico o de investigación afectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas lineales auxiliares |
| Parametros totales | 278.048.262 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de XLM-R base; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización estándar de transformers) |
| Idiomas soportados | de, en |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas auxiliares en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un encoder transformer de 12 capas y 278 millones de parámetros con vocabulario SentencePiece multilingüe. Sobre la representación del primer token (hidden_states[-1][:, 0]) se montan cabezas específicas: una para las categorías emocionales, gestionada por AutoModelForSequenceClassification, y varias cabezas auxiliares definidas en card.json para las dimensiones de appraisal. Cada cabeza auxiliar es un pequeño perceptrón (Dropout, Linear, Tanh, Dropout, Linear) cuyos pesos se cargan desde heads.pt.

El entrenamiento se realizó sobre un único corpus, el corpus de estrategias de anotación de appraisal de Hofmann, Troiano y Klinger (2021), con semilla 13. La model card no detalla el número de tokens ni la composición exacta del dataset, ni indica si hubo RLHF, DPO u otras fases de alineamiento; en un clasificador de este tipo lo habitual es entrenamiento supervisado con pérdida de entropía cruzada binaria para las etiquetas multietiqueta. La validación reportada es de 0,818 en el esquema smith-ellsworth-7, combinando Pearson r para las dimensiones continuas y macro-F1 para las binarias.

La innovación técnica principal no está en la arquitectura, sino en el enfoque de anotación: el corpus se construyó comparando estrategias de anotación (conscientes de la emoción, agnósticas a la emoción y automáticas) para obtener anotaciones de appraisal cognitivo, lo que permite separar la señal emocional de la valoración cognitiva del evento.

## Capacidades

- Clasificación multietiqueta de seis emociones: anger, disgust, fear, joy, sadness y shame_guilt, con umbrales calibrados en card.json.
- Estimación de siete dimensiones de appraisal del esquema Smith-Ellsworth-7: attention, certainty, effort, pleasant, responsibility, control y circumstance.
- Salidas continuas en el rango 0..1 mediante sigmoide, aptas para umbralización o para uso como variables continuas en análisis estadístico.
- Procesamiento bilingüe alemán-inglés gracias al tokenizador y al preentrenamiento multilingüe de XLM-R.
- Ejecución en CPU y GPU de gama baja por su tamaño de encoder base.
- Integración con la librería transformers y con text-embeddings-inference / endpoints compatibles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.

## Casos de uso

- Análisis de diarios o textos personales en investigación psicológica: el modelo permite extraer simultáneamente emoción y appraisal (control, responsabilidad, certeza) de relatos breves, lo que facilita estudios sobre evaluación cognitiva de eventos sin anotación manual.
- Moderación de contenido sensible: clasificar mensajes en alemán o inglés según emociones negativas (fear, anger, shame_guilt) para priorizar revisiones humanas en foros o plataformas comunitarias.
- Investigación en lingüística computacional afectiva: reproducción de experimentos sobre estrategias de anotación de appraisal, comparando las salidas del modelo con anotaciones humanas del corpus WASSA.
- Análisis de reseñas de producto o servicio: extraer dimensiones como pleasant, certainty o responsibility para segmentar opiniones más allá de la polaridad positiva/negativa.
- Detección de riesgo en atención al cliente: identificar shame_guilt o fear en transcripciones cortas para escalar conversaciones a equipos de soporte especializado.
- Enriquecimiento de datasets para entrenamiento de modelos mayores: generar etiquetas auxiliares de emoción y appraisal sobre corpus bilingües que después se usan como señal débil en pipelines de destilación o preentrenamiento.
- Monitorización de clima en comunidades online: agregar las salidas por hilo o por periodo para detectar cambios en la distribución emocional y de appraisal de una comunidad de habla alemana o inglesa.

## Benchmarks y rendimiento

| Esquema / metrica | Resultado |
|---|---|
| smith-ellsworth-7 (Pearson r en dimensiones continuas, macro-F1 en binarias) | 0,818 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un clasificador y no un LLM generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,1 GB para los pesos del modelo (278 M de parámetros), más el overhead de activaciones; con batch pequeño cabe holgadamente en 2-4 GB.
- En fp16 o bf16 el modelo ocupa aproximadamente 0,55 GB, por lo que es viable en GPUs consumer muy modestas (GTX 1650, RTX 3050, RTX 4060) e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para lotes grandes o throughput alto, una RTX 4090 o una A100 no son necesarias pero aceleran el proceso.
- Cabe en cualquier GPU consumer actual y en la mayoría de iGPU y CPUs modernas con AVX2.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference, endpoints compatibles de Hugging Face; también es posible exportar a ONNX o usar cuantización dinámica de PyTorch para reducir latencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del encoder, se espera un throughput de cientos a miles de textos por segundo en GPU y de decenas a cientos en CPU con batch moderado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-appraisal-strategies-writer | 278 M | 512 | de, en | Emoción + appraisal multietiqueta | CC BY 4.0 |
| bamnlp (otros modelos EmotionHub sobre XLM-R base) | ~278 M | 512 | de, en | Emoción (según variante) | CC BY 4.0 |
| GoEmotions (monoetiqueta, RoBERTa base) | ~125 M | 512 | en | 27 emociones | Apache 2.0 / según variante |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | en | 7 emociones | MIT / según variante |

La comparativa directa con alternativas de appraisal cognitivo es limitada: la mayoría de modelos públicos de emoción cubren solo categorías y no dimensiones de appraisal, y los que cubren appraisal suelen ser específicos de un corpus y no están ampliamente replicados. Los datos de rendimiento de los modelos comparados no se han incluido porque no se dispone de ellos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (Hofmann, Troiano y Klinger, 2021), lo que limita la generalización a dominios distintos del de anotación.
- Solo cubre alemán e inglés; el resto de idiomas del tokenizador XLM-R no están validados y pueden dar salidas poco fiables.
- Es un clasificador, no un generador: no produce texto explicativo ni razonamiento, solo puntuaciones por etiqueta.
- Riesgo de falsos positivos y negativos en las categorías emocionales si los umbrales de card.json no se recalibran para el dominio de destino.
- Las dimensiones de appraisal se predicen con cabezas auxiliares cargadas manualmente desde heads.pt; un uso incorrecto del pipeline estándar de transformers puede ignorar estas salidas.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento; conviene revisar las condiciones de las anotaciones originales.
- No se han publicado análisis de sesgos demográficos, culturales ni de género; en aplicaciones sensibles (salud mental, moderación) debe validarse con datos propios antes de producción.
- El modelo tiene muy pocas descargas y likes en el momento de la ficha, lo que sugiere escasa validación externa por parte de la comunidad.
- La información sobre cuantizaciones, latencia y throughput no está disponible en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-appraisal-strategies-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://emotionanalysis.de
- Paper del corpus de entrenamiento: Hofmann, Troiano, Klinger (2021), "Emotion-Aware, Emotion-Agnostic, or Automatic: Corpus Creation Strategies to Obtain Cognitive Event Appraisal Annotations", WASSA (enlace no disponible en la información proporcionada).
