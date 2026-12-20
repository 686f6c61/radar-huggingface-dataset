# MMohamedAlZawqari/arabic-news-classifier

## Resumen

`arabic-news-classifier` es un clasificador de texto para titulares de noticias en arabe, desarrollado por el usuario de Hugging Face MMohamedAlZawqari. No es un modelo de lenguaje neuronal: se trata de un pipeline clasico de scikit-learn que combina un vectorizador TF-IDF con estimadores lineales (LogisticRegression, LinearSVC y MultinomialNB) serializados en un fichero `model.joblib` mediante joblib. El objetivo es asignar cada titular a una de cuatro categorias: Sports, Tech, Finance y Politics.

El modelo se entreno con un corpus muy reducido de 120 titulares (30 por categoria), lo que lo convierte en una pieza de demostracion o prueba de concepto mas que en un sistema listo para produccion. Su relevancia practica es limitada, pero resulta util como ejemplo minimo y reproducible de un flujo completo de NLP en arabe: limpieza de texto, vectorizacion TF-IDF con n-gramas (1,2) y `sublinear_tf=True`, comparacion de clasificadores y despliegue mediante un Space de Gradio y un cuaderno de Colab.

La licencia es MIT y el unico idioma declarado es el arabe. El repositorio ocupa 0.0 GB (los pesos son un unico `.joblib` de tamano minimo), y en el momento de la consulta registra 0 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TfidfVectorizer (ngram_range=(1, 2), sublinear_tf=True) + clasificador lineal (LogisticRegression, LinearSVC o MultinomialNB) |
| Parametros totales | No disponible (no es una red neuronal; el numero de coeficientes depende del vocabulario TF-IDF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificacion por titular; sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica (pesos serializados en joblib, sin cuantizacion) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | joblib (`model.joblib`) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo neuronal: es un pipeline de aprendizaje automatico clasico de scikit-learn. El texto se normaliza mediante una funcion `clean_arabic_text` que elimina diacriticos (`\u0617-\u061A`, `\u064B-\u0652`), la tatweel (`\u0640`), normaliza alef (`إأآا` a `ا`), convierte `ى` en `ي` y `ة` en `ه`, elimina puntuacion y digitos, y filtra una lista corta de stopwords arabas. Despues se vectoriza con TF-IDF de n-gramas 1-2 y `sublinear_tf=True`.

El entrenamiento se realizo sobre 120 titulares de noticias arabes, 30 por cada una de las cuatro clases (Sports, Tech, Finance, Politics). El autor compara tres estimadores dentro del pipeline: LogisticRegression, LinearSVC y MultinomialNB. No se documenta en la informacion disponible cual de ellos quedo finalmente serializado en `model.joblib`, ni se detallan hiperparametros adicionales, validacion cruzada, metricas de evaluacion (accuracy, F1) ni procedimiento de particion train/test. No hay datos de RLHF, DPO ni tecnicas de ajuste modernas, porque no aplica a este tipo de modelo.

## Capacidades

- Clasificacion de texto en arabe: asigna un titular a una de cuatro categorias (Sports, Tech, Finance, Politics).
- Normalizacion de texto arabe: la funcion de limpieza incluida en la model card elimina diacriticos, tatweel, puntuacion y stopwords.
- Inferencia ligera: el modelo es un `.joblib` pequeno que se carga con `joblib.load` y se ejecuta en CPU sin GPU.
- Integracion con Gradio: la model card proporciona una interfaz de demostracion lista para lanzar con `gr.Interface`.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: no son capacidades de un clasificador TF-IDF.
- Sin capacidades multilingues: solo arabe.

## Casos de uso

- Clasificacion de titulares en un agregador de noticias: el modelo recibe un titular en arabe, lo normaliza con `clean_arabic_text` y devuelve una de las cuatro etiquetas para enrutarlo a la seccion correspondiente (deportes, tecnologia, economia o politica).
- Prototipado rapido de un pipeline de NLP en arabe: sirve como plantilla reproducible (cuaderno de Colab incluido) para que desarrolladores e investigadores monten un flujo TF-IDF + clasificador lineal en minutos.
- Filtrado previo en un sistema de recomendacion de contenido: como primera etapa de bajo coste en CPU para descartar o etiquetar titulares antes de pasarlos a un modelo mas grande.
- Demostracion educativa en un curso de machine learning: el repositorio incluye la comparacion de tres clasificadores (LogisticRegression, LinearSVC, MultinomialNB) sobre el mismo pipeline, util para ilustrar el flujo completo de entrenamiento y despliegue.
- Etiquetado asistido de pequenos lotes de titulares: para generar etiquetas iniciales en un corpus nuevo que luego se revise manualmente antes de entrenar un modelo mayor.
- Interfaz de prueba de concepto en un Space de Gradio: el autor publica un Space (`arabic-news-classifier-space`) que expone la prediccion via navegador, util para validar la idea con usuarios no tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se compararon LogisticRegression, LinearSVC y MultinomialNB, pero no incluye metricas (accuracy, F1, matriz de confusion) ni datos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo de scikit-learn sobre CPU; no requiere GPU).
- GPU recomendadas: no aplica; el modelo se ejecuta en CPU.
- Cabe en cualquier equipo: el repositorio ocupa 0.0 GB y el fichero `model.joblib` es de tamano minimo.
- Opciones de despliegue: carga directa con `joblib.load` en Python, integracion en un pipeline de scikit-learn, o exposicion mediante Gradio (`gr.Interface`) como en el Space del autor. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser un pipeline TF-IDF + clasificador lineal sobre CPU, la inferencia es de milisegundos por titular, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MMohamedAlZawqari/arabic-news-classifier | TF-IDF + clasificador lineal (scikit-learn) | No disponible (depende del vocabulario) | No aplica | Arabe | MIT | Hugging Face (0 descargas, 1 like) |
| MMohamedAlZawqari/arabic-sentiment-camel-nb | Naive Bayes para analisis de sentimiento en arabe (proyecto hermano del mismo autor) | No disponible | No aplica | Arabe | No disponible en la informacion | Hugging Face |
| Modelos de clasificacion de texto arabe basados en transformers (p. ej. AraBERT) | Transformer encoder | No disponible en la informacion | No disponible en la informacion | Arabe | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas; la tabla anterior solo refleja lo documentado.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido: 120 titulares (30 por clase). El modelo tiene alta probabilidad de sobreajuste y de generalizar mal a titulares fuera del estilo de los ejemplos de entrenamiento.
- Solo cuatro clases y solo titulares: no esta disenado para cuerpos de texto largos ni para categorias distintas de Sports, Tech, Finance y Politics.
- Riesgo de clasificacion erronea elevado en titulares ambiguos, con jerga, dialectos arabes o errores ortograficos no cubiertos por la normalizacion.
- La normalizacion de texto es agresiva (elimina digitos, diacriticos y puntuacion, y unifica alef/ya/ta marbuta), lo que puede perder informacion discriminativa en algunos casos.
- No se documenta cual de los tres clasificadores (LogisticRegression, LinearSVC, MultinomialNB) esta serializado en `model.joblib`, ni sus hiperparametros.
- No hay metricas de evaluacion publicadas, por lo que no es posible estimar su rendimiento real.
- El Space de demostracion puede devolver errores 403 o detenerse por la cuota gratuita `cpu-basic`; la model card sugiere ejecutarlo desde Colab como alternativa.
- Licencia MIT: permite uso comercial, pero el modelo es una prueba de concepto y no deberia desplegarse en produccion sin reentrenamiento y validacion con datos representativos.
- Sesgos: al provenir de un corpus pequeno y no documentado en cuanto a fuentes, el modelo puede reflejar sesgos de los titulares de entrenamiento; no se ha realizado ninguna auditoria de sesgo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MMohamedAlZawqari/arabic-news-classifier
- Space de demostracion: https://huggingface.co/spaces/MMohamedAlZawqari/arabic-news-classifier-space
- Cuaderno de entrenamiento y subida: https://huggingface.co/MMohamedAlZawqari/arabic-news-classifier/blob/main/arabic_news_classifier_2.ipynb
- Proyecto hermano (analisis de sentimiento en arabe): https://huggingface.co/MMohamedAlZawqari/arabic-sentiment-camel-nb
