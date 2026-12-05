# amazon/chronos-3-mini

## Resumen

Chronos-3 es una familia de modelos fundacionales de predicción de series temporales desarrollada por Amazon Science, publicada en cinco tamanos que van de 25M a 1.5B de parametros. La variante `chronos-3-mini` que cubre esta ficha tiene 46.430.990 parametros y un peso de 92,9 MB en safetensors, lo que la situa en el extremo ligero de la familia, pensada para dispositivos edge y CPUs con pocos nucleos. El modelo resuelve prediccion zero-shot de series temporales en modalidad univariante, multivariante y con covariables, sin necesidad de reentrenamiento sobre el dominio objetivo.

La relevancia de esta version radica en que sustituye a Chronos-2 en el mismo rango de coste: la model card afirma que incluso el modelo mas pequeno de Chronos-3 supera en precision a Chronos-2, con un incremento de la longitud de contexto maxima de 8.192 a 32.768 pasos y de 21 a 103 niveles de cuantil (de 0,001 a 0,999). Ademas incorpora predicciones agregadas (suma, maximo, minimo sobre el horizonte) y la posibilidad de dirigir el pronostico con texto en lenguaje natural, una capacidad que Chronos-2 no tenia.

La libreria de referencia es `chronos-forecasting>=3.0`, con API sobre pandas (`Chronos3Pipeline.predict_df`) y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El modelo se distribuye con el pipeline `time-series-forecasting` y esta entrenado sobre datasets como autogluon/chronos_datasets, Salesforce/GiftEvalPretrain, Datadog/BOOM, Dingdong-Inc/FreshRetailNet-50K y hq-bench/quito-corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; la model card no detalla el bloque interno) |
| Parametros totales | 46.430.990 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos temporales (maximo de la familia Chronos-3) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo opera sobre series numericas; el texto de steering se procesa mediante un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB (fichero de 92,9 MB) |
| Niveles de cuantil | 103 (de 0,001 a 0,999) |
| Modalidades de prediccion | univariante, multivariante y con covariables |
| Libreria | chronos-forecasting >= 3.0 |
| Pipeline | time-series-forecasting |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del bloque (transformer, SSM o hibrido); unicamente se documenta el comportamiento funcional: prediccion probabilistica con 103 niveles de cuantil, soporte de contexto multivariante y de covariables pasadas y futuras, y generacion de pronosticos agregados (suma, maximo, minimo) sobre el horizonte de prediccion. La longitud de contexto maxima de la familia es de 32.768 pasos, frente a los 8.192 de Chronos-2. El modelo `mini` comparte arquitectura con el resto de tamanos de la familia y se diferencia solo en el numero de parametros (25M, 46M, 156M, 473M y 1.5B).

El entrenamiento se realizo sobre un conjunto de datasets publicos de series temporales: autogluon/chronos_datasets, Salesforce/GiftEvalPretrain, Datadog/BOOM, Dingdong-Inc/FreshRetailNet-50K y hq-bench/quito-corpus. No se detalla en la informacion disponible el numero total de tokens ni si hubo fases de RLHF o DPO. La capacidad de steering con texto no forma parte del modelo en si: un LLM externo (en el ejemplo, Claude via Amazon Bedrock) traduce la descripcion en lenguaje natural a declaraciones que el pipeline de Chronos-3 consume en `predict_df`. La model card indica que el fine-tuning no esta disponible en Chronos-3 de momento ("coming soon"), a diferencia de Chronos-2.

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables (pasadas y futuras).
- Pronostico probabilistico con 103 niveles de cuantil entre 0,001 y 0,999.
- Prediccion agregada sobre el horizonte: suma, maximo y minimo de la serie (por ejemplo, el pico de precio del dia siguiente en una sola fila por serie).
- Steering con texto en lenguaje natural: un LLM externo traduce eventos futuros descritos en texto a declaraciones que el modelo incorpora al pronostico.
- Soporte de multiples series en una misma llamada mediante `id_column`, lo que permite procesar lotes heterogeneos.
- Manejo de timestamps y datos tabulares via pandas (`timestamp_column`, `target`).
- Integracion con GPUs mediante `device_map="cuda"` y ejecucion en CPU para los tamanos pequenos.
- No soporta tool calling, agentes ni razonamiento multi-step en el sentido de los LLM; su dominio es exclusivamente la prediccion de series temporales.

## Casos de uso

