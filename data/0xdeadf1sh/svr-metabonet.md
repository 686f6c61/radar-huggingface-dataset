# 0xdeadf1sh/svr-metabonet

## Resumen

SVR - MetaboNet es un modelo de prediccion de glucosa sanguinea para diabetes tipo 1 (T1DM), desarrollado por el autor independiente 0xdeadf1sh dentro del zoo de modelos T1DMAI. El modelo pronostica la glucosa en mg/dL cada 5 minutos para los 120 minutos siguientes, emitiendo una mediana junto con una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95) construida mediante desplazamientos fijos por paso alrededor de la mediana. No es un modelo de lenguaje: es un modelo de series temporales especializado en monitorizacion continua de glucosa (CGM), con entradas de glucosa, insulina y carbohidratos.

El modelo se distribuye en formato ExecuTorch con backend XNNPACK en fp32, pensado para ejecutarse en dispositivos Android a traves de la aplicacion T1DMDROID. El repositorio incluye dos variantes: `zoo-svr`, que recibe las dosis de insulina y carbohidratos posteriores al origen del pronostico, y `zoo-svr-causal`, que solo ve las dosis anteriores al origen. Ambas emplean una ventana de contexto de 72 pasos de 5 minutos (6 horas).

Se publica bajo licencia MIT, con un aviso explicito de uso exclusivamente investigador: no es un dispositivo medico, no esta validado clinicamente y no debe emplearse para decisiones de tratamiento ni de dosificacion de insulina. Su relevancia radica en la disponibilidad de un modelo ligero, desplegable en movil, con evaluacion publica en el leaderboard en vivo de MetaboNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de series temporales; el autor lo describe como "classical") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 72 pasos de 5 minutos (6 horas) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (no aplica; modelo numerico de series temporales) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK; descriptor JSON con formato `t1dm-zoo-1` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de describirla como "classical" y de indicar el pipeline de despliegue: exportacion a ExecuTorch con backend XNNPACK en fp32. El modelo opera sobre ventanas de 72 pasos temporales de 5 minutos y produce pronosticos multi-horizonte de hasta 120 minutos. La salida combina una mediana y una banda de cuantiles generada por desplazamientos fijos por paso respecto a la mediana, no por cabezas de cuantiles independientes.

El entrenamiento se realizo sobre el split de entrenamiento de MetaboNet y sobre DiaData. No se especifican en la informacion disponible el numero de tokens o muestras, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras optimizaciones posteriores. Existen dos variantes con distinto regimen de entradas: `zoo-svr` recibe dosis de insulina y carbohidratos posteriores al origen del pronostico, mientras que `zoo-svr-causal` solo observa las dosis previas al origen.

## Capacidades

- Pronostico de glucosa sanguinea en mg/dL cada 5 minutos hasta 120 minutos de horizonte.
- Emision de mediana y banda de cuantiles en niveles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95.
- Deteccion de excursion hipoglucemica (por debajo de 70 mg/dL) y hiperglucemica (por encima de 180 mg/dL) mediante los bordes de la banda (q25 y q75 respectivamente).
- Integracion de tres tipos de senal: glucosa de CGM, insulina y carbohidratos.
- Dos modos de operacion segun disponibilidad de dosis: con dosis futuras conocidas (`zoo-svr`) o estrictamente causal (`zoo-svr-causal`).
- Ejecucion en Android mediante ExecuTorch y XNNPACK, sin dependencia de servidor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo generativo de texto.

## Casos de uso

- Prediccion de glucosa en aplicaciones moviles de T1DM: el modelo se ejecuta en Android via ExecuTorch y permite mostrar al usuario una previsualizacion de las proximas 2 horas directamente en el dispositivo, sin enviar datos de salud a la nube.
- Investigacion en control de lazo cerrado (páncreas artificial): el pronostico con banda de cuantiles puede alimentar controladores predictivos que necesiten estimaciones de incertidumbre a 30, 60 y 120 minutos.
- Evaluacion comparativa de algoritmos de pronostico: al publicar metricas en el leaderboard en vivo de MetaboNet, sirve como linea base reproducible para nuevos modelos del zoo T1DMAI.
- Sistemas de alerta temprana de hipoglucemia: los bordes q25 de la banda permiten generar alarmas con sensibilidad documentada (0.70 en hipoglucemia a 30 minutos con la banda 25-75 y dosis de insulina y carbohidratos).
- Simulacion y analisis retrospectivo de datos de CGM: el modelo puede reprocesar historicos de pacientes para estudiar la relacion entre dosis registradas y trayectorias de glucosa.
- Prototipado de interfaces de salud digital: desarrolladores pueden integrar el descriptor `t1dm-zoo-1` y el `.pte` en aplicaciones de investigacion sin entrenar un modelo propio, gracias a la licencia MIT.
- Analisis de sensibilidad a dosis: las variantes con y sin dosis futuras permiten estudiar cuanto aporta la informacion de insulina y carbohidratos a la precision del pronostico.

## Benchmarks y rendimiento

Resultados publicados en la model card a 30 minutos de horizonte (extracto; la card incluye tambien 60 minutos y figuras adicionales):

