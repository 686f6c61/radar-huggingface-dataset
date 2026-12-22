# amazon/chronos-3-base

## Resumen

Chronos-3 es una familia de modelos fundacionales de prediccion de series temporales desarrollada por Amazon Science, publicada en Hugging Face bajo el identificador `amazon/chronos-3-base`. La version base cuenta con 473 millones de parametros y un fichero de pesos de aproximadamente 947 MB en formato safetensors. El modelo resuelve el problema de la prediccion de series temporales en regimen zero-shot, sin necesidad de reentrenamiento especifico por dominio, y cubre escenarios univariantes, multivariantes y con covariables.

La relevancia de esta version radica en que amplia el contexto maximo hasta 32.768 pasos (frente a los 8.192 de Chronos-2), eleva el numero de niveles de cuantil disponibles a 103 (de 0,001 a 0,999) y anade la capacidad de agregar predicciones (suma, maximo y minimo) sobre el horizonte de pronostico. Ademas, incorpora la posibilidad de guiar los pronosticos mediante texto en lenguaje natural, una innovacion que permite introducir eventos futuros conocidos en el proceso de prediccion.

Segun la model card, Chronos-3 alcanza el estado del arte en precision zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME, y la version base obtiene una puntuacion de 53,1 en fev-bench, 56,5 en GIFT-Eval y 48,1 en TIME (en porcentaje relativo frente al baseline Seasonal Naive).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 473.358.766 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la prediccion con texto depende de un LLM traductor externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | chronos-forecasting (>= 3.0) |
| Pipeline | time-series-forecasting |
| Tamano del repositorio | 0,9 GB |
| Niveles de cuantil | 103 (0,001 a 0,999) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo mas alla de su naturaleza de modelo fundacional de series temporales dentro de la familia Chronos-3, que se distribuye en cinco tamanos (tiny, mini, small, base y large). La version base ocupa la cuarta posicion de la escala, con 473 millones de parametros, y la model card la recomienda como opcion de precision cercana a la mejor con aproximadamente la mitad del coste de la version large, requiriendo GPU.

En cuanto a los datos de entrenamiento, la model card lista los conjuntos de datos utilizados: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se proporciona el numero total de tokens ni la composicion detallada del dataset, ni se indica si hubo tecnicas de RLHF o DPO. Las innovaciones tecnicas destacadas son el contexto ampliado a 32.768 pasos, los 103 niveles de cuantil, las predicciones agregadas (suma, maximo, minimo) y la guia mediante texto en lenguaje natural, que se implementa en dos pasos: un LLM traduce la descripcion textual en enunciados que el modelo lee, y despues `predict_df` genera el pronostico con ellos.

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables.
- Prediccion probabilistica con 103 niveles de cuantil (de 0,001 a 0,999).
- Prediccion agregada sobre el horizonte: suma, maximo o minimo de la serie pronosticada.
- Guia de pronosticos mediante texto en lenguaje natural (incorporando eventos futuros conocidos), con traduccion opcional a traves de Amazon Bedrock.
- Contexto maximo de 32.768 pasos.
- Soporte de multiples series en una misma llamada mediante `id_column`.
- Uso con timestamps y columnas objetivo mediante la API de pandas (`predict_df`).
- No se dispone de informacion sobre soporte de tool calling, agentes, vision o audio.

## Casos de uso