- Prediccion de demanda en retail: con contexto multivariante y covariables como promociones o festivos, `chronos-3-mini` puede generar pronosticos probabilisticos por SKU y tienda en CPU, adecuado para despliegues en tienda o edge sin GPU.
- Planificacion de capacidad en infraestructura: el ejemplo de la model card pronostica la demanda de CPU de un despliegue cuyo trafico vuelve tras un failover, usando steering con texto para indicar la fecha y duracion del evento.
- Prevision de precios de electricidad: el ejemplo oficial carga `electricity_price/train.parquet` y predice 24 pasos con cuantiles 0,001, 0,1, 0,5, 0,9 y 0,999, util para estrategias de compra/venta con bandas de incertidumbre.
- Gestion de inventario con picos: usando `aggregation="max"` se obtiene directamente el maximo previsto en el horizonte, lo que simplifica el dimensionamiento de stock de seguridad sin postprocesar la serie completa.
- Monitorizacion y alerta temprana: la prediccion con cuantiles extremos (0,001 y 0,999) permite definir umbrales de anomalia sobre la banda de confianza en metricas de negocio o sistemas.
- Analitica financiera y de ventas a escala: el modelo mini procesa lotes de series en CPUs con pocos nucleos, lo que abarata el pronostico de carteras amplias de series cortas o medianas.
- Prototipado rapido en notebooks: al pesar 92,9 MB y cargarse con `Chronos3Pipeline.from_pretrained`, se puede integrar en pipelines de analisis exploratorio sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados de skill probabilistico en porcentaje relativo a la baseline Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

La model card menciona una tabla adicional de skill en prediccion puntual (MASE, %) que aparece truncada en la informacion disponible; no se reproducen sus valores. `chronos-3-mini` supera a Chronos-2 en las tres benchmarks (51,2 frente a 47,3 en fev-bench; 54,9 frente a 51,5 en GIFT-Eval; 47,2 frente a 44,4 en TIME) y queda 2,3 puntos por debajo de `chronos-3-large` en fev-bench.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 92,9 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer; en FP32 el modelo ronda los 186 MB de pesos, y el consumo real dependera del tamano del lote y de la longitud de contexto.
- GPU recomendadas: no requiere GPU; la model card lo situa para "edge devices and CPUs with few cores". En GPU, cualquier tarjeta con al menos 1-2 GB libres es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente todas; tambien en CPU y dispositivos edge.
- Opciones de despliegue: libreria oficial `chronos-forecasting>=3.0` con `Chronos3Pipeline` (soporta `device_map="cuda"` o CPU). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica que `chronos-3-tiny` es el mas rapido en CPU y que `mini` es mas preciso que `tiny` "a casi el mismo coste".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | fev-bench | GIFT-Eval | TIME | Licencia |
|---|---|---|---|---|---|---|---|
| chronos-3-mini | 46M | 32.768 | 103 | 51,2 | 54,9 | 47,2 | Apache 2.0 |
| chronos-3-tiny | 25M | 32.768 | 103 | 49,9 | 53,8 | 46,3 | Apache 2.0 |
| chronos-3-small | 156M | 32.768 | 103 | 52,6 | 55,9 | 48,1 | Apache 2.0 |
| chronos-2 | 28M / 120M | 8.192 | 21 | 47,3 | 51,5 | 44,4 | no disponible en la informacion |

Dentro de la propia familia, `mini` ofrece el mejor equilibrio entre coste y precision para CPU con pocos nucleos: gana 1,3 puntos a `tiny` en fev-bench con un fichero de 92,9 MB frente a 49,5 MB, y queda a 1,4 puntos de `small` con un tercio de los parametros. Frente a Chronos-2, la mejora es de 3,9 puntos en fev-bench y cuadruplica la longitud de contexto. No se dispone de datos de otros modelos fundacionales de series temporales en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos especificos; al entrenarse sobre datasets publicos de dominios concretos (retail, energia, infraestructura, etc.), el rendimiento puede degradarse en series con patrones alejados de esa distribucion.
- Riesgo de alucinacion en el sentido de pronosticos plausibles pero incorrectos: al ser un modelo probabilistico zero-shot, las bandas de cuantil no garantizan calibracion en dominios fuera de los benchmarks evaluados.
- El fine-tuning no esta disponible en Chronos-3 ("coming soon" segun la model card), lo que limita la adaptacion a dominios propios; para ello habria que recurrir a Chronos-2 o a tecnicas de postprocesado.
- El steering con texto depende de un LLM externo (en el ejemplo, Claude via Amazon Bedrock) y de credenciales AWS; la calidad del pronostico dirigido por texto queda condicionada a la traduccion del LLM.
- La longitud de contexto de 32.768 pasos es el maximo de la familia, pero no se documenta el comportamiento en el limite ni el coste computacional asociado.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo se distribuye "tal cual", sin garantias.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion muy temprana y poca validacion externa todavia.
- No se documentan idiomas soportados porque el modelo no procesa texto de forma nativa; el unico punto de contacto con lenguaje natural es el steering via LLM externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-mini
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de steering con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Variantes de la familia: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-base, https://huggingface.co/amazon/chronos-3-large
- Blog de Amazon Science: enlace pendiente (la model card indica "TODO")
