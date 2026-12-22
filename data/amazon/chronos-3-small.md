# amazon/chronos-3-small

## Resumen

Chronos-3 es una familia de modelos fundacionales de predicción de series temporales desarrollada por Amazon Science, publicada en cinco tamanos (de 25M a 1.5B de parametros). El modelo `amazon/chronos-3-small`, objeto de esta ficha, cuenta con 155.645.134 parametros y 311 MB en disco, y esta disenado para inferencia en CPU con muchos nucleos o para inferencia de alto rendimiento en GPU. Resuelve el problema de la prediccion zero-shot de series temporales sin necesidad de reentrenamiento por serie, soportando escenarios univariantes, multivariantes y con covariables.

Su relevancia actual radica en que la version small supera en precision a Chronos-2 completo segun la model card, amplia la longitud de contexto maxima de 8.192 a 32.768 tokens y multiplica por cinco el numero de niveles de cuantil disponibles (de 21 a 103, entre 0.001 y 0.999). Ademas, incorpora dos capacidades nuevas respecto a su predecesor: predicciones agregadas (suma, maximo y minimo sobre el horizonte de prediccion) y la posibilidad de guiar el pronostico con texto en lenguaje natural. La libreria de inferencia es `chronos-forecasting` (version >= 3.0) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; la model card no detalla la arquitectura interna) |
| Parametros totales | 155.645.134 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre series numericas; el guiado por texto delega la traduccion en un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 0.3 GB, pipeline `time-series-forecasting`, libreria `chronos-forecasting`, 39.490 descargas y 5 likes en el Hub. Fecha de creacion: 2026-11-30; ultima actualizacion: 2026-12-18.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion ni tokenizacion de las series), por lo que ese dato figura como no disponible. Si se documenta que Chronos-3 es una familia de modelos fundacionales preentrenados para prediccion de series temporales, con cinco tamanos (tiny de 25M, mini de 46M, small de 156M, base de 473M y large de 1.5B) y una ventana de contexto maxima de 32.768.

