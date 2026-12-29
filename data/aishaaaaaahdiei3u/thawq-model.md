# Aishaaaaaahdiei3u/thawq-model

## Resumen

Thawq (ذوق) es un clasificador binario de sentimiento para resenas de restaurantes en arabe, desarrollado por el usuario Aishaaaaaahdiei3u y publicado en Hugging Face bajo licencia MIT. Convierte una resena en dos clases: satisfecho (1) o no satisfecho (0). El pipeline declarado es `text-classification` y el unico idioma soportado es el arabe.

El modelo no es un transformer preentrenado, sino un clasificador clasico: limpieza de texto, tratamiento de la negacion (por ejemplo, «مو حلو» se convierte en «لا_حلو»), vectorizacion TF-IDF con hasta 8000 palabras y pares de palabras, y una red neuronal con una sola capa oculta de 32 neuronas. El artefacto principal es un unico `model.json` de 2,4 MB que contiene el vocabulario y los pesos.

Su relevancia radica en la eficiencia: con 2,4 MB frente a los 11,8 MB de `bert-mini-arabic`, obtiene una precision de 0,897 en 7049 resenas de prueba y se acerca al transformer en el subconjunto de restaurantes (0,879 frente a 0,872), lo que lo hace atractivo para despliegues con recursos muy limitados o inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward sobre vectorizacion TF-IDF (8000 palabras y pares de palabras), una capa oculta de 32 neuronas |
| Parametros totales | No disponible (no se informa del numero de pesos; el artefacto `model.json` ocupa 2,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre el vector TF-IDF de la resena completa, sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible (los pesos se almacenan en `model.json`; no se documentan formatos cuantizados) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | `model.json` (vocabulario y pesos de la red neuronal); no se publican safetensors ni GGUF |
| Tarea | Clasificacion de texto binaria (sentimiento de resenas de restaurantes) |
| Metricas declaradas | Accuracy y F1 |
| Dataset de entrenamiento | Aishaaaaaahdiei3u/thawq-reviews |

## Arquitectura y entrenamiento

El pipeline es secuencial: limpieza del texto, normalizacion de la negacion (el ejemplo citado en la model card es «مو حلو» convertido en «لا_حلو»), extraccion de caracteristicas mediante TF-IDF limitado a 8000 palabras y pares de palabras, y clasificacion con una red neuronal de una capa oculta de 32 neuronas que produce la etiqueta binaria 1 (satisfecho) o 0 (no satisfecho). Durante el entrenamiento se anadieron 320 frases de negacion cortas generadas por codigo; estas se incorporaron unicamente al conjunto de entrenamiento y no al de prueba.

El entrenamiento se realizo sobre el dataset `thawq-reviews`, que combina resenas de Talabat (dataset de Mendeley, Dheya Mustafa, 2025, licencia CC BY 4.0) y `RES.csv` (ElSahar y El-Beltagy, 2015), este ultimo usado solo en entrenamiento y no redistribuido porque su licencia no esta definida. Se evaluo en 7049 resenas de prueba y, en una comparacion posterior, frente a `bert-mini-arabic` entrenado en Kaggle con GPU T4 y el mismo dato, sobre 3525 resenas no vistas. En esa comparacion el modelo simple se reentreno con una particion 80/10/10, por lo que sus cifras difieren ligeramente de la tabla principal. La model card indica que se eligio el modelo simple por ser mas pequeno y rapido, con un resultado cercano en resenas de restaurantes.

## Capacidades

- Clasificacion binaria de sentimiento en resenas de restaurantes en arabe (clase 1: satisfecho; clase 0: no satisfecho).
- Manejo explicito de la negacion mediante normalizacion previa del texto.
- Clasificacion de resenas de restaurantes (subconjunto RES) y de resenas de reparto (subconjunto Talabat).
- Inferencia en Python con dependencias minimas (`numpy`), sin necesidad de framework de deep learning completo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No tiene capacidades multilingues: solo arabe.
- No tiene modo de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderacion y analisis de opiniones en plataformas de reparto: clasificar automaticamente cada resena de restaurante como positiva o negativa para priorizar incidencias de calidad; el modelo es adecuado porque su accuracy en el subconjunto Talabat es 0,902.
- Cuadro de mando de satisfaccion por restaurante: procesar el historico de resenas en lotes y agregar la proporcion de sentimiento positivo por local, aprovechando que el modelo corre en CPU con un artefacto de 2,4 MB.
- Enrutamiento de reclamaciones: enviar a un equipo de atencion al cliente solo las resenas clasificadas como negativas, reduciendo el volumen de revision manual.
- Analisis de opiniones tras cambios de menu o cierres temporales: comparar la tasa de sentimiento positivo antes y despues en resenas recogidas por fecha, dado el bajo coste por inferencia.
- Inferencia en el borde o en entornos sin GPU: el modelo se ejecuta con `numpy` y `predict.py`, util para desplegar la clasificacion dentro de un servidor pequeno o en un flujo local.
- Etiquetado previo para curar datos de entrenamiento: usar las predicciones como primera pasada de etiquetado de resenas y revisar manualmente solo las de baja confianza.
- Evaluacion academica de lineas base: servir como referencia ligera frente a transformers en estudios de sentimiento arabe, con una accuracy de 0,897 y un tamano de 2,4 MB.

## Benchmarks y rendimiento

Resultados sobre 7049 resenas de prueba:

| Metrica | Valor |
|---|---|
| Accuracy | 0,897 |
| Accuracy en resenas de restaurantes (RES) | 0,884 |
| Accuracy en resenas de reparto (Talabat) | 0,902 |
| Macro F1 | 0,889 |
| Linea base (predecir siempre la clase mayoritaria) | 0,634 |

Comparacion frente a `bert-mini-arabic` (ambos entrenados con los mismos datos, evaluados sobre 3525 resenas no vistas; el modelo simple reentrenado con particion 80/10/10):

| Prueba | Modelo simple | BERT ligero |
|---|---|---|
| Accuracy general | 0,891 | 0,900 |
| Resenas de restaurantes | 0,879 | 0,872 |
| Resenas de reparto | 0,897 | 0,912 |
| Resenas con negacion | 0,878 | 0,867 |
| Tamano del fichero | 2,4 MB | 11,8 MB |

No se publican resultados de MMLU, HumanEval ni GSM8K; el modelo solo aborda clasificacion binaria de texto en arabe.

## Requisitos de hardware

- VRAM para inferencia: no aplica en la practica; el modelo es una red de 32 neuronas sobre TF-IDF y se ejecuta en CPU con `numpy`.
- GPU recomendadas: ninguna es necesaria. En la comparativa, el entrenamiento de `bert-mini-arabic` se realizo con una GPU T4 de Kaggle, pero el modelo simple no requiere aceleracion.
- Cabe en cualquier GPU de consumo; tambien funciona sin GPU.
- Opciones de despliegue: ejecucion directa con `predict.py` y `numpy`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no se publican pesos en esos formatos.
- Latencia y throughput estimados: no disponible (no se reportan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thawq (este modelo) | `model.json` de 2,4 MB; red de 32 neuronas sobre TF-IDF | No disponible | Accuracy 0,897 en 7049 resenas; macro F1 0,889 | MIT | Hugging Face y Space publico |
| `bert-mini-arabic` (referencia de la propia model card) | 11,8 MB en la comparacion | No disponible | Accuracy general 0,900; restaurantes 0,872; negacion 0,867 | No disponible | Usado solo en la comparacion descrita |
| Otros clasificadores de sentimiento arabe basados en transformers | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico competidor con datos en la informacion disponible es `bert-mini-arabic`, con una ventaja de 0,009 en accuracy general y 0,015 en resenas de reparto, pero peor resultado en restaurantes (0,872 frente a 0,879) y en negacion (0,867 frente a 0,878), con un fichero casi cinco veces mayor.

## Limitaciones y advertencias

- Puede fallar con sarcasmo y con resenas que mezclan aspectos positivos y negativos.
- El manejo de la negacion es fragil cuando la palabra anexa aparece pocas veces en los datos (la model card cita como ejemplo «المشاوي مو طرية»).
- Cobertura limitada de dialectos poco representados en el conjunto de entrenamiento.
- Solo arabe: no procesa resenas en otros idiomas.
- La model card advierte explicitamente de que el modelo debe evaluarse en negacion, sarcasmo y variacion dialectal antes de usarse fuera de los datos de entrenamiento.
- Se anadieron 320 frases de negacion generadas por codigo solo al entrenamiento; el rendimiento en negacion del mundo real puede diferir.
- La comparacion con `bert-mini-arabic` se hizo con una particion distinta (80/10/10), por lo que los numeros del modelo simple no son directamente equiparables a la tabla principal.
- La licencia MIT permite uso comercial, pero `RES.csv` se uso en entrenamiento sin redistribuirse por tener licencia no definida; conviene revisar ese aspecto antes de usos comerciales derivados del conjunto de datos.
- La model card indica que ChatGPT ayudo a revisar la documentacion; los datos de la ficha proceden de la model card y no se han verificado de forma independiente.
- Es un modelo binario de un solo dominio (restaurantes y reparto); no es apto para clasificacion multietiqueta ni para generacion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-model
- Space de demostracion: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Dataset Talabat (Mendeley, Dheya Mustafa, 2025): https://data.mendeley.com/datasets/gpg5s6g8s7/2
- RES.csv (ElSahar y El-Beltagy, 2015): https://github.com/hadyelsahar/large-arabic-sentiment-analysis-resouces
- Pagina de perfil citada en la model card: https://huggingface.co/ChickenBroster
