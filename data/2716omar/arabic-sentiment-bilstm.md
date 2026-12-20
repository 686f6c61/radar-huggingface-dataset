# 2716omar/arabic-sentiment-bilstm

## Resumen

`arabic-sentiment-bilstm` es un clasificador de sentimiento en arabe desarrollado por el usuario 2716omar (Omar Abdulfattah Qasim). Clasifica resenas escritas en arabe en tres categorias: Positive, Negative y Mixed (resenas que contienen elogios y criticas a la vez). No es un modelo de lenguaje generativo, sino una red neuronal recurrente especifica para una tarea de clasificacion de texto.

Tecnicamente combina embeddings estaticos FastText en arabe (`cc.ar.300`, 300 dimensiones) con dos capas Bidirectional LSTM (128 y 64 unidades), pooling global maximo y promedio, y una cabeza densa con salida softmax de tres clases. El modelo tiene 30,6 millones de parametros, de los cuales unos 30 millones corresponden a la matriz de embeddings, y trabaja con una longitud maxima de 190 tokens, que cubre el 95 % de las resenas del corpus.

Su relevancia es acotada pero practica: ofrece un clasificador ligero, con licencia MIT y entrenado sobre 79.896 resenas depuradas del dataset Arabic 100K Reviews, facil de desplegar con TensorFlow/Keras y util como linea base o componente de analisis de opinion en productos y servicios en arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM (2 capas) sobre embeddings FastText congelados/ajustados |
| Parametros totales | 30,6 millones (aprox. 30 M en la capa de embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 190 tokens (cubre el 95 % de las resenas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | Keras (`sentiment_model.keras`), con `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

La arquitectura es una red secuencial de Keras: capa de embeddings inicializada con FastText `cc.ar.300` (100.000 palabras x 300 dimensiones), SpatialDropout1D con tasa 0,3, dos capas Bidirectional LSTM de 128 y 64 unidades, concatenacion de GlobalMaxPooling y GlobalAveragePooling, capa densa de 64 neuronas con ReLU, Dropout de 0,5 y capa final densa de 3 unidades con softmax.

El entrenamiento se realizo sobre el dataset `2716omar/arabic-100k-reviews` (propiedad original de Abed Khooli) tras eliminar duplicados, quedando 79.896 ejemplos de entrenamiento, 9.987 de validacion y 9.988 de test. El preprocesado elimina URLs, diacriticos, tatweel y simbolos, unifica alef y reduce letras repetidas, sin stemming ni eliminacion de stopwords para conservar palabras como "la" y "lakin". El 92,7 % de las palabras del vocabulario estaban presentes en los embeddings FastText. El entrenamiento fue en dos fases: primero con embeddings congelados (Adam, lr 0,001, hasta 8 epocas) y despues con embeddings descongelados (Adam, lr 0,0002) con early stopping.

## Capacidades

- Clasificacion de sentimiento en arabe en tres clases: Positive, Negative y Mixed.
- Deteccion de sentimiento mixto (elogio y critica en la misma resena), algo poco habitual en clasificadores binarios.
- Inferencia por lotes mediante la clase `ArabicSentiment` incluida en `inference.py`.
- Incluye la funcion de limpieza de texto y el vocabulario (`vocab.json`) necesarios para reproducir el preprocesado.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada al arabe; no procesa arabe escrito en caracteres latinos (arabizi) ni emojis, que se eliminan en el preprocesado.

## Casos de uso

- Analisis de resenas de productos y hoteles: el modelo fue entrenado precisamente con resenas de hoteles, libros y productos, por lo que puede etiquetar automaticamente opiniones de clientes en plataformas de comercio electronico y agregar puntuaciones por producto.
- Monitorizacion de satisfaccion en encuestas abiertas: procesar respuestas de texto libre en arabe y separar comentarios positivos, negativos y mixtos para priorizar incidencias.
- Clasificacion previa en pipelines de atencion al cliente: etiquetar tickets o mensajes entrantes antes de enrutarlos a un agente humano o a un flujo automatico.
- Analisis de opinion por lotes en investigacion social: el modelo es ligero (repo de 0,1 GB) y puede ejecutarse en CPU para clasificar corpus grandes de resenas sin GPU.
- Filtrado de feedback en apps moviles: detectar resenas negativas o mixtas en tiendas de aplicaciones para activar alertas de calidad.
- Linea base en experimentos de NLP arabe: sirve como referencia para comparar modelos mas grandes (transformers) en tareas de sentimiento con el mismo dataset y split.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 9.988 resenas de test no vistas durante el entrenamiento (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7192 |
| Macro F1 | 0,7196 |
| Precision / Recall / F1 Positive | 0,7518 / 0,7649 / 0,7583 |
| Precision / Recall / F1 Negative | 0,7783 / 0,7502 / 0,7640 |
| Precision / Recall / F1 Mixed | 0,6306 / 0,6423 / 0,6364 |

La clase Mixed es claramente la mas dificil (F1 de 0,6364 frente a 0,758-0,764 de las clases binarias).

## Requisitos de hardware

- Inferencia en CPU: viable, dado que el modelo tiene 30,6 millones de parametros y el repositorio ocupa 0,1 GB; no se publican cifras de latencia.
- VRAM estimada para inferencia en GPU: no disponible en la informacion proporcionada; por tamano de pesos (del orden de 100-120 MB en float32) cabria en cualquier GPU consumer con holgura.
- GPU recomendadas: no se especifican; cualquier GPU con soporte TensorFlow (RTX 3060 o superior, A100, H100) es mas que suficiente.
- Despliegue: requiere TensorFlow 2.21.0 y Keras 3.13.2 segun la model card; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje con pesos en safetensors/GGUF.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Accuracy / F1 | Licencia |
|---|---|---|---|---|---|
| 2716omar/arabic-sentiment-bilstm | BiLSTM + FastText | 30,6 M | 190 tokens | 0,7192 / 0,7196 (Macro F1) | MIT |
| Modelos transformer arabes de sentimiento (p. ej. MARBERT, AraBERT) | Transformer encoder | no disponible en esta ficha | 512 tokens tipico | no disponible | variable segun modelo |
| Clasificadores binarios de sentimiento arabe en Hugging Face | varios | no disponible | no disponible | no disponible | variable |

No se dispone de datos comparativos verificados en la informacion proporcionada para modelos alternativos concretos; la comparativa con transformers arabes solo es cualitativa (mayor contexto y capacidad, pero mayor coste computacional).

## Limitaciones y advertencias

- La clase Mixed tiene un F1 de 0,6364 y el modelo puede confundirla con Positive o Negative.
- Entrenado sobre resenas de hoteles, libros y productos; su precision puede caer en otros dominios como noticias o tuits politicos.
- No entiende caracteres latinos (arabizi) ni emojis, porque se eliminan durante el preprocesado.
- El preprocesado elimina diacriticos y normaliza el texto; textos con mucho ruido ortografico pueden degradar la prediccion.
- Los resultados de benchmark estan declarados por el autor y marcados como no verificados.
- Licencia MIT: permite uso comercial, pero no hay garantias ni soporte del autor.
- Dependencia de versiones concretas de TensorFlow (2.21.0) y Keras (3.13.2); puede requerir ajustes en entornos con otras versiones.
- No es un modelo generativo: no puede explicar sus decisiones ni responder preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2716omar/arabic-sentiment-bilstm
- Demo (Space): https://huggingface.co/spaces/2716omar/arabic-sentiment-analysis
- Dataset: https://huggingface.co/datasets/2716omar/arabic-100k-reviews
