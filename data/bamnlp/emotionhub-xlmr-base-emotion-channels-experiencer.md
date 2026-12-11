# bamnlp/emotionhub-xlmr-base-emotion-channels-experiencer

## Resumen

EmotionHub XLM-R Base (experiencer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP, el grupo de investigación en procesamiento del lenguaje natural de la Universidad de Bamberg, publicado bajo el paraguas del proyecto emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del modelo multilingüe FacebookAI/xlm-roberta-base sobre el corpus Emotion Channels in Fan Fiction de Kim y Klinger (2019), que anota cómo se comunican las emociones en narraciones de fan fiction.

El modelo resuelve una tarea concreta y acotada: dado un fragmento de texto en inglés, asignar una o varias de siete emociones (anger, disgust, fear, joy, sadness, surprise, trust) mediante clasificación multi-etiqueta con umbrales calibrados por clase. No es un modelo generativo ni un asistente conversacional, sino un encoder de 278 millones de parámetros pensado para integrarse como componente de análisis en pipelines de NLP.

Su relevancia es doble: por un lado, forma parte de un esfuerzo sistemático por unificar datasets de emociones bajo un formato común y publicar checkpoints reproducibles; por otro, su licencia CC BY 4.0 y su tamaño moderado lo hacen desplegable en infraestructura modesta. El rendimiento publicado es modesto (macro-F1 de validación de 0,323), lo que refleja la dificultad intrínseca del corpus y debe tenerse en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 278.049.031 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máximo de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos en float16; cuantización posterior no documentada (compatible con las habituales de transformers: int8, GGUF vía conversión) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, vocabulario SentencePiece de 250 002 tokens) al que se le ha añadido una cabeza de clasificación lineal con siete salidas y activación sigmoide, lo que permite etiquetado multi-etiqueta independiente por emoción. Los pesos se distribuyen en float16.

El ajuste fino se realizó sobre el corpus Emotion Channels in Fan Fiction (Kim y Klinger, 2019), en la variante "experiencer", que anota las emociones experimentadas por los personajes en textos de fan fiction. La model card indica que el entrenamiento se ejecutó con semilla 13 y que los umbrales de decisión por clase fueron ajustados (tuned): anger 0,35; disgust 0,40; fear 0,10; joy 0,30; sadness 0,25; surprise 0,30; trust 0,25. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de regularización adicionales más allá del ajuste de umbrales.

La innovación metodológica principal no está en la arquitectura, sino en el enfoque de evaluación y despliegue: la publicación de umbrales calibrados por emoción dentro de un fichero `card.json` y la regla de fallback (si ninguna emoción supera su umbral, se devuelve la más probable) hacen el comportamiento del clasificador explícito y reproducible.

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés sobre siete categorías: anger, disgust, fear, joy, sadness, surprise, trust.
- Asignación de probabilidad independiente por emoción mediante sigmoide sobre los logits.
- Decisión con umbrales calibrados por clase y fallback a la emoción más probable.
- Procesamiento de textos de hasta 512 tokens (truncado configurable, el ejemplo oficial usa 256).
- Integración directa con `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`).
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste fino y la evaluación se restringen al inglés.

## Casos de uso

- Análisis de narrativa y fan fiction: el modelo fue entrenado específicamente para detectar emociones experimentadas por personajes, por lo que es adecuado para estudiar arcos emocionales en relatos, cuantificar la distribución de emociones por capítulo o comparar estilos narrativos entre autores.
- Moderación de contenido sensible en comunidades creativas: clasificar pasajes por carga emocional (miedo, disgusto, tristeza) para enrutar revisiones humanas o aplicar etiquetas de contenido en plataformas de publicación.
- Investigación en psicología computacional: generar variables emocionales a escala sobre corpus de texto en inglés para estudios correlacionales, siempre con validación humana dada la modesta macro-F1.
- Enriquecimiento de datasets para entrenamiento: usar las etiquetas como señal débil (weak labels) en la construcción de corpus anotados de mayor tamaño, combinándolas con anotación manual en un subconjunto.
- Análisis de opiniones y reseñas: detectar emociones en testimonios o comentarios de usuarios para segmentar feedback por tono emocional, con la cautela de que el dominio de entrenamiento es narrativo y la transferencia a otros dominios no está validada.
- Monitorización de comunidades y foros: procesar lotes de mensajes en inglés para alertar sobre picos de miedo o disgusto, integrándolo como paso previo a sistemas de escalado humano.
- Pipeline de análisis documental: incorporar el clasificador como etapa de etiquetado en un sistema mayor de procesamiento de texto, aprovechando su bajo coste computacional (278 M de parámetros) para procesar grandes volúmenes en CPU o GPU modesta.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validación (corpus Emotion Channels, variante experiencer) | 0,323 |

