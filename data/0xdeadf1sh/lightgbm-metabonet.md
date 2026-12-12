# 0xdeadf1sh/lightgbm-metabonet

## Resumen

LightGBM - MetaboNet es un modelo de prediccion de glucosa sanguinea para pacientes con diabetes tipo 1, publicado por el autor 0xdeadf1sh bajo el identificador `0xdeadf1sh/lightgbm-metabonet`. Se trata de un modelo de gradient boosting (LightGBM) serializado para ExecuTorch con backend XNNPACK en fp32, disenado para ejecutarse en dispositivos Android dentro de la aplicacion T1DMDROID. El modelo pronostica glucosa capilar (CGM) en mg/dL a intervalos de 5 minutos para los siguientes 120 minutos, proporcionando una mediana y una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) construida mediante desplazamientos fijos por paso.

El modelo se entrena sobre el split de entrenamiento de MetaboNet y DiaData, y forma parte del zoo T1DMAI. Existen dos variantes: `zoo-lightgbm`, que recibe dosis de insulina y carbohidratos en el origen del pronostico, y `zoo-lightgbm-causal`, que solo ve dosis anteriores al origen. Ambas comparten una ventana de contexto de 72 pasos de 5 minutos (6 horas).

Es relevante por su enfoque practico: un modelo clasico de boosting, ligero y desplegable en movil, con evaluacion detallada en el leaderboard en vivo de MetaboNet. No obstante, es exclusivamente para investigacion: no es un dispositivo medico ni esta validado clinicamente, y no debe usarse para decisiones de dosificacion de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (LightGBM) serializado para ExecuTorch con backend XNNPACK |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 72 pasos de 5 minutos (6 horas) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK) y descriptor JSON `t1dm-zoo-1` |

## Arquitectura y entrenamiento

El modelo es un LightGBM clasico con las mismas features, profundidad, tasa de aprendizaje y numero de rondas que su contrapartida XGBoost del mismo zoo. Se serializa a ExecuTorch y se ejecuta con XNNPACK en fp32, lo que permite inferencia en Android sin dependencias de Python. La ventana de entrada cubre 72 pasos de 5 minutos (6 horas de historial de CGM y, segun la variante, dosis de insulina y carbohidratos).

El entrenamiento utiliza el split de entrenamiento de MetaboNet y DiaData. La salida es una mediana y una banda de cuantiles generada mediante desplazamientos fijos por paso alrededor de la mediana, no mediante regresion cuantilica independiente. El descriptor sigue el formato `t1dm-zoo-1` definido en el repositorio T1DMCOMMON. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo tecnicas de RLHF o DPO (no aplicables a un modelo de boosting).

## Capacidades

- Pronostico de glucosa capilar en mg/dL cada 5 minutos hasta 120 minutos de horizonte.
- Salida de mediana y banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) para incertidumbre.
- Variante con dosis de insulina y carbohidratos en el origen (`zoo-lightgbm`).
- Variante causal que solo usa dosis anteriores al origen (`zoo-lightgbm-causal`).
- Ejecucion en Android mediante ExecuTorch y XNNPACK.
- Deteccion de excursiones hipo e hiperglucemicas a partir de los bordes de la banda.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Investigacion en prediccion de glucosa: el modelo sirve como baseline reproducible en el leaderboard de MetaboNet para comparar arquitecturas de forecasting sobre CGM.
- Aplicacion movil de monitorizacion: integrado en T1DMDROID para mostrar al paciente una previsualizacion de la glucosa a 30, 60 y 120 minutos en el propio telefono, sin conexion.
- Evaluacion de estrategias de dosificacion simuladas: la variante con dosis permite analizar el impacto de insulina y carbohidratos en el pronostico dentro de entornos de investigacion.
- Analisis de incertidumbre: la banda de cuantiles permite estudiar la fiabilidad del pronostico y la cobertura nominal en distintos regimenes de dosis.
- Deteccion temprana de hipoglucemia: los bordes q25 de la banda se usan como alarma de hipo en estudios de sensibilidad y PPV.
- Comparacion de modelos clasicos frente a redes neuronales: sirve como referencia de boosting en el zoo T1DMAI frente a otros modelos del mismo ecosistema.
- Despliegue embebido de bajo consumo: el formato ExecuTorch fp32 permite inferencia local en dispositivos Android sin backend servidor.

