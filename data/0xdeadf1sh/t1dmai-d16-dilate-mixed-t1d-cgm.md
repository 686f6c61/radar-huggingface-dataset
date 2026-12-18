# 0xdeadf1sh/t1dmai-d16-dilate-mixed-t1d-cgm

## Resumen

T1DMAI D16 DILATE mixed es un modelo de series temporales basado en transformer, desarrollado por el usuario 0xdeadf1sh, que predice niveles de glucosa en sangre para pacientes con diabetes tipo 1 a partir de datos de monitorizacion continua de glucosa (CGM), insulina y comidas. El modelo genera pronosticos cada 5 minutos para las siguientes 2 horas (120 minutos) en mg/dL, proporcionando tanto una mediana como una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95).

Se trata de un modelo preentrenado en trazas del simulador polyphemus-sim y posteriormente adaptado mediante un adaptador LoRA de rango 1 (3771 parametros) sobre los dias de entrenamiento del dataset "Type 1 diabetes, one person - CGM, insulin and meals". El modelo se distribuye en formato ExecuTorch con backend XNNPACK en fp32, pensado para ejecutarse en Android a traves del proyecto polyphemus-android. Su relevancia radica en que ofrece pronosticos probabilistas (bandas de cuantiles) para la deteccion temprana de hipoglucemias e hiperglucemias, con una ventana de contexto de 2016 pasos de 5 minutos (7 dias).

Es importante senalar que el modelo es exclusivamente para investigacion: no es un dispositivo medico, no esta validado clinicamente y no debe usarse para decisiones de tratamiento o dosificacion de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con forma DILATE y perdida de timing |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2016 pasos de 5 minutos (7 dias) |
| Tipos de cuantizacion | fp32 (unico formato distribuido) |
| Idiomas soportados | no aplica (modelo de series temporales, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch (.pte) con backend XNNPACK, descriptor JSON y fichero de cabeza (.head.bin) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer entrenada con una forma DILATE (Discrete Interval Learning with Adaptive Temporal Embeddings) y una perdida de timing especifica para series temporales. La salida es probabilista: produce una mediana y siete niveles de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) para cada horizonte de prediccion, lo que permite construir bandas de incertidumbre.

El entrenamiento se realizo en dos fases. Primero, preentrenamiento sobre trazas generadas por el simulador polyphemus-sim, que mezcla pacientes con inyeccion multiple, bombas con sensor aumentado y sistemas de administracion automatica de insulina (AID). Despues, adaptacion con un adaptador LoRA de rango 1 (3771 parametros) sobre los dias de entrenamiento del dataset "Type 1 diabetes, one person - CGM, insulin and meals". Se distribuyen dos variantes: `t1dmai-d16-dilate-mixed-lora` (simulador + LoRA) y `t1dmai-d16-dilate-mixed` (solo simulador). No se especifica el numero de tokens ni la composicion detallada del dataset de entrenamiento.

## Capacidades

- Pronostico de glucosa en sangre cada 5 minutos para los siguientes 120 minutos, en mg/dL.
- Salida probabilista con mediana y banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95).
- Deteccion de hipoglucemia (por debajo de 70 mg/dL) e hiperglucemia (por encima de 180 mg/dL) mediante los bordes de la banda (q25 para hipo, q75 para hiper).
- Acepta como entrada dosis de insulina y carbohidratos, con evaluacion en cuatro configuraciones: insulina + carbohidratos, solo insulina, solo carbohidratos, sin dosis y solo dosis pasadas.
- Ejecucion en Android mediante ExecuTorch y XNNPACK.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Investigacion en prediccion de glucosa: el modelo permite evaluar tecnicas de forecasting probabilista en series CGM con datos reales de un paciente, comparando configuraciones de entrada (con y sin dosis de insulina/carbohidratos).
- Deteccion temprana de hipoglucemia en estudios clinicos: los bordes q25 de la banda permiten generar alarmas con sensibilidad del 74-81% y PPV del 53-70% segun configuracion, util para analizar umbrales de alarma en entornos de investigacion.
- Desarrollo de aplicaciones Android de investigacion: al distribuirse en ExecuTorch con XNNPACK, puede integrarse en prototipos moviles del proyecto polyphemus-android para inferencia local sin conexion.
- Evaluacion de simuladores: el modelo preentrenado solo con simulador (`t1dmai-d16-dilate-mixed`) sirve para medir la brecha entre datos simulados y reales frente a la variante con LoRA.
- Analisis de sensibilidad a dosis: las cuatro configuraciones de entrada permiten estudiar cuanto aporta la informacion de insulina y carbohidratos al pronostico, util para disenar futuros modelos o sensores.
- Benchmarking de metricas de forecasting: el modelo publica resultados en RMSE, MAE, MARD, Clarke, DTS, CG-EGA y deteccion de excursiones, sirviendo como linea base reproducible para nuevos modelos de prediccion de glucosa.

## Benchmarks y rendimiento

Resultados de la variante `t1dmai-d16-dilate-mixed-lora` sobre los ultimos 35 dias del dataset (5980 origenes de pronostico, horizonte de 30 minutos):