No se han publicado en la información disponible resultados adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares sobre el mismo corpus. El único dato de rendimiento documentado es el macro-F1 de validación de 0,323, que debe interpretarse como un rendimiento moderado y dependiente del umbral elegido por clase.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,6 GB de pesos más activaciones; en la práctica, menos de 1,5 GB para lotes pequeños con longitud 256.
- VRAM estimada en float32: en torno a 1,1 GB de pesos más activaciones; cómodo en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). El modelo no requiere aceleradores de gama alta.
- Cabe holgadamente en GPU consumer e incluso puede ejecutarse en CPU con latencias aceptables para lotes moderados.
- Opciones de despliegue: `transformers` en Python, Text Embeddings Inference (soporte declarado por el tag), endpoints de Hugging Face, y conversión a ONNX o GGUF para inferencia optimizada.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-emotion-channels-experiencer | 278 M | 512 | Clasificación multi-etiqueta de 7 emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe (sin cabeza de emoción) | MIT | Hugging Face |
| bamnlp/emotionhub-xlmr-base-emotion-channels-* (otras variantes del proyecto) | 278 M | 512 | Clasificación de emociones sobre otras anotaciones del mismo corpus | CC BY 4.0 | Hugging Face (no verificado en detalle) |
| Modelos de emoción tipo GoEmotions (p. ej. ajustes de RoBERTa) | ~125-355 M | 512 | Clasificación multi-etiqueta de emociones (en) | variable según checkpoint | Hugging Face |

La comparación cuantitativa de rendimiento con alternativas no está disponible: no se han publicado métricas cruzadas en la información proporcionada. La comparación más directa es con el propio modelo base, del que este checkpoint hereda arquitectura y tokenizador, y con otras variantes del proyecto EmotionHub que comparten pipeline y licencia.

## Limitaciones y advertencias

- Rendimiento moderado: macro-F1 de validación de 0,323, lo que implica una tasa considerable de errores en al menos varias clases; no apto para decisiones automatizadas de alto riesgo sin revisión humana.
- Dominio restringido: entrenado sobre fan fiction; la transferencia a otros géneros (noticias, redes sociales, textos técnicos) no está validada y puede degradarse.
- Idioma limitado al inglés: aunque el modelo base es multilingüe, el ajuste fino y la evaluación se circunscriben al inglés; el uso en castellano no está respaldado por datos.
- Riesgo de sesgo: el corpus de fan fiction puede sobrerrepresentar ciertos patrones narrativos y demográficos; las predicciones pueden reflejar esos sesgos.
- Umbrales dependientes del contexto: los umbrales calibrados son específicos de este checkpoint y corpus; su uso fuera de ese dominio puede producir sobreactivación o infraactivación de emociones concretas (por ejemplo, fear con umbral 0,10 es especialmente sensible).
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento según indica la model card.
- Sin garantías de calibración probabilística más allá de los umbrales publicados; las probabilidades no deben interpretarse como medidas absolutas de intensidad emocional.
- No es un modelo generativo: no puede explicar sus decisiones ni mantener conversaciones; cualquier uso conversacional requeriría un componente adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-emotion-channels-experiencer
- Proyecto EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets en formato unificado (variante experiencer): https://www.emotionanalysis.de/datasets/#emotion-channels@experiencer
- Paper del corpus: Kim, Klinger (2019), "An Analysis of Emotion Communication Channels in Fan-Fiction: Towards Emotional Storytelling": https://aclanthology.org/W19-3406/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
