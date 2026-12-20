# Mohamed-almansop/multisource-news-classification-traditional-ml-model

## Resumen

El modelo `multisource-news-classification-traditional-ml-model`, publicado por el usuario Mohamed-almansop, es un clasificador de texto en ingles para articulos de noticias construido con tecnicas de machine learning tradicional, no con redes neuronales. Concretamente, es un pipeline de Scikit-learn que combina un vectorizador TF-IDF (unigramas y bigramas, eliminacion de stop-words en ingles) con un clasificador LinearSVC. Clasifica cada noticia en una de cinco categorias: BUSINESS, POLITICS, SPORTS, TECH y WORLD NEWS.

El modelo se entreno sobre 179.396 registros procedentes de cuatro fuentes (AG News, HuffPost, my_ai2 y Tech News), con un vocabulario TF-IDF de 2.036.277 terminos. Su relevancia practica radica en que ofrece un baseline ligero, rapido y de bajo coste computacional para tareas de enrutado o etiquetado de noticias, sin necesidad de GPU ni de infraestructura de inferencia de modelos generativos. Es un artefacto de 0,1 GB en formato joblib, con licencia Apache 2.0.

Al tratarse de un modelo tradicional y no de un modelo de lenguaje, no dispone de ventana de contexto, parametros en el sentido de un transformer, ni capacidades generativas: recibe una cadena de texto y devuelve una etiqueta de categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Scikit-learn: TfidfVectorizer + LinearSVC (no es un transformer) |
| Parametros totales | No disponible (modelo lineal; el peso principal corresponde al vocabulario TF-IDF de 2.036.277 terminos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de documento completo; sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en joblib; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (`final_text_clf_svm.joblib`) |
| Tarea | Clasificacion de texto (pipeline `text-classification`) |
| Numero de clases | 5 (BUSINESS, POLITICS, SPORTS, TECH, WORLD NEWS) |
| Tamano del repositorio | 0,1 GB |
| Libreria | scikit-learn |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos etapas de Scikit-learn. La primera etapa es un `TfidfVectorizer` configurado con `lowercase=True`, `token_pattern=[a-zA-Z0-9]+`, `stop_words=english` y `ngram_range=(1, 2)`; los parametros `min_df` y `max_df` quedan en sus valores por defecto (1 y 1.0). La segunda etapa es un `LinearSVC` con `C=1.0` (valor por defecto). El flujo de prediccion es: texto de entrada, vectorizacion TF-IDF, LinearSVC y categoria predicha.

El entrenamiento se realizo sobre 179.396 muestras procedentes de cuatro fuentes (AG News, HuffPost, my_ai2 y Tech News). El dataset paso por preprocesamiento, armonizacion de categorias, eliminacion de duplicados y validacion de calidad. El artefacto final se reentreno sobre el conjunto completo de 179.396 registros usando la misma configuracion de pipeline seleccionada durante el desarrollo. No se documenta uso de tecnicas como RLHF, DPO ni aumentado de datos; al ser un modelo lineal, no hay innovaciones de decodificacion ni mecanismos de atencion.

## Capacidades

- Clasificacion de articulos de noticias en ingles en cinco categorias fijas: BUSINESS, POLITICS, SPORTS, TECH y WORLD NEWS.
- Procesamiento de texto en bruto: el pipeline acepta cadenas de texto sin necesidad de preprocesado manual por parte del usuario.
- Extraccion de caracteristicas mediante TF-IDF con unigramas y bigramas y eliminacion de stop-words en ingles.
- Inferencia en CPU con coste computacional muy bajo, adecuada para volumen alto de documentos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No tiene capacidades de vision, audio ni generacion de texto.
- Capacidad multilingue limitada al ingles; no se documenta soporte para otros idiomas.

## Casos de uso

- Enrutado de noticias en un agregador: el modelo recibe el cuerpo o el titular de cada articulo y devuelve una de las cinco categorias, permitiendo asignar automaticamente cada noticia a la seccion correspondiente en un CMS o feed. Su coste en CPU y su velocidad lo hacen apto para procesar lotes grandes sin GPU.
- Moderacion y organizacion de contenido en plataformas de noticias: clasificar articulos entrantes antes de la revision humana para priorizar la cola de moderacion por seccion (por ejemplo, separar TECH de WORLD NEWS).
- Analisis de tendencias por categoria: procesar un corpus historico de noticias y contar la distribucion de categorias por periodo para estudios de medios o cuadros de mando editoriales.
- Etiquetado previo para entrenamiento de modelos mayores: usar el clasificador como etiquetador debil o de bajo coste sobre grandes volumenes de texto antes de entrenar un modelo supervisado mas complejo.
- Filtrado de fuentes en pipelines de datos: al integrar noticias de multiples fuentes (como las cuatro del dataset: AG News, HuffPost, my_ai2 y Tech News), el modelo permite normalizar la categoria de cada registro a un esquema comun de cinco clases.
- Clasificacion en entornos con recursos limitados: despliegue en contenedores pequenos o funciones serverless donde no es viable cargar un transformer, gracias a que el artefacto joblib ocupa 0,1 GB y la inferencia se ejecuta en CPU.
- Prototipado rapido de productos de noticias: validar un flujo de clasificacion editorial en horas con `pip install scikit-learn joblib huggingface_hub`, sin infraestructura de GPU.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la evaluacion del pipeline de desarrollo sobre un conjunto de test externo de 468 registros, no al artefacto final reentrenado sobre el dataset completo.

| Metrica | Valor |
|---|---:|
| Accuracy | 87,18 % |
| Macro Precision | 86,11 % |
| Macro Recall | 87,23 % |
| Macro F1-Score | 86,43 % |
| Weighted F1-Score | 87,23 % |

| Categoria | Precision | Recall | F1-Score | Support |
|---|---:|---:|---:|---:|
| BUSINESS | 84,96 % | 88,89 % | 86,88 % | 108 |
| POLITICS | 80,00 % | 96,00 % | 87,27 % | 75 |
| SPORTS | 97,56 % | 94,12 % | 95,81 % | 85 |
| TECH | 73,77 % | 75,00 % | 74,38 % | 60 |
| WORLD NEWS | 94,26 % | 82,14 % | 87,79 % | 140 |

Observaciones del autor: SPORTS obtiene el F1 mas alto (95,81 %) y TECH el mas bajo (74,38 %); WORLD NEWS concentra el mayor numero de predicciones incorrectas. Una auditoria de solapamiento entre el dataset externo (468 registros) y el interno (179.396 registros) no detecto textos identicos tras el preprocesado (0 coincidencias, 0,00 %), aunque el autor advierte que esta comprobacion no garantiza independencia estadistica ni descarta similitud semantica.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer: si, incluidos portatiles y entornos serverless, dado el tamano del artefacto (0,1 GB) y la naturaleza lineal del clasificador.
- Opciones de despliegue: carga directa con `joblib.load` en Python; integrable en cualquier servicio que ejecute Scikit-learn (Flask, FastAPI, scripts batch). No aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por la naturaleza de TF-IDF + LinearSVC, se espera inferencia en milisegundos por documento en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (TF-IDF + LinearSVC) | Clasificador lineal tradicional | No aplica (vocabulario TF-IDF de 2.036.277 terminos) | No aplica | Accuracy 87,18 % en test externo de 468 registros | Apache 2.0 | Hugging Face, formato joblib |
| Modelos de clasificacion basados en transformers (p. ej. BERT fine-tuned para noticias) | Transformer encoder | Cientos de millones (tipico) | 512 tokens (tipico) | No disponible en esta ficha | Variable segun modelo | Hugging Face |
| Clasificadores Naive Bayes o regresion logistica sobre TF-IDF | Clasificador lineal tradicional | No aplica | No aplica | No disponible en esta ficha | Variable | Diversas librerias |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente.
- El esquema de clases es fijo (cinco categorias); no admite categorias nuevas sin reentrenamiento.
- El rendimiento es desigual por clase: TECH presenta un F1 de 74,38 %, notablemente inferior al de SPORTS (95,81 %), lo que puede sesgar aplicaciones centradas en tecnologia.
- Las metricas publicadas corresponden al pipeline de desarrollo evaluado sobre 468 registros, no al artefacto final reentrenado sobre los 179.396 registros; deben interpretarse como estimaciones de desarrollo y no como evaluacion directa del modelo guardado.
- La auditoria de solapamiento solo comprueba coincidencias exactas de texto tras el preprocesado; no descarta similitud semantica ni garantiza independencia estadistica entre conjuntos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en textos ambiguos o de frontera entre categorias (por ejemplo, noticias de tecnologia con componente politica o economica).
- No se documentan sesgos especificos, pero al entrenarse con cuatro fuentes concretas (AG News, HuffPost, my_ai2, Tech News) el modelo puede reflejar el sesgo editorial y de dominio de esas fuentes.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones de las fuentes originales del dataset si se redistribuye.
- El modelo no genera texto ni razona; no debe usarse para tareas distintas de la clasificacion de noticias en las cinco categorias definidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohamed-almansop/multisource-news-classification-traditional-ml-model
- Dataset asociado: https://huggingface.co/datasets/Mohamed-almansop/multisource-news-classification-traditional-ml
- Perfil del autor: https://huggingface.co/Mohamed-almansop
