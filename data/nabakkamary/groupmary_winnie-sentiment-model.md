# NabakkaMary/groupMary_Winnie-sentiment-model

## Resumen

`groupMary_Winnie-sentiment-model` es un clasificador binario de sentimiento (positivo/negativo) para resenas de peliculas en ingles, desarrollado por NabakkaMary y Winnie Among como parte de un trabajo de grupo. Se trata de un fine-tuning de `distilbert-base-uncased`, la version destilada de BERT con 6 capas, sobre el dataset IMDB de StanfordNLP. El modelo resuelve una tarea acotada y bien definida: asignar una etiqueta de polaridad a un texto corto o medio en ingles.

Con 66.955.010 parametros y un tamano de repositorio de 0,5 GB en formato safetensors, es un modelo ligero pensado para inferencia rapida y despliegue en hardware modesto. Su relevancia es limitada: no es un modelo de proposito general ni compite con LLMs modernos, sino un ejemplo academico de clasificacion de texto con arquitectura encoder-only. Resulta util como referencia para tareas de analisis de sentimiento en dominios similares y como punto de partida para fine-tunings propios.

La model card esta incompleta en varios apartados (miembros del grupo marcados como TODO, ejemplos de prediccion sin rellenar, licencia no especificada), lo que limita su uso en produccion sin una evaluacion adicional por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilacion de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo estandar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica via PyTorch, no documentado por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder-only de 6 capas y 66 millones de parametros obtenido mediante destilacion de conocimiento de BERT-base. La cabeza de clasificacion se sustituye por una capa lineal de dos salidas (positivo/negativo) y se realiza un fine-tuning supervisado sobre el dataset `stanfordnlp/imdb`, compuesto por 50.000 resenas de peliculas etiquetadas (25.000 de entrenamiento y 25.000 de test en el split estandar). No se documenta el numero exacto de tokens de entrenamiento, la composicion del dataset mas alla de IMDB, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo).

No se describen innovaciones tecnicas adicionales: es un fine-tuning convencional de clasificacion con encoder. La model card no detalla hiperparametros (learning rate, batch size, numero de epocas), funcion de perdida ni estrategia de tokenizacion mas alla del tokenizador uncased heredado de DistilBERT.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en textos en ingles.
- Analisis de resenas de peliculas y, por extension, de opiniones textuales de dominio similar.
- Procesamiento de entradas de hasta 512 tokens (limite estandar de la arquitectura).
- Inferencia rapida en CPU y GPU gracias a su tamano reducido (66 M de parametros).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking ni capacidades de vision o audio.
- Capacidad multilingue limitada al ingles; la model card advierte explicitamente de dificultades con texto mixto luganda-ingles.

## Casos de uso

- Moderacion de resenas en plataformas de cine: el modelo puede clasificar automaticamente resenas de usuarios en positivas o negativas para alimentar sistemas de ranking o alertas, aprovechando su entrenamiento especifico en IMDB.
- Analisis de opinion de producto en dominios afines: con un fine-tuning adicional ligero, puede adaptarse a resenas de libros, series o videojuegos, ya que la tarea subyacente (polaridad en texto opinativo) es transferible.
- Filtrado previo en pipelines de NLP: como clasificador rapido y barato, puede actuar como primera etapa para descartar o priorizar textos antes de pasarlos a un LLM mas costoso.
- Monitorizacion de reputacion de marca en ingles: clasificacion de menciones y comentarios en redes o foros para detectar sentimiento negativo de forma automatizada.
- Etiquetado asistido de datasets: uso del modelo para pre-anotar grandes volumenes de resenas que luego se revisan manualmente, reduciendo el coste de anotacion.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de gama baja, es adecuado para servicios edge o contenedores ligeros con requisitos de latencia estrictos.
- Docencia y experimentacion: sirve como ejemplo reproducible de fine-tuning de DistilBERT para cursos de NLP, aunque la documentacion incompleta limita su valor como referencia pedagogica.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son los resultados sobre el conjunto de test de IMDB:

| Metrica | Valor |
|---|---|
| Accuracy | 0,91444 |
| F1 | 0,9153 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un clasificador de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (66 M de parametros, aproximadamente 268 MB de pesos mas activaciones); en FP16 alrededor de 134 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU sin problemas.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en Raspberry Pi para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch con `transformers`, ONNX Runtime, TorchScript, Hugging Face Inference Endpoints, FastAPI con `pipeline("text-classification")`. No se documenta compatibilidad con vLLM, llama.cpp u Ollama (no aplica a un encoder-only de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en decenas de milisegundos por muestra en CPU y por debajo de 10 ms en GPU moderna, aunque no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| groupMary_Winnie-sentiment-model | 66,9 M | 512 | Sentimiento binario (IMDB) | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | Sentimiento binario (SST-2) | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 | Clasificacion general (requiere fine-tuning) | MIT | Hugging Face |
| bert-base-uncased | 110 M | 512 | Clasificacion general (requiere fine-tuning) | Apache 2.0 | Hugging Face |

El modelo es directamente comparable a `distilbert-base-uncased-finetuned-sst-2-english` en arquitectura y tamano, pero este ultimo cuenta con licencia Apache 2.0 y una model card completa, lo que lo hace preferible para produccion. Frente a RoBERTa-base o BERT-base, el modelo de groupMary es mas ligero pero carece de la documentacion y el respaldo de la comunidad de aquellos.

## Limitaciones y advertencias

- Entrenado principalmente con resenas de peliculas en ingles; puede no generalizar bien fuera de ese dominio.
- La model card advierte de dificultades con sarcasmo y con texto mixto luganda-ingles.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero si de clasificaciones erroneas en textos ambiguos o ironicos.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor.
- Documentacion incompleta: apartados TODO sin rellenar, ejemplos de prediccion ausentes y ausencia de hiperparametros de entrenamiento.
- Solo soporta ingles; no hay capacidades multilingues.
- Sin garantias de mantenimiento ni actualizaciones; el repositorio tiene 6 descargas y 0 likes, lo que sugiere escasa validacion por parte de la comunidad.
- No apto para tareas de generacion, razonamiento, codigo o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/NabakkaMary/groupMary_Winnie-sentiment-model
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Modelo base DistilBERT: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de BERT: https://arxiv.org/abs/1810.04805
