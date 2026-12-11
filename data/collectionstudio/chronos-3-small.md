# CollectionStudio/chronos-3-small

## Resumen

Chronos-3-small es un modelo fundacional de prediccion de series temporales desarrollado por Amazon Science, distribuido en Hugging Face bajo el identificador `CollectionStudio/chronos-3-small` (una réplica del original `amazon/chronos-3-small`). Forma parte de la familia Chronos-3, compuesta por cinco tamanos (25M a 1.5B parametros), y esta disenado para pronostico zero-shot en escenarios univariantes, multivariantes y con covariables. Su principal innovacion frente a Chronos-2 es la capacidad de ser guiado mediante lenguaje natural (steering con texto) y una ventana de contexto que se cuadruplica hasta los 32.768 pasos.

El modelo resuelve el problema del pronostico de series temporales sin necesidad de entrenamiento especifico por dominio: dado un historico de valores y, opcionalmente, covariables futuras, genera predicciones probabilisticas con hasta 103 niveles de cuantil (de 0,001 a 0,999). Con 155,6 millones de parametros y un peso de 311 MB en safetensors, chronos-3-small se posiciona como la opcion intermedia de la familia, adecuada para CPUs con muchos nucleos o inferencia de alto rendimiento en GPU.

Su relevancia actual radica en que alcanza precision zero-shot de referencia en los leaderboards fev-bench, GIFT-Eval y TIME, superando a Chronos-2 incluso en su version mas pequena (52,6 frente a 47,3 en fev-bench). Ademas, anade soporte para pronosticos agregados (suma, maximo, minimo) sobre el horizonte de prediccion, lo que amplia su aplicabilidad a casos como la prediccion de picos de demanda o totales acumulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional para series temporales, familia Chronos-3) |
| Parametros totales | 155.645.134 (156M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos temporales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el steering con texto depende de un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,3 GB (pesos: 311 MB) |
| Pipeline | time-series-forecasting |
| Libreria | chronos-forecasting (>= 3.0) |
| Niveles de cuantil | 103 (0,001 a 0,999) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion ni innovaciones como decodificacion especulativa). Se sabe que pertenece a la familia Chronos-3, que soporta pronostico univariante, multivariante y con covariables, y que procesa contextos de hasta 32.768 pasos con 103 niveles de cuantil. La capacidad de steering con texto se implementa en dos fases: un LLM externo (en el ejemplo, Claude via Amazon Bedrock) traduce la descripcion en lenguaje natural a declaraciones que el modelo lee, y despues `predict_df` genera el pronostico condicionado por esas declaraciones.

Respecto a los datos de entrenamiento, la model card referencia los datasets `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`, pero no especifica el numero total de tokens ni la composicion exacta del corpus. Tampoco se documenta si hubo RLHF, DPO u otras tecnicas de alineacion. Un dato relevante es que, a diferencia de Chronos-2, la version 3 no soporta fine-tuning por el momento (la model card indica "coming soon").

## Capacidades

- Pronostico zero-shot univariante, multivariante y con covariables (pasadas y futuras).
- Pronostico probabilistico con 103 niveles de cuantil (0,001 a 0,999).
- Pronosticos agregados sobre el horizonte: suma, maximo y minimo de la serie.
- Steering con lenguaje natural: descripciones de eventos futuros traducidas por un LLM externo para condicionar el pronostico.
- Contexto largo de hasta 32.768 pasos temporales.
- API basada en pandas (`predict_df`) con soporte para multiples series mediante `id_column` y `timestamp_column`.
- Integracion con Amazon Bedrock para la traduccion de texto a declaraciones (requiere `chronos-forecasting[text]` y credenciales AWS).
- No soporta fine-tuning en esta version.
- Capacidades multilingues: no disponible (dependen del LLM externo usado para el steering).

## Casos de uso

