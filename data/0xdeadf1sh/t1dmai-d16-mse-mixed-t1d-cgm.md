# 0xdeadf1sh/t1dmai-d16-mse-mixed-t1d-cgm

## Resumen

T1DMAI D16 MSE mixed es un modelo de prediccion de glucosa sanguinea para pacientes con diabetes tipo 1, desarrollado por el usuario 0xdeadf1sh dentro del proyecto polyphemus-ai. Se trata de un transformer de series temporales que pronostica la glucosa capilar cada 5 minutos para las siguientes 2 horas (120 minutos) en mg/dL, proporcionando una mediana y una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) generada directamente por el modelo.

El modelo se entrena con perdida MSE sobre trazas simuladas de pacientes con diabetes tipo 1 (mezcla de inyeccion, bombas con sensor y sistemas AID), preentrenado en el simulador polyphemus-sim y adaptado mediante un adaptador LoRA de rango 1 (3771 parametros) sobre los dias de entrenamiento del dataset "Type 1 diabetes, one person - CGM, insulin and meals". Su relevancia radica en que es un modelo pequeno, empaquetado en ExecuTorch con XNNPACK en fp32, pensado para ejecutarse en Android (proyecto polyphemus-android), lo que lo hace adecuado para investigacion en dispositivos moviles.

Es importante senalar que se trata de un modelo exclusivamente de investigacion: no es un dispositivo medico, no esta validado clinicamente y no debe usarse para decisiones de tratamiento o dosificacion de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (series temporales) |
| Parametros totales | no disponible (adaptador LoRA de rango 1 con 3771 parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2016 pasos de 5 minutos |
| Tipos de cuantizacion | fp32 (ExecuTorch, XNNPACK) |
| Idiomas soportados | no disponible (modelo numerico de series temporales) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch (.pte) con descriptor JSON y head binario (.head.bin) |

## Arquitectura y entrenamiento

El modelo es un transformer disenado para forecasting de series temporales, con una ventana de contexto de 2016 pasos de 5 minutos (equivalente a 7 dias de lecturas continuas de CGM). Predice la glucosa en mg/dL cada 5 minutos durante los proximos 120 minutos, emitiendo tanto una mediana como una banda de cuantiles en los niveles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95, todos generados por el propio modelo.

El entrenamiento se realiza con perdida MSE sobre trazas simuladas de pacientes con diabetes tipo 1 que cubren un mix de escenarios: inyeccion multiple, bombas con sensor augmentado y sistemas de administracion automatizada de insulina (AID). El preentrenamiento se hace sobre el simulador polyphemus-sim y posteriormente se aplica un adaptador LoRA de rango 1 con 3771 parametros sobre los dias de entrenamiento del dataset "Type 1 diabetes, one person - CGM, insulin and meals". Se distribuyen dos variantes: `t1dmai-d16-mse-mixed-lora` (simulador + LoRA) y `t1dmai-d16-mse-mixed` (solo simulador). El modelo se empaqueta en formato ExecuTorch con backend XNNPACK en fp32 para su despliegue en Android.

## Capacidades

- Pronostico de glucosa sanguinea cada 5 minutos para un horizonte de 120 minutos en mg/dL.
- Generacion de banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) ademas de la mediana, lo que permite cuantificar incertidumbre.
- Soporte de diferentes configuraciones de entrada de dosis: insulina y carbohidratos, solo insulina, solo carbohidratos, sin dosis, o solo dosis pasadas (con la ventana de pronostico a cero).
- Deteccion de excursiones hipoglucemicas (por debajo de 70 mg/dL) e hiperglucemicas (por encima de 180 mg/dL) mediante umbrales en los bordes de la banda (q25 para hipo, q75 para hiper).
- Ejecucion en dispositivos Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues (es un modelo numerico de series temporales).

## Casos de uso

- Investigacion en prediccion de glucosa para diabetes tipo 1: el modelo permite evaluar tecnicas de forecasting a 2 horas sobre datos de CGM, con metricas como RMSE, MAE, MARD, Clarke y DTS, en un entorno reproducible.
- Desarrollo de aplicaciones Android de monitorizacion: al estar empaquetado en ExecuTorch con XNNPACK, puede integrarse en apps moviles para mostrar pronosticos de glucosa e incertidumbre asociada en tiempo real.
- Estudio de deteccion temprana de hipoglucemia: los bordes q25 de la banda permiten generar alarmas de hipoglucemia con sensibilidad y PPV medibles, util para investigar sistemas de alerta.
- Analisis de sensibilidad a la informacion de dosis: el modelo permite comparar escenarios con y sin datos de insulina/carbohidratos, util para estudiar cuanto aporta cada variable al pronostico.
- Benchmarking de modelos de series temporales en el dominio clinico: sirve como referencia para comparar arquitecturas transformer frente a modelos clasicos en prediccion de CGM.
- Simulacion y validacion de algoritmos de control: los pronosticos con banda de cuantiles pueden alimentar simulaciones de lazo cerrado en investigacion sobre sistemas AID.
- Educacion y prototipado: el modelo y su simulador asociado (polyphemus-sim) permiten experimentar con tecnicas de forecasting sin necesidad de datos clinicos reales.

## Benchmarks y rendimiento

Resultados de evaluacion sobre los ultimos 35 dias del dataset "Type 1 diabetes, one person - CGM, insulin and meals" (5980 origenes de pronostico, uno por cada lectura de 5 minutos; 99.2% de origenes con pronostico del modelo). Se muestran los resultados de `t1dmai-d16-mse-mixed-lora` a 30 minutos:

| Forecast | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, median | 13.7 | 9.9 | 8.1 | -2.9 | 14.9 | 92.7 | 99.1 | 92.6 | 100.0 |
| Insulin + carbs, band 25-75 | 9.2 | 4.8 | 3.8 | -1.9 | 10.1 | 96.8 | 99.5 | 96.7 | 100.0 |
| Insulin only, median | 16.0 | 11.6 | 9.7 | -3.1 | 17.1 | 88.6 | 99.1 | 88.3 | 99.9 |
| Insulin only, band 25-75 | 11.7 | 6.4 | 5.2 | -2.5 | 12.5 | 94.3 | 99.6 | 94.2 | 100.0 |
| Carbs only, median | 13.9 | 10.4 | 8.9 | +1.1 | 14.8 | 90.6 | 98.8 | 90.5 | 99.9 |
| Carbs only, band 25-75 | 8.0 | 3.8 | 3.4 | +0.5 | 8.7 | 96.8 | 99.4 | 96.8 | 100.0 |
| No doses, median | 17.3 | 12.5 | 10.6 | -2.3 | 18.3 | 84.8 | 98.1 | 84.6 | 99.8 |
| No doses, band 25-75 | 11.6 | 5.8 | 4.7 | -1.5 | 12.3 | 93.5 | 99.2 | 93.4 | 99.9 |
| Past doses only, median | 16.3 | 11.4 | 9.4 | -4.4 | 17.4 | 88.7 | 99.2 | 88.5 | 100.0 |
| Past doses only, band 25-75 | 12.2 | 6.5 | 5.2 | -3.3 | 13.2 | 93.8 | 99.6 | 93.7 | 100.0 |

Deteccion de excursiones (los bordes de la banda se leen como alarmas, no la proyeccion):

| Forecast | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---:|---:|---:|---:|---:|---:|
| Insulin + carbs, median | 0.54 | 0.73 | 0.62 | 0.68 | 0.89 | 0.76 |
| Insulin + carbs, band 25-75 | 0.70 | 0.56 | 0.61 | 0.84 | 0.77 | 0.79 |
| Insulin only, median | 0.44 | 0.52 | 0.46 | 0.70 | 0.89 | 0.77 |
| Insulin only, band 25-75 | 0.70 | 0.42 | 0.53 | 0.84 | 0.76 | 0.79 |
| Carbs only, median | 0.37 | 0.70 | 0.50 | 0.77 | 0.83 | 0.79 |
| Carbs only, band 25-75 | 0.69 | 0.44 | 0.53 | 0.92 | 0.63 | 0.75 |
| No doses, median | 0.19 | 0.27 | 0.21 | 0.75 | 0.84 | 0.79 |
| No doses, band 25-75 | 0.51 | 0.20 | 0.29 | 0.87 | 0.68 | 0.75 |
| Past doses only, median | 0.56 | 0.56 | 0.55 | 0.69 | 0.92 | 0.79 |

Tambien se reportan resultados de CG-EGA (porcentaje de pronosticos en cada region: AP, BE, EP para hipo, euglucemia e hiper) en el repositorio. Los valores por horizonte para ambos ids estan en `metrics.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo se empaqueta en fp32 para ExecuTorch/XNNPACK, lo que sugiere un modelo de tamano reducido apto para dispositivos moviles.
- GPU recomendadas: no disponible. El objetivo de despliegue principal es Android (CPU/GPU movil via XNNPACK), no GPU de servidor.
- Cabe en consumer GPU: si, por el formato ExecuTorch y el enfoque en dispositivos moviles, aunque no se especifican requisitos exactos.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato .pte + descriptor JSON + head binario); despliegue en Android mediante polyphemus-android.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El modelo pertenece a la categoria de forecasting de series temporales aplicado a CGM en diabetes tipo 1, pero no se proporcionan datos de modelos alternativos comparables.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion: no es un dispositivo medico, no esta validado clinicamente y no debe usarse para tratamiento ni para decisiones de dosificacion de insulina.
- Entrenado sobre datos simulados (polyphemus-sim) y adaptado con LoRA sobre los dias de entrenamiento de un unico paciente; la generalizacion a otros pacientes o poblaciones no esta garantizada.
- Evaluado sobre los ultimos 35 dias de un unico dataset de una persona; el rendimiento en otros individuos, sensores o regimens puede diferir.
- La sensibilidad de deteccion de hipoglucemia es limitada en algunos escenarios (por ejemplo, 0.19 con mediana sin dosis), lo que supone riesgo de falsos negativos en alarmas.
- El modelo no maneja texto ni idiomas; es un modelo numerico de series temporales.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero la advertencia de "research use only" y la falta de validacion clinica limitan su uso en produccion sanitaria.
- No se especifican sesgos conocidos ni riesgos de alucinacion en el sentido habitual de modelos de lenguaje; el riesgo principal es el error de pronostico en contextos clinicos.

## Enlaces

- Hugging Face: https://huggingface.co/0xdeadf1sh/t1dmai-d16-mse-mixed-t1d-cgm
- Dataset: https://huggingface.co/datasets/0xdeadf1sh/t1d-cgm-insulin-meals
- Simulador polyphemus-sim: https://github.com/0xdeadf1sh/polyphemus-sim
- Proyecto polyphemus-ai: https://github.com/0xdeadf1sh/polyphemus-ai
- App Android polyphemus-android: https://github.com/0xdeadf1sh/polyphemus-android
- Especificacion de inferencia: https://github.com/0xdeadf1sh/polyphemus-common/blob/main/SPEC/inference.md
