# lilianaltayyar/thawq-model

## Resumen
Thawq (ذوق, "sabor" en arabe) es un clasificador de sentimiento binario para resenas de restaurantes en arabe, publicado por el usuario lilianaltayyar en Hugging Face. El modelo etiqueta cada resena como satisfactoria (1) o insatisfactoria (0) y esta empaquetado con la libreria scikit-learn bajo la tarea de pipeline text-classification. No es una red neuronal profunda ni un modelo de lenguaje: es un pipeline clasico de TF-IDF seguido de un perceptron multicapa de una sola capa oculta.

El autor lo presenta como el componente de analisis de opiniones de una aplicacion de restaurantes, con los pesos y el vocabulario exportados a un fichero `model.json` que consume un fichero `nlp.js` en el front-end. Su relevancia es acotada: sirve como ejemplo reproducible de analisis de sentimiento en arabe con recursos minimos y despliegue en JavaScript, pero no compite con los modelos de lenguaje modernos para tareas abiertas.

El repositorio registra 0 descargas y 0 likes en el momento de la consulta, la licencia no esta declarada y la documentacion tecnica se limita a la model card. Todo dato no recogido en la model card o en los metadatos de Hugging Face se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (hasta 5000 palabras y bigramas) + red neuronal de una capa oculta con 32 neuronas (MLP) |
| Parametros totales | No disponible (no se publica el numero exacto de pesos; depende del tamano efectivo del vocabulario) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: es un clasificador a nivel de documento, sin ventana de contexto en tokens |
| Tipos de cuantizacion | No aplica / no disponible (se distribuye como `model.json` con pesos en precision nativa de sklearn) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | No disponible |
| Formato de pesos | `model.json` (vocabulario y pesos de la red); libreria `sklearn` para el pipeline original, `nlp.js` en el cliente |

## Arquitectura y entrenamiento
El modelo implementa un pipeline clasico de procesamiento de lenguaje natural en dos etapas. Primero se limpia el texto de la resena y se vectoriza con TF-IDF considerando hasta 5000 terminos, incluyendo unigramas y bigramas. Sobre ese vector se entrena una red neuronal de una unica capa oculta de 32 neuronas que produce la decision binaria satisfecho (1) / insatisfecho (0).

El corpus de entrenamiento y evaluacion procede de RES.csv, un conjunto de resenas de restaurantes en arabe publicado en el repositorio `large-arabic-sentiment-analysis-resouces` de Hady Elsahar. La evaluacion se realizo sobre 2118 resenas de test. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, el preprocesamiento exacto ni si hubo tecnicas de ajuste fino como RLHF o DPO; al no ser un modelo de lenguaje generativo, estas tecnicas no aplican. Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio pipeline.

## Capacidades
- Clasificacion binaria de sentimiento (satisfecho / insatisfecho) sobre resenas de restaurantes escritas en arabe.
- Procesamiento de texto a nivel de documento: devuelve una etiqueta por resena, no por fragmento.
- Funciona sobre vocabulario de hasta 5000 terminos y bigramas, lo que le permite captar algunas expresiones de dos palabras.
- Despliegue ligero en entornos web mediante la serializacion a `model.json` y su lectura desde `nlp.js`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling, uso como agente ni razonamiento multi-paso.
- Capacidad multilingue: limitada exclusivamente al arabe segun los metadatos.

## Casos de uso
- Analisis de resenas en una aplicacion o web de restaurantes: el modelo clasifica cada resena recibida en satisface o no satisface y permite agregar una puntuacion de satisfaccion por local; su formato `model.json` lo hace integrable en el cliente con `nlp.js`.
- Monitorizacion de reputacion en plataformas de delivery: procesamiento por lotes de resenas arabes para generar alertas cuando aumenta la proporcion de resenas negativas en una zona o franquicia concreta.
- Enrutado de quejas a soporte: las resenas etiquetadas como insatisfactorias se envian a un flujo de atencion al cliente o a un sistema de tickets, reduciendo la revision manual.
- Priorizacion de feedback en producto: clasificacion diaria de miles de resenas para que los equipos de operaciones se concentren en los locales o menús con mayor volumen de opiniones negativas.
- Analisis comparativo entre competidores: ejecutar el clasificador sobre resenas publicas de varios restaurantes para obtener una tasa de satisfaccion comparable con un coste computacional minimo.
- Filtrado previo en un pipeline de analisis mas amplio: usar el clasificador como primera etapa barata que descarta las resenas neutras o evidentemente positivas antes de pasar el resto a un modelo mas costoso.
- Integracion en investigacion o docencia: servir como referencia reproducible de un pipeline TF-IDF + MLP aplicado a arabe, con dataset y metrica de comparacion declarados (linea base de 0.750 frente al 0.881 del modelo).

## Benchmarks y rendimiento

| Modelo | Dato | Resultado |
|---|---|---|
| thawq-model | Exactitud sobre 2118 resenas de test | 0.881 |
| thawq-model | Macro F1 sobre 2118 resenas de test | 0.845 |
| Linea base (predecir siempre la clase mayoritaria) | Exactitud | 0.750 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar. No hay datos de latencia o throughput en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: practicamente nula; el modelo es un vectorizador TF-IDF y un MLP de 32 neuronas, por lo que puede ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente, incluso para procesamiento por lotes.
- Cabe en GPU de consumo y en entornos sin GPU, incluidos navegadores y dispositivos moviles si se ejecuta la version `nlp.js`.
- Opciones de despliegue: via scikit-learn en Python, cargando `model.json` en aplicaciones JavaScript con `nlp.js`, o embebido en servicios ligeros. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos comparativos con modelos del mismo tipo en la informacion proporcionada. No se identifican alternativas concretas con metricas publicadas en esta ficha, por lo que la comparativa cuantitativa se marca como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thawq-model | No disponible | No aplica (clasificación de documento) | Exactitud 0.881; Macro F1 0.845 | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos y errores documentados por el autor: falla con sarcasmo, con resenas de sentimiento mixto, con algunas formas coloquiales de negacion (por ejemplo, «الطعم مو حلو») y con dialectos poco representados en los datos.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si el modelo comete falsos positivos o falsos negativos al clasificar; el autor no publica el desglose de recall y precision por clase.
- Cobertura de idioma: solo arabe; el vocabulario esta limitado a 5000 terminos y bigramas, lo que reduce la generalizacion a dominios distintos de las resenas de restaurantes.
- Restricciones de licencia: la licencia no esta declarada, por lo que no se puede asumir permisos de uso comercial sin consultar previamente al autor.
- Caveats para produccion: el modelo es un artefacto academico con 0 descargas y 0 likes; no hay informacion sobre el conjunto de entrenamiento, el proceso de preprocesamiento exacto ni pruebas de robustez fuera del conjunto de test declarado.
- No dispone de soporte para clasificar textos largos, generacion de explicaciones ni integracion con herramientas externas.
- La linea base de 0.750 sugiere un desequilibrio de clases relevante en el conjunto de test, lo que debe tenerse en cuenta al interpretar la exactitud de 0.881.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lilianaltayyar/thawq-model
- Fuente de datos (RES.csv): https://github.com/hadyelsahar/large-arabic-sentiment-analysis-resouces
