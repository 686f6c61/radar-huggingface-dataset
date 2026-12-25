# AmaanP314/youtube-xlm-roberta-base-sentiment-multilingual

## Resumen
El modelo `AmaanP314/youtube-xlm-roberta-base-sentiment-multilingual` es un clasificador de sentimiento derivado de `cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual`, afinado por Amaan Poonawala sobre un corpus propio de comentarios de YouTube. Clasifica cada comentario en una de tres etiquetas: Positive, Neutral o Negative. Su objetivo es cubrir el dominio especifico de YouTube, cuyo tono, jerga y estructura difieren de Twitter, la plataforma sobre la que se entreno el modelo base.

La relevancia practica esta en la mejora medida en su propio conjunto de evaluacion: pasa del 57,3 % de precision del modelo base al 80,17 % tras el ajuste fino. Con 278.045.955 parametros de pesos completos y un pipeline de text-classification, es un modelo encoder pequeno y ligero orientado a inferencia masiva de bajo coste, no a generacion.

El modelo se publica bajo licencia CC-BY-4.0, con pesos en formato safetensors y un repo de 1,1 GB. No se declaran idiomas soportados de forma explicita en los metadatos, aunque hereda la cobertura multilingue del backbone XLM-RoBERTa del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa base con cabeza de clasificacion de secuencia (3 clases) |
| Parametros totales | 278.045.955 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados del modelo base multilingue) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Se trata de un transformer encoder tipo RoBERTa, concretamente el backbone XLM-RoBERTa base de Cardiff NLP adaptado a clasificacion de secuencias con tres etiquetas de salida. El modelo base estaba afinado para sentimiento multilingue en Twitter; este ajuste fino lo especializa en comentarios de YouTube.

El entrenamiento consistio en limpieza y preprocesado de datos, ajuste fino y evaluacion. El dataset es `AmaanP314/youtube-comment-sentiment`, con mas de 1 millon de comentarios de YouTube anotados con etiquetas Positive, Neutral y Negative. No se detalla el numero de tokens de entrenamiento, la composicion interna del dataset, ni si se aplicaron tecnicas de RLHF o DPO; en un clasificador de este tipo lo habitual seria entrenamiento supervisado con funcion de perdida de entropia cruzada, pero ese dato no se explicita en la informacion disponible.

## Capacidades
- Clasificacion de sentimiento de texto en tres clases: Positive, Neutral y Negative.
- Procesamiento por lotes: la tokenizacion admite padding y truncation, lo que permite clasificar listas de comentarios en una sola pasada.
- Dominio especializado en comentarios de YouTube (jerga, tono y estructura propios de la plataforma).
- Capacidad multilingue potencial heredada del backbone XLM-RoBERTa (no confirmada por el autor en la informacion disponible).
- Integracion con la API de inferencia de Hugging Face y con `transformers` (`AutoTokenizer` y `AutoModelForSequenceClassification`).
- No es un modelo generativo: no soporta tool calling, razonamiento multi-step ni agentes.

## Casos de uso
- Moderacion y analisis de comentarios en canales de YouTube: clasificar en lotes miles de comentarios para detectar sentimiento negativo y priorizar revision moderada, aprovechando el entrenamiento especifico en el dominio.
- Paneles de analisis de audiencia: agregar la distribucion Positive/Neutral/Negative por video, idioma o periodo para informes de contenido.
- Sistemas de recomendacion de video: usar el sentimiento agregado de los comentarios como senal complementaria al engagement para reordenar o filtrar contenidos.
- Monitorizacion de reputacion de marca en YouTube: rastrear menciones y clasificarlas automaticamente para alertar de picos de sentimiento negativo.
- Investigacion social y de opinion: etiquetar grandes corpus de comentarios publicos como paso previo a estudios cuantitativos sobre percepcion de temas.
- Pipelines de bajo coste en CPU: al ser un encoder de unos 278 millones de parametros, puede ejecutarse en infraestructura modesta para clasificacion masiva sin GPU dedicada, aunque no se publican cifras de throughput.
- Filtrado previo en sistemas de IA generativa: clasificar comentarios antes de enviarlos a un LLM para descartar toxicidad o ruido y ahorrar tokens.

## Benchmarks y rendimiento

| Metrica | Modelo base | Este modelo (ajuste fino) | Conjunto |
|---|---|---|---|
| Accuracy | 57,3 % | 80,17 % | Conjunto de test retenido de comentarios de YouTube del propio autor |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: alrededor de 1,1 GB solo de pesos (278 M de parametros), mas activaciones; en FP16/BF16 baja a unos 556 MB.
- Cabe con holgura en GPU consumer: RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU para cargas por lotes.
- Para throughput alto en produccion se recomienda GPU tipo A10, L4, A100 o H100, aunque no se publican cifras de latencia ni de rendimiento.
- Opciones de despliegue: `transformers` en Python, API de inferencia de Hugging Face, y servidores de inferencia compatibles con modelos de clasificacion (por ejemplo endpoints de TGI o marcos como ONNX Runtime); no se documentan integraciones especificas en la informacion disponible.
- La longitud de contexto no esta declarada; se aplica truncation en el ejemplo de uso, por lo que comentarios largos se recortan al maximo del tokenizador del backbone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmaanP314/youtube-xlm-roberta-base-sentiment-multilingual | 278.045.955 | no disponible | 80,17 % accuracy en test propio de YouTube | cc-by-4.0 | Hugging Face, 38 descargas, 5 likes |
| cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual | no disponible en la informacion proporcionada | no disponible | 57,3 % accuracy segun el autor de este modelo | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Otros clasificadores de sentimiento multilingue | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente a su propio modelo base; no se dispone de cifras de terceros en la informacion proporcionada.

## Limitaciones y advertencias
- El 80,17 % de accuracy se mide en un test del mismo dominio y del propio autor; no hay validacion independiente ni comparacion con benchmarks publicos.
- Riesgo de sobreajuste al dominio YouTube: el rendimiento en otros dominios (reseñas, prensa, redes distintas) no esta evaluado.
- Riesgo de sesgo y de alucinacion de etiquetas en textos ironicos, sarcasticos o con jerga cambiante; el modelo asigna siempre una de tres clases, sin opcion de "desconocido".
- No se declaran idiomas soportados de forma explicita; la cobertura multilingue es una suposicion heredada del backbone.
- La licencia CC-BY-4.0 permite uso comercial con atribucion obligatoria; hay que citar tanto el modelo base de Cardiff NLP como este proyecto.
- Uso en produccion: el autor no documenta calibracion de probabilidades, umbrales ni evaluacion de robustez frente a texto adversario.
- La longitud maxima de entrada no se especifica; el ejemplo de la model card aplica truncation, lo que puede degradar la clasificacion de comentarios muy largos.

## Enlaces
- Hugging Face: https://huggingface.co/AmaanP314/youtube-xlm-roberta-base-sentiment-multilingual
- Modelo base: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual
- Dataset: https://huggingface.co/datasets/AmaanP314/youtube-comment-sentiment
