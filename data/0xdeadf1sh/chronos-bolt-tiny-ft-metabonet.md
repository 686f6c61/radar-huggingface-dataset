# 0xdeadf1sh/chronos-bolt-tiny-ft-metabonet

## Resumen
Chronos-Bolt tiny fine-tuned - MetaboNet es un modelo de prediccion de series temporales especializado en glucosa en sangre para diabetes tipo 1. Lo desarrolla el usuario 0xdeadf1sh y parte de `amazon/chronos-bolt-tiny` (Apache-2.0), un modelo fundacional de series temporales de unos 9 millones de parametros. El modelo pronostica glucosa cada 5 minutos para los siguientes 120 minutos en mg/dL, devolviendo una mediana y una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) construida mediante desplazamientos fijos por paso.

El modelo resuelve un problema acotado: dar una prediccion probabilistica a corto plazo de la glucosa a partir unicamente de la historia de CGM (monitorizacion continua de glucosa), sin entradas de insulina ni carbohidratos. Se ha ajustado sobre el split de entrenamiento de MetaboNet y DiaData, y forma parte del zoo T1DMAI, con despliegue en Android mediante T1DMDROID.

Es relevante por su enfoque de despliegue en el borde: los pesos se distribuyen en formato ExecuTorch con backend XNNPACK en fp32, lo que permite ejecucion local en dispositivos moviles sin conexion. La model card advierte explicitamente que es solo para investigacion, no es un dispositivo medico y no debe usarse para decisiones de tratamiento o dosificacion de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de series temporales (Chronos-Bolt, base `amazon/chronos-bolt-tiny`) |
| Parametros totales | 9M (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 288 pasos de 5 minutos (24 horas) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK; descriptor JSON `t1dm-zoo-1` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Chronos-Bolt tiny, un transformer de series temporales que tokeniza la serie numerica y genera directamente predicciones multi-paso en una sola pasada (enfoque "bolt", sin decodificacion autoregresiva paso a paso). El ajuste fino se realiza sobre el split de entrenamiento de MetaboNet y DiaData, con entrada exclusiva de glucosa (canal unico). El contexto de entrada es de 288 pasos de 5 minutos, equivalentes a 24 horas de historia CGM, y el horizonte de prediccion es de 120 minutos (24 pasos).

La innovacion practica del ajuste es la construccion de la banda de cuantiles mediante desplazamientos fijos por paso alrededor de la mediana, en lugar de un cabezal probabilistico entrenado de forma independiente. Se publican dos variantes: `zoo-chronos-bolt-tiny-ft` (con dosis posteriores al origen del pronostico) y `zoo-chronos-bolt-tiny-ft-causal` (dosis puestas a cero). Dado que el modelo solo lee glucosa, ambas variantes producen el mismo pronostico, como indica la propia model card. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO (no aplicable a este tipo de modelo).

## Capacidades
- Pronostico de glucosa en sangre en mg/dL cada 5 minutos hasta 120 minutos de horizonte.
- Salida probabilistica: mediana mas banda de cuantiles en niveles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95.
- Deteccion de excursiones hipoglucemicas (por debajo de 70 mg/dL) e hiperglucemicas (por encima de 180 mg/dL) a partir de los bordes de la banda.
- Entrada de un unico canal (glucosa CGM); no admite insulina, carbohidratos ni otras covariables.
- Ejecucion local en Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso
- Investigacion en prediccion de glucosa: el modelo sirve como linea base reproducible para comparar tecnicas de forecasting sobre MetaboNet, con metricas estandarizadas (RMSE, MAE, MARD, Clarke, DTS, CG-EGA).
- Prototipado de aplicaciones moviles de salud: al ejecutarse en Android con ExecuTorch, permite integrar un predictor local en apps de investigacion sin depender de la nube.
- Evaluacion de deteccion de hipoglucemia: la banda de cuantiles permite construir alarmas tempranas usando el borde q25, con sensibilidad reportada del 0.67 a 30 minutos.
- Analisis retrospectivo de datos CGM: procesar historiales de 24 horas y generar pronosticos a 30, 60 y 90 minutos para estudiar la evolucion de la glucosa.
- Benchmarking de modelos fundacionales de series temporales: comparar el rendimiento de Chronos-Bolt tiny ajustado frente a otras arquitecturas en el leaderboard de MetaboNet.
- Educacion y divulgacion: ilustrar el uso de modelos probabilisticos en series temporales biomedicas con un ejemplo completo de despliegue en el borde.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre el leaderboard live de MetaboNet (mg/dL). Se muestran los horizontes de 30, 60 y 90 minutos.

| Horizonte | Forecast | RMSE | MAE | MARD % | ME | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 30 min | Mediana | 20.9 | 14.3 | 10.7 | -1.0 | 85.6 | 98.4 | 85.4 | 99.4 |
| 30 min | Banda 25-75 | 14.8 | 6.8 | 4.8 | -0.7 | 93.4 | 99.2 | 93.3 | 99.7 |
| 60 min | Mediana | 34.3 | 24.2 | 18.1 | -2.2 | 68.0 | 96.1 | 67.8 | 97.1 |
| 60 min | Banda 25-75 | 23.0 | 10.8 | 7.7 | -1.2 | 87.0 | 97.9 | 86.9 | 98.9 |
| 90 min | Mediana | 41.7 | 30.0 | 22.4 | -3.4 | 58.6 | 94.5 | 58.4 | 95.1 |
| 90 min | Banda 25-75 | 26.6 | 12.5 | 8.9 | -1.9 | 84.6 | 97.0 | 84.4 | 98.3 |

Deteccion de excursiones (sensibilidad, PPV, MCC):

| Horizonte | Forecast | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---|---:|---:|---:|---:|---:|---:|
| 30 min | Mediana | 0.36 | 0.48 | 0.40 | 0.83 | 0.85 | 0.80 |
| 30 min | Banda 25-75 | 0.67 | 0.31 | 0.43 | 0.90 | 0.75 | 0.77 |
| 60 min | Mediana | 0.09 | 0.33 | 0.16 | 0.65 | 0.75 | 0.63 |
| 60 min | Banda 25-75 | 0.44 | 0.17 | 0.24 | 0.80 | 0.60 | 0.60 |

Cobertura de banda (nominal 50 % y 90 %):

| Horizonte | 25-75 cobertura % | 5-95 cobertura % | 25-75 anchura | 5-95 anchura | Pinball |
|---|---:|---:|---:|---:|---:|
| 30 min | 54.6 | 92.5 | 21.8 | 75.7 | 4.59 |
| 60 min | 54.9 | 92.7 | 38.6 | 126.4 | 7.61 |

Los datos de 90 minutos para deteccion de excursiones aparecen truncados en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en fp32 para 9M de parametros (unos 36 MB de pesos mas estados intermedios).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Para experimentacion en servidor, cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada.
- Cabe holgadamente en GPU de consumo e incluso en dispositivos moviles Android mediante XNNPACK.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato publicado); el modelo base Chronos-Bolt puede ejecutarse con librerias de series temporales, pero los pesos ajustados solo se distribuyen como `.pte`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-bolt-tiny-ft-metabonet | 9M | 288 pasos (24 h) | Forecast probabilistico de glucosa, edge | Apache-2.0 | Hugging Face, ExecuTorch |
| amazon/chronos-bolt-tiny | 9M | no disponible | Modelo fundacional de series temporales generico | Apache-2.0 | Hugging Face |
| Modelos CGM especificos (p. ej. redes LSTM/GRU) | variable | variable | Prediccion de glucosa supervisada | variable | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada para una comparacion cuantitativa directa.

