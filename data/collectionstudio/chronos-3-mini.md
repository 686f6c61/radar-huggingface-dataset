# CollectionStudio/chronos-3-mini

## Resumen

Chronos-3-mini es un modelo fundacional de prediccion de series temporales desarrollado por Amazon Science, publicado en Hugging Face bajo el identificador `amazon/chronos-3-mini` (la ficha consultada aparece replicada en `CollectionStudio/chronos-3-mini`). Forma parte de la familia Chronos-3, compuesta por cinco tamanos (de 25M a 1.5B de parametros), y esta disenado para realizar pronosticos *zero-shot* sobre series temporales univariantes, multivariantes y con covariables, sin necesidad de reentrenamiento especifico por dominio.

El modelo resuelve el problema de la prediccion de series temporales en escenarios donde no se dispone de datos historicos suficientes para entrenar un modelo ad hoc. Con solo 46,4 millones de parametros y un fichero de 92,9 MB, chronos-3-mini esta pensado para dispositivos edge y CPUs con pocos nucleos, ofreciendo una precision superior a chronos-3-tiny con un coste practicamente identico. Frente a su predecesor Chronos-2, amplia el contexto maximo de 8.192 a 32.768 pasos, eleva los niveles de cuantil de 21 a 103 y anade pronosticos agregados (suma, maximo, minimo) y la posibilidad de guiar los pronosticos con texto en lenguaje natural.

