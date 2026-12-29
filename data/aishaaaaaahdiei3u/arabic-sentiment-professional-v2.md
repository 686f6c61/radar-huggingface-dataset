# Aishaaaaaahdiei3u/arabic-sentiment-professional-v2

## Resumen

Arabic Sentiment Professional V2 es un clasificador de sentimiento en arabe para resenas de texto, entrenado sobre el conjunto `ar_reviews_100k.tsv` (99.999 resenas) y distribuido como un proyecto completo que incluye codigo de limpieza, preparacion de datos, entrenamiento, evaluacion y despliegue. No es una red neuronal profunda: el modelo publicado es un pipeline clasico de scikit-learn que combina vectorizacion TF-IDF a nivel de palabra y caracter con un clasificador LinearSVC, serializado en formato joblib.

El sistema resuelve una tarea de clasificacion multiclase en tres categorias: positiva, mixta y negativa. Su relevancia practica radica en que ofrece una linea base reproducible y ligera (0,2 GB de repositorio) para procesar resenas en arabe sin requerir GPU, junto con particiones de datos sin fuga y metricas verificadas en un conjunto de test de 14.997 ejemplos. El autor mantiene ademas la variante basada en BERT (MARBERT/AraBERT) en un repositorio separado.

El modelo se publica bajo licencia MIT, con soporte exclusivo para arabe y pipeline de `text-classification`. El proyecto incluye aplicacion Gradio y pruebas automaticas con pytest, lo que facilita su evaluacion rapida y su integracion como componente de linea base frente a modelos transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (palabra + caracter) con clasificador LinearSVC de scikit-learn |
| Parametros totales | No disponible (modelo no neuronal; pesos y vocabulario en joblib) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (bag-of-n-grams sin ventana de contexto fija) |
| Tipos de cuantizacion | No aplica (formato joblib; no se ofrecen pesos GGUF, safetensors ni cuantizados) |
| Idiomas soportados | Arabe (ar) |
| Licencia | MIT |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El pipeline combina dos representaciones TF-IDF, a nivel de palabra y a nivel de caracter, sobre texto preprocesado con un modulo de limpieza arabe conservadora que normaliza Unicode, elimina diacriticos (tashkil) y tatwil, unifica variantes de hamza y retira enlaces. Sobre esas caracteristicas se entrena un LinearSVC para separar las tres clases (positivo, mixto, negativo). El proyecto incluye tambien scripts de entrenamiento de MARBERT y AraBERT sobre las mismas particiones, aunque el peso publicado en este repositorio corresponde al modelo lineal.

Los datos provienen de `ar_reviews_100k.tsv` (99.999 resenas) y se dividen con una semilla fija de 42 y un esquema sin fuga de informacion entre train, validation y test. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo coherente con un clasificador supervisado clasico. El conjunto de test empleado para las metricas contiene 14.997 ejemplos.

## Capacidades

- Clasificacion de texto en arabe en tres categorias: positiva, mixta y negativa.
- Procesamiento de resenas y opiniones de texto libre en arabe estandar.
- Preprocesamiento integrado de texto arabe (normalizacion Unicode, diacriticos, tatwil, hamzas y enlaces).
- Inferencia por linea de comandos mediante `deployment/inference.py`.
- Interfaz web ligera con Gradio (`app.py`) para pruebas interactivas.
- Evaluacion y analisis de errores incluidos en el repositorio.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, vision ni audio.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Analisis de opiniones de comercio electronico: clasificar resenas de producto en arabe en positivas, mixtas y negativas para calcular puntuaciones agregadas por articulo, con inferencia en CPU y latencia baja al no requerir GPU.
- Monitorizacion de reputacion en redes sociales: procesar en lote menciones y comentarios en arabe y separar senales negativas criticas de las mixtas, usando el modelo como filtro de primera pasada antes de revision humana.
- Moderacion previa de resenas: detectar automaticamente resenas negativas o mixtas en plataformas de contenidos para priorizar las que requieren atencion del equipo de soporte.
- Linea base en proyectos de investigacion: servir como referencia reproducible (accuracy 0,6644, macro-F1 0,6633) al comparar modelos transformer como MARBERT o AraBERT sobre el mismo conjunto de datos.
- Clasificacion de encuestas abiertas: etiquetar respuestas de texto libre en arabe de cuestionarios de satisfaccion y agregar los resultados por segmento o region.
- Despliegue embebido en servicios internos: integrar el pipeline joblib en una API o en un proceso batch de un servidor sin GPU, dado que el repositorio completo ocupa aproximadamente 0,2 GB y las dependencias son de scikit-learn.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test (14.997 ejemplos):