| Pronostico | RMSE | MAE | MARD % | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 19.1 | 13.0 | 9.7 | 88.1 | 98.6 | 87.8 | 99.5 |
| Insulina + carbohidratos, banda 25-75 | 13.3 | 5.9 | 4.3 | 94.6 | 99.3 | 94.5 | 99.8 |
| Solo insulina, mediana | 19.9 | 13.7 | 10.3 | 86.4 | 98.5 | 86.2 | 99.5 |
| Solo insulina, banda 25-75 | 13.9 | 6.5 | 4.7 | 93.8 | 99.2 | 93.7 | 99.8 |
| Solo carbohidratos, mediana | 21.3 | 14.7 | 11.1 | 84.9 | 98.4 | 84.7 | 99.3 |
| Sin dosis, mediana | 21.1 | 14.5 | 10.9 | 85.3 | 98.4 | 85.0 | 99.3 |
| Solo dosis pasadas (causal), mediana | 20.5 | 14.1 | 10.6 | 86.2 | 98.4 | 85.9 | 99.4 |

Deteccion de excursiones a 30 minutos:

| Pronostico | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 0.42 | 0.51 | 0.45 | 0.83 | 0.88 | 0.82 |
| Insulina + carbohidratos, banda 25-75 | 0.70 | 0.36 | 0.48 | 0.91 | 0.77 | 0.79 |
| Solo dosis pasadas, banda 25-75 | 0.66 | 0.34 | 0.45 | 0.90 | 0.76 | 0.78 |

Cobertura de bandas a 30 minutos:

| Dosis | Cobertura 25-75 % | Cobertura 5-95 % | Anchura 25-75 | Anchura 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| Insulina + carbohidratos | 57.0 | 93.1 | 20.8 | 71.6 | 4.20 |
| Solo insulina | 54.4 | 92.3 | 20.8 | 71.6 | 4.38 |
| Solo carbohidratos | 51.4 | 91.0 | 20.8 | 71.6 | 4.66 |
| Sin dosis | 52.2 | 91.3 | 20.8 | 71.6 | 4.62 |
| Solo dosis pasadas | 55.1 | 92.5 | 21.7 | 74.3 | 4.50 |

A 60 minutos, la mediana con insulina y carbohidratos alcanza RMSE 29.9, MAE 20.8 y MARD 15.6 %, con Clarke A de 74.3 y DTS A de 74.1 (datos parciales en la informacion disponible).

## Requisitos de hardware

- El modelo se publica en fp32 para ExecuTorch con backend XNNPACK, orientado a ejecucion en dispositivos moviles Android mediante T1DMDROID.
- El tamano del repositorio es de 0.0 GB, lo que sugiere un modelo muy ligero; el numero exacto de parametros no esta disponible.
- No requiere GPU dedicada: esta disenado para inferencia en CPU de telefono movil.
- Para evaluacion en escritorio, cualquier CPU moderna es suficiente; no se documentan requisitos de VRAM.
- Opciones de despliegue: ExecuTorch con XNNPACK (unico runtime publicado). No se ofrecen pesos en GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables del mismo zoo (T1DMAI) ni de alternativas externas con especificaciones verificables. La model card referencia el leaderboard en vivo de MetaboNet, donde el modelo se evalua junto a otros participantes, pero no se incluyen en la informacion disponible las cifras de esos competidores.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| SVR - MetaboNet (`zoo-svr`) | no disponible | 72 pasos de 5 min | MIT | ExecuTorch `.pte` |
| SVR - MetaboNet (`zoo-svr-causal`) | no disponible | 72 pasos de 5 min | MIT | ExecuTorch `.pte` |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo medico ni esta validado clinicamente; nunca debe usarse para tratamiento ni para decisiones de dosificacion de insulina.
- La banda de cuantiles se construye con desplazamientos fijos por paso alrededor de la mediana, no con cuantiles estimados de forma independiente; esto limita la calibracion en regimenes extremos.
- La cobertura empirica de la banda 25-75 a 30 minutos es del 57.0 % frente al 50 % nominal en el mejor caso, y la banda 5-95 alcanza el 93.1 % frente al 90 % nominal; hay sobrecobertura moderada.
- La sensibilidad de deteccion de hipoglucemia es baja con la mediana (0.42) y mejora con la banda (0.70), pero con PPV de solo 0.36, lo que implica una tasa alta de falsos positivos.
- El rendimiento decae con el horizonte: el RMSE de la mediana pasa de 19.1 a 30 minutos a 29.9 a 60 minutos.
- La variante causal pierde precision frente a la que conoce dosis futuras (RMSE 20.5 frente a 19.1 a 30 minutos).
- Dependencia del formato propietario `t1dm-zoo-1` y del runtime ExecuTorch; no hay pesos en formatos estandar de la comunidad.
- Solo se distribuye en fp32; no hay versiones cuantizadas publicadas.
- Sin datos publicados sobre sesgos demograficos, composicion del dataset de entrenamiento ni validacion en poblaciones distintas a las de MetaboNet y DiaData.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de pronosticos erroneos en situaciones no representadas en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/svr-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicacion T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificacion del formato `t1dm-zoo-1`: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
