# amazon/chronos-3-mini

## Resumen

Chronos-3-mini es un modelo fundacional de prediccion de series temporales desarrollado por Amazon, segundo miembro de menor tamano de la familia Chronos-3 (cinco tamanos entre 25M y 1.5B parametros). Con 46,4 millones de parametros y un fichero de pesos de 92,9 MB, esta pensado para dispositivos de borde y CPUs con pocos nucleos, ofreciendo una precision superior a chronos-3-tiny "a casi el mismo coste" segun la model card.

A diferencia de aproximaciones especificas por dominio, Chronos-3 se presenta como un modelo de proposito general con capacidad de prediccion zero-shot univariante, multivariante y con covariables. Incorpora ademas dos novedades relevantes frente a Chronos-2: una ventana de contexto maxima de 32.768 pasos (frente a 8.192) y la posibilidad de guiar los pronosticos mediante texto en lenguaje natural, traduciendo descripciones de eventos futuros a representaciones que el modelo consume.

La relevancia actual reside en que, segun los datos de la model card, incluso el modelo mas pequeno de la familia supera a Chronos-2 en los leaderboards fev-bench, GIFT-Eval y TIME, lo que situa a esta variante mini como una opcion atractiva cuando el presupuesto de computo es muy limitado. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; detalles no especificados en la informacion proporcionada) |
| Parametros totales | 46.430.990 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos temporales (maximo de la familia Chronos-3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la entrada de texto se procesa via un LLM traductor externo, no directamente por el modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna de Chronos-3-mini mas alla de que se trata de un modelo fundacional de prediccion de series temporales con soporte para pronostico univariante, multivariante y con covariables. La model card no especifica si emplea un transformer, un modelo hibrido o alguna variante de atencion, ni el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Los conjuntos de datos de preentrenamiento citados en la model card incluyen autogluon/chronos_datasets, Salesforce/GiftEvalPretrain, Datadog/BOOM, Dingdong-Inc/FreshRetailNet-50K y hq-bench/quito-corpus. El modelo produce pronosticos probabilisticos con 103 niveles de cuantil (de 0,001 a 0,999) y admite agregaciones de pronostico (suma, maximo, minimo) sobre el horizonte de prediccion. La funcionalidad de guiado por texto opera en dos etapas: un LLM externo (por ejemplo, Claude en Amazon Bedrock) traduce la descripcion textual a un formato que el modelo lee, y despues el pipeline genera el pronostico condicionado. No se menciona el uso de RLHF o DPO.

## Capacidades

- Prediccion zero-shot de series temporales univariantes y multivariantes.
- Pronostico con covariables conocidas en el futuro (covariate-informed forecasting).
- Pronosticos probabilisticos con 103 niveles de cuantil (0,001 a 0,999).
- Agregacion de pronosticos: suma, maximo o minimo de la serie sobre el horizonte de prediccion.
- Guiado mediante texto en lenguaje natural (steering with text), con traduccion previa via LLM externo.
- Manejo de contextos largos de hasta 32.768 pasos temporales.
- Integracion con pandas mediante la API `predict_df` del paquete `chronos-forecasting`.
- Soporte de multiples series en una misma llamada mediante columna identificadora (`id_column`).

## Casos de uso

- Pronostico de demanda en comercio minorista: con 32.768 pasos de contexto, el modelo puede consumir historiales de ventas de varios anos por SKU y generar pronosticos probabilisticos con cuantiles extremos (0,001 y 0,999) utiles para planificacion de stock y gestion de roturas.
- Prediccion de precios de electricidad: la model card incluye un ejemplo con datos de precios electricos y covariables futuras; chronos-3-mini puede generar pronosticos horarios a 24 pasos en CPU, adecuado para sistemas de gestion energetica con recursos limitados.
- Monitorizacion de infraestructura en el borde: al ejecutarse en dispositivos de borde y CPUs con pocos nucleos, permite predecir demanda de CPU, memoria o red localmente sin enviar datos a la nube.
- Planificacion de capacidad con eventos conocidos: mediante el guiado por texto, se puede indicar a un LLM que traduzca eventos como migraciones de trafico o mantenimientos programados, y el modelo ajusta el pronostico en consecuencia (ejemplo de failover de region en la model card).
- Prevision de picos agregados: con la opcion `aggregation="max"` o `"sum"`, se puede pronosticar directamente la carga maxima diaria o el total semanal de una metrica, simplificando pipelines que antes requerían postprocesar pronosticos paso a paso.
- Analisis financiero y de series macroeconomicas: pronostico multivariante con covariables para indicadores economicos, con cuantiles que permiten construir intervalos de confianza para gestion de riesgo.
- Deteccion temprana de anomalias operativas: comparando el pronostico probabilistico con los valores observados, se pueden identificar desviaciones significativas en metricas de produccion con bajo coste computacional.

## Benchmarks y rendimiento

Habilidad de pronostico probabilistico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fichero de pesos de 92,9 MB); no se dispone de datos de cuantizacion.
- GPU recomendadas: no es necesario GPU; la model card lo recomienda para dispositivos de borde y CPUs con pocos nucleos. Puede ejecutarse en cualquier GPU moderna si se desea.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: paquete oficial `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`; la model card no menciona soporte explicito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card lo describe como la opcion mas rapida que tiny "a casi el mismo coste".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | fev-bench | GIFT-Eval | TIME | Licencia |
|---|---|---|---|---|---|---|
| chronos-3-mini | 46M | 32.768 | 51,2 | 54,9 | 47,2 | Apache 2.0 |
| chronos-3-tiny | 25M | 32.768 | 49,9 | 53,8 | 46,3 | Apache 2.0 |
| chronos-3-small | 156M | 32.768 | 52,6 | 55,9 | 48,1 | Apache 2.0 |
| chronos-2 | 28M / 120M | 8.192 | 47,3 | 51,5 | 44,4 | no disponible en la informacion |

## Limitaciones y advertencias

- La model card indica que el fine-tuning no esta disponible todavia ("coming soon"), a diferencia de Chronos-2; esto limita la adaptacion a dominios especificos.
- El guiado por texto requiere un LLM externo (por ejemplo, Claude en Amazon Bedrock) con credenciales AWS, lo que anade dependencia, coste y latencia al pipeline.
- No se detallan sesgos conocidos ni tasas de alucinacion; al ser un modelo de pronostico, el riesgo principal es la extrapolacion incorrecta ante cambios de regimen no vistos en entrenamiento.
- La informacion no especifica el rendimiento por idioma ni la cobertura geografica de los datasets; los resultados de benchmarks pueden no trasladarse a dominios muy alejados de los datos de preentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datasets de entrenamiento citados (algunos con posibles restricciones especificas no detalladas).
- La model card no proporciona informacion sobre cuantizacion ni sobre el comportamiento en produccion con series de muy alta frecuencia o con valores atipicos extremos.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-3-mini
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Modelos relacionados: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-base, https://huggingface.co/amazon/chronos-3-large
