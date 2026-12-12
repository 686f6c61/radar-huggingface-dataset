# 0xdeadf1sh/xgboost-metabonet

## Resumen

XGBoost - MetaboNet es un modelo de prediccion de glucosa sanguinea para pacientes con diabetes tipo 1, desarrollado por el autor independiente 0xdeadf1sh dentro del ecosistema T1DMAI. A pesar del nombre, no es una red neuronal: es un modelo de gradient boosting (XGBoost) exportado a formato ExecuTorch con backend XNNPACK en fp32, disenado para ejecutarse en dispositivos Android dentro de la aplicacion T1DMDROID. El modelo predice la glucemia cada 5 minutos para los proximos 120 minutos en mg/dL, proporcionando una mediana y una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) construida mediante offsets fijos por paso.

El modelo se entrena sobre el split de entrenamiento de MetaboNet y DiaData, y se distribuye en dos variantes: `zoo-xgboost`, que recibe dosis de insulina y carbohidratos posteriores al origen de la prediccion, y `zoo-xgboost-causal`, que solo ve dosis anteriores al origen. Ambas variantes usan una ventana de contexto de 72 pasos de 5 minutos (6 horas). El modelo se evalua en el leaderboard en vivo de MetaboNet con metricas de error (RMSE, MAE, MARD), consenso (Clarke, DTS, CG-EGA) y deteccion de excursiones hipo/hiperglucemicas.

Es relevante ahora porque demuestra un enfoque de forecasting de series temporales fisiologicas con modelos clasicos de boosting desplegables en movil, sin dependencia de GPUs ni de infraestructura cloud, y porque publica un conjunto de evaluacion bastante completo para un modelo de investigacion. El aviso del autor es explicito: uso exclusivamente en investigacion, no es un dispositivo medico ni esta validado clinicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosted trees), exportado a ExecuTorch con backend XNNPACK |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 72 pasos de 5 minutos (6 horas) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (no aplica, modelo numerico) |
| Licencia | MIT |
| Formato de pesos | `.pte` (ExecuTorch) y `.descriptor.json` (formato `t1dm-zoo-1`) |

## Arquitectura y entrenamiento

El modelo es un ensemble de arboles XGBoost entrenado para regresion de series temporales sobre senales de monitorizacion continua de glucosa (CGM), insulina y carbohidratos. La entrada es una ventana de 72 pasos a 5 minutos; la salida es una prediccion multi-horizonte hasta 120 minutos, con una mediana y una banda de cuantiles generada mediante offsets fijos por paso respecto a la mediana (no se especifica el mecanismo exacto de calibracion de la banda). El modelo se exporta a ExecuTorch con backend XNNPACK en fp32 para inferencia en Android.

El entrenamiento usa el split de entrenamiento de MetaboNet y DiaData. No se detalla en la model card el numero de muestras, la composicion exacta del dataset, ni si hubo tecnicas de regularizacion o calibracion especificas. La variante causal se diferencia de la estandar en que las dosis posteriores al origen se ponen a cero, de modo que solo utiliza informacion disponible en el momento de la prediccion. El descriptor sigue la especificacion `t1dm-zoo-1` del repositorio T1DMCOMMON.

## Capacidades

- Prediccion de glucosa sanguinea en mg/dL cada 5 minutos para horizontes de hasta 120 minutos.
- Salida probabilistica: mediana mas banda de cuantiles en niveles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95.
- Dos modos de operacion: con dosis futuras conocidas (`zoo-xgboost`) y causal, solo con dosis pasadas (`zoo-xgboost-causal`).
- Deteccion de excursiones hipoglucemicas (<70 mg/dL) e hiperglucemicas (>180 mg/dL) mediante los bordes de la banda (q25 y q75).
- Inferencia en dispositivo Android via ExecuTorch y XNNPACK.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas; es un modelo puramente numerico de series temporales.

## Casos de uso

- Prediccion de glucemia en aplicaciones moviles de diabetes tipo 1: el modelo se integra en T1DMDROID y genera forecasts cada 5 minutos en el propio telefono, sin enviar datos a la nube, gracias a su formato ExecuTorch y su tamano reducido.
- Investigacion en forecasting fisiologico: sirve como baseline clasico frente a modelos neuronales en el leaderboard de MetaboNet, con metricas estandarizadas de error y consenso.
- Alertas tempranas de hipoglucemia: usando el borde q25 de la banda como umbral de alarma, el modelo alcanza una sensibilidad de 0.66 y un MCC de 0.50 a 30 minutos con dosis de insulina y carbohidratos, lo que permite generar avisos con antelacion.
- Alertas de hiperglucemia: el borde q75 ofrece sensibilidad de 0.91 y MCC de 0.81 a 30 minutos, adecuado para avisos de hiperglucemia en paneles de monitorizacion.
- Simulacion de escenarios terapeuticos: la variante con dosis permite evaluar como cambiaria la trayectoria de glucosa ante distintas pautas de insulina y carbohidratos, util en estudios de simulacion in silico.
- Evaluacion comparativa de algoritmos: el formato `t1dm-zoo-1` y las metricas publicadas permiten comparar de forma reproducible este modelo con otros del zoo T1DMAI en tareas de prediccion y deteccion.
- Analisis retrospectivo de datos CGM: procesar historicos de pacientes para estudiar la calidad de las predicciones por franja horaria o por regimen terapeutico.

