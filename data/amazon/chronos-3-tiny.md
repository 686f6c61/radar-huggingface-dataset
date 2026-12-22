# amazon/chronos-3-tiny

## Resumen

Chronos-3 es una familia de modelos fundacionales de prediccion de series temporales desarrollada por Amazon Science, disponible en cinco tamanos (de 25M a 1.5B de parametros). La variante `chronos-3-tiny` que nos ocupa cuenta con 24.742.254 parametros y un peso de 49,5 MB en formato safetensors, lo que la convierte en la opcion mas ligera de la familia, pensada para inferencia en CPU, dispositivos edge o escenarios con limites estrictos de latencia.

El modelo resuelve prediccion zero-shot de series temporales en modalidades univariante, multivariante y con covariables, sin necesidad de reentrenamiento. Su principal innovacion frente a Chronos-2 es la posibilidad de "dirigir" los pronosticos mediante descripciones en lenguaje natural (steering with text), ademas de ampliar la longitud de contexto hasta 32.768 pasos y ofrecer 103 niveles de cuantil (de 0,001 a 0,999) para pronosticos probabilisticos. Segun la model card, incluso el modelo mas pequeno de la familia supera en precision a Chronos-2, lo que justifica la actualizacion.

La relevancia actual radica en que Chronos-3 alcanza, segun el autor, precision zero-shot de referencia (state-of-the-art) en los leaderboards fev-bench, GIFT-Eval y TIME, y se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion comercial y su despliegue en Amazon SageMaker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; la model card no detalla la arquitectura interna) |
| Parametros totales | 24.742.254 (aproximadamente 25M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo numerico de series temporales; el steering con texto se apoya en un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del archivo | 49,5 MB |
| Libreria | chronos-forecasting (>= 3.0) |
| Pipeline | time-series-forecasting |
| Niveles de cuantil | 103 (de 0,001 a 0,999) |
| Modalidades de prediccion | univariante, multivariante y con covariables |
| Agregacion de pronosticos | suma, maximo y minimo sobre el horizonte de prediccion |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion, tokenizacion de series, etc.), por lo que este dato debe considerarse no disponible. Si se documenta que Chronos-3 es una familia de modelos fundacionales preentrenados para prediccion de series temporales, con capacidad zero-shot en escenarios univariantes, multivariantes y con covariables, y que el modelo mas pequeno de la familia (25M) supera en precision a Chronos-2.

