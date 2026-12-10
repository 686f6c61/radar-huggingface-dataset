# bamnlp/emotionhub-xlmr-base-full-emotion-channels-experiencer

## Resumen

EmotionHub XLM-R Base (experiencer) es un clasificador de emociones multietiqueta desarrollado por BamNLP, el grupo de investigación en procesamiento de lenguaje natural de la Universidad de Bamberg. Se trata de un ajuste fino del modelo base FacebookAI/xlm-roberta-base (278 millones de parámetros) para la detección de ocho emociones en textos en inglés: anger, disgust, fear, joy, sadness, surprise, trust y anticipation. El modelo forma parte de la plataforma emotionanalysis.de, un esfuerzo por unificar recursos y formatos de anotación emocional entre distintos corpus.

La variante "experiencer" se entrena sobre el corpus Emotion Channels in Fan Fiction de Kim y Klinger (2019), que anota las emociones desde la perspectiva del personaje que las experimenta. El modelo emplea una cabeza de clasificación con activación sigmoide, lo que permite predecir varias emociones simultáneamente para un mismo fragmento de texto, con umbrales de decisión ajustados por clase.

Su relevancia radica en la estandarización: el modelo integra etiquetas compartidas del ecosistema emotionanalysis.de con etiquetas propias del corpus, y publica los umbrales calibrados en un fichero card.json junto a los pesos. No obstante, el rendimiento reportado es modesto (macro-F1 de validación de 0,234), lo que lo sitúa como una herramienta de investigación más que como un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de XLM-R base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto multietiqueta (text-classification) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, anticipation |
| Umbrales ajustados | anger 0,20; disgust 0,30; fear 0,15; joy 0,30; sadness 0,20; surprise 0,20; trust 0,15; anticipation 0,25 |
| Tamano del repositorio | 0,6 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura XLM-RoBERTa base: un transformer encoder con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, preentrenado de forma multilingüe sobre datos de 100 idiomas. Sobre este backbone se añade una cabeza de clasificación lineal con ocho salidas, entrenada con pérdida de entropía cruzada binaria independiente por etiqueta, lo que da lugar a un esquema multietiqueta. La inferencia aplica una sigmoide sobre los logits para obtener una probabilidad por emoción.

El ajuste fino se realizó sobre el corpus Emotion Channels in Fan Fiction (Kim y Klinger, 2019), con semilla 13, en el formato unificado de emotionanalysis.de. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de este tipo). Tampoco se documentan innovaciones arquitectónicas más allá del ajuste de umbrales por clase, que constituye el principal mecanismo de calibración del modelo.

## Capacidades

- Clasificación multietiqueta de emociones: asigna una probabilidad independiente a cada una de las ocho emociones y predice todas aquellas que superan su umbral ajustado.
- Fallback determinista: si ninguna emoción supera su umbral, el modelo devuelve la emoción más probable, garantizando siempre al menos una predicción.
- Procesamiento de texto en inglés con truncamiento configurable (el ejemplo oficial usa max_length=256).
- Integración con la librería transformers mediante AutoModelForSequenceClassification y AutoTokenizer.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingüe limitada: aunque el backbone XLM-R es multilingüe, el ajuste fino y la evaluación se restringen al inglés.

## Casos de uso

- Análisis de relatos de fan fiction: el modelo está entrenado específicamente sobre este dominio, por lo que puede etiquetar pasajes narrativos según la emoción experimentada por los personajes, útil para estudios literarios computacionales.
- Investigación en psicología y narratología: permite cuantificar la distribución emocional de corpus narrativos a gran escala, apoyando análisis comparativos entre autores, géneros o épocas.
- Moderación de contenido sensible en comunidades de escritura: detección de pasajes con carga emocional negativa (fear, sadness, anger) para priorizar revisión humana.
- Etiquetado asistido de datasets emocionales: generación de anotaciones preliminares que luego se validan manualmente, reduciendo el coste de anotación en proyectos de investigación.
- Análisis de opiniones y reseñas creativas: clasificación de comentarios de lectores sobre obras de ficción según las emociones que expresan.
- Sistemas de recomendación literaria: incorporación de perfiles emocionales de textos para sugerir obras con la carga afectiva deseada por el usuario.
- Extracción de señales emocionales en pipelines de análisis de texto: como componente previo a modelos generativos que necesiten contexto afectivo estructurado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validación) | 0,234 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un clasificador de emociones y no de un modelo generativo. El único dato de rendimiento reportado es el macro-F1 de validación de 0,234, que refleja un rendimiento modesto y sugiere dificultad para separar clases en un esquema multietiqueta con umbrales ajustados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (tamaño del repositorio); en float32, alrededor de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints compatibles de Hugging Face; también es viable exportarlo a ONNX para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera inferencia en milisegundos por lote pequeño en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-emotion-channels-experiencer | 278 M | 512 | Clasificación multietiqueta de emociones (8 clases) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe (no ajustado) | MIT | Hugging Face |
| bamnlp/emotionhub-xlmr-base-full-emotion-channels-* (otras variantes) | 278 M | 512 | Clasificación de emociones con otros esquemas de etiquetas | CC BY 4.0 | Hugging Face |

La comparativa directa con otros clasificadores de emociones específicos no está disponible en la información proporcionada. El modelo base XLM-RoBERTa sirve como referencia arquitectónica, pero no como alternativa funcional, al no estar ajustado para esta tarea.

## Limitaciones y advertencias

- Rendimiento limitado: el macro-F1 de validación de 0,234 indica una capacidad de discriminación baja; no es adecuado para decisiones automatizadas de alto riesgo sin revisión humana.
- Dominio restringido: entrenado sobre fan fiction, por lo que su generalización a otros géneros o registros (noticias, redes sociales, texto técnico) es incierta y probablemente inferior.
- Solo inglés: aunque el backbone es multilingüe, el ajuste fino y la evaluación se limitan al inglés; el uso en castellano no está validado.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente con umbrales bajos como fear (0,15) o trust (0,15).
- Sesgos potenciales: el corpus de fan fiction puede sobrerrepresentar ciertos géneros, estilos y demografías de autores, introduciendo sesgos en las predicciones.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a citar los papers de los corpus de entrenamiento (Kim y Klinger, 2019) y a mantener la atribución.
- Dependencia de umbrales: el comportamiento del modelo cambia según los umbrales de card.json; modificarlos sin recalibración puede alterar drásticamente las predicciones.
- Fecha de creación futura (2026) en los metadatos: conviene verificar la vigencia y el mantenimiento del repositorio antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-emotion-channels-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset Emotion Channels (experiencer): https://www.emotionanalysis.de/datasets/#emotion-channels@experiencer
- Paper de Kim y Klinger (2019): https://aclanthology.org/W19-3406/
