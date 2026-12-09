# Abaasa/Raidah_Nawe_sentiment_model

## Resumen

Raidah_Nawe_sentiment_model es un clasificador de sentimiento binario (positivo/negativo) obtenido mediante fine-tuning de `distilbert-base-uncased`. Lo desarrollan Ntale Raidah y Nawe Abaasa, y se publica bajo el identificador `Abaasa/Raidah_Nawe_sentiment_model` en Hugging Face. Resuelve una tarea acotada y bien definida: asignar una polaridad a un texto corto en ingles, con un coste de inferencia muy bajo gracias a la arquitectura destilada de BERT.

El modelo parte de DistilBERT, una version comprimida de BERT que conserva aproximadamente el 97 % del rendimiento del modelo original con un 40 % menos de parametros y una velocidad de inferencia notablemente superior. Con 66.955.010 parametros y un repositorio de 0,5 GB, esta pensado para entornos con recursos limitados: CPU, GPUs de gama de entrada o despliegues de alto throughput donde la latencia importa mas que la profundidad semantica.

Su relevancia es practica y limitada: sirve como componente de clasificacion rapida dentro de pipelines mayores (moderacion, analisis de opiniones, enrutado de tickets), no como modelo generativo. El ajuste se realizo sobre el dataset IMDB de resenas de cine, y el autor reporta una accuracy de 0,9890 y un F1 de 0,9886 en el conjunto de test, cifras que deben interpretarse con cautela por la ausencia de detalles metodologicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, derivado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parametros que se entrena mediante destilacion de conocimiento a partir de BERT-base. La cabeza de clasificacion se sustituye por una capa lineal de dos clases (positivo/negativo) sobre el token `[CLS]`, con la funcion de perdida estandar de clasificacion cruzada.

El entrenamiento se realizo sobre el dataset `stanfordnlp/imdb`, compuesto por resenas de peliculas en ingles con etiquetas binarias de sentimiento. La model card no especifica el numero de tokens de entrenamiento, la configuracion de hiperparametros (learning rate, epochs, batch size), ni si se aplicaron tecnicas de regularizacion o early stopping. Tampoco se documenta el split exacto utilizado para las metricas reportadas, por lo que no es posible verificar si el conjunto de test es independiente del de validacion. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) de textos en ingles.
- Analisis de polaridad en resenas y opiniones de dominio cinematografico.
- Inferencia rapida en CPU y GPU de gama baja gracias al tamano reducido del modelo.
- Procesamiento de textos de hasta 512 tokens (limite arquitectonico de DistilBERT, no confirmado en la model card).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles; el propio autor advierte que no generaliza a idiomas como el luganda.

## Casos de uso

- Moderacion de resenas de cine: clasificar automaticamente resenas de plataformas de streaming o bases de datos cinematograficas para agregar puntuaciones de sentimiento y detectar contenido negativo masivo, aprovechando el ajuste especifico sobre IMDB.
- Enrutado de tickets de soporte: usar la polaridad como senal auxiliar para priorizar quejas negativas en colas de atencion al cliente, siempre que el dominio se valide previamente porque el modelo se entreno con resenas, no con tickets reales.
- Analisis de opinion a gran escala: procesar lotes de miles de textos cortos en CPU con bajo coste, adecuado para dashboards de reputacion o estudios de mercado en ingles.
- Filtrado previo en pipelines de datos: descartar o etiquetar documentos negativos antes de pasarlos a un modelo generativo mas caro, reduciendo el coste computacional total.
- Prototipado rapido: servir como baseline de clasificacion en experimentos academicos o demos, dado su tamano de 0,5 GB y su facilidad de despliegue.
- Clasificacion en dispositivos con recursos limitados: integrable en aplicaciones de escritorio o moviles mediante cuantizacion a int8, aunque el autor no documenta formatos cuantizados.
- Etiquetado asistido de datasets: preanotar grandes volumenes de resenas en ingles para revision humana posterior.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Accuracy (test) | 0,9890 |
| F1 (test) | 0,9886 |

Los datos proceden exclusivamente de la model card del autor. No se especifica el tamano del conjunto de test, el split utilizado ni la comparacion con baselines, por lo que las cifras no son verificables de forma independiente. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SST-2) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (66,9 M de parametros x 4 bytes), mas activaciones y overhead del runtime.
- VRAM estimada en fp16: aproximadamente 0,13 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, GTX 1660, e incluso en GPUs integradas con suficiente memoria compartida.
- Ejecutable en CPU con latencias de decenas de milisegundos por muestra en hardware moderno.
- Opciones de despliegue: Hugging Face `transformers` (pipeline `text-classification`), TorchServe, ONNX Runtime, FastAPI con `transformers`, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Throughput y latencia concretos: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Raidah_Nawe_sentiment_model | 66,9 M | no disponible (hasta 512 por arquitectura) | no disponible | en | Fine-tuning sobre IMDB, accuracy 0,9890 reportada |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 | Apache 2.0 | en | Baseline oficial de HF para sentimiento, ampliamente validado |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 512 | MIT | en | Entrenado en tweets, mejor generalizacion a texto informal |
| nlptown/bert-base-multilingual-uncased-sentiment | 178 M | 512 | MIT | multilingue | Clasificacion en 5 estrellas, cubre varios idiomas |

La comparativa se basa en caracteristicas publicas de modelos ampliamente conocidos; no se dispone de resultados de benchmarks cruzados con este modelo concreto en la informacion proporcionada. La principal desventaja frente a las alternativas es la ausencia de licencia declarada y la falta de validacion externa.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente con resenas de peliculas (IMDB); el autor advierte que puede no generalizar a soporte al cliente, sarcasmo u otros dominios.
- Idioma: solo ingles; el autor menciona explicitamente que no funciona bien en luganda.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor; riesgo legal en produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos/negativos en la clasificacion, especialmente con sarcasmo o negaciones complejas.
- Sin documentacion de sesgos: no se reporta analisis de sesgo demografico, cultural ni de dominio.
- Metricas no verificables: no se detalla el split de test ni el proceso de evaluacion, lo que impide reproducir los resultados.
- Sin informacion sobre cuantizacion: no se ofrecen pesos en GGUF, ONNX ni int8, lo que limita el despliegue en algunos runtimes.
- Ventana de contexto no confirmada en la model card: aunque DistilBERT soporta 512 tokens, el autor no lo explicita.
- Baja traccion: 25 descargas y 0 likes en el momento de la consulta, sin comunidad que valide su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abaasa/Raidah_Nawe_sentiment_model
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/stanfordnlp/imdb
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de BERT: https://arxiv.org/abs/1810.04805
