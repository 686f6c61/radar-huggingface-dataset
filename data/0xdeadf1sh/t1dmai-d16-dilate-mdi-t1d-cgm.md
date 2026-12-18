# 0xdeadf1sh/t1dmai-d16-dilate-mdi-t1d-cgm

## Resumen
T1DMAI D16 DILATE (MDI sim) es un modelo transformer de prediccion de glucosa en sangre para pacientes con diabetes tipo 1 tratados con inyecciones multiples diarias (MDI). Lo desarrolla 0xdeadf1sh y forma parte del ecosistema polyphemus-ai, con despliegue previsto en Android mediante ExecuTorch y XNNPACK.

El modelo predice la glucemia cada 5 minutos para los proximos 120 minutos en mg/dL, devolviendo una mediana y una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95). Se preentreno sobre trazas del simulador polyphemus-sim y se adapto con un adaptador LoRA de rango 1 (3771 parametros) sobre los dias de entrenamiento del dataset publico de un paciente con diabetes tipo 1 (CGM, insulina y comidas). Su relevancia radica en que ofrece prediccion probabilistica ligera y ejecutable en dispositivos moviles, aunque con una advertencia explicita de uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer |
| Parametros totales | no disponible (adaptador LoRA de rango 1 con 3771 parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2016 pasos de 5 minutos (equivale a 7 dias) |
| Tipos de cuantizacion | fp32 (formato ExecuTorch XNNPACK) |
| Idiomas soportados | no aplica (serie temporal numerica) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch (`.pte`), descriptor JSON y fichero de cabeza `.head.bin` |

## Arquitectura y entrenamiento
El modelo es un transformer entrenado con una funcion de perdida de forma y temporizacion DILATE. Trabaja sobre series temporales de monitorizacion continua de glucosa (CGM) junto con entradas de insulina y carbohidratos, con una ventana de contexto de 2016 pasos de 5 minutos. La salida es multi-cuantil: mediana y banda de cuantiles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95, todo generado por el propio modelo.

El entrenamiento se realizo en dos fases. Primero, preentrenamiento sobre trazas generadas por el simulador polyphemus-sim con pacientes MDI simulados. Despues, adaptacion mediante un adaptador LoRA de rango 1 (3771 parametros) sobre los dias de entrenamiento del dataset "Type 1 diabetes, one person - CGM, insulin and meals". Se publican dos variantes: `t1dmai-d16-dilate-mdi-lora` (simulador + LoRA) y `t1dmai-d16-dilate-mdi` (solo simulador). No se especifica el numero de tokens de entrenamiento ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades
- Prediccion de glucosa en sangre cada 5 minutos para un horizonte de 120 minutos en mg/dL.
- Salida probabilistica con mediana y banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95).
- Manejo de multiples configuraciones de entrada: insulina y carbohidratos, solo insulina, solo carbohidratos, sin dosis, o solo dosis pasadas.
- Deteccion de excursiones hipoglucemicas (por debajo de 70 mg/dL) e hiperglucemicas (por encima de 180 mg/dL) a partir de los bordes de la banda.
- Inferencia en dispositivo mediante ExecuTorch y XNNPACK en fp32.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues; es un modelo puramente numerico de series temporales.

## Casos de uso
- Investigacion en prediccion glucemica: el modelo permite evaluar tecnicas de forecasting probabilistico sobre CGM con metricas estandar (Clarke, DTS, CG-EGA) en un dataset publico de un paciente.
- Prototipado de aplicaciones moviles de salud: al compilarse con ExecuTorch y XNNPACK, puede integrarse en una app Android para mostrar predicciones de glucosa a 2 horas sin depender de la nube.
- Estudio de deteccion temprana de hipoglucemia: la banda de cuantiles permite generar alarmas cuando el borde q25 cae por debajo de 70 mg/dL, con sensibilidad de 0.65 y PPV de 0.65 en el escenario de insulina y carbohidratos.
- Analisis de sensibilidad a las entradas de dosis: el modelo se evalua con distintas combinaciones de insulina y carbohidratos, lo que permite estudiar como afecta la informacion de dosis a la precision del pronostico.
- Generacion de datos sinteticos de referencia: la variante entrenada solo con simulador (`t1dmai-d16-dilate-mdi`) sirve como linea base para comparar con la version adaptada con LoRA.
- Validacion de pipelines de inferencia en dispositivo: los ficheros `.pte`, descriptor JSON y `.head.bin` permiten probar el flujo completo de ExecuTorch en hardware movil con el formato de inferencia especificado en polyphemus-common.
- Benchmarking de modelos de series temporales: sus metricas publicadas (RMSE, MAE, MARD, Clarke, DTS, CG-EGA) permiten comparar arquitecturas de forecasting sobre el mismo dataset.

## Benchmarks y rendimiento
Evaluacion sobre los ultimos 35 dias del dataset "Type 1 diabetes, one person - CGM, insulin and meals" (no vistos por el adaptador), con 5980 origenes de pronostico (uno por cada lectura de 5 minutos). El 99,2 % de los origenes tienen pronostico del modelo; el resto usa la ultima lectura. Resultados de `t1dmai-d16-dilate-mdi-lora` a 30 minutos:

