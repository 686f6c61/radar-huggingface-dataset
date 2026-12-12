# 0xdeadf1sh/kalman-metabonet

## Resumen

Kalman filter - MetaboNet es un modelo de predicción de series temporales publicado por el usuario 0xdeadf1sh en Hugging Face, orientado a la previsión de glucosa sanguínea en pacientes con diabetes tipo 1 (T1DM). A diferencia de los modelos de lenguaje, no es una red neuronal profunda: se trata de un filtro de Kalman clásico con tendencia lineal local amortiguada, empaquetado en formato ExecuTorch (XNNPACK, fp32) para su ejecución en dispositivos Android dentro de la aplicación T1DMDROID. Predice la glucosa cada 5 minutos para los próximos 120 minutos en mg/dL, devolviendo una mediana y una banda de cuantiles (0,05, 0,1, 0,25, 0,5, 0,75, 0,9, 0,95) construida mediante desplazamientos fijos por paso.

El modelo forma parte del zoo T1DMAI y se ha entrenado con el split de entrenamiento de MetaboNet y con DiaData. Su relevancia radica en que ofrece una línea base clásica, ligera y determinista frente a los modelos neuronales del mismo zoo, con métricas publicadas en el leaderboard en vivo de MetaboNet. Existe en dos variantes: `zoo-kalman` (que recibe las dosis posteriores al origen de la predicción) y `zoo-kalman-causal` (con las dosis puestas a cero). Dado que el modelo solo lee glucosa, ambas variantes producen la misma predicción.

El aviso del autor es explícito: uso exclusivamente en investigación, no es un dispositivo médico, no está validado clínicamente y nunca debe emplearse para decisiones de tratamiento o dosificación de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Filtro de Kalman clásico con tendencia lineal local amortiguada (no neuronal) |
| Parametros totales | no disponible (modelo de espacio de estados, sin pesos neuronales) |
| Parametros activos | no aplica |
| Longitud de contexto | 36 pasos de 5 minutos (180 minutos de historial de CGM) |
| Tipos de cuantizacion | fp32 (único formato publicado) |
| Idiomas soportados | no disponible (no aplica; salida numérica) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK, más descriptor JSON (`t1dm-zoo-1`) |

## Arquitectura y entrenamiento

La arquitectura es un filtro de Kalman clásico con un modelo de tendencia lineal local amortiguada. No hay transformer, MoE ni SSM: el modelo mantiene un estado latente (nivel y tendencia de la glucosa) que se actualiza recursivamente con cada observación de CGM y se proyecta hacia el futuro. La banda de incertidumbre se genera mediante desplazamientos fijos por paso sobre la mediana, con niveles de cuantil 0,05, 0,1, 0,25, 0,5, 0,75, 0,9 y 0,95.

El ajuste se realizó sobre el split de entrenamiento de MetaboNet y sobre DiaData. No se documenta en la model card el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). La innovación técnica destacable es el empaquetado en ExecuTorch con XNNPACK para inferencia en Android, junto con el formato de descriptor `t1dm-zoo-1` que estandariza la interfaz de los modelos del zoo T1DMAI.

## Capacidades

- Predicción de glucosa sanguínea cada 5 minutos para horizontes de 30, 60, 90 y 120 minutos.
- Salida probabilística: mediana más banda de cuantiles (0,05 a 0,95) por paso.
- Detección de excursiones hipoglucémicas (por debajo de 70 mg/dL) e hiperglucémicas (por encima de 180 mg/dL) a partir de los bordes de la banda (q25 para hipo, q75 para hiper).
- Entrada exclusivamente de glucosa: ignora dosis de insulina, carbohidratos u otras covariables, por lo que ambas variantes del zoo producen la misma predicción.
- Ejecución en dispositivo Android mediante ExecuTorch y XNNPACK en fp32.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en predicción de glucemia: línea base clásica para comparar con modelos neuronales del zoo T1DMAI en el leaderboard de MetaboNet, gracias a sus métricas publicadas por horizonte.
- Aplicaciones móviles de monitorización de CGM: el modelo corre en Android vía ExecuTorch con un contexto de 36 pasos, lo que permite integrarlo en T1DMDROID sin infraestructura de servidor.
- Generación de alarmas de hipoglucemia: usando el borde q25 de la banda por debajo de 70 mg/dL se obtiene una sensibilidad de 0,80 a 30 minutos, útil para sistemas de aviso temprano en investigación.
- Generación de alarmas de hiperglucemia: el borde q75 por encima de 180 mg/dL alcanza una sensibilidad de 0,91 a 30 minutos, adecuado para prototipos de alerta.
- Evaluación de incertidumbre en series temporales biomédicas: la cobertura empírica de la banda (54,7 % para el intervalo 25-75 y 92,4 % para el 5-95 a 30 minutos) sirve para estudiar calibración de intervalos de predicción.
- Reproducción de experimentos: el descriptor `t1dm-zoo-1` y los ficheros `.pte` permiten replicar las evaluaciones del leaderboard en entornos de investigación con Android o emuladores.
- Docencia en filtrado bayesiano: ejemplo real de filtro de Kalman aplicado a datos fisiológicos con métricas clínicas (Clarke, CG-EGA, DTS).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el leaderboard en vivo de MetaboNet. Se muestran los horizontes de 30, 60 y 90 minutos; el de 120 minutos no está incluido en la información disponible.

