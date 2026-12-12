# 0xdeadf1sh/ridge-ar-metabonet

## Resumen

Ridge AR - MetaboNet es un modelo de regresión lineal con regularización ridge para la predicción de glucosa sanguínea en pacientes con diabetes tipo 1. Lo desarrolla el autor independiente 0xdeadf1sh y forma parte del zoo de modelos T1DMAI, orientado a ejecución en dispositivos móviles Android mediante ExecuTorch. El modelo recibe una ventana de 24 lecturas de monitorización continua de glucosa (CGM) a intervalos de 5 minutos y produce una predicción a 120 minutos vista, con un valor mediano y una banda de cuantiles en los niveles 0,05, 0,1, 0,25, 0,5, 0,75, 0,9 y 0,95.

A diferencia de los modelos de deep learning habituales en el ámbito, se trata de un modelo clásico y extremadamente ligero: no es una red neuronal transformer sino una regresión ridge sobre las glucosas recientes, empaquetada en formato ExecuTorch con backend XNNPACK en fp32. Su relevancia radica en que demuestra que un enfoque lineal con bandas de cuantiles calibradas puede ofrecer predicciones con cobertura razonable y ejecutarse íntegramente en el móvil, sin depender de la nube.

El modelo está entrenado sobre el split de entrenamiento de MetaboNet y DiaData, y se distribuye con licencia MIT. Es importante subrayar que el propio autor lo marca como uso exclusivamente de investigación: no es un dispositivo médico, no está validado clínicamente y no debe usarse para decisiones de tratamiento o dosificación de insulina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión ridge (lineal regularizada) sobre ventana de glucosa |
| Parámetros totales | no disponible (modelo lineal, sin recuento publicado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 24 pasos de 5 minutos (120 minutos de historial CGM) |
| Tipos de cuantización | fp32 (único formato publicado) |
| Idiomas soportados | no disponible (modelo numérico de series temporales) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK, más descriptor JSON |

## Arquitectura y entrenamiento

El modelo es una regresión ridge, es decir, una regresión lineal con penalización L2 sobre las 24 lecturas recientes de glucosa. La salida es un pronóstico cada 5 minutos hasta 120 minutos vista, expresado en mg/dL, con un valor mediano y una banda de cuantiles construida mediante desplazamientos fijos por paso alrededor de la mediana. Existen dos variantes: `zoo-ridge-ar`, que incorpora las dosis de insulina posteriores al origen del pronóstico, y `zoo-ridge-ar-causal`, que las pone a cero. Dado que el modelo lee únicamente glucosa, ambas variantes producen el mismo pronóstico en la práctica.

El entrenamiento se realizó sobre el split de entrenamiento de MetaboNet y DiaData. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni sobre si hubo ajuste por RLHF o DPO (no aplicable en un modelo lineal de este tipo). La innovación técnica destacable no está en la arquitectura, sino en el empaquetado: el modelo se exporta a ExecuTorch con XNNPACK en fp32 y se ejecuta en Android dentro de la aplicación T1DMDROID, siguiendo el formato de descriptor `t1dm-zoo-1` definido en la especificación T1DMCOMMON.

## Capacidades

- Predicción de glucosa sanguínea a 5, 10, ..., 120 minutos vista en mg/dL.
- Salida de valor mediano y banda de cuantiles en niveles 0,05, 0,1, 0,25, 0,5, 0,75, 0,9 y 0,95.
- Detección de excursiones de hipoglucemia (por debajo de 70 mg/dL) e hiperglucemia (por encima de 180 mg/dL) a partir de los bordes de la banda.
- Ejecución en dispositivo móvil Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo numérico de series temporales).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Predicción de glucosa en aplicaciones móviles de diabetes tipo 1: el modelo se integra en T1DMDROID y ofrece pronósticos a 2 horas directamente en el teléfono, sin conexión a la nube, gracias a su tamaño mínimo y ejecución con ExecuTorch.
- Alertas tempranas de hipoglucemia: la banda de cuantiles permite generar alarmas cuando el borde q25 cae por debajo de 70 mg/dL, con una sensibilidad de 0,66 a 30 minutos según los datos publicados.
- Alertas de hiperglucemia: el borde q75 por encima de 180 mg/dL permite disparar avisos con sensibilidad de 0,91 a 30 minutos.
- Investigación en pronóstico de CGM: sirve como línea base clásica frente a la que comparar modelos de deep learning del zoo T1DMAI.
- Evaluación de calibración de bandas de incertidumbre: el modelo publica cobertura de bandas (54,7 % para la banda 25-75 y 92,3 % para la 5-95 a 30 minutos), útil para estudiar la calibración de intervalos en series temporales biomédicas.
- Despliegue en dispositivos de bajo consumo: al ser un modelo lineal en fp32, puede ejecutarse en hardware móvil sin aceleradores dedicados, lo que lo hace adecuado para escenarios de borde con recursos limitados.
- Reproducción de experimentos: los descriptores JSON y los ficheros `.pte` permiten reproducir las evaluaciones del leaderboard de MetaboNet.

