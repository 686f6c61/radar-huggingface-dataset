# CollectionStudio/chronos-3-large

## Resumen

Chronos-3-large es el miembro de mayor tamano de la familia Chronos-3, un conjunto de modelos fundacionales preentrenados para prediccion de series temporales desarrollado por Amazon Science (el identificador de Hugging Face refleja una republicacion bajo CollectionStudio, pero el autor original y mantenedor del codigo es amazon-science). Resuelve el problema de la prediccion zero-shot de series temporales sin entrenamiento especifico por dominio, soportando escenarios univariantes, multivariantes y con covariables.

La innovacion principal frente a Chronos-2 es la capacidad de "guiar" los pronosticos mediante texto en lenguaje natural: un LLM traduce una descripcion de eventos futuros a declaraciones que el modelo consume directamente en `predict_df`. Ademas amplia el contexto maximo de 8.192 a 32.768 pasos, pasa de 21 a 103 niveles de cuantil (0,001 a 0,999) y anade pronosticos agregados (suma, maximo, minimo) sobre el horizonte.

Con 1.507.479.406 parametros y un repo de 3,0 GB en safetensors, es el modelo de mayor precision de la familia y, segun la model card, alcanza estado del arte zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.507.479.406 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos temporales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el texto de guiado se procesa via LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna (tipo de transformer, mecanismo de atencion ni detalles de las capas). Lo que si documenta es el regimen de entrenamiento: preentrenamiento sobre un conjunto de datasets de series temporales que incluye `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se indica el numero total de tokens ni la composicion exacta del dataset.

Las innovaciones tecnicas destacables son: soporte nativo de pronostico univariante, multivariante y con covariables (pasadas y futuras); salida probabilistica con 103 niveles de cuantil; pronosticos agregados (suma, maximo, minimo) directamente sobre el horizonte; y guiado por texto, donde un LLM (por ejemplo Claude via Amazon Bedrock) traduce la descripcion en lenguaje natural a declaraciones que el modelo incorpora al pronostico. No se menciona RLHF ni DPO, lo cual es esperable en un modelo de forecasting. El fine-tuning no esta disponible en esta version (la model card indica "coming soon").

## Capacidades

- Prediccion zero-shot de series temporales univariantes.
- Prediccion multivariante (multiples series con `id_column`).
- Prediccion con covariables pasadas y futuras (`future_df`).
- Pronostico probabilistico con 103 niveles de cuantil (0,001 a 0,999).
- Pronosticos agregados sobre el horizonte: suma, maximo y minimo.
- Guiado por texto en lenguaje natural mediante un LLM traductor (requiere `chronos-forecasting[text]` y credenciales AWS).
- Contexto largo de hasta 32.768 pasos.
- API pandas (`predict_df`) para integracion en pipelines de datos.
- No soporta tool calling, agentes ni vision; es un modelo especializado en forecasting.

## Casos de uso

- Prediccion de demanda energetica: con contexto de hasta 32.768 pasos y covariables (temperatura, calendario), el modelo genera pronosticos probabilisticos por cuantiles utiles para planificacion de capacidad y mercados electricos.
- Gestion de inventario retail: usando el dataset FreshRetailNet-50K como referencia de dominio, se puede pronosticar demanda por SKU y agregar el maximo o la suma del horizonte para decidir reposiciones.
- Monitorizacion de infraestructura: el ejemplo de la model card pronostica la demanda de CPU de un despliegue cuyo trafico vuelve tras un failover, guiando el pronostico con texto sobre la fecha y duracion del evento.
- Planificacion financiera y de precios: pronostico de precios de electricidad con covariables futuras, con bandas de cuantiles extremos (0,001 y 0,999) para escenarios de riesgo.
- Prediccion de series multivariantes en IoT: multiples sensores correlacionados modelados conjuntamente con `id_column`, aprovechando el contexto largo para capturar estacionalidades semanales o mensuales.
- Ajuste de pronosticos ante eventos conocidos: integracion con un LLM para incorporar promociones, lanzamientos o mantenimientos planificados sin reentrenar el modelo.
- Evaluacion comparativa en investigacion: uso como baseline zero-shot en los leaderboards GIFT-Eval, fev-bench y TIME.

## Benchmarks y rendimiento

Habilidad de pronostico probabilistico en % relativo al baseline Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

chronos-3-large lidera las tres metricas. La model card afirma que incluso el modelo mas pequeno de la familia supera a Chronos-2.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 3,02 GB; con overhead de activaciones y contexto de 32.768 pasos, se recomienda al menos 8-12 GB de VRAM en GPU (estimacion, no dato oficial).
- GPU recomendadas: la model card indica que chronos-3-large "requiere una GPU"; para produccion de alta concurrencia, A100 o H100; en workstation, RTX 4090 o similar con 16-24 GB.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque el contexto maximo puede requerir mas memoria.
- Alternativas sin GPU: para CPU o dispositivos edge, la familia ofrece chronos-3-tiny (25M), mini (46M) y small (156M).
- Opciones de despliegue: libreria oficial `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | Guiado por texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chronos-3-large | 1,5B | 32.768 | 103 | Si | Apache 2.0 | Hugging Face (amazon/chronos-3-large) |
| chronos-3-base | 473M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face |
| chronos-3-small | 156M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face |
| chronos-2 | 28M / 120M | 8.192 | 21 | No | no disponible en la informacion | Hugging Face |

La comparativa se limita a la propia familia porque la informacion proporcionada no incluye datos de modelos competidores (TimesFM, Moirai, Lag-Llama, etc.).

## Limitaciones y advertencias

- Fine-tuning no disponible en esta version (la model card indica "coming soon"); solo se puede usar zero-shot.
- El guiado por texto depende de un LLM externo (Claude via Amazon Bedrock en el ejemplo), lo que anade coste, latencia y dependencia de credenciales AWS.
- Requiere GPU para el tamano large; en CPU el rendimiento sera bajo o inviable con contexto largo.
- No se documentan sesgos conocidos ni tasas de alucinacion; como modelo probabilistico, los cuantiles extremos (0,001 y 0,999) pueden ser poco fiables con series cortas o ruidosas.
- No se especifican los idiomas soportados ni el comportamiento del guiado por texto en idiomas distintos del ingles.
- El identificador de Hugging Face (`CollectionStudio/chronos-3-large`) no coincide con el autor original (`amazon/chronos-3-large`); conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento.

## Enlaces

- Hugging Face (republicacion): https://huggingface.co/CollectionStudio/chronos-3-large
- Hugging Face (original): https://huggingface.co/amazon/chronos-3-large
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
