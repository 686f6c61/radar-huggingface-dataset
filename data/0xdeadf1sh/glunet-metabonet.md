# 0xdeadf1sh/glunet-metabonet

## Resumen

GluNet - MetaboNet es un modelo de prediccion de glucosa sanguinea para diabetes tipo 1 desarrollado por el autor independiente 0xdeadf1sh. Pronostica la glucosa cada 5 minutos para los siguientes 120 minutos en mg/dL, devolviendo una mediana y una banda de cuantiles (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95) construida mediante offsets fijos por paso. No es un modelo de lenguaje: es un modelo de series temporales de proposito especifico, empaquetado para ExecuTorch con backend XNNPACK en fp32 y disenado para ejecutarse en Android dentro de la aplicacion T1DMDROID.

El modelo se entrena sobre el split de entrenamiento de MetaboNet y DiaData, y forma parte del zoo T1DMAI. Su relevancia radica en que aborda una tarea critica de salud (prediccion de glucemia en diabetes tipo 1) con un formato de despliegue movil (ExecuTorch/XNNPACK) y un descriptor estandarizado (`t1dm-zoo-1`), lo que facilita la integracion en aplicaciones de seguimiento de glucosa. Existen dos variantes: `zoo-glunet`, que recibe dosis de insulina y carbohidratos posteriores al origen del pronostico, y `zoo-glunet-causal`, que solo ve dosis anteriores al origen.

La arquitectura se describe como convoluciones causales dilatadas profundas sobre una ventana de 4 horas (48 pasos de 5 minutos). El modelo es de uso exclusivamente investigador: no es un dispositivo medico ni esta validado clinicamente, y no debe emplearse para decisiones de tratamiento o dosificacion de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones causales dilatadas profundas (deep dilated causal convolutions) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 48 pasos de 5 minutos (4 horas) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (no aplica; modelo de series temporales) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK (fp32) |

## Arquitectura y entrenamiento

El modelo emplea convoluciones causales dilatadas profundas sobre una ventana de contexto de 48 pasos temporales de 5 minutos, es decir, 4 horas de historial. La salida es un pronostico a 120 minutos con resolucion de 5 minutos, compuesto por una mediana y una banda de cuantiles en los niveles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95, colocados alrededor de la mediana mediante offsets fijos por paso. El caracter causal de las convoluciones garantiza que la prediccion en cada instante solo dependa de informacion pasada, lo que es coherente con el uso en produccion sobre datos de monitorizacion continua de glucosa (CGM).

El entrenamiento se realizo sobre el split de entrenamiento de MetaboNet y DiaData. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en este tipo de modelo). Se publican dos variantes con distinto regimen de entradas: `zoo-glunet` recibe dosis de insulina y carbohidratos posteriores al origen del pronostico, mientras que `zoo-glunet-causal` solo ve dosis anteriores al origen. El descriptor de formato `t1dm-zoo-1` esta definido en el repositorio T1DMCOMMON. No se documentan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Pronostico de glucosa sanguinea cada 5 minutos para los siguientes 120 minutos, en mg/dL.
- Salida probabilistica: mediana mas banda de cuantiles en niveles 0.05, 0.1, 0.25, 0.5, 0.75, 0.9 y 0.95.
- Dos regimenes de entrada: con dosis futuras conocidas (insulina y carbohidratos) o solo con dosis pasadas (variante causal).
- Deteccion de excursiones hipo e hiperglucemicas mediante los bordes de la banda (q25 para hipo, q75 para hiper).
- Ejecucion en Android mediante ExecuTorch con backend XNNPACK en fp32.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de series temporales de proposito especifico.

## Casos de uso

