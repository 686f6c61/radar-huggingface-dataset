# LoayALtyyar/arabic-reviews-camelbert

## Resumen

`LoayALtyyar/arabic-reviews-camelbert` es un modelo de clasificación de texto en árabe obtenido mediante ajuste fino (fine-tuning) de CAMeLBERT-mix, el checkpoint base de BERT entrenado por CAMeL-Lab sobre corpus árabes heterogéneos (dialectal, clásico y moderno estándar). El modelo clasifica reseñas en tres categorías de sentimiento: positiva, negativa y mixta. Lo publica el usuario LoayALtyyar en el Hub de Hugging Face con licencia Apache 2.0.

El problema que resuelve es el análisis de sentimiento en reseñas árabes, un dominio con escasez de modelos ajustados y con alta variabilidad lingüística entre dialectos. Con 109 millones de parámetros y una ventana de contexto corta (el entrenamiento se hizo con longitud máxima de 128 tokens), está pensado para integrarse en pipelines de procesamiento de reseñas de productos, hoteles o servicios en árabe.

Su relevancia ahora es limitada pero concreta: es un modelo pequeño, desplegable en CPU o en una T4, con métricas publicadas (accuracy 0,723 y macro F1 0,724 sobre 4.993 reseñas no vistas) y código de entrenamiento reproducible en Kaggle. No obstante, el repositorio no registra descargas ni likes en el momento de la consulta, por lo que debe tratarse como un modelo experimental de un autor individual más que como un recurso consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (CAMeLBERT-mix, base) |
| Parametros totales | 109.083.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó longitud máxima de 128 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización posible a posteriori con herramientas estándar) |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas y dimensión oculta 768, tomado del checkpoint `CAMeL-Lab/bert-base-arabic-camelbert-mix` y añadiendo una cabeza de clasificación de secuencia para tres clases (positiva, negativa y mixta). CAMeLBERT-mix se entrenó originalmente sobre una mezcla de corpus árabes (clásico, dialectal y moderno estándar), lo que aporta cobertura de variantes lingüísticas frente a modelos entrenados solo con árabe moderno estándar.

El ajuste fino se realizó sobre 40.000 reseñas del dataset `LoayALtyyar/arabic-reviews-100k-cleaned` durante dos épocas, con tasa de aprendizaje 2e-5, tamaño de lote 32 y longitud máxima de 128 tokens, sobre una GPU T4. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna innovación técnica adicional como decodificación especulativa o atención lineal; tampoco se detalla la composición del dataset de entrenamiento más allá de su nombre y del número de ejemplos utilizados.

## Capacidades

- Clasificación de sentimiento en árabe en tres etiquetas: positiva, negativa y mixta.
- Procesamiento de reseñas de texto corto (hasta 128 tokens en las condiciones de entrenamiento).
- Cobertura de variantes del árabe gracias al checkpoint base CAMeLBERT-mix.
- Integración directa con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles según las etiquetas del Hub.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No soporta visión ni audio.
- Capacidad multilingüe limitada al árabe según el campo `language: ar`.

## Casos de uso

- Moderación y priorización de reseñas de comercio electrónico: clasificar automáticamente las reseñas de productos en árabe y dirigir las negativas a un flujo de atención al cliente. El modelo es adecuado por su tamaño reducido y su latencia baja en CPU.
- Análisis de opiniones hoteleras: agregar sentimiento por establecimiento a partir de reseñas cortas, usando las tres clases para separar opiniones mixtas que requieren revisión humana.
- Monitorización de reputación en redes sociales: procesar menciones en árabe de longitud corta y detectar picos de sentimiento negativo como señal de alerta.
- Enrutamiento de tickets de soporte: preclasificar quejas y comentarios de usuarios en función del tono para asignarlos a colas de resolución prioritarias.
- Etiquetado semiautomático de datasets: usar el modelo como preanotador de sentimiento en corpus árabes y reducir el trabajo de revisión humana.
- Investigación en PLN árabe: servir como línea base reproducible (el código de entrenamiento está publicado en Kaggle) para comparar con modelos más grandes o ajustados a dominios concretos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 0,723 | 4.993 reseñas no vistas |
| Macro F1 | 0,724 | 4.993 reseñas no vistas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB para los pesos (109 M de parámetros), más el overhead de activaciones para secuencias de hasta 128 tokens.
- En FP16 o BF16: alrededor de 0,25 GB de pesos.
- Cabe sin problemas en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- GPU recomendadas para mayor throughput: T4 (la misma usada en entrenamiento), A10, L4 o A100 para procesamiento masivo por lotes.
- Opciones de despliegue: `transformers`, Text Embeddings Inference (etiqueta `text-embeddings-inference` presente en el Hub), Triton o servidores propios; también es viable exportar a ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en esta tarea |
|---|---|---|---|---|---|
| LoayALtyyar/arabic-reviews-camelbert | 109 M | 128 tokens en entrenamiento | Apache 2.0 | Hub de Hugging Face | Accuracy 0,723; macro F1 0,724 |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | 109 M | no disponible | Apache 2.0 | Hub de Hugging Face | Modelo base sin cabeza de clasificación; no aplica directamente |
| aubmindlab/bert-base-arabertv02 | 109 M | 512 tokens | Apache 2.0 | Hub de Hugging Face | No disponible |
| CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment | 109 M | no disponible | Apache 2.0 | Hub de Hugging Face | No disponible |

## Limitaciones y advertencias

- La clase mixta es la más difícil según la propia model card, y el modelo puede equivocarse en casos de sarcasmo o ironía.
- El texto debe introducirse sin diacríticos (tashkeel), ya que los datos de entrenamiento se limpiaron de esa información; añadirlos puede degradar el rendimiento.
- La longitud de entrenamiento fue de 128 tokens, por lo que reseñas más largas se truncarán y perderán información.
- Solo cubre árabe; no está pensado para otros idiomas ni para mezcla de árabe y latín no documentada.
- Las métricas (0,723 de accuracy) dejan un margen de error considerable; no es adecuado para decisiones críticas sin revisión humana.
- El número de descargas y likes es cero en el momento de la consulta, y el autor es individual; no hay garantía de mantenimiento ni de soporte.
- Aunque la licencia Apache 2.0 permite uso comercial, la model card no documenta el origen ni los permisos del dataset `arabic-reviews-100k-cleaned`; conviene verificar su licencia antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoayALtyyar/arabic-reviews-camelbert
- Dataset de entrenamiento: https://huggingface.co/datasets/LoayALtyyar/arabic-reviews-100k-cleaned
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Cuaderno de entrenamiento en Kaggle: https://www.kaggle.com/code/loayaltyyar/arabic-reviews-camelbert
