# moizasghar/sentiment-model

## Resumen

`sentiment-model` es un clasificador binario de sentimiento para resenas de peliculas, publicado por el usuario `moizasghar` en Hugging Face. No es un modelo de lenguaje neuronal: se trata de un pipeline clasico de procesamiento de lenguaje natural compuesto por vectorizacion TF-IDF seguida de una regresion logistica, serializado con `joblib` (formato habitual de scikit-learn). Su objetivo es determinar si una critica cinematografica tiene polaridad positiva o negativa.

El modelo se entrena sobre el dataset `moizasghar/rotten-tomatoes-course` (version v2), con 8.530 resenas, y reporta una precision de validacion de 0,7486 y una precision de test de 0,7852. El parametro de regularizacion `C` de la regresion logistica es 1,0. El autor documenta que el modelo puede reconstruirse de forma exacta ejecutando `python reproduce.py v2`, lo que sugiere un flujo de entrenamiento reproducible dentro de un curso o proyecto docente.

Su relevancia es limitada: se trata de un artefacto de aprendizaje con 0 descargas y 0 likes en el momento de la consulta, sin model card extendida, sin licencia declarada y sin metadatos de pipeline. Resulta util como referencia didactica de un flujo TF-IDF mas regresion logistica, pero no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresion logistica (pipeline scikit-learn) |
| Parametros totales | no disponible (los coeficientes dependen del vocabulario TF-IDF; no se publica el numero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de bolsa de palabras, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica a un clasificador lineal) |
| Idiomas soportados | no disponible (el dataset de origen es en ingles, pero no se declara) |
| Licencia | no disponible |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clasico de dos etapas: un vectorizador TF-IDF que transforma el texto de entrada en un vector disperso de frecuencias ponderadas, y un clasificador de regresion logistica que asigna una probabilidad a la clase positiva o negativa. No hay capas neuronales, embeddings densos preentrenados ni mecanismo de atencion. El hiperparametro `C` (inverso de la fuerza de regularizacion) esta fijado en 1,0.

El entrenamiento se realizo sobre la version v2 del dataset `moizasghar/rotten-tomatoes-course`, con 8.530 resenas de Rotten Tomatoes. No se documenta el numero de tokens, la composicion exacta del dataset, la division train/validation/test ni si se aplico algun tipo de preprocesado adicional (lematizacion, eliminacion de stopwords, n-gramas). Tampoco se menciona el uso de RLHF, DPO ni tecnicas de ajuste fino, algo esperable en un modelo de esta naturaleza. La unica innovacion destacable es la reproducibilidad: el autor indica que el modelo exacto se reconstruye con `python reproduce.py v2`.

## Capacidades

- Clasificacion binaria de sentimiento (positiva o negativa) sobre texto en ingles de resenas de peliculas.
- Inferencia rapida y de bajo coste computacional, al tratarse de un modelo lineal sobre representacion TF-IDF.
- No soporta generacion de texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas.
- No dispone de modo de razonamiento ni capacidades de vision o audio.
- No se documenta soporte de lotes, streaming ni API estandar de Hugging Face (`pipeline: no disponible`).

## Casos de uso

- Clasificacion de resenas de peliculas en un corpus propio: el modelo puede etiquetar resenas como positivas o negativas para analisis de opinion a escala, siempre que el dominio y el idioma coincidan con los del entrenamiento (ingles, critica cinematografica).
- Filtrado previo en un pipeline de analisis de sentimiento mas amplio: al ser un modelo lineal barato, puede usarse como primera etapa para descartar o priorizar textos antes de pasar a un modelo mas costoso.
- Prototipado docente de un flujo completo de NLP: vectorizacion TF-IDF, entrenamiento de regresion logistica, evaluacion en validacion y test, y serializacion con `joblib`. El script `reproduce.py v2` facilita la repeticion del experimento.
- Linea base de comparacion en experimentos academicos: sirve como referencia clasica frente a modelos neuronales o transformers para tareas de clasificacion de sentimiento en resenas.
- Analisis exploratorio de polaridad en conjuntos pequenos de resenas: con 0,7852 de precision en test, es adecuado para estudios preliminares donde no se requiere maxima exactitud.
- Demo educativa de despliegue de modelos scikit-learn: permite ilustrar como cargar un artefacto `joblib` y servirlo en una API sencilla sin infraestructura de GPU.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son:

| Metrica | Valor |
|---|---|
| Precision en validacion | 0,7486 |
| Precision en test | 0,7852 |
| Hiperparametro C | 1,0 |
| Tamano del dataset de entrenamiento | 8.530 resenas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GLUE, SST-2, etc.) en la informacion disponible. No se documenta la metrica F1, la matriz de confusion ni el equilibrio de clases del dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. Es un modelo lineal serializado con `joblib`; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica. No requiere GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: carga directa con `joblib.load` en Python y uso a traves de la API de scikit-learn; tambien puede envolverse en un servicio web (Flask, FastAPI) o integrarse en un pipeline de procesamiento por lotes. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. Al ser un modelo lineal sobre TF-IDF, la latencia por muestra es del orden de milisegundos en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `moizasghar/sentiment-model` | no disponible (lineal TF-IDF) | no aplica | 0,7852 en test (dataset propio) | no disponible | Hugging Face, 0 descargas |
| Clasificador TF-IDF + regresion logistica de scikit-learn (referencia generica) | no disponible | no aplica | variable segun dataset | BSD-3-Clause (scikit-learn) | Libreria estandar |
| Modelos de sentimiento basados en transformers (p. ej. DistilBERT ajustado en SST-2) | ~66 M | 512 tokens | habitualmente superior a 0,90 en SST-2 | variable segun modelo | Hugging Face |

La comparativa con modelos neuronales no es directa: los benchmarks no son equivalentes (el modelo evalua sobre su propio dataset de Rotten Tomatoes, no sobre SST-2) y no se dispone de resultados comparables en la informacion proporcionada. Frente a un clasificador TF-IDF generico de scikit-learn, la diferencia es el dataset de entrenamiento y la reproducibilidad documentada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero un modelo entrenado solo con resenas de Rotten Tomatoes en ingles puede heredar sesgos del corpus (vocabulario, estilo y distribucion de polaridades del dataset).
- Riesgo de alucinacion: no aplica en sentido estricto, porque no genera texto; el riesgo es de clasificacion erronea, especialmente en textos fuera de dominio o con sarcasmo e ironia.
- Limitaciones de contexto o idioma: no hay ventana de contexto (bolsa de palabras) y no se declara soporte multilingue; se espera un rendimiento pobre fuera del ingles o fuera del dominio de resenas de cine.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para produccion: 0 descargas y 0 likes, sin pipeline declarado, sin model card extendida y con un rendimiento modesto (0,7852 en test). No se recomienda su uso en produccion sin una evaluacion propia sobre el corpus objetivo.
- El tamano del repo figura como 0.0 GB, lo que puede indicar que el artefacto no esta subido o que su peso es despreciable; conviene verificar la disponibilidad real de los ficheros antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/moizasghar/sentiment-model
- Dataset de entrenamiento: https://huggingface.co/datasets/moizasghar/rotten-tomatoes-course/tree/v2
- Perfil del autor: https://huggingface.co/moizasghar
