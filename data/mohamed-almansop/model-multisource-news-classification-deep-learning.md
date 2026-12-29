# Mohamed-almansop/model-multisource-news-classification-deep-learning

## Resumen

El modelo `model-multisource-news-classification-deep-learning` es un clasificador de texto en ingles desarrollado por el usuario Mohamed-almansop que asigna articulos de noticias a cinco categorias (BUSINESS, POLITICS, SCIENCE, SPORTS y WORLD). Se trata de un modelo de aprendizaje profundo construido con TensorFlow y Keras que combina una red convolucional (CNN) con una red bidireccional LSTM (BiLSTM), con un total de 6.427.397 parametros entrenables. El problema que resuelve es la categorizacion automatica de noticias multiorigen en un conjunto cerrado de etiquetas.

El modelo se entreno sobre un corpus equilibrado de 174.340 registros en ingles y alcanza un 86,57 % de exactitud y un F1 macro de 86,59 % en el conjunto de test reservado. Con una ventana de entrada fija de 250 tokens y un vocabulario de 48.990 entradas, es una pieza adecuada para tareas de etiquetado rapido y de bajo coste en pipelines editoriales, no para razonamiento generativo ni para analisis semantico profundo.

Su relevancia actual es limitada pero concreta: se publica bajo licencia Apache 2.0, incluye los artefactos de preprocesado exactos (tokenizador, mapeo de etiquetas y script de limpieza) y dispone de una demo interactiva en Hugging Face Spaces, lo que permite reproducir la inferencia sin ambiguedad. El repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + BiLSTM (TensorFlow/Keras) |
| Parametros totales | 6.427.397 entrenables |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 250 tokens (longitud fija de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Apache License 2.0 |
| Formato de pesos | `.keras` (formato nativo de Keras 3 / TensorFlow 2.22) |

## Arquitectura y entrenamiento

La arquitectura es secuencial: entrada de 250 tokens, capa de embedding de 128 dimensiones, Conv1D de 128 filtros con kernel de tamano 3 y activacion ReLU, BiLSTM con 64 unidades por direccion, dropout de 0,3, una capa de pooling global maximo enmascarada (MaskedGlobalMaxPooling1D), una capa densa de 64 neuronas con ReLU, otro dropout de 0,3 y una capa de salida densa de 5 neuronas con softmax. Se construye una mascara de tokens explicita para gestionar el padding; la mascara de la CNN se deriva de la mascara de entrada y se propaga a la BiLSTM, y el pooling global maximo excluye las posiciones de padding invalidas, lo que evita que la representacion final se contamine con relleno.

El entrenamiento se realizo sobre un dataset equilibrado en ingles de 174.340 registros repartidos con muestreo estratificado: 130.755 para entrenamiento (75 %), 26.151 para validacion (15 %) y 17.434 para test (10 %). El preprocesado aplica conversion a minusculas, eliminacion de puntuacion, URL, HTML, correos electronicos, menciones y hashtags, y expansion de contracciones inglesas. La tokenizacion es a nivel de palabra con un Keras Tokenizer de vocabulario 48.990 (incluyendo padding), token OOV `<UNK>` con ID 1, padding con ID 0, truncacion y relleno en posicion "post" y tipo de dato `int32`. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias humanas.

## Capacidades

- Clasificacion de texto en ingles en 5 categorias cerradas: BUSINESS (ID 0), POLITICS (ID 1), SCIENCE (ID 2), SPORTS (ID 3) y WORLD (ID 4).
- Inferencia con distribucion de probabilidades softmax sobre las cinco clases.
- Manejo correcto de secuencias con padding gracias a la mascara explicita y al pooling enmascarado.
- Truncacion automatica a 250 tokens en entradas mas largas.
- Procesado por lotes (batching) al ser un modelo Keras estandar.
- Capacidad monotarea: no soporta generacion de texto, tool calling, razonamiento multi-paso ni otras tareas distintas de la clasificacion.

## Casos de uso

- Etiquetado automatico de flujos de noticias en portales editoriales: el modelo asigna una de las cinco categorias a cada articulo entrante, con una precision del 87,24 % y recall del 87,09 % en POLITICS, lo que permite el enrutado automatico a secciones.
- Moderacion y organizacion de agregadores RSS: los articulos se clasifican con la funcion `clean_news_text` incluida y se insertan en secciones; la ventana de 250 tokens trunca articulos largos, pero el titular y entradilla suelen ser suficientes para tareas de cribado.
- Sistema de recomendacion preliminar: las probabilidades de clase se usan como senal para filtrar noticias por interes del usuario sin requerir un modelo de lenguaje grande.
- Analisis de tendencias por categoria: al procesar grandes volumenes de noticias se obtienen series temporales de la distribucion de categorias con F1 ponderado del 86,59 %.
- Clasificacion en entornos con recursos limitados: el tamano de 0,1 GB y los 6,4 M de parametros permiten ejecucion en CPU, lo que lo hace adecuado para servidores sin GPU o despliegues edge.
- Prototipos y validacion de pipelines de NLP: al incluirse los artefactos exactos de preprocesado (tokenizer.json, label_mapping.json, preprocessing_config.json), se puede reproducir el comportamiento del modelo sin ambiguedades en pruebas A/B.

## Benchmarks y rendimiento

Resultados publicados sobre el conjunto de test reservado (17.434 registros):

| Metrica | Valor |
|---|---|
| Exactitud de test | 86,57 % |
| F1 macro | 86,59 % |
| F1 ponderado | 86,59 % |
| Perdida de test | 0,3984 |

Rendimiento por clase:

| Categoria | Precision | Recall | F1 |
|---|---|---|---|
| BUSINESS | 82,97 % | 86,06 % | 84,49 % |
| POLITICS | 87,24 % | 87,09 % | 87,17 % |
| SCIENCE | 82,11 % | 85,32 % | 83,68 % |
| SPORTS | 92,15 % | 91,63 % | 91,89 % |
| WORLD | 88,88 % | 82,76 % | 85,71 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GLUE y similares) en la informacion disponible, y el autor advierte explicitamente que estas metricas corresponden al split de test del proyecto y no garantizan el rendimiento sobre otras fuentes o distribuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 6,4 M de parametros en `float32` el peso del modelo ronda los 25-30 MB, por lo que, junto con los state tensors de la capa BiLSTM, el consumo de memoria en inferencia es del orden de pocos cientos de megabytes y cabe en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problema. En caso de usar GPU, cualquier tarjeta con mas de 1 GB de VRAM es suficiente (RTX 4090, A100, H100, T4, etc.).
- Cabe en GPU de consumo: si, con mucho margen, en cualquier GPU reciente o incluso en CPU.
- Opciones de despliegue: `tensorflow.keras` (carga directa con `keras.models.load_model`), `huggingface_hub` para descarga, y la demo en Hugging Face Spaces. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponible. Para un modelo de 6,4 M de parametros y secuencia de 250 tokens, la latencia esperada es de milisegundos por peticion, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| model-multisource-news-classification-deep-learning | 6,43 M | 250 tokens | CNN + BiLSTM, 5 clases de noticias | Apache 2.0 | Hugging Face (repo + Space) |
| DistilBERT-base-uncased (fine-tuning clasico para AG News) | 66 M | 512 tokens | Transformer | Apache 2.0 | Hugging Face |
| TextCNN clasico (paper Kim 2014) | ~1-5 M | 128-256 tokens | CNN | — | Implementaciones publicas |
| no disponible | — | — | — | — | — |

