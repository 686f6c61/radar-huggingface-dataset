# harsheetsingh35/hourcast

## Resumen
Hourcast es un modelo de regresion tabular para prediccion de series temporales, orientado a pronosticar el alquiler de bicicletas en una ciudad una hora por delante. Lo publica el usuario harsheetsingh35 bajo el identificador `harsheetsingh35/hourcast`, con metadatos que lo clasifican como `tabular-regression` y etiquetas de `time-series`, `forecasting` y `bike-sharing`.

Conviene aclarar que no es un modelo de lenguaje ni un transformer generativo: se trata de un pequeno perceptron multicapa (MLP) de 2.945 parametros con dos capas ocultas ReLU de 64 y 32 unidades. El problema que resuelve es concreto: dado el historial de alquileres de las horas 1, 2, 24, 48 y 168 anteriores, mas variables ciclicas de calendario, predecir el recuento de la hora siguiente.

Su relevancia no esta en el tamano sino en el enfoque metodologico: el autor publica un protocolo de evaluacion cronologico reproducible (replay de una hora sobre 2.066 horas retenidas de Washington DC en 2011 y 2012), compara contra cinco referencias triviales y clasicas, y muestra que el MAE global de 27,75 alquileres se dispara a 57,51 en horas punta de dias laborables, donde la cobertura del intervalo del 90% cae al 80,1%. Ademas, el modelo puede ejecutarse en el navegador mediante dos implementaciones portables verificadas frente a las predicciones originales de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) con capas ocultas ReLU de 64 y 32 unidades |
| Parametros totales | 2.945 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; usa 5 lags fijos (horas 1, 2, 24, 48 y 168) mas variables de calendario |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; datos numericos de alquiler) |
| Licencia | No disponible |
| Formato de pesos | Safetensors en PyTorch; exportacion portable a `network.json` |

## Arquitectura y entrenamiento
Hourcast es un perceptron multicapa de 2.945 parametros que estandariza las entradas y reescala la salida no negativa usando las estadisticas de entrenamiento guardadas en `network.json`. Las entradas son los recuentos de alquiler exactamente 1, 2, 24, 48 y 168 horas antes, las variables calendario (hora, dia de la semana, indicador de dia laborable y codificaciones seno/coseno de hora y dia del ano) y ninguna observacion meteorologica ni los dos recuentos de usuarios grandes que suman al objetivo. La salida es un unico valor: la prediccion de alquileres de la hora siguiente.

El entrenamiento sigue un protocolo cronologico: se entrena hasta junio de 2012 sobre 12.451 filas (el escalador se ajusta solo aqui), se valida sobre julio y agosto (1.488 filas) seleccionando la epoca con menor MAE de validacion entre 40 epocas de AdamW y la profundidad de arbol entre 2, 3 y 4, y se calibra sobre septiembre (720 filas). Se empleo una unica semilla de entrenamiento. La calibracion del intervalo de prediccion usa el error absoluto numero 649 ascendente (83,25 alquileres) sumado y restado, con truncamiento en cero en el extremo inferior. Se ayuntan 654 de 17.379 registros por lags ausentes, sin imputar recuentos con ceros. El propio autor advierte que la dependencia serial y la deriva estacional impiden garantizar una cobertura del intervalo.

## Capacidades
- Prediccion de series temporales univariantes: pronostico de alquiler de bicicletas una hora por delante.
- Regresion tabular con caracteristicas de calendario y lags multiples.
- Evaluacion cronologica reproducible con comparacuon de modelos de referencia (baseline de horas previas, ridge, gradient boosting).
- Intervalos de prediccion calibrados empiricamente mediante cuantiles de error absoluto.
- Exportacion portable: ejecucion en el navegador con dos implementaciones verificadas frente a PyTorch (diferencia menor de 0,001 alquileres en todas las filas de prueba).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso
- Planificacion de disponibilidad de bicicletas compartidas: el modelo prevé la demanda de la hora siguiente con MAE de 27,75 alquileres en media, lo que permite rebalancear estaciones con un horizonte de una hora.
- Sistemas de soporte a la operacion de flotas: alertar de caidas o subidas anomales comparando la prediccion con el recuento real de la ultima hora.
- Demostraciones educativas de regresion tabular: el tamano de 2.945 parametros y la reproducibilidad del pipeline (uv, train.py, checks.py, parity.mjs) lo hacen idoneo para ensenar validacion cronologica y calibracion de intervalos.
- Prototipos de prediccion en el cliente sin servidor: las implementaciones portables en `network.json` permiten ejecutar pronosticos en el navegador con latencia despreciable.
- Analisis de rendimiento en horas punta: el modelo documenta que su error asciende a 57,51 alquileres en horas de entrada y salida laboral, util para dimensionar intervalos de confianza especificos por franja horaria.
- Evaluacion de metodos de referencia: sirve como caso de estudio para comparar MLP frente a ridge, gradient boosting y heuristicas de lag simple en la tarea concreta de prediccion de demanda urbana.
- Auditar cobertura de intervalos en produccion: el autor reporta cobertura del 93,8% global frente al 80,1% en las 342 horas punta laborables, un patron util para detectar regimenes de error no estacionarios.

