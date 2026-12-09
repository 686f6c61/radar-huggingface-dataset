# marchaf/sentiment-model

## Resumen

`marchaf/sentiment-model` es un modelo de clasificación de texto publicado en Hugging Face por el usuario marchaf. Por su arquitectura declarada (distilbert) y su número de parámetros (66.955.010, según los pesos en safetensors), se corresponde con la variante base de DistilBERT, un transformer encoder destilado a partir de BERT-base. Está etiquetado para la tarea `text-classification`, lo que lo orienta a tareas de clasificación de secuencias como el análisis de sentimiento.

El modelo se presenta como un ajuste fino sobre la arquitectura DistilBERT, aunque la model card está generada automáticamente y no documenta ni el dataset de entrenamiento, ni el procedimiento de ajuste, ni las métricas obtenidas. La única referencia técnica en las etiquetas es el artículo `arxiv:1910.09700` (Lacoste et al., 2019), que corresponde al calculador de impacto medioambiental citado en la plantilla, no a un paper propio del modelo.

Su relevancia práctica es limitada por la falta de documentación: es un checkpoint pequeño (0,3 GB), compatible con la librería transformers y con text-embeddings-inference, lo que permite desplegarlo en hardware muy modesto. Resulta útil como punto de partida para experimentación con clasificación de sentimiento, pero no como componente de producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT admite hasta 512 tokens por configuración estándar; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización a int8/fp16 con herramientas estándar, no documentado por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a DistilBERT, un transformer encoder de 6 capas que se obtiene mediante destilación por conocimiento de BERT-base (12 capas). El objetivo de la destilación es conservar aproximadamente el 97 % del rendimiento de BERT en tareas de comprensión del lenguaje con un 40 % menos de parámetros y una inferencia unas dos veces más rápida. El número de parámetros reportado (66,9 millones) coincide con la configuración estándar de DistilBERT.

No hay información sobre el entrenamiento de este checkpoint concreto: se desconoce el dataset de ajuste fino, el número de épocas, la función de pérdida, si se aplicó alguna técnica de regularización o si el ajuste se hizo sobre datos en inglés, castellano u otro idioma. La model card no incluye hiperparámetros ni detalles del procedimiento. Tampoco se documenta ninguna innovación técnica adicional más allá de la propia destilación de la arquitectura base.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado a asignar una etiqueta a una secuencia de entrada.
- Análisis de sentimiento: por el nombre del modelo, el ajuste fino apunta a polaridad positiva/negativa, aunque no se confirma el esquema de etiquetas.
- Extracción de embeddings: al ser un encoder, puede emplearse para obtener representaciones vectoriales de frases, si bien no está optimizado explícitamente para ello.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; no se especifica el idioma de entrenamiento.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto: el modelo puede recibir un texto corto y devolver una etiqueta de polaridad; su tamaño reducido permite procesar lotes grandes en CPU.
- Moderación de comentarios en foros: filtrado previo de mensajes con carga emocional negativa antes de una revisión humana, usando la inferencia rápida de DistilBERT.
- Enrutamiento de tickets de soporte: clasificar el tono de las solicitudes entrantes para priorizar casos de insatisfacción, integrándolo en un pipeline de transformers.
- Análisis de opinión en redes sociales: procesamiento por lotes de publicaciones cortas para agregar tendencias de sentimiento a lo largo del tiempo.
- Prototipado rápido de clasificadores: servir como línea base ajustable para experimentos académicos o pruebas de concepto, dado su tamaño de 0,3 GB.
- Extracción de características para modelos posteriores: usar las representaciones del encoder como entrada a un clasificador ligero en una arquitectura de dos etapas.
- Despliegue en entornos con recursos limitados: ejecución en CPU o en GPU de gama baja dentro de servicios de inferencia compatibles con text-embeddings-inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 M de parámetros ocupan unos 268 MB); en fp16, aproximadamente 134 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tarjetas como RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Ejecución en CPU: viable, con latencias de milisegundos por secuencia corta.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, endpoints compatibles; también es posible exportarlo a ONNX o cuantizarlo con herramientas estándar, aunque no está documentado por el autor.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| marchaf/sentiment-model | 66,9 M | no disponible | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Apache 2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 512 tokens | no disponible | Hugging Face |
| finiteautomata/bertweet-base-sentiment-analysis | 135 M | 128 tokens | no disponible | Hugging Face |

La comparación se basa en la categoría (clasificación de sentimiento con encoders pequeños). El modelo de referencia `distilbert-base-uncased-finetuned-sst-2-english` comparte arquitectura y tamaño, pero documenta su dataset (SST-2) y su licencia Apache 2.0, lo que lo hace más adecuado para producción. Los modelos basados en RoBERTa y BERTweet ofrecen mayor tamaño y, en el caso de BERTweet, dominio específico de redes sociales. No se dispone de métricas comparativas para `marchaf/sentiment-model`.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, datos de entrenamiento ni evaluación; no es posible conocer la distribución sobre la que se ajustó.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador, no un generador), pero sí de clasificaciones erróneas sin calibración conocida.
- Se desconoce el esquema de etiquetas de salida, lo que impide interpretar las predicciones sin inspeccionar la configuración del modelo.
- Limitación de contexto: DistilBERT estándar admite 512 tokens; textos más largos requerirán truncado, aunque el valor no se confirma en la documentación.
- Idioma: no se especifica; si el ajuste se hizo solo en inglés, el rendimiento en castellano será previsiblemente bajo.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar al autor.
- Sin métricas publicadas: no hay evidencia de calidad frente a alternativas documentadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin señales de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marchaf/sentiment-model
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculador de impacto medioambiental: https://mlco2.github.io/impact
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
