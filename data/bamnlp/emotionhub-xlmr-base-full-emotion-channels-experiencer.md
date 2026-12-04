# bamnlp/emotionhub-xlmr-base-full-emotion-channels-experiencer

## Resumen

EmotionHub XLM-R Base (experiencer) es un clasificador de emociones multietiqueta desarrollado por BamNLP, el grupo de investigación en procesamiento del lenguaje natural de la Universidad de Bamberg. Se construye mediante fine-tuning del modelo base FacebookAI/xlm-roberta-base sobre el corpus de canales emocionales en fan fiction de Kim y Klinger (2019), con el objetivo de asignar una probabilidad independiente a cada una de las ocho emociones del conjunto compartido de emotionanalysis.de: anger, disgust, fear, joy, sadness, surprise, trust y anticipation.

El modelo resuelve una tarea de clasificación multietiqueta en inglés: dada una frase, devuelve una probabilidad por emoción mediante una sigmoide sobre los logits, aplicando umbrales ajustados por etiqueta para decidir qué emociones se predicen. Su relevancia es acotada: se trata de un checkpoint de investigación con solo 3 descargas y un macro-F1 de validación de 0,234, lo que lo sitúa como un artefacto experimental dentro del ecosistema EmotionHub más que como un modelo listo para producción.

Técnicamente es un transformer encoder de 278 millones de parámetros con pesos en float16, ventana de entrada de 256 tokens en el ejemplo de uso y licencia CC BY 4.0. Su interés principal es la reproducibilidad de la investigación sobre comunicación emocional en narrativa y la disponibilidad de umbrales calibrados por emoción en el fichero card.json del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer de tipo RoBERTa multilingüe, y le añade una cabeza de clasificación de secuencias con ocho salidas, una por emoción. La función de activación de salida es una sigmoide independiente por etiqueta, lo que permite predicción multietiqueta (varias emociones simultáneas en un mismo texto). El repositorio incluye un fichero card.json con las etiquetas y los umbrales ajustados por emoción: anger 0,20; disgust 0,30; fear 0,15; joy 0,30; sadness 0,20; surprise 0,20; trust 0,15; anticipation 0,25.

El entrenamiento se realizó sobre el corpus "Emotion channels in fan fiction (experiencer)" de Kim y Klinger (2019), con semilla 13. Las etiquetas corresponden a las del conjunto compartido de emotionanalysis.de más las etiquetas propias del corpus sin contrapartida en el conjunto compartido, nombradas tal como aparecen en el corpus. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO; al tratarse de un clasificador encoder, estas técnicas no resultan de aplicación habitual. Los pesos se publican en float16.

## Capacidades

- Clasificación multietiqueta de emociones en inglés: devuelve una probabilidad por cada una de las ocho etiquetas (anger, disgust, fear, joy, sadness, surprise, trust, anticipation).
- Predicción con umbrales calibrados por emoción, con regla de respaldo que selecciona la emoción más probable si ninguna supera su umbral.
- Procesamiento de lotes de textos con padding y truncamiento mediante el tokenizador de XLM-RoBERTa.
- Integración con la librería transformers y con Text Embeddings Inference (tag endpoints_compatible).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el fine-tuning y la evaluación declarada son solo en inglés.

## Casos de uso

- Análisis de narrativa y fan fiction: el modelo se entrenó específicamente sobre canales emocionales en fan fiction, por lo que es adecuado para estudiar la expresión emocional de personajes y tramas en corpus de este género.
- Investigación en psicología computacional: permite obtener etiquetas emocionales multietiqueta sobre textos en inglés para estudios de validación de teorías de comunicación emocional, siempre con revisión humana dado el bajo macro-F1.
- Etiquetado asistido de corpus: puede usarse como primer paso de anotación automática que un anotador humano revise, aprovechando los umbrales por emoción para controlar la sensibilidad.
- Detección de emociones simultáneas: útil en escenarios donde un texto expresa varias emociones a la vez (por ejemplo, sorpresa y alegría), gracias a la salida sigmoide independiente por etiqueta.
- Filtrado y moderación exploratoria: como señal auxiliar de contenido emocional en plataformas de relatos o comunidades de escritura, combinada con otras señales y sin decisiones automáticas.
- Reproducibilidad de experimentos: sirve como checkpoint de referencia para comparar variantes del ecosistema EmotionHub (por ejemplo, frente a versiones con subconjuntos de etiquetas o con otros corpus).
- Prototipado rápido de clasificadores emocionales: al ser un modelo de 278 millones de parámetros y 0,6 GB de repositorio, se puede desplegar en entornos modestos para pruebas de concepto.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Macro-F1 de validación (corpus de fan fiction, experiencer) | 0,234 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento declarado es el macro-F1 de validación de 0,234, que debe interpretarse con cautela por su valor bajo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 para los pesos; en la práctica, entre 1 y 2 GB con overhead de activaciones y tokenizador para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en tarjetas de consumo como GTX 1650, RTX 3060, RTX 4090, así como en A100 y H100 sin aprovechar su capacidad.
- Ejecución en CPU: viable para volúmenes moderados, dado el tamaño del modelo.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (tag endpoints_compatible), y exportación a ONNX o cuantización adicional no documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-emotion-channels-experiencer | 278 M | no disponible (ejemplo a 256 tokens) | Clasificación multietiqueta de 8 emociones en inglés | CC BY 4.0 | Hugging Face, 3 descargas |
| FacebookAI/xlm-roberta-base (modelo base) | 278 M | 512 tokens | Modelo encoder general, sin cabeza de emociones | MIT | Hugging Face, ampliamente usado |
| Modelos de análisis de sentimiento/emoción basados en RoBERTa o DeBERTa | variable | 512 tokens | Clasificación de emociones o sentimiento | variable según checkpoint | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Rendimiento bajo: el macro-F1 de validación de 0,234 indica una capacidad predictiva limitada; no es adecuado para decisiones automatizadas sin revisión humana.
- Dominio restringido: entrenado sobre fan fiction, por lo que su comportamiento fuera de ese género narrativo puede degradarse de forma notable.
- Idioma: solo se declara inglés; aunque el modelo base es multilingüe, no hay evidencia de buen rendimiento en otros idiomas.
- Riesgo de sesgos: al derivar de un corpus narrativo concreto, puede reflejar los sesgos de género, culturales y de estilo de ese corpus.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar emociones inexistentes o falsos positivos por la salida multietiqueta y los umbrales ajustados.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; además, el autor pide citar los papers de los corpus de entrenamiento (Kim y Klinger, 2019).
- Advertencia de producción: la combinación de bajo F1, dominio estrecho y escasa adopción (3 descargas) desaconseja su uso en producción sin una validación específica sobre el dominio objetivo.
- Umbrales fijados en card.json: modificarlos cambia el comportamiento del modelo; deben respetarse o recalibrarse con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-emotion-channels-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus de entrenamiento: Kim, Klinger (2019), "An Analysis of Emotion Communication Channels in Fan-Fiction: Towards Emotional Storytelling", Storytelling Workshop.
