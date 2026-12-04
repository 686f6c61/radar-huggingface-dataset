# bamnlp/emotionhub-xlmr-base-dims-context-contarga-reader

## Resumen

EmotionHub XLM-R Base Dims Context-ContArgA Reader es un modelo de clasificación de texto multi-etiqueta especializado en el análisis de emociones y valoraciones cognitivas (appraisals) de receptores de argumentos. Lo desarrolla el grupo bamnlp y se distribuye bajo licencia CC BY 4.0. Se construye mediante fine-tuning del modelo base FacebookAI/xlm-roberta-base y predice, para un texto formateado en una plantilla fija, ocho categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) y quince dimensiones de appraisal del esquema contarga-15.

El modelo no es un generador de propósito general: es un extractor de señales afectivas y cognitivas diseñado para investigación en análisis del discurso argumentativo. Su relevancia radica en que operacionaliza el marco Contextualized Argument Appraisal Framework y el corpus ContArgA (Greschner, Weber y Klinger, 2026, LREC), permitiendo cuantificar cómo un receptor percibe un argumento en función de variables contextuales como el tema, la postura previa y la familiaridad.

Con 278 millones de parámetros y una ventana de entrada de 256 tokens, es un modelo compacto orientado a inferencia sobre CPU o GPU de gama baja. Su uso está restringido a textos en inglés y exclusivamente al formato de plantilla definido por los autores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas lineales por tarea |
| Parámetros totales | 278.049.800 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncación indicada en el ejemplo de uso) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; admite cuantización estándar de transformers) |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas auxiliares) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder de 12 capas y 768 dimensiones ocultas. Sobre la representación del primer token (posición [CLS]) de la última capa oculta se aplican pequeñas cabezas de salida independientes por tipo de tarea: una para las categorías emocionales (clasificación multi-etiqueta con sigmoid y umbrales definidos en `card.json`) y otra para las quince dimensiones de appraisal del esquema contarga-15, cuyas escalas originales de 1 a 5 se reescalan al rango 0..1. Cada cabeza auxiliar es un perceptrón de dos capas lineales con dropout y activación tanh.

El entrenamiento se realizó sobre un único corpus, Context-ContArgA (reader), procedente de Greschner, Weber y Klinger (2026) en LREC, con semilla 13. La model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos no están disponibles. La innovación principal no es arquitectónica sino metodológica: el modelo exige que la entrada respete una plantilla fija que describe hablante, tema, postura y familiaridad del receptor, y predice las emociones y appraisals de ese receptor.

## Capacidades

- Clasificación multi-etiqueta de ocho emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust.
- Predicción de quince dimensiones de appraisal: suddenness, suppression, familiarity, pleasantness, unpleasantness, consequencial_importance, positive_consequentiality, negative_consequentiality, consequence_manageability, internal_check, external_check, response_urgency, cognitive_effort, argument_internal_check y argument_external_check.
- Salidas normalizadas en el rango 0..1, con umbrales de decisión configurables vía `card.json`.
- Procesamiento de textos en inglés dentro de una plantilla fija que parametriza hablante, tema, postura y familiaridad.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés, pese a partir de un modelo base multilingüe.

## Casos de uso

- Investigación en análisis del discurso argumentativo: el modelo permite medir cómo varía la respuesta emocional y las appraisals de un receptor ante un mismo argumento al modificar la postura previa o la familiaridad con el tema, generando variables cuantitativas para estudios empíricos.
- Modelado de opinión y persuasión: integrado en un pipeline que genere variantes de un argumento con distintas posturas y familiaridades, permite estimar la receptividad emocional esperada y priorizar mensajes.
- Anotación asistida de corpus: sirve como preanotador de emociones y appraisals sobre corpus argumentativos en inglés, reduciendo el esfuerzo de anotación humana y sirviendo de base para revisión manual.
- Análisis de contenido en redes sociales o foros: aplicado a textos reformateados en la plantilla, permite caracterizar la carga emocional y la urgencia de respuesta percibida en debates sobre temas concretos.
- Evaluación de sistemas de generación de argumentos: puede usarse como métrica auxiliar para puntuar la respuesta afectiva que un argumento generado por otro modelo provocaría en un receptor simulado.
- Filtrado y priorización en moderación de comunidades: las dimensiones de urgencia de respuesta y consequentialidad permiten señalar hilos con mayor probabilidad de escalada emocional, siempre con supervisión humana.
- Docencia y experimentación en psicología cognitiva: facilita reproducir experimentos sobre appraisal sin necesidad de participantes, usando el modelo como aproximación computacional del juicio del receptor.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Validación, esquema contarga-15 (Pearson r para dimensiones valoradas, macro-F1 para sí/no) | 0,139 |

No se han publicado otros resultados de benchmarks en la información disponible. El valor de validación de 0,139 es bajo y debe interpretarse con cautela: indica una capacidad predictiva limitada sobre el corpus de validación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los pesos del modelo (278 M de parámetros), más overhead de activaciones y tokenizador.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU.
- GPU recomendadas para producción: T4, L4 o A10 para lotes grandes; A100/H100 no aportan ventaja significativa dado el tamaño del modelo.
- Opciones de despliegue: transformers (referencia), Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), endpoints compatibles; llama.cpp y Ollama no son adecuados porque el modelo requiere cabezas personalizadas cargadas desde `heads.pt`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño y la longitud máxima de 256 tokens, se espera latencia de milisegundos por muestra en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmotionHub XLM-R Base Dims Context-ContArgA Reader | 278 M | 256 tokens | Emociones + appraisals sobre plantilla fija | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Representaciones generales (sin cabezas de emoción) | MIT | Hugging Face |
| Modelos de emoción tipo GoEmotions (variantes RoBERTa) | ~125-355 M | 512 tokens | Clasificación de emociones en texto libre | variable | Hugging Face |

No se dispone de comparativas de rendimiento publicadas frente a alternativas en la información proporcionada. La diferencia clave frente a clasificadores de emoción convencionales es la exigencia de plantilla fija y la salida de quince dimensiones de appraisal, que no ofrecen los modelos genéricos de emociones.

## Limitaciones y advertencias

- El modelo solo debe aplicarse a textos en la plantilla exacta definida por los autores; usarlo con texto libre degrada gravemente sus predicciones.
- El rendimiento de validación es bajo (0,139 en el esquema contarga-15), por lo que las salidas deben tratarse como señales débiles y no como etiquetas fiables sin validación adicional.
- Entrenado sobre un único corpus, lo que limita su generalización a otros dominios, registros o poblaciones.
- Solo admite inglés; aunque el modelo base es multilingüe, el fine-tuning se realizó únicamente en inglés.
- Riesgo de sesgos derivados del corpus de entrenamiento: las plantillas con hablantes como "a young woman" o "an old man" pueden inducir asociaciones estereotipadas no controladas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración deficiente: las probabilidades no están necesariamente bien calibradas y los umbrales de `card.json` deben revisarse para cada caso de uso.
- Licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio citar los trabajos del corpus de entrenamiento según indica el autor.
- Requiere cargar `heads.pt` y `card.json` además del modelo principal; un uso naive con `AutoModelForSequenceClassification` sin las cabezas auxiliares no reproduce las predicciones de appraisal.
- No apto para decisiones automatizadas de alto impacto (por ejemplo, moderación sin revisión humana) dado su bajo rendimiento validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-context-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Referencia del corpus: Greschner, Weber, Klinger (2026). Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus. LREC.
- Sitio del proyecto: https://emotionanalysis.de