| Forecast | RMSE | MAE | MARD % | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 13.5 | 9.8 | 8.2 | 92.8 | 99.2 | 92.7 | 100.0 |
| Insulina + carbohidratos, banda 25-75 | 9.1 | 4.6 | 3.7 | 97.1 | 99.5 | 97.0 | 100.0 |
| Solo insulina, mediana | 15.7 | 11.3 | 9.4 | 89.2 | 99.3 | 89.0 | 99.9 |
| Solo insulina, banda 25-75 | 11.4 | 6.1 | 5.0 | 94.8 | 99.6 | 94.7 | 100.0 |
| Solo carbohidratos, mediana | 13.9 | 10.0 | 8.2 | 92.6 | 99.2 | 92.6 | 100.0 |
| Solo carbohidratos, banda 25-75 | 9.7 | 5.0 | 4.0 | 96.6 | 99.4 | 96.5 | 100.0 |
| Sin dosis, mediana | 16.8 | 12.2 | 10.2 | 86.5 | 98.8 | 86.3 | 99.8 |
| Sin dosis, banda 25-75 | 13.7 | 8.4 | 7.0 | 91.2 | 99.2 | 91.1 | 99.9 |
| Solo dosis pasadas, mediana | 16.3 | 11.4 | 9.3 | 89.9 | 99.3 | 89.7 | 99.9 |
| Solo dosis pasadas, banda 25-75 | 12.2 | 6.3 | 4.9 | 94.4 | 99.6 | 94.3 | 100.0 |

Deteccion de excursiones (banda 25-75, lectura de bordes de alarma):

| Forecast | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, banda 25-75 | 0.74 | 0.58 | 0.65 | 0.85 | 0.77 | 0.80 |
| Solo insulina, banda 25-75 | 0.81 | 0.53 | 0.64 | 0.79 | 0.81 | 0.79 |
| Solo carbohidratos, banda 25-75 | 0.74 | 0.70 | 0.71 | 0.85 | 0.79 | 0.81 |
| Sin dosis, banda 25-75 | 0.58 | 0.59 | 0.57 | 0.81 | 0.78 | 0.78 |
| Solo dosis pasadas, banda 25-75 | 96.3 (AP hypo CG-EGA) | no disponible | no disponible | no disponible | no disponible | no disponible |

Los resultados completos por horizonte para ambas variantes estan en `metrics.json` del repositorio. No se proporcionan comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada: no disponible (el repo ocupa 0.0 GB y los pesos se distribuyen en fp32 para ejecucion en dispositivo; el tamano exacto del fichero .pte no se detalla).
- GPU recomendadas: no aplica para el caso de uso principal (inferencia en Android con XNNPACK); para entrenamiento o evaluacion en servidor no se especifican requisitos.
- Cabe en GPU consumer: si, previsiblemente por el formato ExecuTorch y el tamano reducido del adaptador LoRA (3771 parametros), aunque no se publican cifras de VRAM.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (unico formato distribuido); no se ofrecen versiones GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos similares en la informacion disponible. El modelo no incluye referencias a alternativas de forecasting de glucosa ni a otros modelos de series temporales comparables.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: no es un dispositivo medico, no esta validado clinicamente y no debe usarse para decisiones de tratamiento ni dosificacion de insulina.
- Entrenado y evaluado sobre los datos de un unico paciente (dataset "Type 1 diabetes, one person"), por lo que la generalizacion a otras personas no esta demostrada.
- El adaptador LoRA se entreno sobre los dias de entrenamiento del dataset; la evaluacion se realizo sobre los ultimos 35 dias, que el adaptador nunca vio, pero el preentrenamiento con simulador puede introducir sesgos respecto a datos reales.
- El 0.8% de los origenes de pronostico no tienen prediccion del modelo y usan la ultima lectura como fallback.
- La sensibilidad de deteccion de hipoglucemia en la mediana es baja (0.44-0.64 segun configuracion), lo que limita su uso como alarma directa sin umbrales adicionales.
- La licencia MIT permite uso comercial, pero la advertencia de "research use only" y la ausencia de validacion clinica deben respetarse en cualquier despliegue.
- No se especifican sesgos demograficos ni limitaciones de contexto mas alla de la ventana de 2016 pasos (7 dias).
- El modelo no procesa texto ni otros idiomas; es exclusivamente un modelo numerico de series temporales.

## Enlaces

- Hugging Face: https://huggingface.co/0xdeadf1sh/t1dmai-d16-dilate-mixed-t1d-cgm
- Dataset: https://huggingface.co/datasets/0xdeadf1sh/t1d-cgm-insulin-meals
- Simulador polyphemus-sim: https://github.com/0xdeadf1sh/polyphemus-sim
- Proyecto polyphemus-ai: https://github.com/0xdeadf1sh/polyphemus-ai
- Aplicacion Android polyphemus-android: https://github.com/0xdeadf1sh/polyphemus-android
- Especificacion de inferencia: https://github.com/0xdeadf1sh/polyphemus-common/blob/main/SPEC/inference.md