## Limitaciones y advertencias
- Solo para investigacion: no es un dispositivo medico, no esta validado clinicamente y nunca debe usarse para tratamiento ni para calcular dosis de insulina.
- Entrada limitada a glucosa: al leer solo CGM, no captura el efecto de insulina, carbohidratos, ejercicio ni otras covariables, lo que limita la precision en escenarios con cambios bruscos.
- Degradacion con el horizonte: la sensibilidad de hipoglucemia cae de 0.36 a 30 minutos a 0.09 a 60 minutos en la mediana, lo que reduce su utilidad para alarmas a largo plazo.
- Calibracion de la banda: la cobertura 25-75 es de aproximadamente 54-55 % frente al 50 % nominal, y la 5-95 de alrededor del 92 % frente al 90 %, con ligeras desviaciones.
- Sesgos poblacionales: el ajuste se realiza sobre MetaboNet y DiaData; el rendimiento puede no generalizar a otras cohortes, dispositivos CGM o regimenes de tratamiento.
- Idiomas: no aplica, es un modelo numerico.
- Licencia Apache-2.0 permite uso comercial del software, pero la advertencia de uso exclusivamente investigador y la ausencia de validacion clinica desaconsejan cualquier aplicacion medica en produccion.
- Riesgo de alucinacion en el sentido de predicciones fuera de rango fisiologico en entradas anomalas o huecos en la serie.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/chronos-bolt-tiny-ft-metabonet
- Modelo base: https://huggingface.co/amazon/chronos-bolt-tiny
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Repositorio T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificacion del formato del zoo: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
