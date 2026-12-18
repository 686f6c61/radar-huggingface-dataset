# amazon/chronos-3-mini

## Resumen

Chronos-3 es una familia de modelos fundacionales de predicción de series temporales desarrollada por Amazon Science, publicada en Hugging Face bajo el identificador `amazon/chronos-3-mini` para la variante mini. La familia cubre cinco tamanos (25M, 46M, 156M, 473M y 1.5B parametros) y aborda la prediccion zero-shot de series temporales univariantes, multivariantes y con covariables, sin necesidad de reentrenamiento por serie. La variante mini, objeto de esta ficha, tiene 46.430.990 parametros y un fichero de pesos de 92,9 MB.

El modelo es relevante porque la familia Chronos-3 declara alcanzar el estado del arte zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME, y anade dos capacidades nuevas frente a Chronos-2: pronosticos agregados (suma, maximo y minimo sobre el horizonte de prediccion) y "steering" con texto en lenguaje natural, es decir, incorporar descripciones de eventos futuros para guiar el pronostico. Ademas amplia la longitud maxima de contexto de 8.192 a 32.768 pasos y el numero de niveles de cuantil de 21 a 103 (de 0,001 a 0,999).

La variante mini esta pensada para dispositivos edge y CPU con pocos nucleos, con una precision superior a la variante tiny a un coste casi identico, segun la propia model card. La licencia es Apache 2.0 y la libreria de referencia es `chronos-forecasting` (version >= 3.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; la model card no detalla la arquitectura interna) |
| Parametros totales | 46.430.990 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32.768 pasos (maximo de la familia Chronos-3) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (la model card no lista idiomas; el modelo opera sobre series numericas y, opcionalmente, texto en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,1 GB; fichero de 92,9 MB) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna de Chronos-3 (tipo de backbone, mecanismo de atencion o tokenizacion de las series). Si se documenta que la familia soporta prediccion univariante, multivariante y con covariables, que produce pronosticos probabilisticos mediante 103 niveles de cuantil entre 0,001 y 0,999, y que puede generar pronosticos agregados (suma, maximo y minimo) sobre el horizonte de prediccion. La longitud maxima de contexto es de 32.768 pasos.

En cuanto a los datos de entrenamiento, los tags del modelo y la model card listan los siguientes conjuntos: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se indica el numero total de tokens ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO (poco habitual en modelos de series temporales). La innovacion tecnica destacable es el "steering" con texto: un LLM traduce una descripcion en lenguaje natural de eventos futuros a enunciados que el modelo lee, y `predict_df` pronostica condicionado por ellos; el ejemplo de la model card usa `BedrockTranslator` con Claude en Amazon Bedrock.

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables (pasadas y futuras).
- Pronostico probabilistico con 103 niveles de cuantil (0,001 a 0,999).
- Pronosticos agregados sobre el horizonte: suma, maximo y minimo de la serie.
- Steering con texto en lenguaje natural: descripciones de eventos futuros traducidas por un LLM para guiar el pronostico.
- API basada en pandas (`Chronos3Pipeline.predict_df`) con columnas de identificador de serie, timestamp y target.
- Contexto de hasta 32.768 pasos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes; el modelo esta especializado en forecasting.

## Casos de uso

- Prediccion de demanda en retail y cadena de suministro: el modelo puede pronosticar ventas por tienda y producto con cuantiles (por ejemplo, 0,1, 0,5 y 0,9) para dimensionar stock y buffers de seguridad; la variante mini cabe en CPU con pocos nucleos, lo que permite ejecutar el pronostico en tienda o en un nodo edge.
- Gestion de capacidad en infraestructura cloud: con covariables futuras (calendario, eventos programados) y hasta 32.768 pasos de contexto, puede predecir CPU, memoria o trafico de una flota de servicios y anticipar picos.
- Pronostico de precios de energia: el ejemplo de la model card usa precios de electricidad con `prediction_length=24` y covariables futuras; el pronostico agregado con `aggregation="max"` sirve para estimar el precio pico del dia.
- Monitorizacion de sistemas con eventos conocidos: el steering con texto permite incorporar un failover programado o una vuelta de trafico a una region (ejemplo de la model card) y ajustar el pronostico sin reentrenar.
- Planificacion financiera y presupuestaria: series de ingresos o gastos con estacionalidad y covariables (campanas, festivos) para generar escenarios probabilisticos con cuantiles extremos (0,001 y 0,999).
- Deteccion temprana de anomalias en series industriales: comparar la observacion real frente a la banda de cuantiles pronosticada para marcar desviaciones; el bajo coste de la variante mini permite ejecutarlo en el propio equipo o gateway.
- Pronostico de afluencia o trafico urbano: series multivariantes con covariables meteorologicas o de calendario, con horizonte de hasta 32.768 pasos y pronosticos agregados (maximo diario, suma semanal).