- Prediccion de precios de electricidad: el ejemplo oficial de la model card carga un historico de precios y covariables futuras para generar pronosticos de 24 pasos con cuantiles, adecuado para mercados energeticos donde la incertidumbre debe cuantificarse.
- Gestion de capacidad en infraestructura cloud: el caso de failover de la model card pronostica la demanda de CPU de un despliegue cuyo trafico regresa tras una migracion, usando steering con texto para incorporar el evento planificado en un horizonte de 576 pasos.
- Prevision de picos de demanda: con `aggregation="max"` se obtiene directamente el pico esperado en el horizonte (por ejemplo, la tarifa maxima del dia siguiente), util para planificacion de capacidad y compra de energia.
- Planificacion de inventario en retail: los datasets de entrenamiento incluyen FreshRetailNet-50K, orientado a productos frescos; el modelo puede pronosticar ventas por producto con covariables como promociones o festivos.
- Monitorizacion de metricas de sistemas: series de latencia, throughput o errores con contexto largo (32.768 pasos) permiten detectar estacionalidades semanales o mensuales sin reentrenar.
- Pronostico financiero y de demanda agregada: la capacidad de predecir sumas y minimos sobre el horizonte facilita presupuestos agregados o escenarios de riesgo (peor caso) por unidad de negocio.
- Analisis de series cientificas o industriales: el soporte multivariante con covariables permite modelar sensores correlacionados en procesos de fabricacion o monitorizacion ambiental.

## Benchmarks y rendimiento

Skill de pronostico probabilistico en % relativo a la baseline Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

chronos-3-small queda a 0,5-0,9 puntos de chronos-3-base y a 0,9-1,0 puntos de chronos-3-large, con un coste computacional notablemente menor (156M frente a 473M y 1.5B parametros).

## Requisitos de hardware

- VRAM estimada para inferencia: el peso del modelo es de 311 MB en safetensors; en fp32 la huella ronda 0,6 GB y en fp16 unos 0,3 GB, mas el coste de activaciones segun la longitud de contexto (hasta 32.768 pasos).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; la model card indica que las variantes base y large requieren GPU, mientras que small esta pensada para CPUs con muchos nucleos o inferencia de alto rendimiento en GPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, con margen amplio.
- Opciones de despliegue: libreria oficial `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`; el steering con texto requiere `chronos-forecasting[text]` y acceso a Amazon Bedrock (Claude).
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica que small es adecuada para CPUs con muchos nucleos o alto throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | Steering con texto | Fine-tuning | fev-bench | Licencia |
|---|---|---|---|---|---|---|---|
| chronos-3-small | 156M | 32.768 | 103 | Si | No (proximamente) | 52,6 | Apache 2.0 |
| chronos-3-base | 473M | 32.768 | 103 | Si | No (proximamente) | 53,1 | Apache 2.0 |
| chronos-3-tiny | 25M | 32.768 | 103 | Si | No (proximamente) | 49,9 | Apache 2.0 |
| chronos-2 | 28M / 120M | 8.192 | 21 | No | Si | 47,3 | Apache 2.0 |

Dentro de la propia familia, chronos-3-small ofrece un equilibrio entre coste y precision: supera a chronos-2 en 5,3 puntos de fev-bench con un contexto cuatro veces mayor y cinco veces mas niveles de cuantil. No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No soporta fine-tuning en esta version; para dominios muy especificos puede ser necesario esperar a la actualizacion anunciada o usar Chronos-2.
- El steering con texto depende de un LLM externo (Claude via Amazon Bedrock) y de credenciales AWS; no es una capacidad autonoma del modelo.
- La model card no documenta sesgos conocidos ni tasas de alucinacion; como modelo de pronostico, el riesgo principal es la sobreconfianza en las predicciones, mitigable usando los cuantiles extremos (0,001 y 0,999).
- La longitud de contexto de 32.768 pasos puede implicar costes de memoria y latencia elevados en secuencias muy largas; no se han publicado mediciones de throughput.
- No se especifican los idiomas soportados; el comportamiento multilingue depende del LLM usado para el steering.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento referenciados (algunos de terceros como Datadog/BOOM o Dingdong-Inc/FreshRetailNet-50K).
- El repositorio `CollectionStudio/chronos-3-small` tiene 0 descargas y 0 likes en el momento de la consulta; se recomienda usar el repositorio oficial `amazon/chronos-3-small` para produccion.

## Enlaces

- Hugging Face (repositorio consultado): https://huggingface.co/CollectionStudio/chronos-3-small
- Hugging Face (modelo original): https://huggingface.co/amazon/chronos-3-small
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de steering con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