## Benchmarks y rendimiento

Resultados publicados en la model card para el horizonte de 30 minutos (mg/dL y porcentaje en zona):

| Pronóstico | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Solo glucosa, mediana | 21,4 | 15,1 | 11,7 | +1,3 | 24,2 | 84,0 | 98,1 | 83,7 | 99,3 |
| Solo glucosa, banda 25-75 | 14,5 | 6,6 | 4,8 | -0,5 | 16,8 | 93,5 | 99,2 | 93,4 | 99,7 |

Detección de excursiones a 30 minutos:

| Pronóstico | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Solo glucosa, mediana | 0,27 | 0,42 | 0,32 | 0,83 | 0,84 | 0,79 |
| Solo glucosa, banda 25-75 | 0,66 | 0,34 | 0,45 | 0,91 | 0,73 | 0,76 |

Cobertura de bandas a 30 minutos (nominal 50 % y 90 %):

| Dosis | Cobertura 25-75 % | Cobertura 5-95 % | Anchura 25-75 | Anchura 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| Solo glucosa | 54,7 | 92,3 | 23,9 | 76,2 | 4,72 |

A 60 minutos, el RMSE de la mediana sube a 35,6 y el MARD al 20,7 %; a 90 minutos, el RMSE alcanza 43,5 y el MARD el 26,4 %. La sensibilidad de hipoglucemia cae drásticamente con el horizonte (0,03 a 60 minutos y 0,00 a 90 minutos en la mediana). Los valores por horizonte completos están en `metrics.json` del repositorio.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo es lineal y en fp32 ocupa un espacio mínimo (repo de 0,0 GB), por lo que cabe en cualquier dispositivo móvil.
- GPU recomendadas: no requiere GPU; está diseñado para CPU móvil con XNNPACK.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) e incluso en hardware embebido, aunque su destino natural es Android.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato `.pte`); no se publican pesos en GGUF, safetensors ni otros formatos.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo lineal de 24 entradas, se espera latencia muy baja, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, este modelo se sitúa en la categoría de pronóstico clásico de CGM, frente a los modelos de deep learning del mismo zoo T1DMAI (cuyas especificaciones no se incluyen aquí). No se han publicado comparativas directas con alternativas en la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico, no está validado clínicamente y nunca debe usarse para tratamiento o dosificación de insulina.
- El modelo lee únicamente glucosa, por lo que las variantes con y sin dosis producen el mismo pronóstico; no aprovecha información de insulina ni de comidas.
- La sensibilidad de hipoglucemia es muy baja en horizontes largos: 0,27 a 30 minutos, 0,03 a 60 minutos y 0,00 a 90 minutos en la mediana.
- La cobertura de la banda 25-75 (54,7 %) se desvía del nominal del 50 %, lo que indica una calibración imperfecta.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí de predicciones erróneas fuera de distribución.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre MetaboNet y DiaData, puede no generalizar a otras poblaciones o dispositivos CGM.
- Licencia MIT permite uso comercial, pero la advertencia de uso exclusivamente de investigación prevalece para aplicaciones clínicas.
- Sin soporte multilingüe ni de texto; es un modelo puramente numérico.

## Enlaces

- Hugging Face: https://huggingface.co/0xdeadf1sh/ridge-ar-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Aplicación T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificación del formato de descriptor: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
