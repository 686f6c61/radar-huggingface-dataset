# MMohamedAlZawqari/arabic-news-classifier

## Resumen

`MMohamedAlZawqari/arabic-news-classifier` es un clasificador de texto en arabe para categorizar noticias por tematica, publicado por el usuario MMohamedAlZawqari en Hugging Face el 20 de diciembre de 2026. No es un modelo generativo: se trata de un pipeline clasico de aprendizaje automatico serializado con `joblib`, cuyo mejor componente es una regresion logistica entrenada sobre el dataset propio `MMohamedAlZawqari/arabic-news-120`.

El modelo resuelve una tarea acotada de clasificacion supervisada: asignar una etiqueta tematica a titulos o textos de noticias en arabe. Su relevancia es limitada y practica: sirve como linea base reproducible y ligera (repo de 0.0 GB, sin GPU) para experimentos de NLP en arabe, y como ejemplo de extremo a extremo que incluye dataset y Space de demostracion.

Los datos disponibles son escasos: la model card solo declara el algoritmo ganador, dos metricas (accuracy 0.5417 y macro-F1 0.5318) y los enlaces a dataset y demo. No se documentan arquitectura interna, vocabulario, numero de clases, tamano del conjunto de entrenamiento ni hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica clasica (no red neuronal; pipeline serializado con joblib) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de bolsa de caracteristicas/palabras, sin ventana declarada) |
| Tipos de cuantizacion | No aplica; no se distribuyen pesos en formatos cuantizables |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | `joblib` (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

La model card indica unicamente que el mejor modelo es `LogisticRegression`, con accuracy 0.5417 y macro-F1 0.5318. No se especifica la representacion de entrada (por ejemplo, TF-IDF o bolsa de palabras), el preprocesado aplicado al texto arabe (normalizacion, eliminacion de diacriticos, stemming), ni la regularizacion o el esquema de validacion empleado. Tampoco se indica si existe un pipeline con vectorizador y clasificador concatenados en el objeto `joblib`.

El entrenamiento se realizo sobre el dataset enlazado `MMohamedAlZawqari/arabic-news-120`, de autoria del mismo usuario. No se publican el numero de ejemplos, el numero de clases tematicas, la distribucion por clase ni si hubo ajuste de hiperparametros o tecnicas de balanceo. No se reporta uso de RLHF, DPO ni ningun metodo de alineacion, lo cual es coherente con un modelo discriminativo clasico.

## Capacidades

- Clasificacion de texto en arabe por tematica (pipeline `text-classification`).
- Asignacion de una etiqueta por documento, orientada a titulos o fragmentos cortos de noticias.
- Inferencia en CPU, sin requisitos de GPU ni dependencias de aceleracion.
- Ejecucion ligera mediante `joblib` y scikit-learn, facil de integrar en scripts y servicios Python.
- Demo interactiva publicada en un Space de Hugging Face.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- Capacidad multilingue limitada al arabe; no se declaran otros idiomas.

## Casos de uso

- Clasificacion de titulares en un agregador de noticias: el modelo etiqueta cada titular en arabe con una categoria tematica, lo que permite agrupar y filtrar el feed por seccion sin coste de inferencia en GPU.
- Etiquetado inicial de un corpus de noticias arabe para tareas de investigacion: sirve como linea base rapida antes de entrenar modelos basados en transformers, y sus metricas publicadas permiten comparar mejoras.
- Moderacion y organizacion de contenidos en una redaccion: permite enrutar piezas entrantes a la seccion correspondiente para revision humana posterior, con la clasificacion como primera pasada.
- Prototipado en un Space o en un cuaderno: al requerir solo CPU y un objeto `joblib`, es adecuado para demos academicas y validacion conceptual del pipeline completo dataset-modelo-demo.
- Pipeline de analisis de medios: combinado con extraccion de noticias por RSS, permite generar estadisticas de volumen por tematica y detectar cambios en la cobertura informativa.
- Deteccion de contenido fuera de dominio: al conocer la confianza de la prediccion, puede usarse para marcar documentos que no encajan en ninguna de las categorias entrenadas y derivarlos a revision manual.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los del mejor modelo dentro de su propia comparativa interna:

| Metrica | Valor |
|---|---|
| Accuracy | 0.5417 |
| Macro-F1 | 0.5318 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se detallan las metricas de los modelos alternativos evaluados por el autor ni el tamano del conjunto de test.

## Requisitos de hardware

- Inferencia en CPU: el modelo es una regresion logistica serializada con `joblib`; no requiere GPU ni VRAM dedicada.
- Memoria RAM estimada: no disponible, aunque por el formato y el tamano del repo (0.0 GB) el consumo esperado es de decenas o pocos cientos de megabytes.
- GPU recomendadas: ninguna; el uso en A100, H100 o RTX 4090 no aporta ventaja practica.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: carga directa con `joblib.load` en Python, integracion en servicios FastAPI/Flask, o uso a traves del Space publicado. No hay artefactos GGUF, safetensors ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la documentacion; en la practica, una regresion logistica sobre caracteristicas dispersas suele procesar cientos o miles de documentos por segundo en CPU, pero no se ha publicado ninguna medicion.

## Comparativa con modelos similares

No se dispone de datos publicados suficientes para una comparativa cuantitativa con alternativas. A modo de referencia estructural:

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `MMohamedAlZawqari/arabic-news-classifier` | Regresion logistica (joblib) | No disponible | No aplica | Accuracy 0.5417; macro-F1 0.5318 | MIT |
| Clasificadores de noticias arabe basados en transformers (por ejemplo, familia BERT/AraBERT) | Transformer encoder | No disponible | No disponible | No disponible | No disponible |
| Modelos de clasificacion cero-shot multilingues | Transformer generativo o NLI | No disponible | No disponible | No disponible | No disponible |

No se encontraron en la informacion proporcionada modelos comparables con metricas directamente equiparables.

## Limitaciones y advertencias

- Rendimiento modesto: accuracy 0.5417 y macro-F1 0.5318 indican un margen amplio de mejora; el macro-F1 proximo al accuracy sugiere un rendimiento equilibrado entre clases, pero no se publica la matriz de confusion.
- Documentacion insuficiente: no se especifican numero de clases, tamano del dataset, particion train/test, preprocesado ni hiperparametros, lo que dificulta reproducir o auditar los resultados.
- Alcance linguistico reducido: solo arabe; no se documenta el tratamiento de dialectos, textos mixtos arabe-latin o transliteraciones.
- Texto corto: la model card se orienta a noticias y el modelo no declara manejo de documentos largos; la calidad en parrafos extensos no esta verificada.
- Riesgo de sesgo: al entrenarse sobre un dataset propio de origen y composicion desconocidos, puede reflejar los sesgos editoriales de las fuentes utilizadas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de etiquetas erroneas con alta confianza en textos fuera de dominio.
- Uso comercial: la licencia MIT permite uso comercial sin restricciones, con la obligacion habitual de conservar el aviso de copyright.
- Advertencia de produccion: sin una evaluacion externa sobre un conjunto propio, no es recomendable desplegarlo como unico clasificador en un flujo critico; conviene combinarlo con umbrales de confianza y revision humana.
- Popularidad minima: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso o validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MMohamedAlZawqari/arabic-news-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/MMohamedAlZawqari/arabic-news-120
- Space de demostracion: https://huggingface.co/spaces/MMohamedAlZawqari/arabic-news-classifier-space
