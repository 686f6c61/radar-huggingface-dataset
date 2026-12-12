# 0xdeadf1sh/chronos-bolt-mini-ft-metabonet

## Resumen

Chronos-Bolt mini fine-tuned - MetaboNet es un modelo de forecasting de series temporales especializado en la prediccion de glucosa sanguinea en pacientes con diabetes tipo 1. Lo desarrolla el usuario 0xdeadf1sh como parte del zoo T1DMAI y deriva de amazon/chronos-bolt-mini (Apache-2.0), un modelo fundacional de series temporales basado en arquitectura transformer. El modelo pronostica glucosa cada 5 minutos para los siguientes 120 minutos en mg/dL, proporcionando una mediana y una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) construida mediante offsets fijos por paso.

El modelo resuelve un problema concreto: la prediccion a corto plazo de excursiones glucemicas (hipoglucemia e hiperglucemia) a partir de datos de monitorizacion continua de glucosa (CGM). Esta disenado para ejecutarse en dispositivos Android mediante ExecuTorch y XNNPACK, con un tamano de solo 0.1 GB y 21 millones de parametros, lo que lo hace adecuado para inferencia en el borde (edge computing) sin necesidad de conectividad ni servidores.

Es relevante ahora porque demuestra la viabilidad de llevar modelos fundacionales de series temporales a entornos moviles con fines de investigacion en diabetes tipo 1, aunque el propio autor advierte explicitamente que no es un dispositivo medico ni esta validado clinicamente. El modelo solo lee glucosa, por lo que cualquier configuracion de dosis produce el mismo pronostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Chronos-Bolt mini), exportado a ExecuTorch con backend XNNPACK |
| Parametros totales | 21 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 288 pasos de 5 minutos (24 horas de historial de CGM) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK), descriptor JSON con formato `t1dm-zoo-1` |
| Tamano del repositorio | 0.1 GB |
| Horizonte de prediccion | 120 minutos (24 pasos de 5 minutos) |
| Variables de entrada | glucosa unicamente (mg/dL) |
| Salida | mediana + banda de cuantiles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95 |
| Modelo base | amazon/chronos-bolt-mini |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de amazon/chronos-bolt-mini, un modelo fundacional de series temporales de tipo transformer. Chronos-Bolt emplea un enfoque de tokenizacion de series temporales y prediccion directa multi-paso, en lugar de la generacion autorregresiva de la familia Chronos original. El modelo resultante conserva 21 millones de parametros y se exporta a ExecuTorch con el backend XNNPACK en precision fp32, lo que permite su ejecucion en Android.

El fine-tuning se realizo sobre el split de entrenamiento de MetaboNet y DiaData, dos conjuntos de datos de monitorizacion continua de glucosa en diabetes tipo 1. El modelo solo consume la senal de glucosa como entrada, con una ventana de contexto de 288 pasos (24 horas a 5 minutos por paso) y un horizonte de 24 pasos (120 minutos). La banda de cuantiles no se genera de forma nativa por el modelo, sino que se coloca alrededor de la mediana mediante offsets fijos por paso, segun se describe en la model card. Existen dos variantes: una que recibe las dosis administradas tras el origen del pronostico y otra en la que esas dosis se ponen a cero (causal); dado que el modelo solo lee glucosa, ambas producen el mismo pronostico.

## Capacidades

- Pronostico de glucosa sanguinea cada 5 minutos hasta 120 minutos en el futuro, en mg/dL.
- Salida probabilistica: mediana mas banda de cuantiles en los niveles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95.
- Deteccion de excursiones glucemicas: alarmas de hipoglucemia (por debajo de 70 mg/dL) e hiperglucemia (por encima de 180 mg/dL) a partir de los bordes de la banda (q25 y q75).
- Procesamiento de contexto largo: 288 pasos de 5 minutos (24 horas de historial de CGM).
- Inferencia en dispositivo (Android) mediante ExecuTorch y XNNPACK, sin necesidad de servidor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente de series temporales.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Prediccion de hipoglucemia nocturna: el modelo puede pronosticar 120 minutos hacia adelante a partir de 24 horas de historial de CGM, permitiendo a aplicaciones de investigacion generar alarmas tempranas cuando el borde q25 de la banda cae por debajo de 70 mg/dL.
- Alertas de hiperglucemia postprandial: con un horizonte de 120 minutos, el modelo detecta elevaciones por encima de 180 mg/dL usando el borde q75, util en estudios observacionales de control glucemico.
- Investigacion en páncreas artificial (closed-loop): el pronostico de 120 minutos puede integrarse como modulo de prediccion en simuladores o prototipos de control, siempre en entorno de investigacion y nunca para dosificacion real de insulina.
- Aplicaciones moviles de seguimiento de diabetes tipo 1: al ejecutarse en Android via ExecuTorch con 0.1 GB de tamano, puede desplegarse en telefonos de gama media sin conexion a red, mostrando la banda de prediccion al usuario.
- Analisis retrospectivo de datos de CGM: el modelo puede generar pronosticos sobre registros historicos de MetaboNet o DiaData para evaluar la calidad de las alarmas (sensibilidad, PPV, MCC) en cohortes de investigacion.
- Evaluacion comparativa de modelos de forecasting: al estar integrado en el zoo T1DMAI y en el leaderboard en vivo de MetaboNet, sirve como referencia reproducible para comparar arquitecturas de prediccion de glucosa.
- Educacion y demostracion tecnica: ejemplo de exportacion de un modelo fundacional de series temporales a ExecuTorch con XNNPACK para despliegue en el borde.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el leaderboard en vivo de MetaboNet. Se evaluan dos lecturas del pronostico: la mediana y la proyeccion de banda (punto de la banda 25-75 mas cercano al valor de CGM). Hipoglucemia se define por debajo de 70 mg/dL e hiperglucemia por encima de 180 mg/dL.