| Pronostico | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 14.0 | 10.5 | 9.0 | +2.1 | 14.8 | 90.3 | 99.2 | 90.2 | 100.0 |
| Insulina + carbohidratos, banda 25-75 | 9.1 | 5.1 | 4.4 | +0.8 | 9.7 | 96.1 | 99.5 | 96.1 | 100.0 |
| Solo insulina, mediana | 15.7 | 11.7 | 9.9 | +0.3 | 16.6 | 88.4 | 99.3 | 88.1 | 100.0 |
| Solo insulina, banda 25-75 | 10.4 | 5.6 | 4.7 | -0.6 | 11.0 | 94.9 | 99.6 | 94.9 | 100.0 |
| Solo carbohidratos, mediana | 15.4 | 11.6 | 9.9 | +3.6 | 15.9 | 88.2 | 99.1 | 87.9 | 100.0 |
| Solo carbohidratos, banda 25-75 | 11.8 | 7.5 | 6.4 | +2.5 | 12.2 | 93.1 | 99.4 | 93.1 | 100.0 |
| Sin dosis, mediana | 18.2 | 13.5 | 11.4 | +3.9 | 18.8 | 83.6 | 99.2 | 83.5 | 99.9 |
| Sin dosis, banda 25-75 | 15.4 | 10.1 | 8.5 | +2.9 | 16.0 | 88.1 | 99.4 | 88.0 | 99.9 |
| Solo dosis pasadas, mediana | 15.9 | 11.9 | 10.2 | +2.3 | 16.9 | 86.9 | 99.2 | 86.6 | 100.0 |
| Solo dosis pasadas, banda 25-75 | 11.4 | 6.7 | 5.7 | +0.8 | 12.2 | 93.4 | 99.5 | 93.4 | 100.0 |

Deteccion de excursiones (las filas de banda leen los bordes de alarma, no la proyeccion):

| Pronostico | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 0.50 | 0.79 | 0.62 | 0.79 | 0.83 | 0.80 |
| Insulina + carbohidratos, banda 25-75 | 0.65 | 0.65 | 0.64 | 0.89 | 0.68 | 0.76 |
| Solo insulina, mediana | 0.65 | 0.60 | 0.62 | 0.70 | 0.80 | 0.73 |
| Solo insulina, banda 25-75 | 0.81 | 0.52 | 0.64 | 0.86 | 0.65 | 0.73 |
| Solo carbohidratos, mediana | 0.41 | 0.64 | 0.50 | 0.84 | 0.71 | 0.75 |
| Solo carbohidratos, banda 25-75 | 0.65 | 0.60 | 0.61 | 0.90 | 0.60 | 0.72 |
| Sin dosis, mediana | 0.63 | 0.63 | 0.62 | 0.85 | 0.72 | 0.77 |
| Sin dosis, banda 25-75 | 0.74 | 0.58 | 0.64 | 0.87 | 0.60 | 0.70 |
| Solo dosis pasadas, mediana | 0.57 | 0.72 | 0.63 | 0.77 | 0.82 | 0.78 |

La model card incluye tambien tablas CG-EGA por region (hipo, euglucemia, hiper) para el escenario de 30 minutos, asi como figuras de ejemplos, Clarke, DTS, CG-EGA, horizonte, deteccion y fiabilidad. Los valores por horizonte de ambos identificadores estan en `metrics.json`.

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo se distribuye en fp32 con formato ExecuTorch y el tamano del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeno.
- GPU recomendadas: no disponibles; el objetivo declarado es ejecucion en Android con XNNPACK, no en GPU de servidor.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido (adaptador LoRA de 3771 parametros y repo de 0,0 GB), aunque no se publican requisitos concretos.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato `.pte`), integrado en polyphemus-android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas con otros modelos en la informacion disponible. El modelo pertenece a una categoria muy especifica (forecasting de CGM para diabetes tipo 1 en formato ExecuTorch) y la model card no referencia alternativas.

## Limitaciones y advertencias
- Uso exclusivamente investigador: no es un dispositivo medico, no esta validado clinicamente y nunca debe usarse para decisiones de tratamiento o dosificacion de insulina.
- Entrenado solo con pacientes MDI simulados y adaptado con datos de un unico paciente real; la generalizacion a otros pacientes o a terapias con bomba de insulina no esta demostrada.
- Evaluacion limitada a los ultimos 35 dias de un solo paciente (5980 origenes), sin validacion externa multicentrica.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero si existe riesgo de predicciones erroneas; el 0,8 % de los origenes no tienen pronostico del modelo y usan la ultima lectura.
- Limitaciones de contexto: ventana de 2016 pasos de 5 minutos (7 dias); no se especifica comportamiento con huecos o datos faltantes.
- Restricciones de licencia: MIT permite uso comercial, pero la advertencia de uso investigador y la ausencia de validacion clinica desaconsejan cualquier aplicacion medica en produccion.
- Caveat importante: el modelo no sustituye a un sistema de alerta clinico; las metricas de deteccion de hipoglucemia (sensibilidad 0,50-0,81 segun escenario) son insuficientes para uso clinico autonomo.

## Enlaces
- Hugging Face: https://huggingface.co/0xdeadf1sh/t1dmai-d16-dilate-mdi-t1d-cgm
- Dataset: https://huggingface.co/datasets/0xdeadf1sh/t1d-cgm-insulin-meals
- Simulador polyphemus-sim: https://github.com/0xdeadf1sh/polyphemus-sim
- Proyecto polyphemus-ai: https://github.com/0xdeadf1sh/polyphemus-ai
- App Android polyphemus-android: https://github.com/0xdeadf1sh/polyphemus-android
- Especificacion de inferencia: https://github.com/0xdeadf1sh/polyphemus-common/blob/main/SPEC/inference.md
