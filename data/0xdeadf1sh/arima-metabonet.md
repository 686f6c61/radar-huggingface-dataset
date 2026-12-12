# 0xdeadf1sh/arima-metabonet

## Resumen

ARIMA - MetaboNet es un modelo de previsión de series temporales especializado en glucemia capilar continua (CGM) para pacientes con diabetes tipo 1. Lo desarrolla el autor 0xdeadf1sh y forma parte del zoo T1DMAI, un conjunto de modelos pensados para ejecutarse en dispositivos Android a través de la aplicación T1DMDROID. El modelo pronostica la glucemia cada 5 minutos para los próximos 120 minutos, en mg/dL, devolviendo una mediana y una banda de cuantiles (0,05, 0,1, 0,25, 0,5, 0,75, 0,9, 0,95) construida con desplazamientos fijos por paso.

A diferencia de los modelos deep learning del mismo zoo, este modelo es de tipo clásico y solo consume la señal de glucosa: no incorpora dosis de insulina ni carbohidratos, por lo que todas las configuraciones de dosis producen el mismo pronóstico. El modelo se distribuye en formato ExecuTorch con backend XNNPACK en fp32, bajo el formato descriptor `t1dm-zoo-1`, y está pensado para inferencia en el propio teléfono.

La relevancia del modelo es doble: por un lado, sirve como línea base clásica frente a la que comparar modelos más complejos del zoo; por otro, demuestra un pipeline completo de despliegue en dispositivo móvil con ExecuTorch. Su licencia MIT y su tamaño reducido facilitan la experimentación, aunque el propio autor advierte que es exclusivamente para investigación y nunca para decisiones de tratamiento o dosificación de insulina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ARIMA clásica (modelo estadístico de series temporales, no red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 48 pasos de 5 minutos (240 minutos de historial de glucosa) |
| Tipos de cuantizacion | fp32 (único formato publicado) |
| Idiomas soportados | no disponible (modelo numérico, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` con backend XNNPACK, más descriptor JSON |

## Arquitectura y entrenamiento

El modelo es una ARIMA clásica aplicada a la serie de glucosa, con un contexto de 48 pasos de 5 minutos (4 horas de historial) y un horizonte de 24 pasos (120 minutos). La salida es una mediana y una banda de cuantiles generada mediante desplazamientos fijos por paso sobre la mediana, no mediante un modelo probabilístico entrenado de forma conjunta. El modelo no consume covariables exógenas: únicamente la señal de CGM.

El entrenamiento se realizó sobre el split de entrenamiento de MetaboNet y sobre DiaData. El modelo se exporta a ExecuTorch con backend XNNPACK en fp32 y se acompaña de un descriptor JSON que sigue la especificación `t1dm-zoo-1`. Se publican dos variantes: `zoo-arima`, que recibe las dosis posteriores al origen del pronóstico, y `zoo-arima-causal`, en la que esas dosis se ponen a cero. Dado que el modelo solo lee glucosa, ambas variantes producen el mismo pronóstico.

## Capacidades

- Previsión de glucemia a 5, 10, ..., 120 minutos en mg/dL.
- Salida puntual (mediana) y banda de cuantiles con niveles 0,05, 0,1, 0,25, 0,5, 0,75, 0,9 y 0,95.
- Detección de excursion hipoglucémica (por debajo de 70 mg/dL) e hiperglucémica (por encima de 180 mg/dL) a partir de los bordes de la banda.
- Inferencia en dispositivo Android mediante ExecuTorch y XNNPACK.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico de forecasting.
- No incorpora visión, audio ni modo de razonamiento.

## Casos de uso

- Línea base en investigación sobre predicción de glucemia: sirve como referencia clásica contra la que medir la mejora de modelos deep learning del zoo T1DMAI en el leaderboard de MetaboNet.
- Despliegue en aplicación móvil de monitorización: el modelo cabe en un teléfono Android y se ejecuta con ExecuTorch, permitiendo generar pronósticos localmente sin enviar datos de salud a la nube.
- Generación de alarmas de hipoglucemia: usando el borde q25 de la banda como umbral de alarma (sensibilidad de 0,81 a 30 minutos), se puede avisar al usuario con antelación.
- Generación de alarmas de hiperglucemia: con el borde q75 (sensibilidad de 0,91 a 30 minutos) se pueden lanzar avisos de glucosa alta.
- Evaluación comparativa de modelos de forecasting: al ser una ARIMA pura sobre glucosa, permite aislar la contribución de las covariables (insulina, carbohidratos) en modelos más complejos.
- Docencia y prototipado de pipelines ExecuTorch: el par descriptor JSON + `.pte` sirve como ejemplo mínimo de exportación y ejecución de un modelo de series temporales en dispositivo.
- Investigación sobre calibración de bandas de predicción: los datos de cobertura nominal 50 % y 90 % permiten estudiar la fiabilidad de las bandas en distintos horizontes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el leaderboard de MetaboNet. Se evalúan dos lecturas del pronóstico: la mediana y la proyección de la banda 25-75 (el punto de la banda más cercano al valor de CGM).

A 30 minutos:

| Forecast | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 22,4 | 15,4 | 11,6 | +0,1 | 24,5 | 84,0 | 98,8 | 83,6 | 99,1 |
| Glucosa solo, banda 25-75 | 15,7 | 7,2 | 5,1 | -0,7 | 17,4 | 92,7 | 99,5 | 92,5 | 99,6 |

A 60 minutos:

| Forecast | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 39,1 | 27,9 | 20,8 | +0,2 | 44,6 | 62,3 | 96,2 | 62,0 | 95,0 |
| Glucosa solo, banda 25-75 | 26,1 | 12,3 | 8,6 | -1,0 | 30,5 | 84,9 | 98,2 | 84,7 | 98,1 |

A 90 minutos:

| Forecast | RMSE | MAE | MARD % | ME | gRMSE | Clarke A | Clarke A+B | DTS A | DTS A+B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 49,9 | 36,2 | 27,1 | +0,3 | 58,0 | 50,9 | 93,8 | 50,6 | 91,0 |
| Glucosa solo, banda 25-75 | 31,8 | 15,1 | 10,6 | -0,9 | 38,3 | 81,4 | 97,2 | 81,3 | 97,0 |

Detección de excursiones a 30 minutos (los bordes de la banda se leen como umbrales de alarma):

| Forecast | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 0,55 | 0,37 | 0,43 | 0,85 | 0,82 | 0,79 |
| Glucosa solo, banda 25-75 | 0,81 | 0,24 | 0,41 | 0,91 | 0,72 | 0,75 |

Detección de excursiones a 60 minutos:

| Forecast | Sens hipo | PPV hipo | MCC hipo | Sens hiper | PPV hiper | MCC hiper |
|---|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 0,28 | 0,18 | 0,19 | 0,70 | 0,67 | 0,60 |
| Glucosa solo, banda 25-75 | 0,64 | 0,11 | 0,21 | 0,82 | 0,54 | 0,55 |

Cobertura de banda (nominal 50 % y 90 %):

| Horizonte | Cobertura 25-75 % | Cobertura 5-95 % | Anchura 25-75 | Anchura 5-95 | Pinball |
|---|---:|---:|---:|---:|---:|
| 30 min | 55,1 | 92,5 | 23,7 | 80,9 | 4,93 |
| 60 min | 55,1 | 92,5 | 44,7 | 142,7 | 8,72 |

CG-EGA a 30 minutos (porcentaje de pronósticos en cada región):

| Forecast | AP hipo | BE hipo | EP hipo | AP eu | BE eu | EP eu | AP hiper | BE hiper | EP hiper |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 76,0 | 0,0 | 24,0 | 98,2 | 1,6 | 0,1 | 95,4 | 4,2 | 0,4 |
| Glucosa solo, banda 25-75 | 92,6 | 0,0 | 7,4 | 99,2 | 0,8 | 0,0 | 97,7 | 2,1 | 0,2 |

CG-EGA a 60 minutos:

| Forecast | AP hipo | BE hipo | EP hipo | AP eu | BE eu | EP eu | AP hiper | BE hiper | EP hiper |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 39,7 | 0,0 | 60,3 | 99,4 | 0,3 | 0,3 | 94,9 | 2,1 | 3,0 |
| Glucosa solo, banda 25-75 | 72,5 | 0,0 | 27,5 | 99,8 | 0,1 | 0,1 | 97,6 | 1,0 | 1,5 |

CG-EGA a 90 minutos:

| Forecast | AP hipo | BE hipo | EP hipo | AP eu | BE eu | EP eu | AP hiper | BE hiper | EP hiper |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Glucosa solo, mediana | 27,8 | 0,0 | 72,2 | 99,0 | 0,0 | 1,0 | 92,2 | 0,1 | 7,7 |
| Glucosa solo, banda 25-75 | 63,9 | 0,0 | 36,1 | 99,7 | 0,0 | 0,3 | 96,3 | 0,1 | 3,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo es una ARIMA clásica exportada a ExecuTorch en fp32 y su huella es muy reducida (el repositorio ocupa 0,0 GB según Hugging Face).
- GPU recomendadas: no requiere GPU; está diseñado para ejecución en CPU de dispositivos móviles mediante XNNPACK.
- Cabe en cualquier GPU de consumo, e incluso en un teléfono Android; no hay requisitos de VRAM relevantes.
- Opciones de despliegue: ExecuTorch con backend XNNPACK (formato `.pte`), integrado en la aplicación T1DMDROID para Android. No se publican pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros modelos del zoo T1DMAI en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel cualitativo:

| Modelo | Tipo | Entradas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARIMA - MetaboNet (`zoo-arima`) | ARIMA clásica, ExecuTorch | Glucosa solo | 48 pasos (240 min) | MIT | Hugging Face |
| `zoo-arima-causal` | ARIMA clásica, ExecuTorch | Glucosa solo, dosis a cero | 48 pasos (240 min) | MIT | Hugging Face |
| Otros modelos del zoo T1DMAI | no disponible | no disponible | no disponible | no disponible | Repositorio T1DMAI |

## Limitaciones y advertencias

- Aviso explícito del autor: uso exclusivo en investigación; no es un dispositivo médico, no está validado clínicamente y nunca debe usarse para decisiones de tratamiento ni de dosificación de insulina.
- El modelo solo consume glucosa: no incorpora insulina, carbohidratos ni otras covariables, por lo que no puede anticipar el efecto de una dosis o de una comida.
- La banda de cuantiles se construye con desplazamientos fijos por paso sobre la mediana, no con un modelo probabilístico entrenado; la cobertura empírica se desvía de la nominal (55,1 % frente a 50 % en la banda 25-75).
- El rendimiento cae con el horizonte: el RMSE de la mediana pasa de 22,4 mg/dL a 30 minutos a 49,9 mg/dL a 90 minutos, y la sensibilidad de hipoglucemia baja de 0,55 a 0,19.
- La detección de hipoglucemia tiene PPV bajo (0,24 en banda a 30 minutos), lo que implica falsos positivos frecuentes.
- El contexto está limitado a 48 pasos de 5 minutos; no hay soporte para secuencias más largas.
- No hay información sobre sesgos demográficos ni sobre el rendimiento por subgrupos de pacientes.
- No se especifican idiomas soportados porque el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero la advertencia de uso exclusivo en investigación prevalece para cualquier aplicación clínica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xdeadf1sh/arima-metabonet
- MetaboNet: https://metabo-net.org/
- Repositorio T1DMAI: https://github.com/0xdeadf1sh/T1DMAI
- Repositorio T1DMDROID: https://github.com/0xdeadf1sh/T1DMDROID
- Especificación del formato de descriptor `t1dm-zoo-1`: https://github.com/0xdeadf1sh/T1DMCOMMON/blob/main/SPEC/zoo.md
