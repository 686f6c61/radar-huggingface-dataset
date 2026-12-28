# Abdullah1Hizam/arabic-reviews-sentiment-tfidf-nb

## Resumen

`arabic-reviews-sentiment-tfidf-nb` es un clasificador de sentimiento para resenas en arabe publicado por el usuario Abdullah1Hizam en Hugging Face. A diferencia de los modelos basados en redes neuronales, es un pipeline clasico de `scikit-learn`: un vectorizador TF-IDF limitado a 10.000 caracteristicas seguido de un `MultinomialNB` (Naive Bayes multinomial). La tarea es de clasificacion multiclase en tres etiquetas: `Mixed`, `Negative` y `Positive`.

El modelo se entrena sobre dos datasets del mismo autor (`arabic-reviews-sentiment-raw` y `arabic-reviews-sentiment-cleaned`), con una particion estratificada 80/20 y `random_state=42`. El autor compara cuatro variantes de preprocesado y selecciona `cleaned_text`, que alcanza una accuracy de 0,6507 sobre 20.000 ejemplos de test. Es relevante como referencia ligera y reproducible de linea base para sentiment analysis en arabe, no como alternativa a modelos Transformer.

El repositorio ocupa 0,0 GB, no tiene descargas ni likes en el momento de la consulta, no declara licencia y se distribuye en formato `joblib` con un modulo de preprocesado (`preprocess.py`) que debe importarse para aplicar la misma limpieza de texto que en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TfidfVectorizer(max_features=10000) + MultinomialNB |
| Parametros totales | No disponible (modelo no neuronal; el estado son los pesos del vectorizador TF-IDF y las probabilidades de clase de Naive Bayes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; el clasificador opera sobre una bolsa de palabras (bag-of-words) sin ventana de contexto |
| Tipos de cuantizacion | No aplica (no hay pesos en coma flotante de red neuronal; se serializa con joblib) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | No disponible |
| Formato de pesos | joblib (`model.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal generativo sobre representacion TF-IDF: `TfidfVectorizer(max_features=10000)` transforma el texto en un vector disperso de frecuencias ponderadas y `MultinomialNB()` estima la distribucion de probabilidad de cada clase asumiendo independencia condicional entre terminos. No hay embedding contextual, ni atencion, ni mecanismo de orden de palabras.

El entrenamiento usa los datasets `arabic-reviews-sentiment-raw` y `arabic-reviews-sentiment-cleaned` con un split estratificado 80/20 y `random_state=42`. Se evaluaron cuatro representaciones de texto; la accuracy obtenida fue: `cleaned_text` 0,6507, `cleaned_text_enhanced` 0,6507, `lemmatized_text` 0,6406 y `stemmed_text` 0,6357. La seleccion se hizo directamente sobre el conjunto de test, sin validation set, tal y como reconoce el autor. El preprocesado normaliza las palabras antes de eliminar stopwords, mientras que la lista de stopwords no esta normalizada, de modo que parte de ellas permanece en el texto.

## Capacidades

- Clasificacion de texto en tres clases: `Mixed`, `Negative` y `Positive`, con salida de etiqueta y probabilidades por clase (`predict` y `predict_proba`).
- Preprocesado especifico para arabe mediante la funcion `clean_text` del modulo `preprocess.py` incluido en el repositorio.
- Inferencia sobre lotes de cadenas: el ejemplo oficial pasa una lista de textos al modelo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta generacion de texto, traduccion, codigo, matematicas, vision ni audio.
- Capacidad multilingue limitada al arabe; no declara soporte de otros idiomas.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Etiquetado rapido de resenas de hoteles, restaurantes o productos en arabe: dado un corpus de opiniones, el pipeline permite obtener tres etiquetas de sentimiento con una accuracy de referencia del 65 % y un coste de calculo minimo en CPU.
- Filtrado previo en pipelines de analitica: usar la clase `Negative` (recall 0,701, F1 0,697) como primera capa para priorizar las resenas que requieren revision humana o respuesta del equipo de atencion al cliente.
- Deteccion de resenas mixtas para enrutamiento: las resenas clasificadas como `Mixed` pueden dirigirse a un modelo mayor o a revisores humanos, aprovechando que esta es la clase mas debil del clasificador y la que mas se beneficia de un segundo analisis.
- Linea base de investigacion reproducible: el repositorio incluye dataset crudo y limpio, split estratificado con semilla fija y matriz de confusion, lo que facilita comparar nuevos modelos de sentiment analysis en arabe contra una referencia barata.
- Prototipado embebido sin GPU: al no requerir framework neuronal, el modelo se carga con `joblib.load` en entornos con CPU y poca memoria, adecuado para scripts de exploracion o notebooks.
- Analisis de tendencias por lotes: procesar miles de resenas descargadas de una tienda o plataforma y agregar la proporcion de `Positive` frente a `Negative` por periodos o categorias.

## Benchmarks y rendimiento

Resultados de test sobre 20.000 ejemplos, segun la model card:

| Clase | Precision | Recall | F1-score |
|---|---|---|---|
| Mixed | 0,568 | 0,569 | 0,569 |
| Negative | 0,692 | 0,701 | 0,697 |
| Positive | 0,693 | 0,681 | 0,687 |

Metricas globales:

| Metrica | Valor |
|---|---|
| accuracy | 0,6507 |
| precision_macro | 0,6508 |
| recall_macro | 0,6507 |
| f1_macro | 0,6507 |

Accuracy por variante de preprocesado:

| Columna | Accuracy |
|---|---|
| cleaned_text | 0,6507 |
| cleaned_text_enhanced | 0,6507 |
| lemmatized_text | 0,6406 |
| stemmed_text | 0,6357 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el modelo es un pipeline de scikit-learn con TF-IDF de 10.000 caracteristicas y no requiere GPU.
- VRAM estimada: 0 GB; el consumo es de RAM del proceso Python, no cuantificable a partir del tamano del repo (0,0 GB).
- GPU recomendadas: no aplica.
- Cabe en cualquier consumer GPU y en equipos sin GPU; no hay requisito de aceleracion.
- Opciones de despliegue: carga directa con `joblib.load` en Python, tal como muestra la model card; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un formato GGUF ni de un modelo de pesos neuronales.
- Latencia y throughput estimados: no disponibles; no se publican medidas en la model card.
- Advertencia de seguridad: `joblib.load` ejecuta codigo al deserializar, por lo que solo debe cargarse desde fuentes de confianza, como indica el propio autor.

## Comparativa con modelos similares

No disponible. La model card no compara con otros clasificadores y la informacion proporcionada no incluye alternativas de referencia con metricas equiparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-reviews-sentiment-tfidf-nb | No especificado (TF-IDF + NB) | No aplica (bag-of-words) | Accuracy 0,6507; F1 macro 0,6507 | No disponible | Hugging Face, 0 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Accuracy moderada (0,6507); la clase `Mixed` es claramente la mas debil, con precision 0,568 y F1 0,569.
- El modelo no modela el orden de las palabras, por lo que falla en negaciones, sarcasmo y construcciones dependientes de sintaxis, segun reconoce el autor.
- La seleccion del metodo de preprocesado se hizo sobre el conjunto de test, sin validation set, por lo que las metricas pueden ser ligeramente optimistas.
- Se normalizan las palabras antes de eliminar stopwords y la lista de stopwords no esta normalizada, de modo que parte de ellas permanece en el texto; el comportamiento se mantiene tal cual del proyecto original.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo ni composicion demografica del dataset.
- Riesgo de alucinacion: no aplica estrictamente al no ser un modelo generativo, pero las probabilidades de clase pueden ser incorrectas en entradas fuera de dominio.
- Idioma: solo arabe; sin datos de rendimiento en dialectos concretos ni en texto mezclado con latin.
- Licencia: no disponible, por lo que no debe asumirse uso comercial sin consultar al autor.
- Carga con `joblib.load` implica ejecucion de codigo al deserializar; solo debe hacerse desde repositorios de confianza.
- En produccion: el codigo de preprocesado debe mantenerse sincronizado con el usado en entrenamiento, importando `clean_text` desde el propio repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdullah1Hizam/arabic-reviews-sentiment-tfidf-nb
- Dataset crudo: https://huggingface.co/datasets/Abdullah1Hizam/arabic-reviews-sentiment-raw
- Dataset limpio: https://huggingface.co/datasets/Abdullah1Hizam/arabic-reviews-sentiment-cleaned
- Demo web (Spaces): https://huggingface.co/spaces/Abdullah1Hizam/arabic-reviews-sentiment-web