Horizonte de 30 minutos:

| Pronostico | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 20.8 | 14.2 | 10.6 | -1.3 | 23.4 | 85.9 | 98.5 | 85.6 | 99.4 |
| Glucosa solo, banda 25-75 | 14.7 | 6.7 | 4.8 | -0.7 | 16.7 | 93.5 | 99.3 | 93.4 | 99.7 |

Horizonte de 60 minutos:

| Pronostico | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 34.1 | 24.1 | 18.0 | -2.4 | 40.5 | 68.2 | 96.1 | 68.0 | 97.2 |
| Glucosa solo, banda 25-75 | 22.9 | 10.7 | 7.6 | -1.3 | 27.9 | 87.2 | 97.9 | 87.0 | 98.9 |

Horizonte de 90 minutos:

| Pronostico | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 41.5 | 29.8 | 22.3 | -3.4 | 50.7 | 58.8 | 94.5 | 58.6 | 95.2 |
| Glucosa solo, banda 25-75 | 26.5 | 12.4 | 8.8 | -1.9 | 33.6 | 84.7 | 97.0 | 84.5 | 98.4 |

Deteccion de excursiones a 30 minutos:

| Pronostico | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 0.39 | 0.47 | 0.41 | 0.83 | 0.86 | 0.80 |
| Glucosa solo, banda 25-75 | 0.69 | 0.30 | 0.43 | 0.90 | 0.76 | 0.77 |

Cobertura de banda a 30 minutos (nominal 50 % y 90 %):

| Configuracion | Cobertura 25-75 % | Cobertura 5-95 % | Anchura 25-75 | Anchura 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| Glucosa solo | 54.8 | 92.5 | 21.6 | 75.2 | 4.56 |

Los datos completos por horizonte estan en `metrics.json` del repositorio. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo pesa 0.1 GB en fp32 y esta disenado para ejecutarse en CPU movil mediante XNNPACK.
- GPU recomendadas: no requiere GPU; el backend objetivo es XNNPACK sobre CPU (Android). Para experimentacion en escritorio puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es su entorno objetivo; el modelo es lo suficientemente pequeno para ejecutarse en CPU.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato `.pte`), integrado en T1DMDROID para Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Horizonte | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| chronos-bolt-mini-ft-metabonet | 21 M | 288 pasos (24 h) | 120 min | Apache-2.0 | ExecuTorch / XNNPACK |
| amazon/chronos-bolt-mini (base) | 21 M | no disponible | no disponible | Apache-2.0 | safetensors (PyTorch) |
| Otros modelos del zoo T1DMAI | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base amazon/chronos-bolt-mini es un modelo fundacional general de series temporales, no especializado en glucosa; el fine-tuning sobre MetaboNet y DiaData lo adapta al dominio de CGM en diabetes tipo 1. No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: no es un dispositivo medico, no esta validado clinicamente y nunca debe usarse para decisiones de tratamiento o dosificacion de insulina.
- El modelo solo lee glucosa; no incorpora dosis de insulina, comidas ni actividad fisica, por lo que ambas variantes (con dosis y causal) producen el mismo pronostico.
- La banda de cuantiles se construye con offsets fijos por paso, no con estimacion probabilistica nativa; la cobertura empirica (54.8 % para 25-75 y 92.5 % para 5-95 a 30 minutos) se desvia ligeramente de la nominal.
- La sensibilidad de deteccion de hipoglucemia a 60 minutos es baja (0.09 para la mediana y 0.44 para la banda), lo que limita su uso como alarma temprana a horizontes largos.
- El rendimiento se degrada con el horizonte: RMSE de 20.8 a 30 minutos frente a 41.5 a 90 minutos en la mediana.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre MetaboNet y DiaData, puede heredar sesgos de esas cohortes.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede producir pronosticos poco fiables fuera de la distribucion de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la advertencia de uso exclusivo en investigacion del autor prevalece para cualquier aplicacion clinica.
- No soporta entrada de texto ni capacidades multilingues; no es adecuado para tareas fuera del forecasting de glucosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/chronos-bolt-mini-ft-metabonet
- Modelo base: https://huggingface.co/amazon/chronos-bolt-mini
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicacion T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificacion del formato zoo: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
