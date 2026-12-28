# cellenv/sim-evoked-baseline

## Resumen

`cellenv/sim-evoked-baseline` es un modelo estadistico minimo publicado por el proyecto Cellenv (organizacion `cellenv` en Hugging Face) para predecir la respuesta evocada de una red de electrodos a un estimulo electrico. En concreto, estima cuantos spikes dispara cada uno de los 64 electrodos de una matriz 8x8 en los 100 ms posteriores a un pulso, a partir de las tasas espontaneas de la cultura y de los parametros del estimulo. No es una red neuronal profunda: es una regresion tabular de 11 parametros (un kernel espacial 3x3 de spikes por nC y dos parametros de escala y desplazamiento para la tasa espontanea) implementada con NumPy y safetensors.

Su relevancia es metodologica: sirve como linea base de referencia ("baseline") sobre el conjunto `cellenv/sim-evoked`, de modo que cualquier modelo mas complejo debe superarla antes de justificar su coste. Es importante subrayar que se ha entrenado exclusivamente sobre datos de un simulador, no sobre culturas biologicas reales, por lo que no aporta conocimiento transferible a experimentos con celulas vivas.

El proyecto se enmarca en el area de organoid intelligence y neurociencia computacional, con un pipeline declarado de `tabular-regression` y una licencia Apache-2.0 permisiva. El repositorio ocupa 0.0 GB, coherente con un modelo de 11 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estadistico tabular de regresion de Poisson (kernel espacial 3x3 mas tasa espontanea), implementado en NumPy |
| Parametros totales | 11 (3x3 kernel = 9, mas escala y desplazamiento de tasa espontanea) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de prediccion fija de 100 ms) |
| Tipos de cuantizacion | No disponible (pesos en precision nativa; sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles (campo `language: en` de la model card; no aplica generacion de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, cargados junto a `modeling.py` |

## Arquitectura y entrenamiento

El modelo no es un transformer ni una red neuronal: es un predictor lineal con restriccion de positividad. La respuesta esperada de cada electrodo se calcula como una combinacion de la tasa espontanea de la cultura (escalada y desplazada mediante dos parametros globales) y de la contribucion del pulso, que se reparte segun un kernel espacial 3x3 donde cada celda indica los spikes por nC esperados a un desplazamiento determinado respecto al electrodo estimulado. La matriz completa son 9 pesos mas los 2 parametros de la componente espontanea, es decir, 11 parametros en total.

El entrenamiento se realizo con `hf/model/train.py` del repositorio de Cellenv (version 0.5.0) mediante maxima verosimilitud de Poisson con pesos no negativos. El tamano del kernel (3x3) se selecciono sobre las culturas de validacion, y la evaluacion final se hizo sobre 4 culturas de test que no participaron ni en el ajuste ni en esa seleccion. El fichero `metrics.json` del repositorio publica los resultados y los SHA-256 de los ficheros de datos usados.

El modelo se entrena sobre datos generados por un simulador, no sobre grabaciones reales de culturas. El kernel aprendido (spikes por nC, con el electrodo estimulado en el centro) es: 1.60, 1.42, 1.53 en la primera fila; 1.77, 5.14, 1.72 en la central; 1.64, 1.43, 1.57 en la ultima. Los valores del simulador son 6.11 en el centro y 2.14 en los alrededores; el modelo sale mas bajo porque suma las respuestas de electrodos vecinos, mientras el simulador toma la mayor, lo que le lleva a sobreestimar donde hay solapamiento y subestimar en el resto.

## Capacidades

- Prediccion de la tasa de spikes por electrodo (64 salidas) en los 100 ms posteriores a un estimulo electrico, a partir de la tasa espontanea medida por electrodo y de los parametros del pulso.
- Acepta estimulos definidos por canales estimulados (de 1 a 4 canales), amplitud (0.5 a 3 microamperios) y anchura (100 a 400 microsegundos).
- Inferencia con NumPy y safetensors; no requiere GPU ni frameworks de deep learning.
- No realiza generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes, razonamiento multi-paso ni modo "thinking" (etiquetas think no aplicables).
- No tiene capacidades multilingues; el etiquetado `en` corresponde a la documentacion.

## Casos de uso

- Linea base en la evaluacion de modelos predictivos de respuesta evocada: sirve para fijar el suelo de rendimiento (RMSE 0.240 y 0.968 de techo en log-verosimilitud de Poisson sobre el conjunto de test) frente al que medir cualquier modelo mas complejo sobre `cellenv/sim-evoked`.
- Validacion de pipelines de datos de matrices de microelectrodos: al ser un modelo de 11 parametros con inferencia en NumPy, permite comprobar de extremo a extremo la carga de tasas espontaneas, la definicion de estimulos y el formato de salida antes de invertir en modelos mayores.
- Prototipado rapido en entornos sin GPU: investigadores que quieran explorar el comportamiento de un experimento simulado pueden ejecutar predicciones en CPU sin dependencias pesadas.
- Analisis de sensibilidad a parametros del pulso: variando amplitud y anchura dentro del rango soportado se puede estudiar como escala la respuesta esperada, util para disenar barridos experimentales en simulacion.
- Herramienta docente en neurociencia computacional: ilustra con un modelo transparente de 11 parametros la relacion entre carga inyectada, geometria del array y tasa de disparo evocada.
- Referencia para calibracion de simuladores: comparar el kernel aprendido (5.14 spikes/nC en el centro) con el del simulador (6.11) permite detectar discrepancias de formulacion, como la suma frente al maximo en respuestas solapadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 4 culturas de test (fuera del ajuste y de la seleccion del tamano de kernel). La "cuota de techo" situa la log-verosimilitud de Poisson entre ignorar el pulso (0) y conocer las tasas reales del simulador (1). El RMSE se mide contra los spikes esperados por el propio simulador, por lo que excluye el ruido de spike no predecible.

| Conjunto de test | Trials | Cuota de techo | RMSE | RMSE ignorando el pulso |
|---|---|---|---|---|
| Todos los trials de test | 1.280 | 0.968 | 0.240 | 0.752 |
| Un solo canal | 320 | 0.978 | 0.098 | 0.446 |
| Varios canales, respuestas separadas | 160 | 0.986 | 0.192 | 0.902 |
| Varios canales, respuestas solapadas | 800 | 0.961 | 0.285 | 0.815 |

Kernel espacial aprendido (spikes por nC), con el electrodo estimulado en el centro:

| | | |
|---|---|---|
| 1.60 | 1.42 | 1.53 |
| 1.77 | 5.14 | 1.72 |
| 1.64 | 1.43 | 1.57 |

Valores del simulador de referencia: 6.11 en el centro y 2.14 en los alrededores. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo tiene 11 parametros y se ejecuta en NumPy sobre CPU.
- GPU recomendadas: ninguna; funciona en cualquier CPU moderna.
- Cabe en GPU de consumo: no es necesario; el cuello de botella es la carga de datos, no el calculo.
- Opciones de despliegue: ejecucion directa con `huggingface_hub` (`snapshot_download`), `safetensors` y NumPy, importando `EvokedModel` desde `modeling.py`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (una prediccion lineal de 64 salidas) el coste dominante sera la sobrecarga de Python, no el calculo.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables publicados en el Hub para esta tarea concreta. Como referencia interna del propio proyecto, la unica alternativa citada es el predictor trivial que ignora el pulso, cuyas cifras de RMSE se incluyen en la tabla de benchmarks (0.752 en el total de trials frente a 0.240 del modelo).

| Modelo | Parametros | Contexto/ventana | Rendimiento (RMSE, todos los trials) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cellenv/sim-evoked-baseline | 11 | 100 ms | 0.240 | Apache-2.0 | Hugging Face |
| Predictor que ignora el pulso | No aplica | 100 ms | 0.752 | No disponible | Referencia de la model card |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado sobre un simulador, no sobre celulas vivas: la model card advierte explicitamente de que no dice nada sobre culturas reales y que sus pesos no son un punto de partida para un modelo de culturas reales.
- No debe usarse para decidir si una estimulacion es segura; esa responsabilidad corresponde a la envolvente de seguridad del proyecto, que no emplea ningun modelo.
- Ambito restringido: un unico simulador, un unico tamano de rejilla (8x8), una ventana de 100 ms, 1 a 4 canales, amplitudes de 0.5 a 3 microamperios y anchuras de 100 a 400 microsegundos. Cualquier uso fuera de ese rango carece de garantias.
- Supuestos de linealidad: en el simulador, y por tanto en el modelo, las respuestas son lineales en carga y no cambian con el tiempo. Las culturas reales saturan, se adaptan y presentan rafagas.
- Dependencia de la linea base: la tasa espontanea debe medirse en la misma cultura, no en otra.
- Sesgo conocido de formulacion: al sumar las respuestas de electrodos vecinos en lugar de tomar la mayor, sobreestima donde hay solapamiento espacial y compensa subestimando en el resto.
- Riesgo de alucinacion: no aplica en el sentido habitual de un modelo generativo, pero si existe riesgo de extrapolacion silenciosa fuera de los rangos de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial; las limitaciones anteriores son tecnicas, no legales.
- Codigo ejecutable del Hub: la model card recomienda leer `modeling.py` antes de importarlo, como con cualquier codigo descargado del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cellenv/sim-evoked-baseline
- Conjunto de datos de entrenamiento y evaluacion: https://huggingface.co/datasets/cellenv/sim-evoked
- Repositorio de Cellenv (incluye `hf/model/train.py`): https://github.com/cellenv/cellenv
- Documentacion de la envolvente de seguridad: https://github.com/cellenv/cellenv/blob/main/docs/safety-envelope.md
- Fichero de metricas: `metrics.json` (incluido en el repositorio del modelo, con los resultados y los SHA-256 de los datos de entrenamiento)
