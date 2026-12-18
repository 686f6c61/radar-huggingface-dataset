# amazon/chronos-3-small

## Resumen

Chronos-3 es una familia de modelos fundacionales preentrenados para predicción de series temporales, desarrollada por Amazon Science y publicada en Hugging Face bajo el identificador `amazon/chronos-3-small`. La familia se compone de cinco tamanos (25M, 46M, 156M, 473M y 1.5B parametros); esta ficha cubre la variante `small`, con 155.645.134 parametros y un tamano de repositorio de 0,3 GB. El modelo resuelve forecasting zero-shot en escenarios univariantes, multivariantes y con covariables, sin necesidad de reentrenamiento por serie.

Su relevancia actual radica en dos avances frente a Chronos-2: amplia la longitud maxima de contexto de 8.192 a 32.768 pasos y permite "dirigir" el pronostico con texto en lenguaje natural (steering with text), ademas de ofrecer pronosticos agregados (suma, maximo, minimo) sobre el horizonte de prediccion. Segun la model card, la familia Chronos-3 alcanza el estado del arte zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME, y el modelo mas pequeno de la familia ya supera en precision a Chronos-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; detalles de la arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 155.645.134 (156M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales; no procesa texto de forma autonoma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del archivo de pesos 311 MB, tamano total del repo 0,3 GB, libreria `chronos-forecasting`, pipeline `time-series-forecasting`, 15.011 descargas y 5 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de backbone, mecanismo de atencion ni diseno de tokens para series temporales). Si se especifica que la familia Chronos-3 soporta forecasting univariante, multivariante y con covariables, con una longitud maxima de contexto de 32.768 pasos y 103 niveles de cuantil (de 0,001 a 0,999) para pronosticos probabilisticos. La variante `small` esta recomendada para CPUs con muchos nucleos o para inferencia de alto rendimiento en GPU.

