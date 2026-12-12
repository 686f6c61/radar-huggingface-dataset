# 0xdeadf1sh/ridge-arx-metabonet

## Resumen

ARX (ridge) - MetaboNet es un modelo de prediccion de glucosa sanguinea para pacientes con diabetes tipo 1, publicado por el autor 0xdeadf1sh bajo el identificador `0xdeadf1sh/ridge-arx-metabonet`. A diferencia de las aproximaciones basadas en redes neuronales profundas, se trata de un modelo clasico de regresion lineal con regularizacion ridge que opera sobre las lecturas recientes de monitorizacion continua de glucosa (CGM), las dosis de insulina y la ingesta de carbohidratos. El modelo genera un pronostico cada 5 minutos para los siguientes 120 minutos, expresado en mg/dL, acompanado de una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) construida mediante desplazamientos fijos por paso.

El modelo se distribuye en formato ExecuTorch con backend XNNPACK en fp32, lo que permite su ejecucion en dispositivos Android dentro de la aplicacion T1DMDROID. Forma parte del zoo T1DMAI y sigue el formato de descriptor `t1dm-zoo-1`. Se ofrece en dos variantes: una que recibe las dosis de insulina y carbohidratos posteriores al origen del pronostico (`zoo-ridge-arx`) y otra causal que solo ve las dosis anteriores al origen (`zoo-ridge-arx-causal`). Ambas emplean una ventana de contexto de 72 pasos de 5 minutos (6 horas).

La relevancia de este modelo reside en su caracter ligero y determinista: al ser una regresion lineal, su huella computacional es minima y puede ejecutarse en el propio telefono sin conexion, lo que resulta adecuado para escenarios de investigacion sobre prediccion glucosa en entornos con recursos limitados. No obstante, el autor advierte explicitamente que es de uso exclusivamente investigador, no es un dispositivo medico, no esta validado clinicamente y nunca debe emplearse para decisiones de tratamiento o dosificacion de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal con regularizacion ridge (ARX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 72 pasos de 5 minutos (6 horas) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo numerico de series temporales) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK, mas descriptor JSON |

## Arquitectura y entrenamiento

El modelo sigue una formulacion ARX (AutoRegressive with eXogenous inputs) resuelta mediante regresion ridge. Las entradas exogenas son las lecturas de CGM, las dosis de insulina y la ingesta de carbohidratos; la salida es un pronostico multi-paso de glucosa cada 5 minutos hasta 120 minutos. La banda de cuantiles no se aprende de forma probabilistica: se coloca alrededor de la mediana mediante desplazamientos fijos por paso, lo que simplifica enormemente el modelo a costa de una calibracion menos flexible.

El entrenamiento se realizo sobre el split de entrenamiento de MetaboNet y sobre el conjunto DiaData. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales. Al ser un modelo lineal, no emplea RLHF ni DPO. La innovacion tecnica principal es su empaquetado para ExecuTorch con XNNPACK, que permite inferencia en Android, y la existencia de dos variantes (con dosis futuras conocidas y causal) para evaluar el impacto de la informacion de dosificacion en el pronostico.

## Capacidades

- Prediccion de glucosa sanguinea cada 5 minutos hasta un horizonte de 120 minutos.
- Salida de mediana mas banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95).
- Deteccion de excursiones de hipoglucemia (por debajo de 70 mg/dL) e hiperglucemia (por encima de 180 mg/dL) a partir de los bordes de la banda.
- Dos variantes de entrada: con dosis de insulina y carbohidratos posteriores al origen, o causal (solo dosis previas).
- Inferencia en dispositivo Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo numerico de series temporales.

## Casos de uso

- Prediccion de glucosa en investigacion clinica: el modelo genera pronosticos a 30, 60 y 120 minutos utiles para estudiar la dinamica glucidica en cohortes de diabetes tipo 1, con la ventaja de ser reproducible y de bajo coste computacional.
- Aplicaciones moviles de seguimiento: integrado en T1DMDROID, permite mostrar al usuario una proyeccion de glucosa en el propio telefono sin conexion, gracias a su formato ExecuTorch y su reducida huella.
- Analisis de sensibilidad a la dosificacion: las variantes con y sin dosis permiten a investigadores cuantificar cuanto mejora el pronostico al conocer la insulina y los carbohidratos futuros.
- Deteccion temprana de hipoglucemia en estudios observacionales: los bordes de la banda q25 permiten construir alarmas con sensibilidad medible (0.64-0.69 en la variante de banda a 30 minutos).
- Evaluacion comparativa de modelos en el leaderboard de MetaboNet: sirve como linea base clasica frente a modelos neuronales, con metricas RMSE, MAE, MARD, Clarke, DTS y CG-EGA ya publicadas.
- Prototipado rapido en entornos con recursos limitados: al no requerir GPU, puede desplegarse en dispositivos embebidos o moviles para validar pipelines de datos CGM antes de invertir en modelos mas pesados.

