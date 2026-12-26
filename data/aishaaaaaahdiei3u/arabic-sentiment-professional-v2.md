# Aishaaaaaahdiei3u/arabic-sentiment-professional-v2

## Resumen

Arabic Sentiment Professional V2 es un proyecto completo de clasificación de sentimiento en arabe publicado por el usuario Aishaaaaaahdiei3u en Hugging Face. No es un modelo de lenguaje generativo, sino un clasificador de texto (pipeline `text-classification`) que asigna a cada resena en arabe una de tres etiquetas: positiva, mixta o negativa. El modelo entrenado que se distribuye en el repositorio es un clasico lineal LinearSVC sobre caracteristicas TF-IDF de palabras y caracteres, empaquetado en formato `joblib` (scikit-learn), acompanado de todo el codigo del proyecto: limpieza, preparacion de datos, entrenamiento, evaluacion, despliegue con Gradio y pruebas.

El proyecto parte del corpus `ar_reviews_100k.tsv` (99.999 resenas) y reporta en su model card un rendimiento verificado en test de Accuracy = 0.6644 y Macro-F1 = 0.6633 sobre 14.997 ejemplos. La clase mas dificil es `Mixed`, con F1 aproximado de 0.5647, frente a F1 aproximado de 0.71 para `Positive` y `Negative`. Es relevante ahora como referencia reproducible y ligera (repo de 0.2 GB) para tareas de analisis de opiniones en arabe con recursos limitados, y como ejemplo de estructura de proyecto de NLP de extremo a extremo con licencia MIT.

El repositorio incluye scripts para entrenar alternativas basadas en transformers (MARBERT y AraBERT) sobre los mismos splits, aunque el modelo comparativo BERT se distribuye en otro repositorio separado (`Aishaaaaaahdiei3u/arabic-sentiment-bert`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal LinearSVC sobre TF-IDF de palabras y caracteres (scikit-learn) |
| Parametros totales | No disponible (modelo basado en vocabulario TF-IDF y vector de pesos por clase) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es una ventana de contexto; se procesa texto completo mediante bolsa de n-gramas con truncado no especificado) |
| Tipos de cuantizacion | No aplica (formato `joblib`, no cuantizable como pesos neuronales) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | `joblib` (scikit-learn) |

## Arquitectura y entrenamiento

El modelo distribuido es un pipeline classico de procesamiento de lenguaje natural: transformacion TF-IDF combinando n-gramas de palabras y de caracteres, seguida de un clasificador lineal Support Vector Classifier (`LinearSVC`) de scikit-learn. Antes de la vectorizacion se aplica un modulo de limpieza conservadora en arabe (`src/cleaning.py`) que normaliza Unicode, elimina diacriticos (tashkeel) y alargamientos (tatweel), normaliza hamzas y limpia enlaces.

Los datos de entrenamiento proceden del corpus `ar_reviews_100k.tsv` con 99.999 resenas. El proyecto prepara splits train/validation/test con una semilla fija de 42 y sin fuga de datos; el conjunto de test contiene 14.997 ejemplos. La model card tambien documenta scripts para entrenar MARBERT y AraBERT sobre esos mismos splits (`models/train_transformer.py`), pero los resultados publicados y verificados corresponden al clasificador lineal. No se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias (no aplica a un clasificador de este tipo).

## Capacidades

- Clasificacion de texto en arabe en tres categorias: `Positive`, `Mixed` y `Negative`.
- Analisis de resenas de productos o servicios en arabe estandar y dialectal moderado, segun el corpus de origen.
- Preprocesamiento especifico de arabe incluido en el repositorio (normalizacion Unicode, tashkeel, tatweel, hamzas, URLs).
- Inferencia por linea de comandos mediante `deployment/inference.py` y aplicacion demo en Gradio (`app.py`).
- Evaluacion reproducible con comparacion de modelos y analisis de errores (`evaluation/`).
- Pruebas automatizadas con pytest (`tests/`).
- Notebook en arabe preparado para Google Colab.
- No ofrece generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: es un clasificador supervisado de una sola etiqueta por texto.
- Soporte multilingue limitado al arabe (`ar`).

## Casos de uso

