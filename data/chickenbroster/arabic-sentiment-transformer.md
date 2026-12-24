# ChickenBroster/arabic-sentiment-transformer

## Resumen

Arabic Sentiment Transformer es un modelo de clasificacion de sentimiento en arabe desarrollado por el usuario ChickenBroster, construido integramente con Keras y TensorFlow. Clasifica resenas de texto en arabe en tres clases: negativa, mixta y positiva. Se trata de una red Transformer pequena, entrenada desde cero con embeddings de 64 dimensiones y cuatro cabezas de autoatencion, sin partir de un modelo preentrenado de gran escala.

El modelo se publica junto a su dataset limpio (`ChickenBroster/arabic-reviews-clean`), derivado de `akhooli/ar_reviews_100k_3` (99.999 resenas, 99.947 tras el filtrado), y con un cuaderno de entrenamiento reproducible. Su relevancia es principalmente practica y didactica: ofrece una linea base ligera, con licencia MIT y pesos en formato nativo de Keras, para tareas de analisis de opiniones en arabe sin depender de modelos multilingues de gran tamano.

El rendimiento declarado por el autor en el conjunto de test (14.993 resenas) es de 0,681 de accuracy y 0,678 de Macro F1, por debajo de una linea base clasica de TF-IDF con LinearSVC (0,703 de accuracy), lo que conviene tener en cuenta antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con autoatencion (4 cabezas), embeddings de palabra (64 dim) mas posicionales, dos capas feed-forward (128 y 64) con conexiones residuales y normalizacion, pooling por media de vectores y salida softmax sobre 3 clases |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 120 tokens (palabras y simbolos) |
| Tipos de cuantizacion | no disponible (formato nativo Keras) |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | `model.keras` (formato nativo de Keras), con `token_layer.py` y `vocab.txt` (20.000 palabras) |

## Arquitectura y entrenamiento

La red procesa cada palabra como un vector de 64 dimensiones al que se suma un embedding posicional (`token_layer.py`). Sobre esa secuencia se aplica un bloque de autoatencion con cuatro cabezas, seguido de una red feed-forward de dos capas (128 y 64 unidades) con conexiones residuales y normalizacion tras cada subcapa. La representacion final se obtiene promediando los vectores de palabra y se pasa a una capa softmax de tres clases. El entrenamiento usa el optimizador Adam, funcion de perdida sparse categorical cross-entropy y parada temprana sobre la perdida de validacion.

Los datos provienen de `akhooli/ar_reviews_100k_3`: 99.999 resenas balanceadas, reducidas a 99.947 tras un pipeline de limpieza en diez pasos (eliminacion de enlaces, diacriticos, tatweel, normalizacion de alef/ya/ta/ hamza, numeros y tokenizacion), mas la eliminacion de 4 filas sin palabra arabe, 18 con texto duplicado y etiquetas contradictorias y 30 duplicados tras la limpieza. La division es 70% entrenamiento, 15% validacion y 15% test, estratificada. El vocabulario de 20.000 palabras se construye solo con los datos de entrenamiento. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion de sentimiento en arabe en tres clases: negativo, mixto y positivo.
- Analisis de resenas y opiniones de texto corto y medio (hasta 120 tokens).
- Inferencia ligera en Keras/TensorFlow, con dependencias minimas.
- Reproducibilidad completa: el repositorio incluye `notebook.ipynb`, `train.py` y el dataset limpio.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento ni etiquetas think.
- No soporta vision ni audio.
- Capacidad multilingue limitada al arabe.

## Casos de uso

- Analisis de resenas de comercio electronico: clasificar opiniones de clientes en arabe para calcular puntuaciones agregadas por producto o vendedor, dado que el modelo fue entrenado especificamente con resenas.
- Monitorizacion de reputacion en redes y foros: procesar comentarios en arabe para detectar sentimiento negativo y activar alertas de atencion al cliente mediante un pipeline sencillo de Keras.
- Filtrado previo en encuestas abiertas: etiquetar respuestas de texto libre en arabe para segmentar respuestas positivas, negativas y mixtas antes de un analisis manual.
- Moderacion de contenido en plataformas: usar el sentimiento negativo como senal auxiliar para priorizar la revision humana de comentarios.
- Linea base en investigacion de PNL arabe: comparar nuevos modelos o tecnicas contra una arquitectura Transformer pequena reproducible con licencia MIT.
- Docencia y prototipado: el cuaderno y la estructura sencilla permiten ensenar autoatencion y clasificacion de texto en un entorno Keras sin depender de modelos preentrenados.
- Analisis de opiniones en encuestas de servicio publico: clasificar respuestas en arabe de baja latencia gracias al tamano reducido del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test de `ChickenBroster/arabic-reviews-clean` (14.993 resenas):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Transformer con autoatencion (este modelo) | 0,681 | 0,678 |
| Red simple (media de vectores de palabra) | 0,672 | 0,673 |