## Benchmarks y rendimiento

La model card publica el skill probabilistico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor): SQL en fev-bench y WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53,5 | 56,9 | 48,5 |
| `chronos-3-base` | 53,1 | 56,4 | 48,4 |
| `chronos-3-small` | 52,6 | 55,9 | 48,1 |
| `chronos-3-mini` | 51,2 | 54,9 | 47,2 |
| `chronos-3-tiny` | 49, (valor truncado en la informacion disponible) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks clasicos de NLP (MMLU, HumanEval, GSM8K), que no aplican a un modelo de forecasting. Tampoco se incluyen en la informacion proporcionada los valores de Chronos-2 en estas tablas, aunque la model card afirma que incluso el modelo Chronos-3 mas pequeno supera a Chronos-2 en precision.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos es de 92,9 MB (46,4M parametros); en fp32 serian unos 186 MB, por lo que la huella en GPU es inferior a 1 GB incluyendo overhead.
- GPU recomendadas: no requiere GPU; la model card la recomienda para dispositivos edge y CPU con pocos nucleos. En GPU, cualquier tarjeta consumer (por ejemplo, RTX 4090) es sobrada; tambien funciona en A100/H100 para lotes grandes.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en iGPU o CPU.
- Opciones de despliegue: libreria `chronos-forecasting>=3.0` (`Chronos3Pipeline.from_pretrained(..., device_map="cuda")`); tag de despliegue `deploy:sagemaker` en el Hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card solo indica cualitativamente que mini es "mas precisa que tiny a casi el mismo coste" y que tiny es la mas rapida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | Steering con texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `amazon/chronos-3-mini` | 46M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face, SageMaker |
| `amazon/chronos-3-tiny` | 25M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face |
| `amazon/chronos-3-small` | 156M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face |
| Chronos-2 (28M y 120M) | 28M / 120M | 8.192 | 21 | No | no disponible en la informacion | Hugging Face (referenciado en la model card) |

Dentro de la propia familia, mini ocupa el segundo escalon por tamano: frente a tiny gana precision (51,2 vs. valor truncado en fev-bench; 54,9 en GIFT-Eval y 47,2 en TIME) con un fichero de 92,9 MB frente a 49,5 MB. Frente a small, base y large pierde entre 1,0 y 2,3 puntos en fev-bench, pero con un coste de computo mucho menor. No se dispone en la informacion proporcionada de comparativas con otros modelos fundacionales de series temporales de terceros.

## Limitaciones y advertencias

- La model card indica que el fine-tuning no esta disponible todavia en Chronos-3 ("coming soon"), a diferencia de Chronos-2; no se puede adaptar el modelo a dominios propios por ahora.
- El steering con texto depende de un LLM externo (el ejemplo usa Claude en Amazon Bedrock) y de credenciales de AWS; requiere `pip install "chronos-forecasting[text]>=3.0"`.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de NLP, pero al ser un modelo probabilistico de forecasting sus intervalos de cuantil pueden estar mal calibrados en regimenes fuera de distribucion.
- La longitud de contexto es de 32.768 pasos como maximo de la familia; no se detalla si mini tiene alguna restriccion adicional.
- No se documentan idiomas soportados; el texto de steering se procesa mediante un LLM traductor, por lo que la cobertura linguistica dependera de ese traductor.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar los terminos de los datasets de entrenamiento listados si se requiere trazabilidad.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia como llama.cpp u Ollama; el despliegue esta pensado para la libreria `chronos-forecasting`.
- Los resultados de benchmarks publicados son relativos a Seasonal Naive en tres leaderboards concretos; no hay datos de rendimiento en dominios especificos del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-3-mini
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de steering con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Variantes de la familia: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-base, https://huggingface.co/amazon/chronos-3-large
- Dataset de ejemplo (precios de electricidad): https://autogluon.s3.amazonaws.com/datasets/timeseries/electricity_price/train.parquet
