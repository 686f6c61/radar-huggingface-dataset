# jdherman94/novapay-sentiment

## Resumen

novapay-sentiment es un modelo de clasificación de texto obtenido mediante fine-tuning supervisado de distilbert-base-uncased, la variante destilada de BERT desarrollada por Hugging Face. Lo publica el usuario jdherman94 bajo licencia Apache 2.0 y está orientado a análisis de sentimiento, presumiblemente en el contexto de una plataforma de pagos llamada NovaPay, aunque la model card no documenta el conjunto de datos de entrenamiento ni la taxonomía de etiquetas.

Se trata de un modelo encoder-only de 66.955.010 parámetros (aproximadamente 67 millones), con arquitectura transformer de 6 capas y tokenizador WordPiece en inglés. El entrenamiento se realizó durante 2 épocas con un batch size de 16, learning rate 2e-05, optimizador AdamW fused y scheduler lineal, alcanzando una accuracy de 0,888 y un F1 de 0,8869 sobre el conjunto de evaluación declarado por el autor.

Su relevancia práctica es limitada pero concreta: es un artefacto pequeño (0,5 GB de repositorio), rápido en CPU y adecuado para tareas de clasificación binaria o multiclase de sentimiento en dominios financieros o de atención al cliente. La ausencia de documentación sobre el dataset, las etiquetas y los idiomas lo convierte en un modelo a validar antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantización dinámica INT8 vía PyTorch) |
| Idiomas soportados | no disponible (el modelo base es inglés; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder-only de 6 capas y 768 dimensiones ocultas que se obtuvo por destilación de conocimiento de BERT-base. DistilBERT reduce el número de parámetros en aproximadamente un 40 % respecto a BERT-base manteniendo alrededor del 97 % del rendimiento en tareas de comprensión del lenguaje, lo que se traduce en una latencia de inferencia notablemente menor. El tokenizador es WordPiece con vocabulario uncased de 30.522 tokens.

El fine-tuning se realizó con el Trainer de Hugging Face (versión 5.22.1) sobre un dataset no especificado. Los hiperparámetros documentados son: learning rate 2e-05, batch size de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas completas (626 pasos totales). No se documenta composición del dataset, número de ejemplos, proceso de anotación, ni si hubo balanceo de clases. Tampoco se indica ninguna innovación técnica adicional más allá del fine-tuning estándar de clasificación.

## Capacidades

- Clasificación de texto: la tarea declarada es text-classification, orientada a análisis de sentimiento.
- Salida de probabilidades por clase mediante la cabeza de clasificación sobre el token [CLS].
- Procesamiento de secuencias de hasta 512 tokens (límite arquitectónico heredado del modelo base).
- Inferencia rápida en CPU y GPU de gama baja gracias a sus 67 millones de parámetros.
- Compatibilidad con el pipeline de Hugging Face y con text-embeddings-inference según los tags del repositorio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking ni de etiquetas think.
- No tiene capacidades de visión, audio ni generación de texto libre.
- Capacidades multilingües: no documentadas; el modelo base es monolingüe inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de comercio electrónico: clasificar opiniones de clientes sobre transacciones o productos en positivo, negativo o neutro, aprovechando la baja latencia del modelo para procesar lotes grandes en CPU.
- Monitorización de tickets de soporte: etiquetar automáticamente el tono de las incidencias entrantes para priorizar casos con sentimiento negativo y escalar a agentes humanos.
- Clasificación de feedback en encuestas NPS: procesar respuestas abiertas y agregar el sentimiento por segmento de cliente para alimentar dashboards de satisfacción.
- Moderación de comentarios en comunidades financieras: detectar mensajes con carga negativa o quejas recurrentes sobre un servicio de pagos, con un umbral de confianza calibrado sobre la salida softmax.
- Enrutamiento de correos de atención al cliente: combinar la predicción de sentimiento con reglas de negocio para derivar correos enfadados a colas prioritarias y el resto a respuestas automatizadas.
- Análisis de sentimiento en redes sociales para una marca: ingesta por lotes de menciones y clasificación con un pipeline de transformers, dado que el modelo cabe en cualquier instancia pequeña y no requiere GPU.
- Preetiquetado para anotación humana: usar el modelo como primer paso de un flujo de etiquetado semi-automático, revisando manualmente solo los casos con probabilidad baja.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en la model card. El model-index no contiene entradas en `results`, por lo que no hay comparación formal con otros modelos.

| Metrica | Valor (conjunto de evaluacion del autor) |
|---|---|
| Loss | 0,5044 |
| Accuracy | 0,888 |
| F1 | 0,8869 |

Evolución durante el entrenamiento:

| Epoca | Paso | Validation loss | Accuracy | F1 |
|---|---|---|---|---|
| 1.0 | 313 | 0,4613 | 0,875 | 0,8797 |
| 2.0 | 626 | 0,5044 | 0,888 | 0,8869 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SST-2, etc.) en la información disponible. El incremento de validation loss entre la época 1 y la 2 junto con la mejora de accuracy y F1 sugiere un posible inicio de sobreajuste, aunque sin conocer el tamaño del conjunto de evaluación no puede confirmarse.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos, más activaciones; en la práctica cabe holgadamente en cualquier GPU con 1 GB o más.
- VRAM estimada con cuantización dinámica INT8: en torno a 70-100 MB para los pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona bien en CPU. Para lotes grandes, cualquier GPU consumer sirve (GTX 1650, RTX 3060, RTX 4090), así como T4, A10 o A100 si se necesita throughput masivo.
- Cabe en cualquier GPU consumer, incluida una Raspberry Pi con suficiente RAM si se usa cuantización y llama.cpp no aplica (es un modelo encoder-only; para CPU se recomienda ONNX Runtime u Optimum).
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (tag endpoints_compatible), ONNX Runtime, Optimum, FastAPI con batching, TorchServe.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput de miles de secuencias por segundo en GPU moderna con batching, pero es una estimación, no un dato medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| novapay-sentiment | 67 M | 512 | Apache 2.0 | Hugging Face | Fine-tune específico, sin dataset documentado |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 | Apache 2.0 | Hugging Face | Referencia estándar de sentimiento en inglés, ampliamente validada |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 512 | MIT | Hugging Face | Especializado en redes sociales, tres clases, muy usado en producción |
| bhadresh-savani/distilbert-base-uncased-emotion | 67 M | 512 | Apache 2.0 | Hugging Face | Clasificación de emociones (6 clases) en lugar de sentimiento binario |

