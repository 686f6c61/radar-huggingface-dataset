# KirubaLS/resolveiq-intent-classifier

## Resumen

ResolveIQ Intent Classifier es un modelo de clasificación de texto derivado de DistilBERT, desarrollado por el usuario KirubaLS, que clasifica mensajes de clientes de comercio electrónico en 46 categorías de intención de soporte al cliente. Se presenta explícitamente como un prototipo de investigación para soporte inteligente en e-commerce, no como un sistema validado en producción.

El modelo parte de la arquitectura DistilBERT (una versión destilada de BERT con 6 capas y 66.988.846 parámetros totales) y se ha ajustado de forma supervisada para una tarea de clasificación multiclase con 46 etiquetas, sobre el dataset sintético Bitext Retail E-commerce. Su longitud máxima de secuencia es de 128 tokens, lo que lo limita a mensajes cortos.

Su relevancia es acotada: con solo 19 descargas, 0 likes y una model card que admite no haber sido validado con tráfico real, debe tratarse como una prueba de concepto. La licencia Apache 2.0 facilita su reutilización, pero la atribución del dataset de origen introduce condiciones adicionales que conviene revisar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT, 6 capas) |
| Parámetros totales | 66.988.846 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, es decir, un transformer encoder de 6 capas obtenido por destilación de conocimiento de BERT, con una cabeza de clasificación lineal sobre el token [CLS] adaptada a 46 clases. La tarea es clasificación multiclase de texto con una longitud máxima de entrada de 128 tokens.

El entrenamiento consistió en un ajuste fino supervisado con una partición estratificada de entrenamiento sobre el dataset Bitext Retail E-commerce LLM Chatbot Training Dataset, compuesto por ejemplos sintéticos de atención al cliente. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo técnicas de RLHF o DPO (no aplicables habitualmente en clasificación). La model card indica que existe un informe por intención en `evaluation/classification_report.csv`, pero no se aportan detalles sobre hiperparámetros, épocas o estrategia de validación.

## Capacidades

- Clasificación de mensajes de clientes en 46 categorías de intención de soporte al cliente de comercio electrónico.
- Procesamiento de entradas de hasta 128 tokens, adecuado para mensajes cortos o consultas breves.
- Salida de etiqueta única por mensaje (clasificación multiclase, no multietiqueta según la documentación).
- Integración con la librería transformers y con Text Embeddings Inference (tag `text-embeddings-inference`), lo que permite desplegarlo como endpoint compatible.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.

## Casos de uso

- Enrutamiento de tickets en soporte al cliente: clasificar cada mensaje entrante en una de las 46 intenciones para dirigirlo al equipo o flujo adecuado; el tamaño reducido del modelo permite inferencia de baja latencia en CPU.
- Triaje en chat de e-commerce: etiquetar consultas sobre pedidos, devoluciones o pagos antes de pasarlas a un agente humano o a un LLM generativo, reduciendo coste por consulta.
- Análisis de volumen de contactos: agregar las intenciones detectadas en grandes lotes de mensajes históricos para identificar las causas más frecuentes de contacto.
- Preprocesado para pipelines RAG: usar la intención como metadato para recuperar la base de conocimiento o la plantilla de respuesta correcta.
- Filtrado y priorización: detectar intenciones críticas (por ejemplo, reclamaciones o fraude) para escalarlas con mayor rapidez.
- Prototipado rápido: al ser un modelo de 67 M de parámetros y 0,3 GB de repositorio, sirve para validar una taxonomía de 46 intenciones antes de invertir en un modelo mayor o en datos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test reservado:

| Métrica | Valor |
|---|---|
| Test loss | 0,0183 |
| Test accuracy | 0,9953 |
| Macro precision | 0,9956 |
| Macro recall | 0,9954 |
| Macro F1 | 0,9954 |

No se han publicado comparaciones con otros modelos en la información disponible. Cabe advertir que estas métricas proceden de un test sobre datos sintéticos del mismo dataset de entrenamiento, por lo que no son extrapolables a tráfico real.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (67 M de parámetros); en fp16, unos 0,13 GB. Con activaciones y overhead, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una T4 permiten lotes grandes sin problema. También funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; es un modelo apto para despliegue en CPU.
- Opciones de despliegue: transformers, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles, y exportación a ONNX si se desea optimizar latencia (no documentada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResolveIQ Intent Classifier | 66,99 M | 128 tokens | Clasificación de 46 intenciones de e-commerce | Apache 2.0 | Hugging Face (19 descargas) |
| DistilBERT base (distilbert-base-uncased) | 66,96 M | 512 tokens | Modelo base genérico, requiere ajuste | Apache 2.0 | Hugging Face, ampliamente usado |
| BERT base (bert-base-uncased) | 110 M | 512 tokens | Modelo base genérico, requiere ajuste | Apache 2.0 | Hugging Face, ampliamente usado |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada. La comparación se limita a parámetros, contexto y licencia; el contexto de 128 tokens es inferior al de los modelos base de los que deriva.

## Limitaciones y advertencias

- Prototipo de investigación: el propio autor indica que no ha sido validado con interacciones reales de clientes ni con tráfico de producción.
- Entrenado sobre datos sintéticos del dataset Bitext; el rendimiento en mensajes reales, con ruido, errores ortográficos o jerga, puede degradarse de forma notable.
- Métricas de evaluación muy elevadas (accuracy 0,995) obtenidas sobre un test del mismo dataset sintético, lo que sugiere posible sobreajuste al dominio sintético y no garantiza generalización.
- Ventana de contexto de solo 128 tokens: los mensajes largos se truncan, lo que puede perder información relevante.
- Idiomas soportados no documentados; no se debe asumir multilingüismo.
- Sesgos conocidos: no documentados, pero al derivar de DistilBERT y de un dataset sintético de e-commerce, puede heredar sesgos de dominio y de idioma.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí riesgo de clasificación errónea con alta confianza en entradas fuera de distribución.
- Licencia del modelo Apache 2.0, pero el dataset de origen (Bitext) tiene sus propias condiciones de atribución y share-alike que deben revisarse antes de redistribuir artefactos derivados.
- Sin soporte documentado de tool calling, agentes ni otras capacidades más allá de la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KirubaLS/resolveiq-intent-classifier
- Dataset Bitext Retail E-commerce LLM Chatbot Training Dataset (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Informe de evaluación por intención: `evaluation/classification_report.csv` dentro del repositorio del modelo