Los conjuntos de datos de preentrenamiento declarados en el Hub y en la model card son `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se especifica en la informacion disponible el numero total de tokens ni la composicion porcentual del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el ajuste fino (fine-tuning) no esta disponible todavia para Chronos-3 ("coming soon"), a diferencia de Chronos-2, donde si lo estaba.

La innovacion tecnica mas destacable es el guiado por texto (*steering with text*): un LLM externo (el ejemplo usa Claude en Amazon Bedrock mediante `BedrockTranslator`) traduce una descripcion en lenguaje natural de eventos futuros a enunciados que el modelo lee durante la prediccion. Este flujo requiere instalar `chronos-forecasting[text]>=3.0` y credenciales de AWS.

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables (pasadas y futuras).
- Prediccion probabilistica con 103 niveles de cuantil (de 0.001 a 0.999).
- Predicciones agregadas sobre el horizonte de prediccion: suma, maximo y minimo (`aggregation="sum"|"max"|"min"`).
- Guiado del pronostico mediante texto en lenguaje natural, con traduccion previa a traves de un LLM externo.
- API basada en pandas (`Chronos3Pipeline.predict_df`) con soporte de multiples series mediante columna de identificador, columna de timestamp y columna objetivo.
- Contexto de hasta 32.768 pasos.
- Soporte de despliegue en Amazon SageMaker (tag `deploy:sagemaker`).
- No dispone de tool calling, modo de razonamiento explicito ni capacidades de vision o audio, al tratarse de un modelo especializado en series temporales.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede pronosticar ventas por tienda y producto usando series historicas y covariables futuras (por ejemplo, calendario o promociones) gracias a su soporte de covariables y a una ventana de contexto de 32.768 pasos, que permite capturar estacionalidades anuales y de mayor periodo.
- Gestion de capacidad en infraestructura cloud: prediccion de demanda de CPU o trafico de red con series multivariantes; el guiado por texto permite incorporar eventos planificados (por ejemplo, "el trafico que migro a otra region vuelve el 31 de enero a las 12:00 durante unas 3 horas"), tal como muestra el ejemplo de la model card.
- Planificacion energetica y precios de electricidad: el ejemplo oficial de la model card usa un dataset de precios de electricidad; el modelo genera pronosticos de 24 pasos con cuantiles 0.001, 0.1, 0.5, 0.9 y 0.999, adecuados para estimar escenarios extremos de precio.
- Prediccion de picos agregados: con `aggregation="max"` o `"sum"` se puede pronosticar directamente el pico o el total de una serie en el horizonte (por ejemplo, el precio maximo del dia siguiente) sin postprocesar las predicciones paso a paso.
- Monitorizacion y alertas en produccion: al ser un modelo de 156M y 311 MB, puede ejecutarse en CPU con muchos nucleos para generar pronosticos de corto plazo por lotes en pipelines de observabilidad, con cuantiles que alimentan umbrales de alerta.
- Evaluacion comparativa de modelos de pronostico: su inclusion en los leaderboards fev-bench, GIFT-Eval y TIME permite usarlo como referencia zero-shot en estudios internos de seleccion de modelos de forecasting.
- Inferencia de alto rendimiento en GPU: la model card lo recomienda explicitamente para "high-throughput inference on GPU", por lo que encaja en servicios que sirven predicciones para miles de series concurrentes.

## Benchmarks y rendimiento

La model card proporciona la habilidad de pronostico probabilistico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME. Los datos disponibles para la familia son:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53.5 | 57.0 | 48.3 |
| chronos-3-base | 53.1 | 56.5 | 48.1 |
| chronos-3-small | 52.6 | 55.9 | 47.8 |
| chronos-3-mini | 51.2 | 55.0 | 46.9 |
| chronos-3-tiny | 49 (dato truncado en la informacion disponible) | no disponible | no disponible |

La model card afirma que Chronos-3 alcanza el estado del arte zero-shot en fev-bench, GIFT-Eval y TIME, y que incluso el modelo mas pequeno (tiny) supera a Chronos-2. No se han publicado en la informacion disponible resultados comparativos detallados frente a modelos de otros autores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia, el fichero de pesos ocupa 311 MB en safetensors, por lo que la inferencia en precision completa requiere del orden de 1 GB o menos de memoria, mas el estado de activaciones segun el tamano del lote y la longitud de contexto.
- GPU recomendadas: la model card no especifica modelos concretos de GPU. Indica que small esta recomendado para "CPUs con muchos nucleos o inferencia de alto rendimiento en GPU"; base y large requieren GPU.
- Cabe en GPU de consumo: si, dado el tamano de 311 MB del fichero de pesos, aunque la model card no lo confirma explicitamente ni cita modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: libreria `chronos-forecasting>=3.0` (API `Chronos3Pipeline` con `device_map="cuda"` o CPU), despliegue en Amazon SageMaker (tag `deploy:sagemaker`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica cualitativamente que tiny es el mas rapido en CPU y que mini tiene "casi el mismo coste" que tiny con mayor precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| chronos-3-small (este modelo) | 156M | 32.768 | Apache 2.0 | 103 cuantiles, agregados, guiado por texto, sin fine-tuning aun |
| chronos-3-mini | 46M | 32.768 | Apache 2.0 | Mas preciso que tiny a coste similar; para edge y CPU con pocos nucleos |
| chronos-3-base | 473M | 32.768 | Apache 2.0 | Precision casi optima a mitad de coste que large; requiere GPU |
| chronos-3-large | 1.5B | 32.768 | Apache 2.0 | Mejor precision de la familia; requiere GPU |
| chronos-3-tiny | 25M | 32.768 | Apache 2.0 | El mas rapido en CPU; para dispositivos edge |
| Chronos-2 (predecesor) | 28M y 120M | 8.192 | no disponible en la informacion | 21 cuantiles, sin agregados ni guiado por texto, con fine-tuning |

Dentro de la propia familia, small ofrece 52.6 en fev-bench frente a 53.1 de base y 53.5 de large, es decir, una precision a 0.5-0.9 puntos de los modelos grandes con un tercio del tamano de base. No se dispone de datos de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino no esta disponible todavia para Chronos-3 ("coming soon"), lo que impide adaptar el modelo a dominios especificos mediante entrenamiento supervisado, a diferencia de Chronos-2.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni limitaciones por idioma; al operar sobre series numericas, el riesgo de alucinacion se traslada a la calidad de las predicciones probabilisticas y a la calibracion de los cuantiles.
- El guiado por texto depende de un LLM externo (el ejemplo usa Claude en Amazon Bedrock con credenciales de AWS); errores o interpretaciones erroneas de ese LLM pueden degradar el pronostico.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de preentrenamiento declarados (por ejemplo, `Dingdong-Inc/FreshRetailNet-50K`) si se requiere trazabilidad completa.
- Los datos de benchmark de la familia tiny aparecen truncados en la informacion disponible, por lo que no se puede confirmar su rendimiento completo en GIFT-Eval y TIME.
- La model card no detalla la arquitectura interna ni los requisitos de hardware concretos, lo que limita la planificacion precisa de despliegues en produccion.
- El contexto maximo de 32.768 pasos es amplio, pero la model card no indica como se comporta el modelo con series mas largas ni si existe truncado o ventaneo recomendado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-small
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Modelos hermanos: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-base, https://huggingface.co/amazon/chronos-3-large
