# Mariaelmrabet/distilbert-tweeteval-sentiment

## Resumen

DistilBERT TweetEval Sentiment es un modelo de clasificación de sentimiento en tres clases (negativo, neutro, positivo) para texto en inglés. Lo desarrolla Maria El Mrabet y consiste en un ajuste fino (fine-tuning) del checkpoint `distilbert-base-uncased` sobre el conjunto de datos `cardiffnlp/tweet_eval`, un corpus de referencia para análisis de opiniones en redes sociales. El modelo resuelve una tarea acotada y bien definida: asignar una etiqueta de polaridad a una frase corta, típicamente un tuit o una reseña breve.

La arquitectura es la de DistilBERT, un transformer encoder destilado de BERT-base que reduce el número de capas de 12 a 6 y conserva 66.955.779 parámetros totales. Esa compresión lo hace especialmente adecuado para inferencia de bajo coste y despliegue en CPU o GPU de gama baja, a cambio de una capacidad de representación inferior a la de modelos BERT completos. El repositorio ocupa 0,3 GB, con pesos en formato safetensors.

Su relevancia es práctica más que investigadora: ofrece un clasificador de sentimiento ligero, con licencia Apache 2.0 y métricas publicadas (accuracy del 68,37 % y macro F1 del 67,40 % sobre el conjunto de test), lo que permite integrarlo como componente de filtrado o enrutado en pipelines de análisis de opiniones sin requerir infraestructura pesada. No es un modelo generativo ni soporta instrucciones, tool calling ni razonamiento multi-paso: es un clasificador discriminativo de una sola etiqueta por entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base; 6 capas) |
| Parametros totales | 66.955.779 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de DistilBERT, limite posicional de 512 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser un modelo de 67 M de parametros, admite cuantizacion a int8 y fp16 mediante herramientas estandar de PyTorch/ONNX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con PyTorch via transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de 6 capas y 66 millones de parametros obtenido por destilacion de conocimiento de BERT-base. Sobre esa base se anade una cabeza de clasificacion de secuencia con tres salidas (negativo, neutro, positivo) y se ajusta de forma supervisada sobre el conjunto TweetEval de sentimiento. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo coherente con la naturaleza discriminativa de la tarea.

El conjunto de entrenamiento fue limpiado previamente para eliminar duplicados exactos y resolver etiquetas duplicadas en conflicto. Los tamanos reportados son 45.586 muestras de entrenamiento, 2.000 de validacion y 12.284 de test. No se especifican en la informacion disponible el numero de tokens procesados, la composicion detallada del corpus ni los hiperparametros de entrenamiento (tasa de aprendizaje, numero de epocas, batch size). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) para texto en ingles.
- Procesamiento de entradas cortas, tipicamente frases de redes sociales, titulares o resenas breves.
- Salida de etiqueta unica por entrada, sin generacion de texto explicativo.
- Inferencia de bajo coste: 67 millones de parametros permiten ejecucion en CPU con latencia reducida.
- Integracion directa con el pipeline `text-classification` de Hugging Face Transformers.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; el modelo esta entrenado y evaluado unicamente en ingles.

## Casos de uso

- Monitorizacion de redes sociales: clasificar en tiempo real grandes volumenes de tuits o comentarios en ingles para medir la polaridad de la conversacion sobre una marca, gracias a su bajo coste computacional y a su entrenamiento directo sobre TweetEval.
- Analisis de resenas de comercio electronico: etiquetar resenas de producto como positivas, neutras o negativas para agregar puntuaciones de satisfaccion; la model card advierte que el rendimiento puede diferir del obtenido en TweetEval.
- Enrutado en atencion al cliente: usar la etiqueta de sentimiento como senal previa para derivar conversaciones negativas a un agente humano o a un modelo generativo de mayor capacidad.
- Filtrado de datos para entrenamiento: descartar o priorizar muestras segun su polaridad antes de construir corpus supervisados o de ajuste fino.
- Analisis de encuestas abiertas: procesar respuestas de texto libre en ingles y agregar la distribucion de sentimiento por pregunta o segmento de usuarios.
- Deteccion temprana de crisis de reputacion: alimentar un panel de alertas que dispare avisos cuando la proporcion de clasificaciones negativas supere un umbral en una ventana temporal.
- Preprocesamiento en pipelines NLP: como primer eslabon barato antes de modelos mas grandes, reduciendo el coste total al evitar invocar modelos pesados en entradas claramente neutras.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de TweetEval (12.284 muestras):

| Metrica | Valor |
|---|---:|
| Accuracy | 68,37 % |
| Macro precision | 68,95 % |
| Macro recall | 66,46 % |
| Macro F1-score | 67,40 % |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3-0,5 GB en fp32 para los pesos (67 M de parametros); menos de 0,2 GB en int8. El consumo real depende del batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; una T4, L4 o incluso una GTX 1650 bastan. En A100 o H100 el cuello de botella sera el preprocesado, no el modelo.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y practicamente cualquier GPU con 2 GB o mas de VRAM.
- Despliegue: pipeline de Transformers, Text Embeddings Inference (soportado segun los tags), ONNX Runtime, TorchScript o exportacion a llama.cpp no aplica (no es un modelo generativo). Tambien es viable servirlo con FastAPI o como funcion serverless.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por frase en CPU moderna y throughput de miles de frases por segundo en GPU con batch alto, aunque estas cifras no estan verificadas en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mariaelmrabet/distilbert-tweeteval-sentiment | 66,9 M | No disponible (limite posicional de 512) | Sentimiento 3 clases, ingles | Apache 2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | Sentimiento 3 clases, ingles | No disponible en la informacion | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Sentimiento binario, ingles | Apache 2.0 | Hugging Face |

La comparativa se limita a alternativas conocidas de la misma categoria; no se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada para establecer una jerarquia cuantitativa fiable. En terminos de arquitectura, el modelo aqui descrito comparte tamano con la variante SST-2 de DistilBERT, pero difiere en el numero de clases (tres frente a dos) y en el dominio de entrenamiento (tuits frente a resenas).

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta garantizado ni evaluado.
- Dificultades documentadas con sarcasmo, ironia y expresiones ambiguas.
- El rendimiento en resenas de comercio electronico puede diferir del obtenido en TweetEval, segun advierte el propio autor.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de clasificaciones erroneas con alta confianza en entradas fuera de dominio.
- Sesgos potenciales heredados de DistilBERT y del corpus TweetEval: el modelo puede reflejar sesgos presentes en los tuits de entrenamiento, aunque la model card no documenta un analisis de sesgos.
- Ventana de contexto limitada por el encoder de DistilBERT; entradas largas requieren truncado y pueden perder informacion relevante.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales documentadas.
- El modelo tiene un volumen de descargas muy bajo (33 en el momento de la consulta) y cero likes, lo que sugiere escasa validacion por parte de la comunidad; conviene evaluarlo en el dominio objetivo antes de usarlo en produccion.
- No se documentan hiperparametros de entrenamiento ni analisis de robustez, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mariaelmrabet/distilbert-tweeteval-sentiment
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset TweetEval: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de TweetEval: https://arxiv.org/abs/2010.12421
- Perfil del autor: https://huggingface.co/Mariaelmrabet