## Benchmarks y rendimiento

Resultados a 30 minutos (extracto de la model card; el resto de horizontes esta en `metrics.json`):

| Forecast | RMSE | MAE | MARD % | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 17.6 | 12.1 | 9.2 | 89.5 | 98.3 | 89.3 | 99.7 |
| Insulina + carbohidratos, banda 25-75 | 12.0 | 5.3 | 3.8 | 95.7 | 99.3 | 95.5 | 99.9 |
| Solo insulina, mediana | 18.4 | 12.7 | 9.7 | 88.3 | 98.1 | 88.0 | 99.7 |
| Solo insulina, banda 25-75 | 12.7 | 5.7 | 4.2 | 95.0 | 99.1 | 94.9 | 99.8 |
| Solo carbohidratos, mediana | 20.6 | 14.4 | 11.1 | 85.0 | 97.7 | 84.8 | 99.4 |
| Solo carbohidratos, banda 25-75 | 14.7 | 7.0 | 5.2 | 93.1 | 99.0 | 92.9 | 99.7 |
| Sin dosis, mediana | 20.6 | 14.3 | 11.1 | 85.0 | 97.5 | 84.8 | 99.5 |
| Sin dosis, banda 25-75 | 14.7 | 7.0 | 5.2 | 93.1 | 99.0 | 92.9 | 99.7 |
| Solo dosis pasadas, mediana | 19.8 | 13.8 | 10.6 | 86.1 | 97.5 | 85.9 | 99.5 |
| Solo dosis pasadas, banda 25-75 | 13.7 | 6.3 | 4.6 | 94.2 | 99.0 | 93.9 | 99.8 |

Deteccion de excursiones a 30 minutos:

| Forecast | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 0.26 | 0.68 | 0.41 | 0.84 | 0.88 | 0.83 |
| Insulina + carbohidratos, banda 25-75 | 0.66 | 0.41 | 0.50 | 0.91 | 0.79 | 0.81 |
| Solo dosis pasadas, banda 25-75 | 0.54 | 0.39 | 0.44 | 0.90 | 0.77 | 0.78 |

Cobertura de la banda:

| Dosis | Cobertura 25-75 % | Cobertura 5-95 % | Ancho 25-75 | Ancho 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| Insulina + carbohidratos | 58.0 | 93.6 | 20.1 | 68.0 | 3.90 |
| Solo insulina | 56.1 | 92.9 | 20.1 | 68.0 | 4.05 |
| Solo carbohidratos | 51.0 | 90.6 | 20.1 | 68.0 | 4.52 |
| Sin dosis | 51.0 | 90.7 | 20.1 | 68.0 | 4.52 |
| Solo dosis pasadas | 55.4 | 92.7 | 21.7 | 72.7 | 4.38 |

Los resultados a 60 y 120 minutos estan disponibles en la model card y en `metrics.json`; el rendimiento empeora con el horizonte (a 60 minutos, RMSE de 27.5 y MARD de 14.7 % con insulina y carbohidratos en la mediana).

## Requisitos de hardware

- Inferencia en dispositivo movil Android via ExecuTorch y XNNPACK; no requiere GPU.
- Tamano del repositorio de 0.0 GB segun Hugging Face, lo que sugiere un artefacto muy pequeno (modelo de arboles compilado, no una red neuronal de gran tamano).
- No necesita A100, H100 ni RTX 4090; esta pensado para CPU de telefono.
- No se publican datos de latencia ni throughput en la informacion disponible.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (unico formato publicado); integracion con T1DMDROID y el zoo T1DMAI.

## Comparativa con modelos similares

No se dispone de datos de otros modelos del zoo T1DMAI ni de alternativas comparables en la informacion proporcionada. Los modelos neuronales de forecasting de glucosa (por ejemplo, arquitecturas LSTM o transformer publicadas en la literatura de MetaboNet) podrian servir de referencia, pero no se incluyen sus metricas en esta ficha. No disponible.

## Limitaciones y advertencias

- Uso exclusivamente en investigacion: no es un dispositivo medico, no esta validado clinicamente y no debe usarse para decisiones de tratamiento ni de dosificacion de insulina.
- La sensibilidad de deteccion de hipoglucemia es baja en la mediana (0.26 con insulina y carbohidratos); solo la banda 25-75 mejora la sensibilidad a costa de menor PPV (0.41).
- La cobertura de la banda 25-75 supera la nominal (58.0 % frente a 50 %), lo que indica una calibracion conservadora; la banda 5-95 se aproxima mejor (93.6 % frente a 90 %).
- El rendimiento decae con el horizonte: a 60 minutos el MARD sube a 14.7 % y el RMSE a 27.5 en la mejor configuracion.
- El modelo solo maneja senales numericas (CGM, insulina, carbohidratos); no procesa texto ni otros datos clinicos.
- No se detalla la composicion del dataset de entrenamiento ni la representatividad de la poblacion, por lo que el sesgo demografico es desconocido.
- Licencia MIT permite uso comercial, pero el aviso de "research use only" del autor debe respetarse en cualquier despliegue.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso externo ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/xgboost-metabonet
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicacion T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificacion del formato de zoo: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
- MetaboNet: https://metabo-net.org/