No se identifican modelos comparables especificos para la tarea exacta (clasificacion de noticias en las cinco categorias BUSINESS, POLITICS, SCIENCE, SPORTS, WORLD) en la informacion proporcionada. DistilBERT con fine-tuning sobre una tarea equivalente ofreceria mayor contexto (512 tokens) y probablemente mayor rendimiento, a cambio de mas parametros y coste de inferencia.

## Limitaciones y advertencias

- El modelo solo admite ingles; no hay evidencia de soporte multilingue.
- La ventana de entrada es de 250 tokens, insuficiente para articulos largos; la truncacion a 250 tokens puede descartar informacion relevante.
- Las metricas (86,57 % de exactitud) se han medido en el conjunto de test del propio proyecto y no garantizan generalizacion a otras fuentes, dominios o estilos editoriales; el autor lo advierte explicitamente.
- No se documenta uso de tecnicas de calibracion, regularizacion adicional ni ajuste por preferencias; el riesgo de sobrerrepresentacion de sesgos presentes en el corpus de entrenamiento (por ejemplo, en la clase POLITICS) es desconocido.
- El modelo no genera texto, por lo que no aplican riesgos de alucinacion en sentido estricto, pero si existe riesgo de clasificacion erronea en entradas cortas o ambiguas (ciencia vs. politica, world vs. business).
- Existe una incoherencia documentada por el autor: el campo `remove_contractions` de `preprocessing_config.json` no refleja el comportamiento real de la funcion `clean_news_text`, que es la fuente autoritativa. Un uso incorrecto del JSON podria introducir discrepancias entre entrenamiento e inferencia.
- La licencia Apache 2.0 permite uso comercial, pero conviene atribuir correctamente al autor y verificar el cumplimiento si se distribuye derivado.
- No hay cuantizaciones publicadas, por lo que no se puede reducir aun mas el footprint sin recurrir a conversiones propias.
- La carga del modelo requiere registrar previamente la capa personalizada `MaskedGlobalMaxPooling1D` con `keras.utils.register_keras_serializable()`; un error en este paso provoca fallo en `load_model`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohamed-almansop/model-multisource-news-classification-deep-learning
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Mohamed-almansop/multisource-news-classifier-deep-learning
- Repositorio del modelo (archivos): https://huggingface.co/Mohamed-almansop/model-multisource-news-classification-deep-learning/tree/main
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