En cuanto a los datos de entrenamiento, la model card lista los siguientes conjuntos de datos: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se especifica el numero total de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de series temporales). Como innovaciones tecnicas destacables, la model card menciona el steering con texto (traduccion de una descripcion en lenguaje natural a declaraciones que el modelo lee, mediante un LLM como Claude en Amazon Bedrock) y la capacidad de pronosticar directamente la suma, el maximo o el minimo de una serie sobre el horizonte de prediccion.

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables (pasadas y futuras).
- Pronosticos probabilisticos con 103 niveles de cuantil (de 0,001 a 0,999).
- Agregacion de pronosticos: prediccion directa de la suma, el maximo o el minimo de la serie sobre el horizonte.
- Steering con texto: el modelo puede ser dirigido mediante descripciones en lenguaje natural de eventos futuros, traducidas por un LLM externo (por ejemplo, Claude en Amazon Bedrock).
- Contexto largo de hasta 32.768 pasos, adecuado para series con estacionalidades largas o historicos extensos.
- API basada en pandas (`predict_df`) con soporte para multiples series identificadas por `id_column` y marcas de tiempo (`timestamp_column`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes; el modelo es especifico de series temporales.

## Casos de uso

- Prediccion de demanda y ventas en retail: el modelo puede pronosticar series de ventas por producto y tienda con covariables (promociones, festivos) gracias a la modalidad covariate-informed y a un contexto de 32.768 pasos, suficiente para capturar estacionalidades anuales.
- Gestion de capacidad en infraestructura cloud: prediccion de demanda de CPU o trafico de red con steering textual para incorporar eventos planificados (por ejemplo, el retorno de trafico tras un failover), tal como se muestra en el ejemplo de la model card.
- Pronostico de precios de electricidad: el ejemplo oficial carga un dataset de precios de electricidad y genera predicciones con covariables futuras, util para planificacion energetica y trading a corto plazo.
- Monitorizacion y alertas en DevOps: al ser el modelo mas ligero de la familia (49,5 MB), puede ejecutarse en CPU o dispositivos edge para pronosticar metricas de sistemas y detectar desviaciones con baja latencia.
- Planificacion financiera y presupuestaria: pronosticos probabilisticos con cuantiles extremos (0,001 y 0,999) para escenarios de riesgo, y agregacion directa del maximo o minimo esperado en el horizonte.
- Prediccion de series IoT en dispositivos edge: el modelo tiny esta recomendado explicitamente para dispositivos edge o limites estrictos de latencia, lo que permite inferencia local sin depender de la nube.
- Analisis de series con eventos conocidos: mediante steering con texto, se pueden incorporar cambios regulatorios, lanzamientos de producto o eventos meteorologicos descritos en lenguaje natural sin reentrenar el modelo.

## Benchmarks y rendimiento

La model card incluye resultados de habilidad probabilistica de pronostico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME. La tabla se corta en la fila de `chronos-3-tiny`, por lo que solo se dispone del valor parcial "49." para fev-bench en ese modelo.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53,5 | 57,0 | 48,3 |
| `chronos-3-base` | 53,1 | 56,5 | 48,1 |
| `chronos-3-small` | 52,6 | 55,9 | 47,8 |
| `chronos-3-mini` | 51,2 | 55,0 | 46,9 |
| `chronos-3-tiny` | 49,x (valor truncado en la model card) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks para `chronos-3-tiny` en GIFT-Eval ni TIME, ni comparativas numericas directas con Chronos-2 mas alla de la afirmacion cualitativa de que el modelo mas pequeno de Chronos-3 supera a Chronos-2.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 25M de parametros y 49,5 MB en safetensors, la huella en memoria es minima; puede ejecutarse en CPU sin GPU dedicada. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no se especifican; la model card indica que `chronos-3-tiny` esta recomendado para CPU y dispositivos edge, y que solo `chronos-3-base` y `chronos-3-large` requieren GPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer (incluso integradas), dado el tamano del modelo.
- Opciones de despliegue: libreria `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained`; despliegue en Amazon SageMaker (tag `deploy:sagemaker`); el steering con texto requiere `chronos-forecasting[text]>=3.0` y credenciales de AWS para usar Amazon Bedrock.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica cualitativamente que es "el mas rapido en CPU" de la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | Steering con texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `chronos-3-tiny` | 25M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face |
| `chronos-3-mini` | 46M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face |
| `chronos-3-small` | 156M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face |
| `chronos-3-base` | 473M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face |
| `chronos-3-large` | 1.5B | 32.768 | 103 | Si | Apache 2.0 | Hugging Face |
| Chronos-2 (28M y 120M) | 28M / 120M | 8.192 | 21 | No | no disponible en la informacion | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, TimesFM, Moirai o Lag-Llama) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de series temporales, los sesgos dependerian de la composicion de los datasets de entrenamiento (retail, energia, datos de Datadog, etc.).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los pronosticos son probabilisticos y pueden desviarse en regimenes no vistos durante el entrenamiento; se recomienda validar con datos historicos propios.
- Limitaciones de contexto: el maximo es de 32.768 pasos; series mas largas requeriran truncado o ventanas deslizantes.
- El steering con texto depende de un LLM externo (Claude en Amazon Bedrock) y de credenciales de AWS, lo que introduce una dependencia adicional y costes externos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Fine-tuning: la model card indica que el fine-tuning no esta disponible en Chronos-3 ("coming soon"), a diferencia de Chronos-2; para casos que requieran ajuste fino habra que esperar o usar la version anterior.
- El modelo no genera texto ni codigo; no debe confundirse con un LLM.
- Los resultados de benchmark de `chronos-3-tiny` estan incompletos en la model card (solo un valor parcial en fev-bench), por lo que no se puede evaluar su rendimiento completo frente a la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-tiny
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de steering con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Dataset de ejemplo (precios de electricidad): https://autogluon.s3.amazonaws.com/datasets/timeseries/electricity_price/train.parquet
