# bamnlp/emotionhub-xlmr-base-goodnewseveryone-experiencer

## Resumen

GoodNewsEveryone (experiencer) es un clasificador de emociones multietiqueta desarrollado por BamNLP, el grupo de investigación en procesamiento del lenguaje natural de la Universidad de Bamberg, publicado bajo el paraguas del proyecto emotionanalysis.de. El modelo parte del encoder XLM-RoBERTa base de Facebook AI y se ha ajustado finamente para predecir, de forma independiente, nueve categorías emocionales sobre titulares de noticias en inglés. Resuelve la tarea de análisis emocional a nivel de documento corto: dado un texto, devuelve una probabilidad por emoción y aplica umbrales calibrados por clase para decidir qué emociones están presentes.

La relevancia del modelo es acotada pero concreta: es un componente especializado de un ecosistema mayor de clasificadores EmotionHub, y su interés reside en la anotación con roles semánticos y percepción del lector del corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), que va más allá del etiquetado emocional plano. Con 278 millones de parámetros y pesos en float16, es ligero y desplegable en hardware modesto. Su macro-F1 de validación es de 0,425, un valor moderado que refleja la dificultad del corpus.

No es un modelo generativo ni un LLM: es un encoder de clasificación con licencia CC BY 4.0, orientado exclusivamente a inglés y con un uso muy específico en investigación de emociones y análisis de medios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta |
| Parámetros totales | 278.050.569 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantización | Pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de FacebookAI/xlm-roberta-base, un encoder transformer de 12 capas y 278 millones de parámetros. Sobre la representación del token de clasificación se aplica una cabeza lineal con nueve salidas, una por etiqueta (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none). La inferencia es multietiqueta: se aplica una sigmoide sobre los logits para obtener una probabilidad independiente por emoción, en lugar de un softmax excluyente.

El ajuste se realizó sobre el corpus GoodNewsEveryone en su variante "experiencer" (Bostan, Kim y Klinger, 2020, LREC), que anota titulares de noticias con emociones, roles semánticos y la percepción del lector. La model card indica el uso de la semilla 13 para el entrenamiento. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de este tipo). Los umbrales de decisión están calibrados por clase y se distribuyen en el fichero card.json: anger 0.30, disgust 0.40, fear 0.35, joy 0.65, sadness 0.65, surprise 0.35, shame_guilt 0.40, trust 0.35, none 0.50.

## Capacidades

- Clasificación multietiqueta de emociones en textos cortos en inglés, con nueve categorías: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Salida de una probabilidad independiente por emoción mediante sigmoide sobre los logits.
- Aplicación de umbrales calibrados por clase para la decisión final, con lógica de respaldo: si ninguna emoción supera su umbral, se devuelve la más probable.
- Procesamiento por lotes con tokenizador y padding/truncation configurables (ejemplo a 256 tokens).
- Integración con la librería transformers y con text-embeddings-inference / endpoints compatibles.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste y la evaluación se han hecho solo en inglés.

## Casos de uso

- Análisis de sentimiento emocional en titulares de prensa: el modelo clasifica titulares cortos en las nueve categorías, útil para estudios de framing mediático y para monitorizar la carga emocional de portadas a lo largo del tiempo.
- Investigación en psicología y comunicación: al derivar del corpus GoodNewsEveryone con percepción del lector, sirve para replicar o extender estudios sobre cómo las emociones de los titulares afectan a la audiencia.
- Moderación de contenido asistida: detección de carga emocional negativa (anger, fear, disgust) en comentarios o textos breves para priorizar revisión humana, usando los umbrales calibrados para reducir falsos positivos.
- Enriquecimiento de datasets: etiquetado automático de grandes volúmenes de titulares o tuits cortos en inglés para construir corpus emocionales anotados que luego se revisan manualmente.
- Análisis de reputación de marca: seguimiento de la mezcla emocional (trust, joy, shame_guilt) asociada a una entidad en noticias y redes, con agregación por ventanas temporales.
- Componente en pipelines de NLP: al ser un encoder ligero de 278 M de parámetros, se puede desplegar como microservicio de clasificación junto a otros modelos del ecosistema EmotionHub para tareas de análisis documental.
- Filtrado previo en sistemas de alerta: detección de sorpresa o miedo en textos entrantes como señal para escalar a un analista.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Macro-F1 de validación | 0,425 |
| Corpus de evaluación | GoodNewsEveryone (experiencer) |
| Semilla de entrenamiento | 13 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas numéricas con otros clasificadores de emociones. El único dato de rendimiento disponible es el macro-F1 de validación de 0,425.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (278 M de parámetros × 2 bytes) más el overhead de activaciones y tokenizador; en float32, alrededor de 1,1 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) con un uso marginal de memoria.
- También puede ejecutarse en CPU para volúmenes moderados, dado su tamaño reducido.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints compatibles; el formato safetensors es compatible con TGI y con frameworks de servicio estándar. No se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-goodnewseveryone-experiencer | 278 M | 512 | Clasificación multietiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Encoder base multilingüe (sin ajuste emocional) | MIT | Hugging Face |
| Clasificadores GoEmotions (p. ej. basados en RoBERTa) | ~125-355 M | 512 | Clasificación de emociones (en) | variable | Hugging Face |

La comparación con alternativas concretas de la misma categoría no está disponible en la información proporcionada. El modelo base XLM-RoBERTa se incluye como referencia arquitectónica, no como competidor directo en la tarea emocional.

## Limitaciones y advertencias

- Rendimiento moderado: un macro-F1 de validación de 0,425 indica que la clasificación es ruidosa, especialmente en clases minoritarias; no es adecuado para decisiones automatizadas sin revisión humana.
- Sesgos del corpus: entrenado sobre titulares de noticias en inglés, puede no generalizar a otros dominios (conversación, redes sociales, textos largos) ni a otras variedades del inglés.
- Idioma: solo inglés; aunque el modelo base es multilingüe, el ajuste no se ha validado en otros idiomas.
- Longitud: los textos se truncan (el ejemplo a 256 tokens; el máximo del encoder es 512), por lo que documentos largos pierden información.
- Riesgo de falsos positivos y negativos por la naturaleza multietiqueta y los umbrales calibrados; la etiqueta "none" no garantiza ausencia real de emoción.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los papers de los corpus de entrenamiento (GoodNewsEveryone, Bostan, Kim y Klinger, 2020).
- No es un modelo generativo: no debe usarse para generar texto ni para tareas de razonamiento.
- Sin datos publicados sobre robustez ante texto adversarial, jerga o sarcasmo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-goodnewseveryone-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus GoodNewsEveryone: Bostan, Kim y Klinger (2020), "GoodNewsEveryone: A Corpus of News Headlines Annotated with Emotions, Semantic Roles, and Reader Perception", LREC.