Los datasets de preentrenamiento citados en la model card son `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se indica el numero total de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Como innovacion tecnica destacable, el modelo admite steering con texto: un LLM traduce una descripcion en lenguaje natural de eventos futuros a afirmaciones que el modelo lee durante la prediccion (por ejemplo, mediante `BedrockTranslator` sobre Amazon Bedrock). La model card indica que el fine-tuning no esta disponible todavia ("coming soon").

## Capacidades

- Forecasting zero-shot univariante, multivariante y con covariables (pasadas y futuras).
- Pronosticos probabilisticos con 103 niveles de cuantil (0,001 a 0,999).
- Pronosticos agregados sobre el horizonte: suma, maximo y minimo (`aggregation="sum"`, `"max"`, `"min"`).
- Steering con texto en lenguaje natural para incorporar eventos conocidos futuros (requiere un LLM traductor, por ejemplo Claude en Amazon Bedrock).
- Contexto largo de hasta 32.768 pasos, adecuado para series de alta frecuencia o historicos extensos.
- API basada en pandas (`Chronos3Pipeline.predict_df`) con soporte de multiples series mediante `id_column`, `timestamp_column` y `target`.
- No dispone de capacidades de generacion de texto, codigo, vision ni audio: es un modelo especializado exclusivamente en series temporales.

## Casos de uso

- Prediccion de demanda retail: con series de ventas por producto y covariables como promociones o calendario, el modelo genera pronosticos probabilisticos a horizonte corto y medio; su contexto de 32.768 pasos permite capturar estacionalidades anuales en datos horarios.
- Gestion de capacidad en infraestructura cloud: prediccion de demanda de CPU o trafico de red con steering por texto para incorporar eventos planificados (por ejemplo, el retorno de trafico tras un failover, caso documentado en la model card).
- Pronostico de precios de electricidad: el ejemplo oficial carga series de precios y covariables futuras para predecir las 24 horas siguientes con cuantiles; la agregacion `max` permite estimar directamente el pico diario.
- Planificacion energetica y de renovables: prediccion de generacion solar o eolica con covariables meteorologicas futuras, usando los cuantiles extremos (0,001 y 0,999) para dimensionar escenarios de riesgo.
- Monitorizacion y alertas en produccion: deteccion temprana de anomalias comparando valores observados con intervalos de prediccion; la inferencia en CPU con la variante small facilita el despliegue junto a los servicios monitorizados.
- Planificacion financiera y de tesoreria: pronostico de flujos de caja agregados por serie (`aggregation="sum"`) para estimar necesidades de liquidez sobre el horizonte.
- Despliegue en Amazon SageMaker: el modelo esta etiquetado con `deploy:sagemaker`, lo que facilita su integracion en pipelines gestionados de AWS.

## Benchmarks y rendimiento

La model card reporta la habilidad de pronostico probabilistico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor): SQL en fev-bench y WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53,5 | 56,9 | 48,5 |
| `chronos-3-base` | 53,1 | 56,4 | 48,4 |
| `chronos-3-small` | 52,6 | 55,9 | 48,1 |
| `chronos-3-mini` | 51,2 | 54,9 | 47,2 |
| `chronos-3-tiny` | 49 (valor truncado en la informacion disponible) | no disponible | no disponible |

La model card afirma que la familia alcanza el estado del arte zero-shot en fev-bench, GIFT-Eval y TIME, y que incluso el modelo mas pequeno supera a Chronos-2. No se proporcionan resultados de Chronos-2 en la informacion disponible para comparar cifra a cifra.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos en safetensors ocupa 311 MB; en precision completa se puede ejecutar en CPU o en cualquier GPU consumer. No se dispone de cifras de VRAM pico con lotes grandes.
- GPU recomendadas: la model card indica que `small` esta pensado para CPUs con muchos nucleos o para inferencia de alto rendimiento en GPU; `base` y `large` requieren GPU. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, dado el tamano de 156M parametros y 311 MB de pesos; no se detallan cuales.
- Opciones de despliegue: libreria oficial `chronos-forecasting>=3.0` (con extra `[text]` para steering), despliegue en Amazon SageMaker (etiqueta `deploy:sagemaker`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | Steering con texto | Fine-tuning | Licencia |
|---|---|---|---|---|---|---|
| `chronos-3-small` | 156M | 32.768 | 103 | Si | No (proximamente) | Apache 2.0 |
| `chronos-3-mini` | 46M | 32.768 | 103 | Si | No (proximamente) | Apache 2.0 |
| `chronos-3-base` | 473M | 32.768 | 103 | Si | No (proximamente) | Apache 2.0 |
| Chronos-2 (28M / 120M) | 28M y 120M | 8.192 | 21 | No | Si | no disponible en la informacion proporcionada |

Dentro de la propia familia, `small` ofrece un equilibrio entre coste y precision: pierde 0,5 puntos frente a `base` en fev-bench (52,6 frente a 53,1) con un tercio de los parametros. Frente a Chronos-2, la mejora es estructural: contexto cuatro veces mayor, 103 cuantiles frente a 21, agregaciones y steering con texto. No se dispone de datos de otros modelos fundacionales de series temporales (por ejemplo, TimesFM o Moirai) en la informacion proporcionada.

## Limitaciones y advertencias

- Fine-tuning no disponible: la model card lo marca como "coming soon"; para ajustar el modelo a dominios concretos habra que esperar o usar tecnicas externas.
- Steering con texto dependiente de un LLM externo: requiere credenciales de AWS y Amazon Bedrock (el ejemplo usa Claude); no es una capacidad autonoma del modelo.
- Riesgo de alucinacion en el sentido de pronosticos mal calibrados en regimenes no vistos: no se documentan analisis de sesgo ni de robustez ante cambios de distribucion en la informacion disponible.
- El modelo no procesa texto ni idiomas de forma nativa; la unica entrada textual es la traduccion previa mediante el LLM traductor.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de preentrenamiento citados si se requiere trazabilidad completa.
- Los valores de benchmark de `chronos-3-tiny` aparecen truncados en la informacion disponible; no deben extrapolarse.
- La fecha de creacion del repositorio (2026-11-30) y la ausencia de resultados de terceros independientes aconsejan validar el rendimiento en el dominio propio antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-small
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de steering con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Variantes de la familia: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-base, https://huggingface.co/amazon/chronos-3-large
