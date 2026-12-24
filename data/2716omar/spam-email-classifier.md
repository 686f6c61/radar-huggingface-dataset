# 2716omar/spam-email-classifier

## Resumen

`2716omar/spam-email-classifier` es un clasificador binario de correo electrónico (spam frente a ham) publicado en Hugging Face por el usuario 2716omar (Omar Abdulfattah Qasim). No es un modelo de lenguaje neuronal: es un pipeline clásico de scikit-learn que combina vectorización TF-IDF sobre unigramas y bigramas con un clasificador Linear SVM, serializado en un fichero `joblib`. El problema que resuelve es el filtrado de correo no deseado en inglés, con un coste computacional mínimo y sin necesidad de GPU.

El autor declara una precisión (accuracy) de 0,9878 y un F1 de 0,9887 para la clase spam sobre el conjunto de test del dataset `2716omar/spam-ham-emails` (configuración `clean`), con un 20 % de los datos reservado para evaluación y un reentrenamiento final sobre las 9.834 muestras completas. El pipeline compara tres modelos (Linear SVM, regresión logística y Naive Bayes) y selecciona el SVM lineal.

Su relevancia práctica es la de una línea base reproducible y muy barata para tareas de moderación de texto: ocupa menos de 1 MB en disco (tamaño de repo 0,0 GB), se carga con `joblib` en milisegundos y no requiere infraestructura de inferencia dedicada. La versión actual corrige un problema de etiquetas invertidas que afectaba a una versión previa, según indica el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clásico de scikit-learn: TF-IDF (unigramas + bigramas, `sublinear_tf`) + Linear SVM |
| Parametros totales | No disponible (no es un modelo neuronal; el tamaño depende del vocabulario TF-IDF y de los pesos del SVM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (bolsa de n-gramas; cada documento se vectoriza de forma independiente, sin ventana de contexto) |
| Tipos de cuantizacion | No aplica (no hay pesos en coma flotante de red neuronal; el modelo se distribuye como joblib) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Joblib (`spam_classifier.joblib`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de procesamiento de lenguaje natural clásico con tres etapas. Primero, una función de limpieza (`preprocess.py` dentro del repositorio) que pasa el texto a minúsculas y elimina URLs, números, signos de puntuación y palabras vacías. Segundo, una vectorización TF-IDF con unigramas y bigramas y `sublinear_tf` activado. Tercero, un clasificador Linear SVM entrenado sobre esos vectores.

El entrenamiento se realizó sobre el dataset `2716omar/spam-ham-emails`, con una partición de 20 % reservada para test en la fase de comparación de modelos (Linear SVM: 0,9878 de accuracy y 0,9887 de F1 en spam; regresión logística: 0,9837 y 0,9849; Naive Bayes: 0,9695 y 0,9710). Elegido el SVM lineal como mejor candidato, se reentrenó sobre la totalidad de las 9.834 muestras disponibles. No se documenta número de tokens de entrenamiento (irrelevante para este tipo de pipeline), ni uso de RLHF o DPO, ni técnicas de aumento de datos. La model card señala que la primera versión se entrenó sobre datos con las etiquetas invertidas y que esta versión corrige ese fallo.

## Capacidades

- Clasificación binaria de texto en inglés: asigna cada correo a la etiqueta `spam` o `ham`.
- Aplicable a cualquier texto corto o medio en inglés (no está restringido a correo electrónico formal).
- Inferencia exclusivamente por CPU, con latencia muy baja para lotes o llamadas individuales.
- Integración directa con entornos Python mediante `joblib` y `huggingface_hub`.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modo de pensamiento extendido.
- No soporta visión, audio ni generación de texto.
- Capacidades multilingües: ninguna; solo inglés.

## Casos de uso

- Filtro de correo masivo en servidores propios: el modelo se carga con `joblib` y se invoca por cada mensaje entrante en un servidor MTA o en un servicio de enrutamiento, con coste de CPU despreciable frente a un modelo neuronal.
- Moderación de formularios de contacto y tickets de soporte: permite descartar envíos automáticos o fraudulentos antes de que entren en una cola humana, aplicando el pipeline TF-IDF + SVM sobre el texto del campo de mensaje.
- Línea base en procesos de evaluación de modelos: sirve como referencia cuantitativa (0,9878 de accuracy) frente a la que comparar clasificadores neuronales más grandes en la misma tarea.
- Clasificación de comentarios en inglés en plataformas tipo CMS o foros: el modelo permite preetiquetar grandes volúmenes de comentarios antes de una revisión humana o de un clasificador más caro.
- Automatización de pipelines de datos de correo: al ejecutarse en CPU y con un único fichero `joblib`, encaja en tareas batch (cron, Spark, Airflow) que procesen miles de mensajes por minuto.
- Prototipado académico y trabajo docente: el repositorio incluye `training.ipynb`, `preprocess.py` y `metrics.json`, lo que permite reproducir la comparativa entre Linear SVM, regresión logística y Naive Bayes desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Modelo | Accuracy | F1 (spam) |
|---|---|---|
| Linear SVM | 0,9878 | 0,9887 |
| Logistic Regression | 0,9837 | 0,9849 |
| Naive Bayes | 0,9695 | 0,9710 |

Evaluación realizada sobre el dataset `2716omar/spam-ham-emails`, configuración `clean`, con 20 % de las muestras reservadas para test. El modelo final (Linear SVM) se reentrenó después sobre las 9.834 muestras completas. No consta la métrica de precisión ni de recall por clase, ni resultados sobre porcentajes de error de falsos positivos y falsos negativos.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta íntegramente en CPU.
- GPU recomendadas: no se necesita ninguna; el SVM entrenado con TF-IDF funciona en un entorno de pocos núcleos de CPU.
- Diseño de consumo: apto para cualquier máquina, incluidos contenedores en entornos sin GPU o instancias gratuitas.
- Latencia: no disponible en la documentación; el coste se limita al cálculo del vector TF-IDF y a un producto interno con los pesos del SVM, lo que en la práctica se traduce en tiempos de orden de milisegundos por documento en hardware modesto.
- Formatos de despliegue: carga directa de `spam_classifier.joblib` con `joblib` en Python; se puede encapsular en una API (FastAPI, Flask), en un servicio de inferencia por lotes o ejecutarse desde un contenedor.
- Dependencias: `scikit-learn==1.10.0`, `joblib` y `huggingface_hub`, según indica la model card.
- Proxies alternativos: no hay conversión a GGUF ni integración en vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Rendimiento (accuracy) | Disponibilidad |
|---|---|---|---|---|---|
| 2716omar/spam-email-classifier | TF-IDF + Linear SVM (sklearn) | Inglés | Apache 2.0 | 0,9878 | Repo Hugging Face con `joblib` |
| Clasificadores de correo basados en transformers (tipo distilbert-base-uncased fine-tuned para spam) | Transformer encoder | Inglés (multilingüe en variantes) | Variable según repo | No disponible en esta ficha | Diversos repos |
| Filtros bayesianos clásicos (Naive Bayes) | Bag-of-words | Inglés | Variable | En este repo: 0,9695 | Diversas implementaciones |
| Filtros basados en reglas (bogofilter, SpamAssassin) | Heurísticos | Multilingüe parcial | Varias (GPL u otras) | No disponible | Distribuciones Linux |

No se dispone de datos verificados de modelos comparables en la misma búsqueda; la comparación se limita a lo documentado en el propio repositorio (Linear SVM frente a regresión logística y Naive Bayes).

## Limitaciones y advertencias

- Solo procesa texto en inglés; cualquier correo en otro idioma se clasificará sin base lingüística sólida.
- Los datos de entrenamiento proceden de fuentes relativamente antiguas (Enron y listas de correo, según el autor), por lo que la precisión puede caer frente a campañas de spam modernas o con técnicas de evasión.
- Las métricas se declaran en el model-index con `verified: false`; no existe una validación independiente publicada.
- La versión previa del modelo se entrenó con etiquetas invertidas; conviene asegurar que quien lo despliegue use la versión actual del repositorio.
- No existe información sobre sesgos específicos, pero al ser un clasificador binario entrenado sobre un corpus histórico, puede penalizar sistemáticamente ciertos mensajes legítimos con vocabulario asociado a spam (palabras comerciales, ofertas).
- Riesgo de alucinación no aplicable (no genera texto), pero sí de falsos positivos y falsos negativos en la clasificación; la model card no publica tasas de error por clase.
- La afirmación de la licencia Apache 2.0 permite uso comercial, pero no se detallan datos del dataset de entrenamiento más allá de su origen; conviene revisar la licencia del dataset `2716omar/spam-ham-emails` antes de uso en producción.
- No apta para el filtrado de correo en idiomas distintos del inglés ni para mensajes con contenido mayoritariamente numérico o de imagen (los números y URLs se eliminan en el preprocesamiento).

## Enlaces

- Repositorio del modelo: https://huggingface.co/2716omar/spam-email-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/2716omar/spam-ham-emails
- Notebook de limpieza del dataset: https://huggingface.co/datasets/2716omar/spam-ham-emails/blob/main/cleaning.ipynb
- Notebook de entrenamiento: https://huggingface.co/2716omar/spam-email-classifier/blob/main/training.ipynb
- Perfil del autor: https://huggingface.co/2716omar
