# Abdullah1Hizam/First_Assignment

## Resumen

`Abdullah1Hizam/First_Assignment` no es un modelo de lenguaje en el sentido habitual del termino, sino un cuaderno de Jupyter publicado en Hugging Face que documenta un pipeline clasico de procesamiento de lenguaje natural para analisis de sentimiento en arabe. El autor, Abdullah1Hizam, combina tecnicas de limpieza de texto arabe (PyArabic, CAMeL Tools), tratamiento de emojis con tres estrategias distintas, comparacion entre stemming y lemmatization, y un clasificador Multinomial Naive Bayes sobre caracteristicas TF-IDF.

El sistema se entrena y evalua sobre el conjunto `ar_reviews_100k.tsv`, con 99.999 resenas etiquetadas de forma equilibrada en tres clases (Positive, Mixed, Negative), y alcanza una precision global del 65,1 % en el mejor de los cuatro experimentos comparados. No contiene pesos de red neuronal ni un transformer: el "modelo" subido al repositorio es, en la practica, el cuaderno y su metodologia.

Su relevancia es limitada fuera del ambito docente o de prototipado rapido, pero resulta util como referencia reproducible de un baseline de NLP arabe con tecnicas ligeras que no requieren GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal: TF-IDF (max_features=10000) + Multinomial Naive Bayes |
| Parametros totales | No disponible (no es una red neuronal; el "modelo" es un vectorizador y un clasificador probabilistico) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (bolsa de palabras TF-IDF, sin ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Arabe (unico idioma del pipeline) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene un cuaderno Jupyter, no pesos serializados) |

## Arquitectura y entrenamiento

El pipeline parte de texto crudo en arabe y aplica dos niveles de limpieza: `clean_text` (eliminacion de tashkeel y tatweel con PyArabic, normalizacion de alif, hamzas, ta marbuta y alif maqsura con CAMeL Tools, reduccion de repeticiones excesivas de letras, eliminacion de URLs, numeros y puntuacion) y `clean_text_enhanced` (descodificacion de entidades HTML, eliminacion de etiquetas y caracteres de control Unicode, normalizacion de espacios). Sobre el texto limpio se aplican dos variantes morfologicas: stemming ligero con `ArabicLightStemmer` de Tashaphyne y lemmatization contextual con `MLEDisambiguator` de CAMeL Tools, acelerada mediante `@lru_cache(maxsize=50000)`.

La representacion se obtiene con `TfidfVectorizer(max_features=10000)` y la clasificacion con `MultinomialNB`. El conjunto de datos `ar_reviews_100k.tsv` contiene 99.999 resenas sin valores faltantes, con 33.333 ejemplos por clase (Positive, Mixed, Negative), dividido en 80 % entrenamiento y 20 % test de forma estratificada con `random_state=42` (20.000 muestras de test). Tras la limpieza solo quedaron 18 textos vacios, gestionados con `fillna('')`. No se emplea RLHF, DPO ni ningun tipo de ajuste por preferencias.

Como innovacion tecnica destacable, el cuaderno protege las herramientas de negacion arabes (لا، ليس، ليست، لم، لن، ما، مش، مو) al construir la lista de stopwords: parte de las 701 palabras de NLTK en arabe y las reduce a 700 utiles sin eliminar los marcadores de negacion. Ademas, define tres funciones independientes de tratamiento de emojis (eliminacion, descripcion verbal en arabe y etiquetado semantico en categorias como positivo, enfado, tristeza, risa, negativo, entusiasmo o rapidez), aunque estas funciones no estan activadas dentro de `clean_text` en el entrenamiento actual.

## Capacidades