- Prediccion de glucemia en aplicaciones moviles de diabetes tipo 1: el modelo se integra via ExecuTorch en T1DMDROID para mostrar un pronostico a 120 minutos con banda de incertidumbre, aprovechando su formato `.pte` y su ejecucion en dispositivo.
- Alertas tempranas de hipoglucemia: los bordes q25 de la banda permiten generar alarmas cuando el limite inferior cae por debajo de 70 mg/dL, con una sensibilidad reportada del 0.79 en la variante con insulina y carbohidratos a 30 minutos.
- Alertas de hiperglucemia: el borde q75 por encima de 180 mg/dL activa alarmas con sensibilidad de 0.92 en la misma variante y horizonte.
- Analisis retrospectivo de control glucemico: el modelo puede generar pronosticos sobre datos historicos de CGM para estudiar la evolucion de la glucosa y comparar escenarios con y sin dosis.
- Investigacion en simulacion de escenarios terapeuticos: las variantes con y sin dosis futuras permiten comparar el impacto de distintas pautas de insulina y carbohidratos en el pronostico, siempre en contexto de investigacion.
- Evaluacion de algoritmos de prediccion: al publicarse metricas detalladas (RMSE, MAE, MARD, Clarke, DTS, CG-EGA, cobertura de banda), el modelo sirve como referencia en el leaderboard de MetaboNet para comparar nuevos modelos.
- Despliegue en dispositivos de bajos recursos: al ser un modelo convolucional pequeno en fp32 con XNNPACK, puede ejecutarse en telefonos Android sin GPU dedicada, lo que facilita prototipos de bajo coste.

## Benchmarks y rendimiento

Se presentan resultados a 30 minutos (horizonte completo en la informacion disponible). Las metricas corresponden al leaderboard de MetaboNet.

| Forecast | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 18.1 | 12.4 | 9.3 | -0.3 | 20.3 | 89.3 | 99.0 | 89.0 | 99.6 |
| Insulina + carbohidratos, banda 25-75 | 12.5 | 5.5 | 3.9 | -0.6 | 14.4 | 95.3 | 99.5 | 95.2 | 99.8 |
| Solo insulina, mediana | 18.9 | 13.0 | 9.9 | -0.1 | 21.2 | 87.8 | 98.9 | 87.5 | 99.6 |
| Solo insulina, banda 25-75 | 13.2 | 6.0 | 4.4 | -0.5 | 15.1 | 94.5 | 99.4 | 94.4 | 99.8 |
| Solo carbohidratos, mediana | 22.4 | 15.6 | 11.8 | -0.9 | 24.8 | 83.1 | 98.8 | 82.7 | 99.0 |
| Solo carbohidratos, banda 25-75 | 16.5 | 8.1 | 5.9 | -1.3 | 18.5 | 91.4 | 99.4 | 91.2 | 99.5 |
| Sin dosis, mediana | 21.3 | 14.6 | 11.0 | -0.1 | 23.6 | 85.1 | 98.8 | 84.8 | 99.2 |
| Sin dosis, banda 25-75 | 15.5 | 7.3 | 5.3 | -0.8 | 17.5 | 92.6 | 99.4 | 92.5 | 99.6 |
| Solo dosis pasadas, mediana | 20.6 | 14.3 | 10.8 | +0.1 | 23.2 | 85.6 | 98.5 | 85.4 | 99.4 |
| Solo dosis pasadas, banda 25-75 | 14.3 | 6.6 | 4.7 | -0.6 | 16.5 | 93.6 | 99.3 | 93.5 | 99.7 |

Deteccion de excursiones a 30 minutos (los bordes de banda leen los umbrales de alarma, no la proyeccion):