| Modelo | Accuracy | Macro-F1 | F1 clase Mixed | F1 clases Positive/Negative |
|---|---|---|---|---|
| TF-IDF + LinearSVC (este repositorio) | 0,6644 | 0,6633 | ~0,5647 | ~0,71 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con los modelos transformer del proyecto en este repositorio.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un pipeline TF-IDF + LinearSVC serializado en joblib, por lo que no requiere GPU.
- VRAM estimada: 0 GB; el consumo de memoria es el del proceso de scikit-learn y el vocabulario cargado.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente.
- GPU de consumo: no aplica; el modelo cabe en cualquier equipo, incluidos portatiles sin GPU.
- Opciones de despliegue: script `deployment/inference.py`, aplicacion Gradio `deployment/app.py`, integracion directa en Python con scikit-learn o como servicio batch.
- Latencia y throughput: no disponible en la informacion proporcionada; por la naturaleza del pipeline (TF-IDF + SVM lineal), se espera una latencia muy baja, pero no se publican mediciones.
- Entrenamiento: el script `models/train_ml.py` puede ejecutarse en CPU; el entrenamiento de MARBERT/AraBERT mencionado en el proyecto requeriria GPU, aunque no se documentan requisitos concretos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Arabic Sentiment Professional V2 | TF-IDF + LinearSVC | No disponible (no neuronal) | No aplica | Accuracy 0,6644 / macro-F1 0,6633 | MIT | Hugging Face (este repositorio) |
| Arabic Sentiment BERT (Aishaaaaaahdiei3u/arabic-sentiment-bert) | BERT (MARBERT/AraBERT) | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (repositorio separado del mismo autor) |
| Modelos basados en MARBERT/AraBERT | Transformer | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Referenciados en el proyecto, sin metricas publicadas aqui |

## Limitaciones y advertencias

- El propio autor advierte que deben evaluarse la negacion, el sarcasmo y la variacion dialectal antes de usar el modelo fuera de los datos de entrenamiento.
- La clase mixta es claramente la mas dificil (F1 aproximado de 0,5647 frente a ~0,71 en positiva y negativa), lo que implica un riesgo alto de confusion en resenas con sentimiento ambiguo o contradictorio.
- Al ser un modelo TF-IDF sin contexto secuencial, pierde informacion de orden de palabras y puede fallar en negaciones y construcciones complejas.
- El rendimiento global (accuracy 0,6644) es moderado; para produccion con requisitos altos se recomienda comparar con los modelos transformer del mismo proyecto.
- Soporte exclusivo de arabe: no se garantiza comportamiento en otros idiomas ni en mezclas de idiomas.
- No se dispone de informacion sobre sesgos demograficos o de dominio en los datos de entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor recomienda validar el modelo en el dominio concreto antes de desplegarlo.
- El repositorio ocupa 0,2 GB porque incluye codigo, datos y artefactos completos; para despliegue en produccion solo seria necesario el artefacto joblib y las dependencias de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-professional-v2
- Repositorio del modelo BERT del mismo autor: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert
- Conjunto de datos citado en la model card: `ar_reviews_100k.tsv` (incluido en `data/raw/` del repositorio)
