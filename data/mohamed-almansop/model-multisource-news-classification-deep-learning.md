# Mohamed-almansop/model-multisource-news-classification-deep-learning

## Resumen

El modelo `Mohamed-almansop/model-multisource-news-classification-deep-learning` es un clasificador de texto para noticias en ingles desarrollado por el usuario Mohamed-almansop, publicado en Hugging Face el 22 de diciembre de 2026 bajo licencia Apache 2.0. Implementa una arquitectura CNN + BiLSTM en TensorFlow/Keras y asigna cada noticia a una de cinco categorias: BUSINESS, POLITICS, SCIENCE, SPORTS y WORLD.

El problema que resuelve es la categorizacion automatica de articulos de noticias en ingles, comun en pipelines de agregacion de medios. El modelo cuenta con 6.427.397 parametros entrenables y una longitud de entrada fija de 250 tokens, con una ventana de contexto equivalente a esa secuencia.

Es relevante ahora por su reciente publicacion y porque distribuye todos los activos de preprocesado junto al modelo (tokenizer, funcion de limpieza de texto y mapeo de etiquetas), lo que permite reproducir el pipeline exacto de inferencia. No obstante, registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + BiLSTM (TensorFlow/Keras) |
| Parametros totales | 6.427.397 (entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 250 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos Keras nativos, sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.keras` (modelo Keras nativo) |

Otros datos tecnicos: dimension de embedding 128, Conv1D con 128 filtros y kernel de tamano 3 (ReLU), BiLSTM de 64 unidades por direccion, Dropout 0.3, Masked Global Max Pooling, capa densa de 64 (ReLU), Dropout 0.3 y salida Softmax de 5 clases. Vocabulario de 48.990 tokens (incluyendo padding), OOV `<UNK>` con ID 1, padding con ID 0, padding y truncamiento `post`, tipo de entrada `int32`. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

La red sigue un pipeline secuencial: entrada de 250 tokens, embedding de 128 dimensiones, Conv1D de 128 filtros con kernel 3 y activacion ReLU, BiLSTM de 64 unidades por direccion, dropout de 0,3, agrupacion max global enmascarada, capa densa de 64 unidades con ReLU, dropout de 0,3 y capa de salida de 5 unidades con softmax. Se construye una mascara de tokens explicita para gestionar el padding: la mascara de la CNN se deriva de la mascara de entrada y se pasa a la BiLSTM, y el pooling global max enmascarado excluye las posiciones de padding invalidas.

Los datos de entrenamiento provienen de un conjunto equilibrado de noticias en ingles con 174.340 registros repartidos en cinco categorias, dividido mediante muestreo estratificado en 130.755 ejemplos de entrenamiento (75%), 26.151 de validacion (15%) y 17.434 de test (10%). La model card no indica numero de tokens totales procesados, composicion detallada del dataset, proceso de RLHF/DPO ni tecnicas como decodificacion especulativa.

## Capacidades

- Clasificacion de texto en ingles en cinco categorias: BUSINESS, POLITICS, SCIENCE, SPORTS y WORLD.
- Procesamiento de articulos de noticias con secuencias de hasta 250 tokens.
- Inferencia con pipeline de preprocesado incluido: funcion `clean_news_text` (minuSCULIZACION, eliminacion de puntuacion, URLs, HTML, correos, menciones y hashtags) y tokenizador Keras a nivel de palabra.
- Manejo explicito del padding mediante mascaras, que evita que las posiciones rellenas afecten al pooling.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Clasificacion automatica de noticias en agregadores: el modelo asigna una de las cinco categorias a cada articulo de hasta 250 tokens, adecuado para pipelines de ingesta masiva con preprocesado reproducible.
- Enrutamiento de contenidos en portales de prensa: permite dirigir articulos a las secciones de negocios, politica, ciencia, deportes o internacional de forma automatica.
- Moderacion y organizacion de feeds RSS: clasificar entradas de multiples fuentes en tiempo de ingestion con un coste de computo bajo (6,4 millones de parametros).
- Etiquetado de datasets para entrenamiento posterior: generar etiquetas preliminares sobre corpus de noticias en ingles antes de una revision humana.
- Analisis de cobertura mediatica: agrupar articulos por tematica para cuantificar el volumen de noticias por categoria en un periodo.
- Deteccion de cambios editoriales: monitorizar la distribucion de categorias en una fuente para identificar sesgos de cobertura o cambios de enfoque.
- Filtrado previo en sistemas de recomendacion: clasificar noticias antes de aplicar modelos de recomendacion mas costosos.

## Benchmarks y rendimiento

Metricas sobre el split de test reservado (17.434 registros):

| Metrica | Valor |
|---|---:|
| Exactitud de test | 86,57% |
| Macro F1 | 86,59% |
| F1 ponderado | 86,59% |
| Perdida de test | 0,3984 |

Rendimiento por clase:

| Categoria | Precision | Recall | F1 |
|---|---:|---:|---:|
| BUSINESS | 82,97% | 86,06% | 84,49% |
| POLITICS | 87,24% | 87,09% | 87,17% |
| SCIENCE | 82,11% | 85,32% | 83,68% |
| SPORTS | 92,15% | 91,63% | 91,89% |
| WORLD | 88,88% | 82,76% | 85,71% |

No se han publicado comparaciones con modelos externos ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 6,4 millones de parametros en float32 (unos 25,7 MB de pesos) y TensorFlow 2.22, el uso de memoria es reducido y puede ejecutarse en CPU.
- GPU recomendadas: no se indican; el modelo es lo suficientemente ligero para cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) e incluso para ejecucion en CPU.
- Compatibilidad con GPU consumer: si, dado el reducido tamano del modelo.
- Opciones de despliegue: TensorFlow/Keras nativo (el repositorio incluye ejemplo de carga con `keras.models.load_model` y `snapshot_download`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Este modelo (CNN-BiLSTM) | 6,43 M | 250 tokens | Clasificador de noticias en 5 categorias | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta rendimiento multilingue.
- Entrada limitada a 250 tokens; las noticias mas largas se truncan (`post`), lo que puede perder informacion relevante al final del texto.
- Las metricas provienen de un unico split de test y la propia model card advierte que no garantizan rendimiento sobre otras fuentes o distribuciones.
- La clase SPORTS obtiene el mejor rendimiento (F1 91,89%) y SCIENCE y BUSINESS los mas bajos (83,68% y 84,49%), lo que indica posibles confusiones en esas categorias.
- Posible sesgo derivado del dataset de entrenamiento, cuya composicion y fuentes no se detallan.
- Inconsistencia documentada en `preprocessing_config.json`: el campo `remove_contractions` no refleja el comportamiento real; la funcion Python de limpieza es la referencia.
- Requiere registrar la capa personalizada `MaskedGlobalMaxPooling1D` antes de cargar el modelo, y depende de TensorFlow 2.22.0.
- Licencia Apache 2.0 permite uso comercial con atribucion; no se indican restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Mohamed-almansop/model-multisource-news-classification-deep-learning
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