| Forecast | Hypo sens | Hypo PPV | Hypo MCC | Hyper sens | Hyper PPV | Hyper MCC |
|---|---:|---:|---:|---:|---:|---:|
| Insulina + carbohidratos, mediana | 0.57 | 0.51 | 0.52 | 0.85 | 0.87 | 0.82 |
| Insulina + carbohidratos, banda 25-75 | 0.79 | 0.32 | 0.48 | 0.92 | 0.78 | 0.80 |
| Solo insulina, mediana | 0.55 | 0.50 | 0.51 | 0.85 | 0.86 | 0.82 |
| Solo insulina, banda 25-75 | 0.77 | 0.32 | 0.47 | 0.91 | 0.77 | 0.79 |
| Solo carbohidratos, mediana | 0.55 | 0.34 | 0.41 | 0.84 | 0.83 | 0.79 |
| Solo carbohidratos, banda 25-75 | 0.77 | 0.25 | 0.41 | 0.90 | 0.75 | 0.76 |
| Sin dosis, mediana | 0.51 | 0.40 | 0.43 | 0.84 | 0.84 | 0.80 |
| Sin dosis, banda 25-75 | 0.76 | 0.28 | 0.43 | 0.90 | 0.75 | 0.77 |
| Solo dosis pasadas, mediana | 0.40 | 0.47 | 0.41 | 0.83 | 0.85 | 0.80 |
| Solo dosis pasadas, banda 25-75 | 0.70 | 0.30 | 0.43 | 0.90 | 0.75 | 0.77 |

Cobertura de banda nominal 50% y 90%:

| Dosis | Cobertura 25-75 % | Cobertura 5-95 % | Anchura 25-75 | Anchura 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| Insulina + carbohidratos | 57.6 | 93.8 | 20.2 | 70.4 | 4.00 |
| Solo insulina | 55.6 | 92.9 | 20.2 | 70.4 | 4.17 |
| Solo carbohidratos | 48.7 | 89.7 | 20.2 | 70.4 | 4.93 |
| Sin dosis | 51.4 | 90.8 | 20.2 | 70.4 | 4.66 |
| Solo dosis pasadas | 55.3 | 92.7 | 22.1 | 75.6 | 4.55 |

Los resultados a 60 y 120 minutos estan parcialmente disponibles en la model card (se muestra el inicio de la tabla de 60 minutos con RMSE de 28.9 y MAE de 20.2 para la variante con insulina y carbohidratos en mediana), pero no se incluyen completos en la informacion proporcionada.

## Requisitos de hardware

- El modelo se distribuye en fp32 para ExecuTorch/XNNPACK, pensado para ejecucion en dispositivo movil Android.
- No se especifica el numero de parametros ni el tamano exacto del artefacto `.pte`; el repositorio ocupa 0.0 GB segun Hugging Face, lo que sugiere un modelo de muy pequeno tamano.
- Al ser un modelo convolucional pequeno en fp32, es previsible que quepa en GPUs de consumo, aunque no se publican requisitos minimos de VRAM.
- GPU recomendadas: no disponible.
- Despliegue: ExecuTorch con backend XNNPACK; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El propio modelo se evalua frente a variantes de si mismo (con y sin dosis) en el leaderboard de MetaboNet, pero no se ofrecen datos de modelos alternativos de prediccion de glucemia.

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo medico ni esta validado clinicamente.
- Nunca debe usarse para decisiones de tratamiento o dosificacion de insulina.
- Sesgos conocidos: no disponible; el entrenamiento se limita a MetaboNet y DiaData, por lo que la generalizacion a otras poblaciones o dispositivos CGM no esta documentada.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero existe riesgo de pronosticos erroneos, especialmente en hipoglucemia (sensibilidad de 0.40-0.57 en mediana y PPV de 0.25-0.51 en banda).
- Limitaciones de contexto: ventana fija de 48 pasos (4 horas); no maneja horizontes mas largos ni datos fuera de esa ventana.
- Restricciones de licencia: MIT permite uso comercial, pero la advertencia de uso investigador y la ausencia de validacion clinica limitan su uso en produccion sanitaria.
- La cobertura de la banda al 50% es superior a la nominal (48.7-57.6%), lo que indica una calibracion imperfecta de los cuantiles.
- No se documentan idiomas ni capacidades multilingues (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/0xdeadf1sh/glunet-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Repositorio T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificacion del formato de zoo: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
