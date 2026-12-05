# bamnlp/emotionhub-xlmr-base-dims-appraisal-enisear-writer

## Resumen

EmotionHub XLM-R Base (Appraisal-enISEAR, variante writer) es un modelo de clasificación de texto especializado en el análisis de emociones y dimensiones de appraisal (evaluación cognitiva). Lo desarrolla el grupo bamnlp y se distribuye a través de la plataforma emotionanalysis.de. Se construye mediante fine-tuning del modelo multilingüe FacebookAI/xlm-roberta-base sobre un único corpus: Appraisal-enISEAR, derivado del trabajo de Hofmann, Troiano, Sassenberg y Klinger (COLING 2020) sobre teorías de appraisal aplicadas a la clasificación de emociones en texto.

El modelo resuelve dos tareas simultáneas sobre un texto de entrada: por un lado clasifica seis categorías emocionales (anger, disgust, fear, joy, sadness, shame_guilt) mediante activación sigmoide con umbrales definidos en el fichero card.json; por otro, estima siete dimensiones de appraisal según el esquema Smith-Ellsworth (attention, certainty, effort, pleasant, responsibility, control, circumstance), originalmente en escala 0-3 y remapeadas a 0-1.

Con 278 millones de parámetros y un tamaño de repositorio de 0,6 GB, es un modelo compacto orientado a inferencia ligera. Su relevancia radica en que combina clasificación emocional categórica con dimensiones cognitivas continuas, lo que permite análisis psicolingüísticos más matizados que un simple etiquetado de emociones. La validación reportada por el autor es de 0,732 (Pearson r para dimensiones valoradas, macro-F1 para las binarias) en el esquema smith-ellsworth-7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación adicionales |
| Parametros totales | 278.048.262 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa max_length=256 en el ejemplo, pero no se declara contexto máximo oficial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo principal) y heads.pt (cabezas auxiliares en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder de 12 capas y 278 millones de parámetros. Sobre la representación del primer token (estado oculto de la última capa) se aplican cabezas de salida independientes para cada tarea de appraisal. Cada cabeza es un pequeño perceptrón con dropout 0,1, capa lineal de tamaño hidden_size a hidden_size, activación Tanh, segundo dropout 0,1 y capa lineal final al número de dimensiones de la tarea. Los pesos de estas cabezas se distribuyen aparte en el fichero heads.pt, mientras que el cuerpo del modelo y la cabeza de clasificación estándar de transformers se cargan con AutoModelForSequenceClassification.

El entrenamiento se realizó con semilla 13 sobre el corpus Appraisal-enISEAR (writer), un único corpus derivado del trabajo de Hofmann et al. (2020). No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un modelo de clasificación de este tamaño). La innovación principal es la separación entre categorías emocionales (sigmoid + umbrales) y dimensiones de appraisal continuas (sigmoid sobre escala remapeada 0-1), lo que permite una caracterización psicológica más rica que un clasificador plano.

## Capacidades

- Clasificación multi-etiqueta de seis emociones: anger, disgust, fear, joy, sadness, shame_guilt, con umbrales de decisión definidos en card.json.
- Estimación de siete dimensiones de appraisal Smith-Ellsworth: attention, certainty, effort, pleasant, responsibility, control, circumstance, en rango 0-1.
- Procesamiento de texto en inglés a nivel de frase o párrafo corto.
- Inferencia por lotes con truncamiento (el ejemplo de la model card usa max_length=256).
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta razonamiento multi-paso ni comportamiento agente.
- Capacidad multilingüe limitada al inglés, aunque el modelo base XLM-R sea multilingüe (el fine-tuning se realizó solo en inglés).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de sentimiento emocional en redes sociales: clasificar publicaciones en inglés en las seis categorías emocionales y obtener además el perfil de appraisal para estudios de opinión pública o monitorización de marca.
- Investigación en psicología computacional: cuantificar dimensiones como control, responsabilidad o certeza percibida en respuestas de encuestas abiertas, sustituyendo codificación manual.
- Moderación de contenido sensible: detectar shame_guilt, fear o anger con umbrales ajustables para priorizar revisiones humanas en foros o comunidades.
- Atención al cliente: enriquecer tickets en inglés con etiquetas emocionales y de appraisal para enrutar casos de alta carga emocional a agentes especializados.
- Análisis de testimonios y narrativas: procesar relatos personales (el ejemplo de la model card es un sueño) para extraer la estructura emocional y cognitiva del texto.
- Investigación de mercado: analizar reseñas de productos en inglés combinando la emoción detectada con la dimensión pleasant y responsibility para segmentar la reacción del cliente.
- Sistemas de salud mental asistidos: señalizar patrones de shame_guilt o sadness en textos de pacientes como apoyo a la triage (siempre con supervisión clínica).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validación (Pearson r dimensiones valoradas, macro-F1 binarias), esquema smith-ellsworth-7 | 0,732 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los pesos (278 M parámetros), más overhead de activaciones; en la práctica, 2-3 GB son suficientes para lotes pequeños.
- VRAM estimada en fp16: alrededor de 0,6 GB para pesos, con 1-2 GB totales para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe sobradamente en GPU de consumo (incluso en iGPU con suficiente memoria compartida para lotes de 1).
- Opciones de despliegue: transformers (con el código de la model card), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles de Hugging Face; no se documenta soporte nativo en llama.cpp, Ollama o vLLM (este último está orientado a generativos).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de pocos milisegundos por frase en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-appraisal-enisear-writer | 278 M | no disponible | Clasificación emocional + appraisal | cc-by-4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Representaciones multilingües (base) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de 7 emociones | MIT | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 tokens | Clasificación de 6 emociones | Apache 2.0 | Hugging Face |

La comparativa se ofrece como referencia de categoría; no se dispone de resultados de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (Appraisal-enISEAR), lo que limita la generalización a dominios distintos del de entrenamiento.
- Solo soporta inglés; no se garantiza un comportamiento correcto en otros idiomas aunque el modelo base sea multilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas o sobreconfiadas en textos ambiguos o fuera de distribución.
- Los umbrales de decisión están fijados en card.json; cambiarlos altera el equilibrio precisión/recall y deben calibrarse para cada caso de uso.
- Las dimensiones de appraisal se remapean de escala 0-3 a 0-1; la interpretación absoluta de los valores requiere conocer esta transformación.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers del corpus de entrenamiento (Hofmann et al., COLING 2020).
- El modelo requiere cargar pesos adicionales (heads.pt) fuera del flujo estándar de transformers, lo que añade complejidad de integración y riesgo de errores en producción.
- No apto para diagnóstico clínico ni para decisiones automatizadas de alto impacto sin supervisión humana.
- Sesgos no documentados en la información disponible; al entrenarse en un corpus académico concreto, puede reflejar los sesgos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-appraisal-enisear-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus (Hofmann, Troiano, Sassenberg, Klinger, COLING 2020): https://aclanthology.org/2020.coling-main.22/
- Plataforma emotionanalysis.de: https://emotionanalysis.de
