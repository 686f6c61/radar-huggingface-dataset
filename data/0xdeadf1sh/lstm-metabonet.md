# 0xdeadf1sh/lstm-metabonet

## Resumen

LSTM - MetaboNet es un modelo de prediccion de glucosa en sangre para pacientes con diabetes tipo 1, desarrollado por el usuario 0xdeadf1sh y publicado en Hugging Face. Se trata de una red LSTM que, a partir de dos horas de historial de monitorizacion continua de glucosa (CGM) en pasos de 5 minutos, genera un pronostico de los proximos 120 minutos en mg/dL: una mediana y una banda de cuantiles (0,05, 0,1, 0,25, 0,5, 0,75, 0,9, 0,95) construida mediante desplazamientos fijos por paso alrededor de esa mediana.

El modelo forma parte del zoo T1DMAI y esta pensado para ejecutarse en Android mediante T1DMDROID, usando ExecuTorch con el backend XNNPACK en fp32. Se distribuye en dos variantes: `zoo-lstm`, que recibe dosis de insulina y carbohidratos posteriores al origen del pronostico, y `zoo-lstm-causal`, que solo ve las dosis anteriores al origen. Ambas comparten una ventana de contexto de 24 pasos (2 horas).

Es relevante por su enfoque practico de despliegue en dispositivo (on-device) para una tarea de series temporales con requisitos de cuantificacion de incertidumbre, y por publicar una evaluacion detallada con metricas clinicas estandar (RMSE, MARD, Clarke, DTS, CG-EGA, deteccion de hipo/hiperglucemia y cobertura de bandas). El autor advierte explicitamente que es de uso exclusivamente de investigacion y que no es un dispositivo medico ni esta validado clinicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (red recurrente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 24 pasos de 5 minutos (2 horas de historial) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK; descriptor JSON `t1dm-zoo-1` |

## Arquitectura y entrenamiento

El modelo es una LSTM profunda que consume una ventana de 24 pasos temporales (2 horas a resolucion de 5 minutos) y produce un pronostico multi-horizonte de 120 minutos. La salida se estructura en una mediana y una banda de cuantiles (0,05, 0,1, 0,25, 0,5, 0,75, 0,9, 0,95) generada mediante desplazamientos fijos por paso alrededor de la mediana, en lugar de un cabezal de cuantiles aprendido de forma independiente. El modelo se exporta a ExecuTorch con XNNPACK en fp32 para inferencia en Android.

El entrenamiento se realizo sobre el split de entrenamiento de MetaboNet y sobre DiaData. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial (no aplicables en este dominio). La evaluacion se realiza sobre el leaderboard en vivo de MetaboNet, con cinco configuraciones de dosis: insulina y carbohidratos dados, solo insulina, solo carbohidratos, sin dosis y solo dosis pasadas (modelo causal).

## Capacidades

- Prediccion de glucosa en sangre en mg/dL a horizontes de 30, 60 y 120 minutos con pasos de 5 minutos.
- Pronostico probabilistico mediante banda de cuantiles (0,05 a 0,95) alrededor de la mediana.
- Dos modos de entrada de dosis: con dosis futuras conocidas (`zoo-lstm`) y solo con dosis pasadas (`zoo-lstm-causal`).
- Deteccion de excursiones de hipoglucemia (por debajo de 70 mg/dL) e hiperglucemia (por encima de 180 mg/dL) a partir de los bordes de la banda (q25 y q75).
- Inferencia on-device en Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo numerico de series temporales.

## Casos de uso

- Investigacion en prediccion de glucosa: el modelo sirve como linea base reproducible para comparar arquitecturas LSTM frente a alternativas en el benchmark MetaboNet, con metricas clinicas estandar ya publicadas.
- Prototipado de aplicaciones moviles de monitorizacion: al ejecutarse con ExecuTorch en Android, permite integrar un pronostico de 2 horas directamente en el telefono sin depender de la nube, usando el descriptor `t1dm-zoo-1`.
- Estudio de deteccion temprana de hipoglucemia: los bordes q25 de la banda permiten generar alarmas con sensibilidad del 0,81 y PPV de 0,30 en la configuracion insulina+carbohidratos a 30 minutos, util para analizar el compromiso entre sensibilidad y falsos positivos.
- Analisis de incertidumbre en series temporales clinicas: la calibracion de bandas (cobertura del 57,3 % en la banda 25-75 y del 93,7 % en la 5-95 con dosis completas a 30 minutos) permite estudiar tecnicas de cuantificacion de incertidumbre con offsets fijos frente a metodos aprendidos.
- Evaluacion de escenarios contrafactuales de dosis: las variantes con dosis dadas, solo insulina, solo carbohidratos y sin dosis permiten analizar como cambia el pronostico segun la informacion disponible en el origen.
- Educacion y divulgacion: como ejemplo de pipeline completo de investigacion en salud (entrenamiento, exportacion a ExecuTorch, evaluacion con Clarke, DTS y CG-EGA) para cursos de machine learning aplicado a series temporales.

## Benchmarks y rendimiento

Resultados a 30 minutos sobre el leaderboard de MetaboNet (mg/dL y % en zona):

| Pronostico | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 18,7 | 12,8 | 9,7 | +0,2 | 20,9 | 88,5 | 99,0 | 88,2 | 99,6 |
| Insulina + carbohidratos, banda 25-75 | 13,0 | 5,8 | 4,1 | -0,6 | 14,8 | 94,9 | 99,5 | 94,8 | 99,8 |
| Solo insulina, mediana | 19,7 | 13,6 | 10,2 | -0,2 | 21,9 | 86,8 | 99,0 | 86,5 | 99,5 |
| Solo insulina, banda 25-75 | 13,8 | 6,3 | 4,5 | -0,9 | 15,7 | 94,1 | 99,5 | 93,9 | 99,8 |
| Solo carbohidratos, mediana | 22,6 | 15,8 | 12,0 | +0,4 | 24,9 | 82,9 | 98,7 | 82,5 | 99,0 |
| Solo carbohidratos, banda 25-75 | 16,5 | 8,1 | 5,9 | -0,7 | 18,5 | 91,4 | 99,3 | 91,2 | 99,5 |
| Sin dosis, mediana | 21,8 | 15,1 | 11,3 | +0,3 | 24,1 | 84,5 | 98,8 | 84,2 | 99,1 |
| Sin dosis, banda 25-75 | 15,9 | 7,5 | 5,4 | -0,9 | 17,8 | 92,3 | 99,4 | 92,2 | 99,6 |
| Solo dosis pasadas, mediana | 21,2 | 14,7 | 11,1 | +0,4 | 23,8 | 85,0 | 98,6 | 84,7 | 99,3 |
| Solo dosis pasadas, banda 25-75 | 14,8 | 6,8 | 4,9 | -0,6 | 16,9 | 93,3 | 99,3 | 93,2 | 99,7 |

Deteccion de excursiones a 30 minutos:

| Pronostico | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 0,58 | 0,48 | 0,51 | 0,86 | 0,85 | 0,82 |
| Insulina + carbohidratos, banda 25-75 | 0,81 | 0,30 | 0,47 | 0,92 | 0,76 | 0,79 |
| Solo insulina, mediana | 0,58 | 0,45 | 0,50 | 0,85 | 0,85 | 0,81 |
| Solo insulina, banda 25-75 | 0,80 | 0,29 | 0,46 | 0,91 | 0,76 | 0,78 |
| Solo carbohidratos, mediana | 0,52 | 0,35 | 0,40 | 0,85 | 0,82 | 0,79 |
| Solo carbohidratos, banda 25-75 | 0,76 | 0,25 | 0,41 | 0,90 | 0,73 | 0,76 |
| Sin dosis, mediana | 0,51 | 0,39 | 0,42 | 0,85 | 0,83 | 0,79 |
| Sin dosis, banda 25-75 | 0,78 | 0,27 | 0,43 | 0,90 | 0,74 | 0,76 |
| Solo dosis pasadas, mediana | 0,43 | 0,43 | 0,41 | 0,84 | 0,83 | 0,79 |
| Solo dosis pasadas, banda 25-75 | 0,73 | 0,28 | 0,43 | 0,90 | 0,74 | 0,76 |

Cobertura de bandas a 30 minutos:

| Dosis | Cobertura 25-75 % | Cobertura 5-95 % | Anchura 25-75 | Anchura 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| Insulina + carbohidratos | 57,3 | 93,7 | 20,8 | 72,5 | 4,14 |
| Solo insulina | 55,0 | 92,8 | 20,8 | 72,5 | 4,33 |
| Solo carbohidratos | 49,0 | 90,0 | 20,8 | 72,5 | 4,98 |
| Sin dosis | 51,3 | 90,9 | 20,8 | 72,5 | 4,78 |
| Solo dosis pasadas | 55,2 | 92,7 | 22,7 | 77,9 | 4,68 |

A 60 minutos, la configuracion insulina+carbohidratos con mediana obtiene RMSE 30,3, MAE 21,2, MARD 15,9 %, Clarke A 73,5 y Clarke A+B 97,7; la banda 25-75 obtiene RMSE 20,0, MAE 8,9 y MARD 6,2. La informacion proporcionada no incluye el resto de la tabla de 60 minutos ni datos a 120 minutos.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye en fp32 para ExecuTorch y esta pensado para ejecucion en dispositivo movil, no en GPU de servidor.
- GPU recomendadas: no aplica para el caso de uso previsto (Android con XNNPACK); no se publican requisitos de GPU para inferencia en servidor.
- Compatibilidad con GPU de consumo: no se documenta; el despliegue objetivo es on-device, no en tarjetas graficas de consumo.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato `.pte`), mediante T1DMDROID en Android y el descriptor `t1dm-zoo-1` definido en T1DMCOMMON. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. Como referencia interna, el propio zoo T1DMAI incluye la variante `zoo-lstm-causal`, que comparte arquitectura y contexto (24 pasos) pero solo recibe dosis anteriores al origen; en la evaluacion a 30 minutos rinde peor que `zoo-lstm` con dosis completas (RMSE 21,2 frente a 18,7 en la mediana, y sensibilidad de hipoglucemia 0,73 frente a 0,81 en la banda 25-75). No se conocen otros modelos de la misma categoria con datos publicados en esta ficha.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: no es un dispositivo medico, no esta validado clinicamente y no debe usarse para decisiones de tratamiento ni de dosificacion de insulina.
- Riesgo de alucinacion en sentido amplio: el modelo puede producir pronosticos erroneos, especialmente en excursiones de hipoglucemia, donde la sensibilidad de la mediana cae al 0,43-0,58 y el PPV al 0,35-0,48 segun la configuracion.
- La banda de cuantiles se construye con desplazamientos fijos por paso, no con un cabezal de cuantiles aprendido; la cobertura empirica se desvia de la nominal (57,3 % frente al 50 % en la banda 25-75 con dosis completas).
- El rendimiento decae con el horizonte: a 60 minutos el RMSE de la mediana sube a 30,3 y el Clarke A baja a 73,5 en la mejor configuracion.
- La variante causal pierde precision al no disponer de dosis futuras, lo que limita su uso en escenarios donde se conoce el plan de insulina y carbohidratos.
- Solo se publica en fp32; no hay versiones cuantizadas a int8 ni otras, lo que puede limitar el tamano en dispositivos con poca memoria.
- La licencia MIT permite uso comercial, pero la advertencia de uso exclusivamente de investigacion y la ausencia de validacion clinica desaconsejan cualquier despliegue en produccion sanitaria.
- No se documentan sesgos demograficos ni la composicion del dataset de entrenamiento (MetaboNet y DiaData), por lo que se desconoce su comportamiento en poblaciones no representadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/lstm-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Repositorio T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificacion del descriptor `t1dm-zoo-1`: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