- Clasificacion de sentimiento en arabe en tres clases: Positive, Mixed y Negative.
- Limpieza y normalizacion de texto arabe con dos niveles de intensidad.
- Comparacion reproducible entre stemming y lemmatization sobre el mismo corpus.
- Tratamiento de emojis con tres estrategias: eliminacion, descripcion verbal y etiquetado semantico.
- Proteccion de marcadores de negacion arabes durante la eliminacion de stopwords.
- Inferencia sobre frases nuevas mediante una funcion `predict_sentiment()`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Analisis de resenas de productos o servicios en arabe: el clasificador permite etiquetar automaticamente resenas de comercio electronico en Positive, Mixed y Negative, con un coste computacional minimo y sin GPU.
- Monitorizacion de redes sociales en paises arabohablantes: el pipeline ligero puede procesar volumenes altos de publicaciones en tiempo casi real para detectar tendencias de opinion.
- Baseline academico para investigacion en NLP arabe: sirve como referencia reproducible frente a modelos neuronales, con resultados de precision documentados (65,1 %) y particiones fijas.
- Filtrado previo en pipelines de atencion al cliente: clasificar rapidamente el tono de tickets o mensajes entrantes antes de enrutarlos a un agente humano o a un sistema mas complejo.
- Enriquecimiento de datasets de formacion: usar el clasificador para etiquetar grandes volumenes de texto no anotado y generar datos de entrenamiento adicionales.
- Analisis de encuestas abiertas: procesar respuestas en texto libre en arabe y agregar sentimiento por segmento o pregunta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 20.000 muestras de test:

| Metodo | Columna de texto | Accuracy | F1 clase superior |
|---|---|---|---|
| Texto limpio basico | `cleaned_text` | 0,65105 | Negative (0,70) |
| Texto limpio mejorado | `cleaned_text_enhanced` | 0,65105 | Negative (0,70) |
| Lemmatization | `lemmatized_text` | 0,64025 | Negative (0,69) |
| Stemming | `stemmed_text` | 0,63555 | Negative (0,68) |

Informe de clasificacion del mejor modelo (`cleaned_text`):

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Mixed | 0,57 | 0,57 | 0,57 | 6.666 |
| Negative | 0,69 | 0,70 | 0,70 | 6.667 |
| Positive | 0,69 | 0,68 | 0,69 | 6.667 |
| Global | — | — | 0,65 | 20.000 |

## Requisitos de hardware

- Inferencia en CPU: el clasificador TF-IDF + Naive Bayes es completamente ejecutable en CPU, sin necesidad de GPU.
- VRAM estimada: 0 GB (no se usan aceleradores).
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo, incluido portatil de gama baja o Raspberry Pi.
- Opciones de despliegue: ejecucion directa del cuaderno Jupyter o exportacion del vectorizador y del clasificador con `joblib`/`pickle` para servir con FastAPI o Flask.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (TF-IDF + Naive Bayes) se espera latencia de milisegundos por peticion, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia conceptual de la misma tarea (analisis de sentimiento en arabe) podrian considerarse modelos como MARBERT, AraBERT o CAMeLBERT, pero los datos del repositorio no incluyen ninguna comparacion con ellos ni resultados sobre los mismos conjuntos de evaluacion.

## Limitaciones y advertencias

- Precision global moderada (65,1 %): la clase Mixed obtiene solo 0,57 de F1, lo que indica confusion frecuente con las clases polares.
- El modelo es una bolsa de palabras TF-IDF: no captura orden, contexto largo ni matices pragmaticos.
- Ejemplos publicados muestran errores claros: "الكتاب ليس سيء" (el libro no es malo) se clasifica como Negative, lo que evidencia que la proteccion de negaciones no evita falsos negativos.
- Las funciones de tratamiento de emojis estan definidas pero no activadas en el pipeline de entrenamiento, por lo que el modelo final no aprovecha esa informacion.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- No hay pesos serializados ni API de inferencia publicada; el repositorio es un cuaderno, no un modelo listo para produccion.
- El conjunto de datos no se distribuye en el repositorio, por lo que la reproducibilidad depende de disponer de `ar_reviews_100k.tsv`.
- Solo cubre arabe; no hay soporte multilingue.
- Riesgo de sesgo derivado del corpus de resenas (dominio concreto: opiniones de productos o servicios), con posible degradacion fuera de ese dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Abdullah1Hizam/First_Assignment
- No se han encontrado otros enlaces (paper, blog, demo o repositorio adicional) en la informacion proporcionada.
