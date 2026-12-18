# 0xdeadf1sh/t1dmai-d16-mse-mdi-t1d-cgm

## Resumen

T1DMAI D16 MSE MDI es un modelo de series temporales basado en transformer, desarrollado por 0xdeadf1sh, disenado para predecir glucemia en pacientes con diabetes tipo 1. El modelo pronostica valores de glucosa en sangre cada 5 minutos para las siguientes 2 horas (120 minutos) en mg/dL, proporcionando tanto una mediana como una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95). Es parte del ecosistema polyphemus-ai y esta optimizado para ejecutarse en Android mediante ExecuTorch y XNNPACK.

El modelo se entreno primero en trazas simuladas de pacientes con inyecciones multiples diarias (MDI) usando polyphemus-sim, y posteriormente se adapto con un adaptador LoRA de rango 1 (3771 parametros) sobre los dias de entrenamiento de un dataset real de un paciente con diabetes tipo 1. El contexto es de 2016 pasos de 5 minutos (7 dias). Se distribuye en formato ExecuTorch fp32 y su licencia es MIT, aunque el autor marca explicitamente que es solo para investigacion y no para uso clinico ni para decisiones de dosificacion de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2016 pasos de 5 minutos (7 dias) |
| Tipos de cuantizacion | fp32 (ExecuTorch, XNNPACK) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch (.pte) con descriptor JSON y head binario |

## Arquitectura y entrenamiento

El modelo es un transformer entrenado con perdida MSE sobre pacientes simulados con regimen de inyecciones multiples diarias (MDI). Se preentreno con trazas generadas por polyphemus-sim y despues se adapto mediante un adaptador LoRA de rango 1 con 3771 parametros sobre los dias de entrenamiento del dataset "Type 1 diabetes, one person - CGM, insulin and meals". La salida del modelo incluye una mediana y una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) generada directamente por el modelo.

El modelo procesa entradas de contexto de 2016 pasos de 5 minutos (7 dias de historial) y produce pronosticos para los siguientes 120 minutos (24 pasos de 5 minutos). La evaluacion se realizo sobre los ultimos 35 dias del dataset real, con 5980 origenes de pronostico, probando diferentes configuraciones de entrada de dosis (insulina y carbohidratos, solo insulina, solo carbohidratos, sin dosis, y solo dosis pasadas). El 99.2% de los origenes tienen pronostico del modelo; el resto usa la ultima lectura.

## Capacidades

- Pronostico de glucemia en sangre cada 5 minutos para las siguientes 2 horas en mg/dL.
- Generacion de mediana y banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) para cuantificar incertidumbre.
- Soporte de multiples configuraciones de entrada: insulina y carbohidratos, solo insulina, solo carbohidratos, sin dosis, y solo dosis pasadas.
- Deteccion de excursiones hipoglucemicas (por debajo de 70 mg/dL) e hiperglucemicas (por encima de 180 mg/dL) mediante umbrales en los bordes de la banda.
- Ejecucion en dispositivos Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo numerico de series temporales).

## Casos de uso

- Monitorizacion continua de glucosa en investigacion: el modelo puede integrarse en pipelines de analisis de datos de CGM para generar pronosticos a 2 horas y evaluar la deteccion temprana de hipoglucemias e hiperglucemias en cohortes de estudio.
- Evaluacion de algoritmos de alerta temprana: los bordes de la banda (q25 y q75) permiten construir alarmas de hipoglucemia e hiperglucemia con sensibilidad y PPV medibles, util para comparar estrategias de deteccion en entornos de investigacion.
- Simulacion y validacion de estrategias de dosificacion en entornos simulados: el modelo acepta diferentes configuraciones de dosis (insulina, carbohidratos, ambas o ninguna) y permite estudiar como cambia el pronostico segun la informacion disponible.
- Investigacion sobre incertidumbre en pronostico de glucosa: la salida de cuantiles permite analizar calibracion y fiabilidad de las bandas de prediccion mediante diagramas de fiabilidad y metricas como CG-EGA.
- Desarrollo de aplicaciones Android de investigacion: al ejecutarse con ExecuTorch y XNNPACK, el modelo puede desplegarse en dispositivos moviles para experimentos de inferencia local sin conexion.
- Analisis retrospectivo de datos de un paciente: con 5980 origenes de pronostico en 35 dias, el modelo sirve para estudiar el rendimiento por horizonte temporal y por configuracion de dosis en datos reales de un unico paciente.

## Benchmarks y rendimiento

Resultados de `t1dmai-d16-mse-mdi-lora` a 30 minutos (5980 origenes, ultimos 35 dias del dataset real):