## Benchmarks y rendimiento

Resultados a 30 minutos (extracto del leaderboard de MetaboNet):

| Forecast | RMSE | MAE | MARD % | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, median | 17.6 | 12.1 | 9.2 | 89.5 | 98.3 | 89.3 | 99.7 |
| Insulin + carbs, band 25-75 | 12.0 | 5.3 | 3.8 | 95.7 | 99.3 | 95.5 | 99.9 |
| Insulin only, median | 18.4 | 12.7 | 9.7 | 88.3 | 98.1 | 88.0 | 99.7 |
| Carbs only, median | 20.6 | 14.4 | 11.1 | 84.9 | 97.6 | 84.7 | 99.4 |
| No doses, median | 20.6 | 14.4 | 11.1 | 84.9 | 97.5 | 84.7 | 99.5 |
| Past doses only, median | 19.8 | 13.8 | 10.6 | 86.0 | 97.5 | 85.9 | 99.5 |

Resultados a 60 minutos (extracto):

| Forecast | RMSE | MAE | MARD % | Clarke A | Clarke A+B |
|---|---:|---:|---:|---:|---:|
| Insulin + carbs, median | 27.6 | 19.3 | 14.7 | 76.2 | 96.7 |

Cobertura de banda (nominal 50% y 90%):

| Doses | 25-75 cobertura % | 5-95 cobertura % | 25-75 ancho | 5-95 ancho | Pinball |
|---|---:|---:|---:|---:|---:|
| Insulin + carbs | 58.0 | 93.6 | 20.1 | 68.0 | 3.90 |
| Insulin only | 56.0 | 92.9 | 20.1 | 68.0 | 4.06 |
| Carbs only | 50.8 | 90.6 | 20.1 | 68.0 | 4.53 |
| No doses | 50.9 | 90.7 | 20.1 | 68.0 | 4.52 |
| Past doses only | 55.5 | 92.7 | 21.8 | 72.7 | 4.38 |

Deteccion de excursiones (30 min):

| Forecast | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, median | 0.25 | 0.68 | 0.40 | 0.84 | 0.88 | 0.83 |
| Insulin + carbs, band 25-75 | 0.66 | 0.40 | 0.50 | 0.91 | 0.79 | 0.81 |
| No doses, median | 0.09 | 0.62 | 0.22 | 0.85 | 0.84 | 0.80 |

Los datos completos por horizonte estan en `metrics.json` del repositorio.

## Requisitos de hardware

- Inferencia en fp32 sobre ExecuTorch con XNNPACK; el tamano del repositorio es de 0.0 GB (pesos ligeros, coherente con un modelo de boosting).
- Disenado para ejecutarse en dispositivos Android de gama media; no requiere GPU dedicada.
- Cabe en cualquier dispositivo con ExecuTorch runtime y backend XNNPACK.
- Despliegue via ExecuTorch (`.pte`); no se publican pesos en GGUF, safetensors ni otros formatos.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LightGBM - MetaboNet | LightGBM + ExecuTorch | 72 pasos (6 h) | MIT | Hugging Face |
| XGBoost (mismo zoo T1DMAI) | XGBoost | 72 pasos (6 h) | no disponible | Referenciado en model card |
| Otros modelos del zoo T1DMAI | no disponible | no disponible | no disponible | GitHub T1DMAI |

No se dispone de datos comparativos de rendimiento frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: no es un dispositivo medico ni esta validado clinicamente.
- Nunca debe usarse para decisiones de tratamiento ni de dosificacion de insulina.
- Sensibilidad a hipoglucemia baja en la mediana (0.25 con insulin + carbs; 0.09 sin dosis), lo que limita su uso como alarma.
- Cobertura de la banda 25-75 por encima de la nominal en varios regimenes (hasta 58.0%), lo que indica calibracion imperfecta.
- La banda se construye con desplazamientos fijos por paso, no con regresion cuantilica independiente.
- Solo se publica en fp32; no hay versiones cuantizadas.
- Dependencia del ecosistema ExecuTorch/XNNPACK para su ejecucion.
- Sin datos de sesgo poblacional ni de generalizacion a cohortes fuera de MetaboNet y DiaData.
- Idiomas no aplicables (modelo numerico).

## Enlaces

- Hugging Face: https://huggingface.co/0xdeadf1sh/lightgbm-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicacion T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificacion del formato zoo: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