Horizonte 30 min:

| Prediccion | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Solo glucosa, mediana | 22,2 | 15,3 | 11,4 | +0,1 | 24,5 | 84,2 | 98,8 | 83,8 | 99,1 |
| Solo glucosa, banda 25-75 | 15,8 | 7,2 | 5,1 | -0,8 | 17,6 | 92,6 | 99,4 | 92,5 | 99,6 |

Horizonte 60 min:

| Prediccion | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Solo glucosa, mediana | 38,5 | 27,2 | 20,4 | +0,2 | 43,9 | 63,5 | 96,2 | 63,3 | 95,2 |
| Solo glucosa, banda 25-75 | 26,1 | 12,3 | 8,6 | -1,2 | 30,6 | 84,9 | 98,2 | 84,8 | 98,1 |

Horizonte 90 min:

| Prediccion | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Solo glucosa, mediana | 48,8 | 35,1 | 26,3 | +0,2 | 56,8 | 52,5 | 94,0 | 52,3 | 91,4 |
| Solo glucosa, banda 25-75 | 31,7 | 15,0 | 10,6 | -1,1 | 38,2 | 81,5 | 97,2 | 81,4 | 97,0 |

Detección de excursiones a 30 min:

| Prediccion | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Solo glucosa, mediana | 0,52 | 0,38 | 0,42 | 0,85 | 0,82 | 0,79 |
| Solo glucosa, banda 25-75 | 0,80 | 0,25 | 0,42 | 0,91 | 0,73 | 0,76 |

Cobertura de banda a 30 min (nominal 50 % y 90 %):

| Dosis | Cobertura 25-75 % | Cobertura 5-95 % | Anchura 25-75 | Anchura 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| Solo glucosa | 54,7 | 92,4 | 23,1 | 79,8 | 4,89 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es un filtro de Kalman empaquetado en ExecuTorch, sin pesos neuronales densos.
- GPU recomendadas: no aplica; el destino es CPU móvil (Android) con backend XNNPACK.
- Cabe en cualquier dispositivo Android moderno; el tamaño del repositorio es de 0,0 GB.
- Opciones de despliegue: ExecuTorch con XNNPACK en Android (aplicación T1DMDROID); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos del zoo T1DMAI ni alternativas comparables con parámetros, contexto o licencia documentados. Como referencia cualitativa, el zoo T1DMAI incluye otros modelos (el propio autor lo cita como "zoo"), pero no se detallan sus especificaciones en la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente en investigación: no es un dispositivo médico, no está validado clínicamente y no debe usarse para decisiones de tratamiento ni dosificación de insulina.
- El modelo solo lee glucosa; ignora dosis de insulina, carbohidratos y otras covariables, por lo que no captura el efecto de las intervenciones.
- El rendimiento se degrada con el horizonte: a 90 minutos la mediana cae a Clarke A de 52,5 y la sensibilidad de hipoglucemia baja a 0,18.
- La PPV de hipoglucemia es baja (0,25 a 30 minutos con la banda), lo que implica una tasa elevada de falsos positivos en las alarmas.
- El contexto está limitado a 36 pasos de 5 minutos (180 minutos de historial).
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo puede producir predicciones mal calibradas fuera de la distribución de MetaboNet y DiaData.
- Licencia MIT: permite uso comercial, pero el aviso de "research use only" del autor debe respetarse en cualquier despliegue clínico.
- Solo se publica en fp32 para ExecuTorch/XNNPACK; no hay variantes GGUF, safetensors ni cuantizaciones alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/kalman-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Repositorio T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificación del formato `t1dm-zoo-1`: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
