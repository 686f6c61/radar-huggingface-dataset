# amazon/chronos-3-mini

## Resumen

Chronos-3-mini es un modelo fundacional de predicción de series temporales desarrollado por Amazon Science, perteneciente a la familia Chronos-3, que se publica en cinco tamaños (de 25M a 1.5B parámetros). Con 46,4 millones de parámetros y un tamaño de repositorio de 0,1 GB, chronos-3-mini está pensado para dispositivos de borde y CPU con pocos núcleos, ofreciendo una precisión superior a chronos-3-tiny con un coste prácticamente idéntico.

El modelo resuelve el problema de la predicción de series temporales en modo zero-shot, sin necesidad de entrenamiento específico por dominio, y admite predicción univariante, multivariante y con covariables. Frente a su predecesor Chronos-2, amplía la longitud máxima de contexto de 8.192 a 32.768 tokens, eleva el número de niveles de cuantil de 21 a 103 (de 0,001 a 0,999), incorpora previsiones agregadas (suma, máximo, mínimo) y permite guiar las predicciones con texto en lenguaje natural mediante un traductor LLM.

La relevancia actual radica en que la familia Chronos-3 declara alcanzar precisión zero-shot de última generación en los leaderboards fev-bench, GIFT-Eval y TIME, y el propio autor recomienda migrar desde Chronos-2 porque incluso el modelo más pequeño de la nueva familia supera al anterior. La licencia Apache 2.0 y el soporte de despliegue en SageMaker facilitan su adopción tanto en investigación como en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales de la familia Chronos-3; no se detalla la arquitectura interna en la informacion proporcionada) |
| Parametros totales | 46.430.990 (46M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 (maximo de la familia Chronos-3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales; admite guiado con texto en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de chronos-3-mini mas alla de su pertenencia a la familia Chronos-3 de modelos fundacionales preentrenados para prediccion de series temporales. El modelo opera en modo zero-shot sobre series univariantes, multivariantes y con covariables, y produce previsiones probabilisticas mediante niveles de cuantil (hasta 103 niveles entre 0,001 y 0,999 en la familia).

Los datasets de preentrenamiento citados en la model card son autogluon/chronos_datasets, Salesforce/GiftEvalPretrain, Datadog/BOOM, Dingdong-Inc/FreshRetailNet-50K y hq-bench/quito-corpus. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovaciones destacables de la familia Chronos-3 frente a Chronos-2 figuran la ampliacion del contexto a 32.768, los 103 niveles de cuantil, las previsiones agregadas (suma, maximo, minimo) y el guiado de predicciones con texto mediante un traductor LLM (por ejemplo, Claude en Amazon Bedrock). La model card indica que el fine-tuning no esta disponible todavia en Chronos-3 ("coming soon").

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables (pasadas y futuras).
- Previsiones probabilisticas con hasta 103 niveles de cuantil (0,001 a 0,999).
- Previsiones agregadas sobre el horizonte de prediccion: suma, maximo y minimo.
- Guiado de las predicciones con texto en lenguaje natural: un LLM traduce la descripcion de eventos futuros a enunciados que el modelo lee antes de predecir.
- Contexto largo de hasta 32.768 tokens, cuatro veces el de Chronos-2.
- API de alto nivel basada en pandas (`Chronos3Pipeline.predict_df`) con soporte de multiples series mediante columnas de identificador y marca temporal.
- No dispone de fine-tuning en esta version (marcado como proximamente).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede generar previsiones probabilisticas por tienda y producto usando series historicas de ventas y covariables como promociones o festivos, gracias a su soporte multivariante y de covariables y a sus 103 niveles de cuantil para cuantificar la incertidumbre.
- Gestion de capacidad en infraestructura cloud: con un contexto de 32.768 tokens puede modelar series largas de uso de CPU o red y anticipar picos; el guiado con texto permite incorporar eventos conocidos, como el retorno de trafico tras un failover, tal y como muestra el ejemplo de la model card.
- Planificacion energetica y precios de electricidad: el ejemplo oficial predice precios de electricidad a partir de series historicas y covariables futuras, y la agregacion `max` permite estimar directamente el precio pico del dia siguiente.
- Monitorizacion de sistemas y deteccion temprana de anomalias: al producir intervalos de cuantil amplios (hasta 0,001 y 0,999), las desviaciones fuera de banda sirven como senal de alerta en telemetria de servidores o sensores.
- Previsiones financieras y de tesoreria: series de flujo de caja o volumen de transacciones con cuantiles extremos para escenarios de riesgo, ejecutandose en CPU con latencia baja gracias al tamano de 46M de parametros.
- Despliegue en dispositivos de borde: el modelo esta recomendado para dispositivos de borde y CPU con pocos nucleos, por lo que encaja en gateways industriales o equipos de campo que predicen carga o consumo localmente sin GPU.
- Evaluacion comparativa de modelos de forecasting: al ser un modelo pequeno y de licencia Apache 2.0, sirve como linea base reproducible en pipelines de investigacion sobre fev-bench, GIFT-Eval o TIME.

## Benchmarks y rendimiento

La model card publica la habilidad de prevision probabilistica en porcentaje relativo a la linea base Seasonal Naive (mas alto es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME. Los datos disponibles para chronos-3-mini son:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 57,0 | 48,3 |
| chronos-3-base | 53,1 | 56,5 | 48,1 |
| chronos-3-small | 52,6 | 55,9 | 47,8 |
| chronos-3-mini | 51,2 | 55,0 | 46,9 |
| chronos-3-tiny | 49, (dato truncado en la informacion disponible) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks de chronos-3-mini frente a modelos de otras familias (por ejemplo, Chronos-2 en valores numericos concretos); la model card solo afirma que incluso el modelo mas pequeno de Chronos-3 supera a Chronos-2.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 92,9 MB en safetensors (46M de parametros), por lo que la huella en memoria es inferior a 1 GB incluso con overhead de runtime; no se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que chronos-3-mini esta recomendado para dispositivos de borde y CPU con pocos nucleos, y que los modelos base y large son los que requieren GPU.
- Cabe en cualquier GPU consumer: con menos de 1 GB de pesos, es viable en GPUs de gama baja y en CPU; el ejemplo oficial usa `device_map="cuda"`, pero el modelo esta pensado para ejecutarse tambien en CPU.
- Opciones de despliegue: libreria `chronos-forecasting>=3.0` (con extra `[text]` para el guiado con texto), despliegue en Amazon SageMaker (tag `deploy:sagemaker`) y ejecucion local via Python/pandas.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Prevision zero-shot (fev-bench / GIFT-Eval / TIME) | Disponibilidad |
|---|---|---|---|---|---|
| chronos-3-mini | 46M | 32.768 | Apache 2.0 | 51,2 / 55,0 / 46,9 | Hugging Face, SageMaker |
| chronos-3-tiny | 25M | 32.768 | Apache 2.0 | 49, (truncado) / no disponible / no disponible | Hugging Face |
| chronos-3-small | 156M | 32.768 | Apache 2.0 | 52,6 / 55,9 / 47,8 | Hugging Face |
| chronos-3-base | 473M | 32.768 | Apache 2.0 | 53,1 / 56,5 / 48,1 | Hugging Face |
| chronos-3-large | 1,5B | 32.768 | Apache 2.0 | 53,5 / 57,0 / 48,3 | Hugging Face |
| Chronos-2 | 28M y 120M (dos tamanos) | 8.192 | no disponible en la informacion | no disponible (la model card afirma que Chronos-3 lo supera) | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, TimesFM, Moirai o Lag-Llama).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado sobre datasets financieros, de retail y de infraestructura, su comportamiento fuera de esos dominios no esta caracterizado en la informacion disponible.
- Riesgo de alucinacion en el sentido de previsiones mal calibradas: aunque el modelo emite cuantiles, la calidad de la incertidumbre depende del dominio y no se ofrecen garantias de calibracion.
- El fine-tuning no esta disponible en Chronos-3 ("coming soon"), lo que impide adaptar el modelo a dominios propios en esta version.
- El guiado con texto depende de un LLM traductor externo (el ejemplo usa Claude en Amazon Bedrock) y de credenciales de AWS, lo que introduce una dependencia adicional y costes de inferencia.
- La longitud de contexto de 32.768 tokens es el maximo de la familia; no se detalla si chronos-3-mini tiene una ventana efectiva menor.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento citados (por ejemplo, Datadog/BOOM o FreshRetailNet-50K) si se requiere trazabilidad completa.
- No se documentan idiomas soportados ni capacidades fuera del ambito numerico de series temporales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-mini
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Dataset de ejemplo (precios de electricidad): https://autogluon.s3.amazonaws.com/datasets/timeseries/electricity_price/train.parquet
- Ejemplo de failover (contexto): https://autogluon.s3.amazonaws.com/chronos-3/examples/failover/context.parquet