F1 por clase de este modelo:

| Clase | F1 |
|---|---|
| Negative | 0,728 |
| Mixed | 0,581 |
| Positive | 0,725 |

En una division anterior de los datos, el autor reporta BiLSTM con accuracy 0,679 y TF-IDF con LinearSVC con accuracy 0,703.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, por debajo de 1 GB, dado que la red tiene embeddings de 64 dimensiones y dos capas feed-forward de 128 y 64 unidades (el numero exacto de parametros no esta disponible).
- GPU recomendadas: no requiere GPU; funciona en CPU para inferencia por lotes pequenos.
- Cabe en cualquier GPU consumer y en equipos sin GPU dedicada (CPU).
- Despliegue: carga directa con Keras (`keras.models.load_model("model.keras")`) importando antes `token_layer.py`; no hay conversiones publicadas a GGUF, ONNX ni soporte declarado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al ser un modelo pequeno cabe esperar baja latencia en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arabic Sentiment Transformer (este) | no disponible | 120 tokens | Accuracy 0,681; Macro F1 0,678 | MIT | Hugging Face, formato Keras |
| TF-IDF + LinearSVC (linea base del autor) | no disponible | variable | Accuracy 0,703 | no disponible | reportado en la model card |
| BiLSTM (division previa del autor) | no disponible | no disponible | Accuracy 0,679 | no disponible | reportado en la model card |

El autor senala ademas que el modelo es una version de equipo del proyecto `SafaaYaseer/saf-arabic-nlp-project`, aunque no se detallan sus especificaciones ni resultados comparativos. No se dispone de datos de otros modelos comparables de sentimiento en arabe en la informacion proporcionada.

## Limitaciones y advertencias

- La clase "mixta" es la mas dificil de clasificar (F1 0,581 frente a 0,728 y 0,725 en negativo y positivo), porque combina elogio y critica en el mismo texto.
- El modelo solo lee los primeros 120 tokens (palabras y simbolos); resenas largas pierden informacion relevante.
- Es un modelo entrenado desde cero con 64 dimensiones de embedding y solo 4 cabezas de atencion, por lo que su capacidad es limitada y su accuracy (0,681) queda por debajo de una linea base TF-IDF + LinearSVC (0,703) publicada en la misma model card.
- Solo soporta arabe; el texto debe pasar por el mismo pipeline de limpieza del cuaderno antes de la prediccion, lo que introduce dependencias de preprocesado.
- Los resultados declarados en `model-index` estan marcados como `verified: false`; no hay verificacion externa independiente.
- Aunque la licencia MIT permite uso comercial y modificacion, las metricas son moderadas y conviene validar el modelo en el dominio concreto antes de sustituir un sistema mas robusto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no se ha publicado numero de parametros ni memoria requerida, lo que dificulta evaluar su coste exacto.
- No hay versiones cuantizadas ni conversiones a formatos de inferencia estandarizados, lo que limita su integracion en servidores de modelos convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChickenBroster/arabic-sentiment-transformer
- Space de demostracion: https://huggingface.co/spaces/ChickenBroster/Arabic-Sentiment-Analyzer
- Cuaderno de entrenamiento en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/ChickenBroster/arabic-sentiment-transformer/blob/main/notebook.ipynb
- Dataset limpio: https://huggingface.co/datasets/ChickenBroster/arabic-reviews-clean
- Dataset original: https://huggingface.co/datasets/akhooli/ar_reviews_100k_3
- Proyecto origen del equipo: https://huggingface.co/SafaaYaseer/saf-arabic-nlp-project