## Benchmarks y rendimiento

Resultados publicados en el leaderboard de MetaboNet, horizonte de 30 minutos (mg/dL y % en zona):

| Pronostico | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 20.5 | 14.4 | 11.1 | +1.2 | 23.2 | 85.5 | 98.3 | 85.2 | 99.4 |
| Insulina + carbohidratos, banda 25-75 | 13.9 | 6.2 | 4.5 | -0.4 | 16.0 | 94.1 | 99.3 | 93.9 | 99.7 |
| Sin dosis, mediana | 21.5 | 15.3 | 11.8 | +1.2 | 24.5 | 83.8 | 98.0 | 83.5 | 99.3 |
| Sin dosis, banda 25-75 | 14.8 | 6.8 | 5.0 | -0.5 | 17.1 | 93.3 | 99.2 | 93.1 | 99.7 |
| Solo dosis pasadas, mediana | 21.3 | 15.1 | 11.6 | +1.1 | 24.2 | 84.2 | 98.1 | 83.9 | 99.3 |
| Solo dosis pasadas, banda 25-75 | 14.4 | 6.5 | 4.7 | -0.5 | 16.7 | 93.6 | 99.2 | 93.5 | 99.7 |

Deteccion de excursiones a 30 minutos:

| Pronostico | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 0.32 | 0.46 | 0.36 | 0.84 | 0.85 | 0.80 |
| Insulina + carbohidratos, banda 25-75 | 0.69 | 0.35 | 0.47 | 0.91 | 0.74 | 0.77 |
| Sin dosis, banda 25-75 | 0.64 | 0.34 | 0.44 | 0.90 | 0.73 | 0.76 |

Cobertura de banda (nominal 50% y 90%):

| Dosis | Cobertura 25-75 % | Cobertura 5-95 % | Anchura 25-75 | Anchura 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| Insulina + carbohidratos | 56.4 | 92.7 | 23.4 | 74.9 | 4.53 |
| Sin dosis | 53.4 | 91.9 | 23.4 | 74.9 | 4.75 |

Los datos de horizonte a 60 minutos aparecen truncados en la informacion disponible; no se dispone de las cifras completas a 60 y 120 minutos.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; al ser un modelo lineal en fp32 empaquetado para ExecuTorch, su huella de memoria es minima (compatible con moviles y dispositivos embebidos).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer e incluso en telefonos Android mediante XNNPACK.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato `.pte`); tambien puede reimplementarse la regresion ridge en cualquier runtime numerico, aunque no se publican pesos en otros formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza lineal del modelo, se espera una latencia muy baja por inferencia.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (prediccion de glucosa en diabetes tipo 1) con parametros, contexto, rendimiento y licencia verificables. Los modelos neuronales del zoo T1DMAI y otras propuestas del leaderboard de MetaboNet no aparecen detallados en la informacion disponible, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo medico, no esta validado clinicamente y no debe emplearse para decisiones de tratamiento ni dosificacion de insulina.
- La banda de cuantiles se construye con desplazamientos fijos por paso, no con un modelo probabilistico calibrado; la cobertura observada (56.4% para nominal 50%, 92.7% para nominal 90%) muestra desviaciones respecto a lo nominal.
- La sensibilidad de deteccion de hipoglucemia es baja en la mediana (0.32) y moderada en la banda (0.69), con PPV limitado (0.35-0.46), lo que implica falsos positivos y negativos.
- Al ser un modelo lineal ARX, no captura relaciones no lineales complejas de la dinamica glucidica; su capacidad predictiva esta acotada por la formulacion.
- Solo se publican pesos en fp32 para ExecuTorch/XNNPACK; no hay versiones GGUF, safetensors ni otras cuantizaciones.
- La informacion sobre idiomas y composicion exacta del dataset de entrenamiento no esta disponible.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero la advertencia de uso investigador y la ausencia de validacion clinica desaconsejan cualquier aplicacion medica real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/ridge-arx-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicacion T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificacion del formato zoo: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