Las cifras de rendimiento de los modelos comparados no se incluyen porque no forman parte de la información proporcionada; para una comparación rigurosa debe consultarse cada model card.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, la taxonomía de etiquetas ni el número de ejemplos, lo que impide evaluar la representatividad del modelo.
- No se declaran idiomas soportados; el modelo base es inglés, por lo que el rendimiento en castellano u otros idiomas es incierto y probablemente deficiente.
- El validation loss aumenta de la época 1 a la 2 mientras la accuracy mejora, lo que puede indicar sobreajuste; conviene validar sobre un conjunto externo antes de desplegar.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en dominios distintos al de entrenamiento.
- Sesgos: al derivar de BERT entrenado con texto web en inglés, puede heredar sesgos de género, raza y edad presentes en los corpus originales; no se ha realizado ninguna evaluación de sesgo documentada.
- No es un modelo generativo: no puede producir explicaciones ni texto, solo etiquetas y probabilidades.
- La licencia Apache 2.0 permite uso comercial, pero al no conocerse el dataset de entrenamiento no puede garantizarse la limpieza de derechos sobre los datos.
- El repositorio tiene 64 descargas y 0 likes, sin evidencia de uso en producción ni de validación por terceros.
- La fecha de creación indicada (2026) y las versiones de framework (Transformers 5.22.1, PyTorch 2.14.1) son anómalas respecto al ecosistema actual; conviene verificar la integridad del artefacto antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jdherman94/novapay-sentiment
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