- Prediccion de precios de la electricidad: la model card incluye un ejemplo con datos de `electricity_price` que utiliza `context_df` y `future_df` para generar pronosticos con covariables y `prediction_length=24`, con cuantiles para obtener intervalos de prediccion.
- Planificacion de capacidad de infraestructura: el ejemplo de failover de trafico en la model card muestra como guiar el pronostico con texto ("el trafico que migro a otra region el 2019-01-27 vuelve aqui el 2019-01-31 12:00 en unas 3 horas") para predecir la demanda de CPU de un despliegue con `prediction_length=576`.
- Pronostico de picos de demanda: mediante `aggregation="max"` se obtiene directamente el precio o valor maximo previsto en el horizonte (por ejemplo, el pico de precio del dia siguiente) en una fila por serie.
- Demanda minorista y de retail: los datos de entrenamiento incluyen `FreshRetailNet-50K`, lo que respalda escenarios de prevision de ventas y stock por tienda o producto con series multiples.
- Monitorizacion y observabilidad: el dataset `Datadog/BOOM` en el entrenamiento resulta relevante para pronosticar metricas de sistemas y detectar desviaciones en series de telemetria.
- Evaluacion comparativa de modelos de forecasting: el modelo puede usarse como baseline zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME para contrastar alternativas en pipelines de investigacion.

## Benchmarks y rendimiento

La model card presenta la habilidad de pronostico probabilistico en porcentaje relativo frente al baseline Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53,5 | 57,0 | 48,3 |
| `chronos-3-base` | 53,1 | 56,5 | 48,1 |
| `chronos-3-small` | 52,6 | 55,9 | 47,8 |
| `chronos-3-mini` | 51,2 | 55,0 | 46,9 |
| `chronos-3-tiny` | 49 (valor truncado en la informacion disponible) | No disponible | No disponible |

La model card afirma que Chronos-3 alcanza el estado del arte zero-shot en fev-bench, GIFT-Eval y TIME, y que incluso el modelo mas pequeno supera a Chronos-2. No se han publicado en la informacion disponible resultados de benchmarks clasicos de LLM como MMLU, HumanEval o GSM8K, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- La model card indica que `chronos-3-base` requiere GPU, a diferencia de tiny, mini y small, que pueden ejecutarse en CPU.
- Tamano de pesos: 947 MB en safetensors (0,9 GB de repositorio), lo que implica un consumo de VRAM del orden de 1-2 GB en precision completa, sin contar activaciones ni el contexto.
- La model card no especifica GPUs concretas recomendadas (A100, H100, RTX 4090, etc.). Por el tamano del modelo, cabe en GPUs de consumo como las de la gama RTX, aunque no se dispone de datos oficiales que lo confirmen.
- Opciones de despliegue: la libreria oficial `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`; la etiqueta del Hub incluye `deploy:sagemaker`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica que base ofrece precision cercana a la mejor con aproximadamente la mitad del coste de large.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | fev-bench | GIFT-Eval | TIME | Licencia |
|---|---|---|---|---|---|---|
| `chronos-3-base` | 473M | 32.768 | 53,1 | 56,5 | 48,1 | Apache 2.0 |
| `chronos-3-large` | 1,5B | 32.768 | 53,5 | 57,0 | 48,3 | Apache 2.0 |
| `chronos-3-small` | 156M | 32.768 | 52,6 | 55,9 | 47,8 | Apache 2.0 |
| Chronos-2 | 28M y 120M (dos tamanos) | 8.192 | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La model card afirma que incluso el Chronos-3 mas pequeno supera a Chronos-2 en precision, aunque no se proporcionan las cifras concretas de Chronos-2. No se dispone de datos de otros modelos comparables de forecasting en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica que el fine-tuning no esta disponible en Chronos-3 ("coming soon"), a diferencia de Chronos-2, lo que limita la adaptacion a dominios especificos.
- La prediccion guiada con texto requiere un LLM traductor externo (el ejemplo usa Claude en Amazon Bedrock) y credenciales de AWS, lo que introduce dependencias adicionales y costes.
- No se dispone de informacion sobre sesgos del modelo ni sobre riesgos de alucinacion en el contexto de series temporales.
- No se especifican los idiomas soportados; la funcionalidad de texto depende del LLM traductor, no del propio modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento listados.
- El valor de fev-bench de `chronos-3-tiny` aparece truncado en la informacion disponible (49), por lo que no se puede citar con precision.
- No hay datos publicados de latencia, throughput ni cuantizacion, lo que dificulta la planificacion de despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-3-base
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Modelos de la familia: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-large