| Forecast | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 13.3 | 9.7 | 8.1 | -2.0 | 14.2 | 92.6 | 99.3 | 92.5 | 100.0 |
| Insulina + carbohidratos, banda 25-75 | 9.5 | 5.2 | 4.3 | -1.5 | 10.2 | 96.3 | 99.5 | 96.2 | 100.0 |
| Solo insulina, mediana | 17.8 | 12.6 | 10.2 | -8.1 | 19.0 | 86.8 | 99.5 | 86.6 | 99.9 |
| Solo insulina, banda 25-75 | 13.4 | 7.1 | 5.5 | -5.5 | 14.4 | 93.0 | 99.7 | 92.9 | 100.0 |
| Solo carbohidratos, mediana | 13.6 | 10.1 | 8.4 | -0.9 | 14.4 | 91.9 | 99.3 | 91.7 | 100.0 |
| Solo carbohidratos, banda 25-75 | 9.8 | 5.6 | 4.6 | -0.8 | 10.4 | 96.2 | 99.6 | 96.1 | 100.0 |
| Sin dosis, mediana | 17.2 | 12.4 | 10.2 | -5.8 | 18.2 | 87.1 | 99.6 | 86.9 | 99.9 |
| Sin dosis, banda 25-75 | 12.8 | 6.9 | 5.4 | -3.9 | 13.6 | 93.2 | 99.7 | 93.1 | 99.9 |
| Solo dosis pasadas, mediana | 16.1 | 11.6 | 9.6 | -3.0 | 17.2 | 88.1 | 99.3 | 87.8 | 100.0 |
| Solo dosis pasadas, banda 25-75 | 12.6 | 7.2 | 5.8 | -2.7 | 13.5 | 93.1 | 99.7 | 93.0 | 100.0 |

Deteccion de excursiones a 30 minutos (sensibilidad, PPV y MCC):

| Forecast | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 0.61 | 0.65 | 0.62 | 0.73 | 0.90 | 0.80 |
| Insulina + carbohidratos, banda 25-75 | 0.73 | 0.54 | 0.61 | 0.88 | 0.79 | 0.82 |
| Solo insulina, mediana | 0.78 | 0.46 | 0.59 | 0.62 | 0.95 | 0.76 |
| Solo insulina, banda 25-75 | 0.87 | 0.31 | 0.50 | 0.78 | 0.88 | 0.82 |
| Solo carbohidratos, mediana | 0.55 | 0.65 | 0.59 | 0.80 | 0.82 | 0.80 |
| Solo carbohidratos, banda 25-75 | 0.73 | 0.56 | 0.62 | 0.91 | 0.75 | 0.81 |
| Sin dosis, mediana | 0.71 | 0.49 | 0.58 | 0.60 | 0.86 | 0.70 |
| Sin dosis, banda 25-75 | 0.86 | 0.32 | 0.50 | 0.82 | 0.81 | 0.81 |
| Solo dosis pasadas, mediana | 0.61 | 0.60 | 0.59 | 0.71 | 0.86 | 0.77 |
| Solo dosis pasadas, banda 25-75 | 0.76 | 0.47 | 0.59 | 0.83 | 0.78 | 0.79 |

Los valores por horizonte para ambos ids (`t1dmai-d16-mse-mdi-lora` y `t1dmai-d16-mse-mdi`) estan en `metrics.json` del repositorio. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo se distribuye en fp32 para ExecuTorch; el tamano del repo es 0.0 GB, lo que sugiere un modelo muy pequeno, pero no se especifica el numero de parametros).
- GPU recomendadas: no disponible; el modelo esta orientado a ejecucion en Android con XNNPACK, no a GPU de servidor.
- Cabe en consumer GPU: no disponible; esta disenado para ejecucion en dispositivos moviles Android mediante ExecuTorch.
- Opciones de despliegue: ExecuTorch con XNNPACK (formato .pte con descriptor JSON y head binario). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo pertenece a la categoria de pronostico de series temporales aplicado a CGM en diabetes tipo 1, pero no se incluyen referencias a alternativas como modelos de pronostico de glucosa basados en LSTM, GRU o transformers especificos del dominio.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: el autor indica explicitamente que no es un dispositivo medico, no esta validado clinicamente y nunca debe usarse para tratamiento ni para decisiones de dosificacion de insulina.
- Entrenado solo con pacientes simulados MDI y adaptado con LoRA sobre los dias de entrenamiento de un unico paciente real; la generalizacion a otros pacientes o a otros regimenes (por ejemplo, bomba de insulina) no esta validada.
- Evaluacion sobre los ultimos 35 dias de un unico paciente (5980 origenes); no hay validacion multi-paciente ni externa.
- El 0.8% de los origenes no tienen pronostico del modelo y usan la ultima lectura.
- El modelo no procesa texto ni idiomas; es un modelo numerico de series temporales.
- La licencia MIT permite uso comercial, pero la advertencia de "research use only" y la falta de validacion clinica limitan su uso en produccion sanitaria.
- Riesgo de alucinacion en el sentido de pronosticos poco fiables en regimenes o poblaciones fuera de la distribucion de entrenamiento; las metricas de deteccion de hipoglucemia muestran PPV bajos en algunas configuraciones (por ejemplo, 0.31 en solo insulina con banda 25-75).
- No se dispone de informacion sobre sesgos demograficos, edad, tipo de sensor CGM ni condiciones comorbidas.

## Enlaces

- Hugging Face: https://huggingface.co/0xdeadf1sh/t1dmai-d16-mse-mdi-t1d-cgm
- Dataset: https://huggingface.co/datasets/0xdeadf1sh/t1d-cgm-insulin-meals
- Simulador polyphemus-sim: https://github.com/0xdeadf1sh/polyphemus-sim
- Proyecto polyphemus-ai: https://github.com/0xdeadf1sh/polyphemus-ai
- App Android polyphemus-android: https://github.com/0xdeadf1sh/polyphemus-android
- Especificacion de inferencia: https://github.com/0xdeadf1sh/polyphemus-common/blob/main/SPEC/inference.md
