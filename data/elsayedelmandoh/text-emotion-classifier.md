# elsayedelmandoh/text-emotion-classifier

## Resumen

`elsayedelmandoh/text-emotion-classifier` es un clasificador de texto en inglés que asigna a cada entrada una de tres etiquetas de sentimiento: Negative, Neutral o Positive. Lo desarrolla el autor independiente elsayedelmandoh y se publica en Hugging Face bajo licencia MIT, con la librería Keras. No es un modelo de lenguaje generativo, sino una red neuronal pequeña entrenada para una tarea concreta de clasificación sobre textos cortos de redes sociales.

Su arquitectura es un embedding de 1.960 palabras por 64 dimensiones seguido de una capa Bidirectional LSTM de 32 unidades, dropout de 0,5 y un bloque denso (128, 256, 128 con ReLU) hasta una salida softmax de tres clases. La longitud máxima de secuencia es de 13 tokens, fijada en el percentil 95 de los textos tokenizados. El modelo se entrenó en CPU en menos de un minuto sobre 865 filas de entrenamiento.

La relevancia de este modelo es limitada: se trata de una pieza educativa o de prototipado, con un conjunto de datos sintético de 732 publicaciones y etiquetas plegadas manualmente de unas 100 emociones finas a tres clases. Resulta útil como ejemplo reproducible de un pipeline completo (preprocesado, tokenización, entrenamiento y evaluación) y como baseline rápido, pero no como componente de producción para análisis de sentimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding + Bidirectional LSTM + Dropout + bloque Dense + softmax |
| Parametros totales | No disponible (el vocabulario es de 1.960 palabras y el embedding tiene forma 1.960 x 64; el total no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 13 tokens (longitud fija de secuencia, percentil 95 del corpus tokenizado) |
| Tipos de cuantizacion | No disponible (formato Keras/HDF5, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | `model.keras` (formato nativo de Keras) y `model.h5` (HDF5 heredado) |

## Arquitectura y entrenamiento

La red es una pila secuencial: una capa de embedding de 1.960 x 64, una LSTM bidireccional de 32 unidades con activación tanh que devuelve secuencias, un dropout de 0,5, tres capas densas de 128, 256 y 128 unidades con ReLU, un Flatten y una capa densa final de 3 unidades con softmax y regularización L2 de 0,01. El entrenamiento usó 20 épocas, batch de 32, optimizador Adam, entropía cruzada categórica y semilla 42.

Los datos proceden del Social Media Sentiments Analysis Dataset de Kaggle: 732 publicaciones cortas etiquetadas con unas 100 emociones finas. El autor eliminó duplicados y plegó esas emociones en tres clases mediante un mapa manual (por ejemplo, Admiration, Gratitude y Pride a Positive; Anger, Grief y Shame a Negative; Surprise, Acceptance y Confusion a Neutral). Después aplicó `RandomOverSampler` para equilibrar las clases, obteniendo 1.236 filas divididas 70/15/15 (865 / 185 / 186) con semilla 42. El preprocesado incluye minúsculas, eliminación de caracteres no alfabéticos, tokenización con NLTK, eliminación de stopwords salvo negaciones, descarte de tokens de uno y dos caracteres, stemming de Porter y lematización con WordNet. El vocabulario ajustado tiene 1.959 palabras.

## Capacidades

- Clasificación de texto en tres clases de sentimiento (Negative, Neutral, Positive) sobre entradas cortas en inglés.
- Inferencia sobre textos de hasta 13 tokens tras el preprocesado; las secuencias más largas se truncan.
- Salida de probabilidades por clase mediante softmax, lo que permite umbrales personalizados.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling ni flujos de agentes multi-paso.
- No es multilingüe: solo inglés.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación rápida de comentarios en un prototipo: el modelo procesa textos cortos en inglés y devuelve una etiqueta con probabilidad, adecuado para validar una idea de producto antes de invertir en un modelo mayor.
- Filtrado preliminar de reseñas o tuits en un pipeline de datos: con 13 tokens de ventana y una red de tamaño reducido, sirve para etiquetar grandes volúmenes de textos muy cortos en CPU.
- Enrutamiento de mensajes en un chatbot de demostración: las tres clases permiten separar quejas (Negative) de mensajes neutros y positivos para dirigir la conversación.
- Baseline en experimentos de NLP: el autor compara este modelo con un pipeline TF-IDF + Multinomial Naive Bayes (91,9 % en el mismo split), por lo que es útil como referencia para medir mejoras de modelos más complejos.
- Material docente y reproducción de pipelines: el repositorio incluye `preprocess.py`, `tokenizer.json` y el notebook de Kaggle, lo que facilita enseñar el ciclo completo de entrenamiento y evaluación.
- Monitorización de sentimiento en encuestas internas con textos muy breves: si las respuestas son de una frase en inglés, el modelo puede agregar tendencias por lote sin requerir GPU.
- Detección de casos ambiguos para revisión humana: la clase Neutral concentra las emociones plegadas más difusas, de modo que las predicciones con probabilidad repartida pueden enviarse a revisión manual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión de validación | 0,8973 (185 filas) |
| Precisión de test | 0,9462 (186 filas) |
| F1 macro (test) | 0,946 |
| Precisión Negative / Neutral / Positive | 0,897 / 0,949 / 1,000 |
| Recall Negative / Neutral / Positive | 0,984 / 0,903 / 0,952 |
| F1 Negative / Neutral / Positive | 0,938 / 0,926 / 0,975 |
| Baseline TF-IDF + Multinomial Naive Bayes (mismo split) | 91,9 % |

La matriz de confusión de test (filas = verdadero: Negative, Neutral, Positive) es `[[61, 1, 0], [6, 56, 0], [1, 2, 59]]`. El autor advierte de que el modelo memoriza el conjunto de entrenamiento (precisión de entrenamiento 1,0000 y pérdida 0,0018, mientras la pérdida de validación no mejora tras las primeras épocas) y de que el conjunto de test tiene solo 186 filas, por lo que diferencias de tres puntos equivalen a cinco ejemplos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo es una red pequeña con embedding de 1.960 x 64 y LSTM de 32 unidades.
- GPU recomendadas: no requiere GPU; funciona en CPU en milisegundos por lote. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer y también en entornos sin GPU.
- Opciones de despliegue: TensorFlow/Keras en Python (carga con `load_model`), exportación a TensorFlow SavedModel o TFLite para entornos ligeros. No hay versiones GGUF ni soporte directo en vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles de forma publicada; por el tamaño de la red y la longitud fija de 13 tokens, la inferencia por lote en CPU es del orden de milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elsayedelmandoh/text-emotion-classifier` | No disponible (embedding 1.960 x 64 + BiLSTM 32) | 13 tokens | 94,6 % en test sintético de 186 filas | MIT | Hugging Face, Keras |
| TF-IDF + Multinomial Naive Bayes (mismo notebook) | No aplica (modelo lineal) | Bag of words | 91,9 % en el mismo split | No especificada | Notebook de Kaggle |
| Modelos de sentimiento basados en transformers (por ejemplo, familia BERT) | Cientos de millones | 512 tokens | No disponible en esta ficha | Variable según modelo | Hugging Face |

La comparación directa con modelos transformer no es posible con los datos disponibles: este clasificador está pensado para textos de hasta 13 tokens y un vocabulario de 1.959 palabras, mientras que un transformer multilingüe o en inglés maneja contextos de 512 tokens y vocabularios de decenas de miles de tokens. La alternativa más cercana y documentada es el baseline TF-IDF + Naive Bayes del mismo notebook, con 91,9 % frente al 94,6 % de la LSTM.

## Limitaciones y advertencias

- Sesgos conocidos: los datos son sintéticos (usuarios con nombres como `User123` y emociones asignadas, no observadas), por lo que el modelo refleja el etiquetado artificial del dataset y no el lenguaje real.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí hay riesgo de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: solo inglés y solo textos de hasta 13 tokens; no transfiere bien a reseñas, documentos largos ni texto de usuarios reales.
- Restricciones de licencia: MIT permite uso comercial, pero el dataset de Kaggle pertenece a su publicador y no se redistribuye con el modelo; conviene revisar sus términos si se reutilizan los datos.
- Caveats para producción: el modelo memoriza el conjunto de entrenamiento (precisión de entrenamiento 1,0000), el test tiene solo 186 filas y la clase Neutral es la más difusa por el plegado manual de etiquetas. La precisión de 94,6 % debe interpretarse como una afirmación sobre este dataset sintético, no sobre sentimiento en el mundo real.
- El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/elsayedelmandoh/text-emotion-classifier
- GitHub: https://github.com/elsayedelmandoh/text-emotion-classifier
- Notebook de Kaggle (código de entrenamiento): https://www.kaggle.com/code/elsayedelmandoh/emotion-classification-tfidf-vs-lstm
- Portfolio del autor: https://elsayedelmandoh.github.io/
- Dataset de origen: https://www.kaggle.com/datasets/kashishparmar02/social-media-sentiments-analysis-dataset