- Analisis de resenas de comercio electronico: clasificar opiniones de usuarios en arabe en `Positive`, `Mixed` o `Negative` para alimentar paneles de satisfaccion y alertas por producto, dado que el modelo ha sido entrenado sobre un corpus de resenas.
- Moderacion de comentarios y redes sociales: filtrar o priorizar mensajes negativos de clientes en arabe para atencion temprana del equipo de soporte.
- Volcado y monitorizacion de encuestas de satisfaccion (NPS) en arabe: agregar respuestas abiertas mediante TF-IDF + LinearSVC por su bajo coste computacional en entornos sin GPU.
- Investigacion academica y docencia de NLP en arabe: el proyecto ofrece particiones sin fuga, semilla fija, scripts de entrenamiento y pruebas, lo que facilita replicar resultados y comparar con MARBERT o AraBERT.
- Clasificacion inicial en pipelines de triaje antes de modelos mas caros: usar el clasificador lineal como primera capa para descartar textos poco informativos y reservar los modelos transformer para los casos dudosos (especialmente la clase `Mixed`).
- Demostraciones y prototipado rapido con Gradio: el repositorio incluye `deployment/app.py` y `deployment/inference.py` para validar el modelo con textos de ejemplo sin infraestructura GPU.
- Integracion en aplicaciones de bajo consumo hardware: al ser un modelo scikit-learn serializado en `joblib`, puede desplegarse en una CPU dentro de un servicio HTTP ligero.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test de 14.997 ejemplos:

| Modelo | Accuracy | Macro-F1 | F1 Positive (aprox.) | F1 Negative (aprox.) | F1 Mixed (aprox.) |
|---|---|---|---|---|---|
| TF-IDF (word + char) + LinearSVC | 0.6644 | 0.6633 | ~0.71 | ~0.71 | ~0.5647 |
| MARBERT / AraBERT (scripts incluidos) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; estos benchmarks no son aplicables a un clasificador de sentimiento.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el modelo es un `joblib` de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria. Los scripts de entrenamiento de MARBERT y AraBERT (no evaluados en la informacion disponible) requeririan GPU, pero el modelo distribuido no.
- Cabe en cualquier equipo consumidor: ordenador portatil o servidor sin GPU.
- Opciones de despliegue: `deployment/inference.py` (CLI) y `deployment/app.py` (Gradio); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son aplicables al formato `joblib`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el tamano del repositorio es de 0.2 GB, lo que sugiere un artefacto TF-IDF manejable en memoria.
- Tamanos de vocabulario, dimension de caracteristicas y consumo de RAM exactos: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en este dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Arabic Sentiment Professional V2 (TF-IDF + LinearSVC) | Clasificador lineal clasico | No disponible (bolsa de n-gramas) | No disponible | Accuracy 0.6644, Macro-F1 0.6633 | MIT | Repositorio HF completo |
| MARBERT (script de entrenamiento incluido) | Transformer BERT para arabe | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Requiere entrenamiento por el usuario |
| AraBERT (script de entrenamiento incluido) | Transformer BERT para arabe | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Requiere entrenamiento por el usuario |
| Arabic Sentiment BERT de la misma autora (`Aishaaaaaahdiei3u/arabic-sentiment-bert`) | Transformer BERT entrenado | No disponible | No disponible | No disponible | No disponible en la informacion | Repositorio separado en HF |

No se dispone de resultados numericos de los modelos transformer en esta ficha, por lo que la comparativa cuantitativa se limita al clasificador lineal.

## Limitaciones y advertencias

- El rendimiento es moderado: Accuracy 0.6644 y Macro-F1 0.6633, insuficiente para usos criticos sin revision humana.
- La clase `Mixed` es la mas debil (F1 aproximado de 0.5647), por lo que los textos con opiniones contradictorias se clasificaran peor.
- Sesgos conocidos: no se documenta analisis de sesgos en la informacion proporcionada; el modelo hereda los sesgos del corpus `ar_reviews_100k.tsv`.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en textos fuera de dominio o dialectos alejados de los datos de entrenamiento.
- Limitaciones de idioma: solo arabe (`ar`); el texto en otros idiomas o transliterado no esta soportado.
- Limitaciones de contexto: TF-IDF con truncado interno no documentado; textos muy largos pueden perder informacion.
- Restricciones de licencia: MIT, uso comercial permitido con atribucion y conservando el aviso de licencia y copyright.
- El repositorio llama "modelo" a una arquitectura clasica; no esperar capacidades de razonamiento, generacion, tool calling ni agentes.
- Los modelos BERT mencionados (MARBERT/AraBERT) no se han entrenado ni evaluado en el material proporcionado; no confundir con el clasificador LinearSVC.
- El repositorio pesa 0.2 GB, por lo que hay que prever espacio en disco al descargarlo completo, incluidos datos y artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-professional-v2
- Repositorio BERT separado citado en la model card: `Aishaaaaaahdiei3u/arabic-sentiment-bert` (no se proporciona URL directa en la informacion disponible)
- Resultado de busqueda web no relacionado con el modelo: https://en.wikipedia.org/wiki/Dubai_chocolate (se menciona solo como referencia de la busqueda; no aporta informacion sobre el modelo)