Su relevancia actual radica en que, segun la model card, la familia Chronos-3 alcanza el estado del arte en precision *zero-shot* en los leaderboards fev-bench, GIFT-Eval y TIME, y el modelo mas pequeno de la familia supera ya a Chronos-2. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales (detalles internos de la arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 46.430.990 (46M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 pasos (maximo de la familia Chronos-3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre series numericas; el texto de guiado se traduce mediante un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB (fichero del modelo: 92,9 MB) |
| Libreria | chronos-forecasting (>= 3.0) |
| Pipeline | time-series-forecasting |
| Niveles de cuantil | 103 (de 0,001 a 0,999) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna (tipo de transformer, mecanismos de atencion, etc.) ni sobre el numero exacto de tokens de entrenamiento. La model card indica que Chronos-3 es una familia de modelos fundacionales preentrenados para pronostico de series temporales, entrenados sobre un conjunto de datasets que incluye `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`.

Entre las innovaciones tecnicas destacadas de la familia figuran: soporte nativo de pronostico univariante, multivariante y con covariables; una salida probabilistica con 103 niveles de cuantil; la capacidad de pronosticar directamente agregados (suma, maximo, minimo) sobre el horizonte de prediccion; y el guiado mediante texto, donde un LLM externo (por ejemplo, Claude en Amazon Bedrock) traduce una descripcion en lenguaje natural de eventos futuros a enunciados que el modelo lee para ajustar el pronostico. No se menciona en la informacion disponible el uso de RLHF o DPO, ni detalles sobre decodificacion especulativa. La model card senala que el fine-tuning no esta disponible todavia para Chronos-3 (marcado como "coming soon").

## Capacidades

- Pronostico *zero-shot* de series temporales univariantes.
- Pronostico multivariante y con covariables (pasadas y futuras).
- Pronostico probabilistico con 103 niveles de cuantil (de 0,001 a 0,999).
- Pronostico de agregados sobre el horizonte: suma, maximo y minimo de la serie.
- Guiado de pronosticos mediante texto en lenguaje natural (requiere un LLM traductor externo, p. ej. Claude en Amazon Bedrock).
- Contexto maximo de 32.768 pasos, adecuado para series largas.
- API basada en pandas (`predict_df`) para integracion en flujos de datos.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Pronostico de demanda en retail: el modelo puede predecir ventas por producto y tienda a partir de series historicas con covariables (promociones, festivos) usando `predict_df` con `future_df`, sin entrenamiento especifico por SKU.
- Gestion de capacidad en infraestructura: prediccion de demanda de CPU o trafico de red a partir de series historicas, con la posibilidad de incorporar eventos planificados mediante guiado por texto (por ejemplo, la vuelta de trafico tras un failover), como ilustra la model card.
- Planificacion energetica: pronostico de precios de la electricidad o de carga de red con cuantiles para evaluar riesgo, usando la salida probabilistica de 103 niveles.
- Prediccion de picos para planificacion de recursos: uso de la agregacion `max` para estimar el pico de demanda en el horizonte y dimensionar capacidad o stocks de seguridad.
- Despliegue en dispositivos edge: al ocupar 92,9 MB y requerir solo CPU con pocos nucleos, es adecuado para pronosticos locales en pasarelas IoT o sistemas embebidos con latencia estricta.
- Monitorizacion y alertas en produccion: generacion de bandas de prediccion con cuantiles extremos (0,001 y 0,999) para detectar anomalias cuando la serie observada sale del intervalo esperado.
- Analisis financiero y de series de negocio: pronostico de indicadores (ingresos, visitas, conversiones) con contexto largo de hasta 32.768 pasos para capturar estacionalidades anuales.

## Benchmarks y rendimiento

Resultados de habilidad de pronostico probabilistico en porcentaje relativo a la baseline Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

chronos-3-mini supera a chronos-2 en los tres leaderboards (51,2 frente a 47,3 en fev-bench; 54,9 frente a 51,5 en GIFT-Eval; 47,2 frente a 44,4 en TIME) y queda por debajo de chronos-3-small, base y large, como corresponde a su menor tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fichero de 92,9 MB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta moderna (RTX 4090, A100, H100) es mas que suficiente, aunque el modelo esta optimizado para escenarios de bajo coste.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales e incluso en CPU.
- Opciones de despliegue: libreria `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")` o en CPU; el guiado por texto requiere `chronos-forecasting[text]>=3.0` y credenciales de AWS para Amazon Bedrock.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card lo recomienda para dispositivos edge y CPUs con pocos nucleos por su bajo coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | fev-bench | GIFT-Eval | TIME | Licencia |
|---|---|---|---|---|---|---|---|
| chronos-3-mini | 46M | 32.768 | 103 | 51,2 | 54,9 | 47,2 | Apache 2.0 |
| chronos-3-tiny | 25M | 32.768 | 103 | 49,9 | 53,8 | 46,3 | Apache 2.0 |
| chronos-3-small | 156M | 32.768 | 103 | 52,6 | 55,9 | 48,1 | Apache 2.0 |
| chronos-2 | 28M / 120M | 8.192 | 21 | 47,3 | 51,5 | 44,4 | No disponible |

chronos-3-mini se situa como la opcion intermedia de bajo coste de la familia: mas preciso que tiny y que chronos-2, y con un coste muy inferior a small, base y large. No se dispone de informacion sobre otros modelos fundacionales de series temporales de terceros para ampliar la comparativa.

## Limitaciones y advertencias

- El fine-tuning no esta disponible en Chronos-3 (marcado como "coming soon" en la model card); para adaptacion a dominios especificos habria que esperar o usar otras variantes.
- El guiado por texto depende de un LLM externo (Claude en Amazon Bedrock) y de credenciales de AWS, lo que anade coste, latencia y dependencia de un servicio de terceros.
- No se documentan los idiomas soportados ni el comportamiento del modelo ante texto en idiomas distintos del usado por el traductor.
- Riesgo de alucinacion en el sentido de pronosticos poco fiables fuera de la distribucion de los datos de entrenamiento; la model card no detalla sesgos conocidos.
- La precision es menor que la de chronos-3-small, base y large; para aplicaciones donde la exactitud sea critica conviene evaluar esos tamanos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar los terminos de los datasets de entrenamiento citados si se redistribuye el modelo.
- No se dispone de informacion sobre cuantizacion, por lo que no se pueden dar recomendaciones especificas al respecto.
- El repositorio consultado (`CollectionStudio/chronos-3-mini`) no es el oficial de Amazon; para produccion se recomienda usar el identificador oficial `amazon/chronos-3-mini`.

## Enlaces

- Hugging Face (ficha consultada): https://huggingface.co/CollectionStudio/chronos-3-mini
- Hugging Face (modelo oficial): https://huggingface.co/amazon/chronos-3-mini
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