## Benchmarks y rendimiento

Los resultados reportados en la model card corresponden a un replay historico rodante de una hora sobre 2.066 horas retenidas de Washington DC (2011-2012):

| Predictor | MAE | RMSE |
|---|---:|---:|
| Hora anterior | 76,91 | 119,80 |
| Misma hora de ayer | 75,36 | 125,27 |
| Misma hora de la semana pasada | 69,62 | 115,13 |
| Regresion ridge | 49,84 | 76,27 |
| Gradient boosting | 32,70 | 50,82 |
| PyTorch MLP (Hourcast) | 27,75 | 44,80 |

MAE de validacion durante la seleccion de epoca: 28,78 frente a 34,28 de gradient boosting. En horas punta de dias laborables (7 a 9 y 16 a 18), el MAE del MLP sube a 57,51 alquileres; el intervalo calibrado al 90% cubrio el 93,8% de todas las horas pero solo el 80,1% de esas 342 horas. No se han publicado otros benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: practicamente despreciable; 2.945 parametros en precision float32 ocupan unos 12 KB. No hay cuantizacion documentada.
- GPU recomendadas: no aplica. El modelo no requiere GPU; puede ejecutarse en CPU con latencia sub-milisegundo.
- Compatibilidad con GPU de consumo: cabe en cualquier CPU y GPU, por minima que sea, dado su tamano de kilobytes.
- Opciones de despliegue: `predict.py` con PyTorch, `network.json` para implementaciones portables, servidor HTTP estatico para la demo web (`python3 -m http.server`), exportacion a otros lenguajes mediante los pesos JSON.
- Latencia y throughput: no se reportan metricas formales, si bien el tamano del modelo hace que el cuello de botella sea la carga de datos y no el calculo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / features | MAE (mismo test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hourcast (MLP) | 2.945 | 5 lags + calendario | 27,75 | No disponible | Hugging Face + demo |
| Gradient boosting | No disponible | 5 lags + calendario | 32,70 | No disponible | Referencia en la model card |
| Ridge regression | No disponible | 5 lags + calendario | 49,84 | No disponible | Referencia en la model card |
| Misma hora semana pasada | 0 | 1 lag | 69,62 | No disponible | Referencia en la model card |

En la misma tarea de prediccion de demanda de bike-sharing en el dataset de UCI (Fanaee-T, 2013) existen trabajos con gradient boosting y modelos de redes recurrentes; sin embargo, no se han publicado comparativas externas verificadas en la informacion disponible que sean directamente comparables con este protocolo de replay.

## Limitaciones y advertencias
- Cobertura geografica y temporal: el modelo esta entrenado y evaluado solo en Washington DC para 2011-2012. No es transferible sin reentrenamiento.
- Supuesto en produccion: el protocolo asume que el recuento de la hora anterior esta disponible incluso en test; en despliegue real habra que confirmar este supuesto y adaptarse a retrasos en datos.
- Sesgo de regimen: el error se dispara en horas punta laborables (MAE de 57,51) y el intervalo del 90% solo cubre el 80,1% en esas franjas; no conviene usar una unica banda de error para todo el dia.
- Fuera de alcance: no hay pronosticos multi-paso, no incorpora datos meteorologicos ni inventario por estacion, y no dispone de alimentacion en vivo.
- Semilla unica: el entrenamiento uso una sola semilla; no se reporta variabilidad entre ejecuciones.
- Licencia del modelo: no disponible. El dataset de origen (Fanaee-T, 2013, UCI) es CC BY 4.0 y esta atribuido en la model card.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos; el riesgo es dar predicciones erroneas con intervalos demasiado estrechos en regimenes no cubiertos por la calibracion.
- Auto-advertencia del autor: la dependencia serial y la deriva estacional impiden garantizar cobertura del intervalo en datos futuros.

## Enlaces
- Hugging Face: https://huggingface.co/harsheetsingh35/hourcast
- Demo interactiva (Space): https://huggingface.co/spaces/harsheetsingh35/hourcast
- Codigo de entrenamiento: https://github.com/harsheet35/hourcast
- Metricas: https://github.com/harsheet35/hourcast/blob/main/metrics.json
- Dataset fuente (UCI, Fanaee-T 2013): https://doi.org/10.24432/C5W894
- Licencia del dataset: https://creativecommons.org/licenses/by/4.0/
