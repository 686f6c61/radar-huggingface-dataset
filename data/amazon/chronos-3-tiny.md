# amazon/chronos-3-tiny

## Resumen

Chronos-3 es una familia de modelos fundacionales de predicción de series temporales desarrollada por Amazon Science (equipo de AutoGluon), publicada en cinco tamanos que van de 25M a 1.5B de parametros. El modelo que documenta esta ficha, `amazon/chronos-3-tiny`, es la variante mas pequena con 24.742.254 parametros reales (aprox. 25M) y unos 49,5 MB de pesos en safetensors. Resuelve el problema de la prediccion zero-shot de series temporales: dado un historico de valores (y opcionalmente covariables pasadas y futuras), genera distribuciones predictivas cuantilicas sin necesidad de reentrenamiento especifico por dominio.

La relevancia de Chronos-3 frente a su predecesor Chronos-2 es notable: amplia la longitud maxima de contexto de 8.192 a 32.768 pasos, pasa de 21 a 103 niveles de cuantil (de 0.001 a 0.999), anade prediccion de agregados (suma, maximo, minimo sobre el horizonte) y permite dirigir los pronosticos con descripciones en lenguaje natural mediante un LLM intermedio. La version tiny, pese a su tamano, supera en precision a Chronos-2 en los tres leaderboards de referencia (fev-bench, GIFT-Eval y TIME), lo que la convierte en la opcion mas ligera y rapida de la familia para CPU, dispositivos edge y escenarios de latencia estricta.

La arquitectura concreta no se detalla en la model card, pero el modelo se distribuye a traves de la libreria `chronos-forecasting>=3.0` (pipeline `Chronos3Pipeline`) bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo fundacional de series temporales; detalles no publicados en la model card) |
| Parametros totales | 24.742.254 (aprox. 25M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos temporales |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (la prediccion es numerica; el control por texto delega en un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano de repo 0.0 GB; fichero aprox. 49,5 MB) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna (tipo de transformer, mecanismo de atencion, tokenizacion de la serie temporal ni detalles del encoder). Lo que si se documenta es el comportamiento funcional: soporta prediccion univariante, multivariante y con covariables (pasadas y futuras), genera 103 niveles de cuantil y puede producir directamente pronosticos agregados (suma, maximo o minimo sobre el horizonte) mediante el parametro `aggregation` de `predict_df`.

El entrenamiento se realizo sobre un conjunto de datasets publicos citados en la model card: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se indica el numero total de tokens ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO (poco probables en un modelo de forecasting). La innovacion destacable es el "steering" con texto: un LLM (por ejemplo, Claude en Amazon Bedrock via `BedrockTranslator`) traduce una descripcion en lenguaje natural de eventos futuros a declaraciones que el modelo lee para ajustar el pronostico. La model card indica que el fine-tuning no esta disponible todavia en Chronos-3 ("coming soon").

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables (pasadas y futuras).
- Pronostico probabilistico con 103 niveles de cuantil (0.001 a 0.999), lo que permite intervalos de prediccion muy finos.
- Prediccion de agregados sobre el horizonte: suma, maximo y minimo de la serie.
- Contexto maximo de 32.768 pasos, cuatro veces mayor que Chronos-2.
- Steering con lenguaje natural: un LLM traduce texto sobre eventos futuros a senales que el modelo incorpora al pronostico.
- API de alto nivel basada en pandas (`predict_df`) con columnas de identificador, timestamp y target.
- No soporta tool calling, agentes ni razonamiento multi-paso en el sentido de los LLM; es un modelo especializado en forecasting.
- Capacidades multilingues: no aplica directamente; el texto de steering se procesa mediante un LLM externo.

## Casos de uso

- Prediccion de demanda en retail: usar `chronos-3-tiny` para pronosticar ventas por SKU y tienda a partir de historicos y covariables como promociones o festivos, con cuantiles para planificar stock en funcion del riesgo. Su bajo coste permite ejecutarlo en CPU para miles de series.
- Prevision de precios de electricidad: el ejemplo oficial de la model card carga un dataset de precios electricos y genera predicciones a 24 pasos con covariables futuras, util para trading o gestion de cartera energetica.
- Planificacion de capacidad en infraestructura: pronosticar demanda de CPU o trafico de red por despliegue; combinado con el steering por texto, se puede informar al modelo de eventos como la vuelta de trafico tras un failover y obtener un pronostico ajustado a ese escenario.
- Deteccion temprana de anomalias operativas: generar la distribucion predictiva y marcar como anomalia los valores observados fuera de los cuantiles extremos (0.001 / 0.999), en monitorizacion de sensores o metricas de negocio.
- Gestion de inventario y cadena de suministro: pronosticar series con estacionalidad multiple y agregados (por ejemplo, demanda total diaria) usando `aggregation="sum"` para planificar compras.
- Edge computing y dispositivos con recursos limitados: con 25M de parametros y unos 49,5 MB, cabe en dispositivos embebidos o gateways IoT para pronosticos locales sin conexion a la nube.
- Prototipado rapido en notebooks: al ser la variante mas rapida en CPU, sirve para validar pipelines de forecasting antes de escalar a `chronos-3-base` o `chronos-3-large`.

## Benchmarks y rendimiento

Habilidad de pronostico probabilistico en % relativo a la baseline Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53.5 | 56.9 | 48.5 |
| `chronos-3-base` | 53.1 | 56.4 | 48.4 |
| `chronos-3-small` | 52.6 | 55.9 | 48.1 |
| `chronos-3-mini` | 51.2 | 54.9 | 47.2 |
| `chronos-3-tiny` | 49.9 | 53.8 | 46.3 |
| `chronos-2` | 47.3 | 51.5 | 44.4 |

`chronos-3-tiny` supera a Chronos-2 en los tres leaderboards (49.9 frente a 47.3 en fev-bench; 53.8 frente a 51.5 en GIFT-Eval; 46.3 frente a 44.4 en TIME), aunque queda por debajo del resto de la familia Chronos-3. La model card incluye una seccion de resultados de error puntual (point forecast) colapsada en el extracto disponible, sin datos numericos accesibles.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (49,5 MB); con overhead de activaciones y batches grandes, unos pocos cientos de MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU; para alto throughput se puede usar cualquier GPU moderna (RTX 4090, A100, H100) o incluso GPUs integradas.
- Cabe en consumer GPU: si, en todas (GTX 1060, RTX 3060, RTX 4090, etc.), y tambien en CPU y dispositivos edge.
- Opciones de despliegue: libreria oficial `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM, no a este tipo de modelo).
- Latencia y throughput: la model card lo describe como "fastest on CPU" y recomendado para "edge devices or strict latency limits", pero no publica cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | fev-bench | GIFT-Eval | TIME | Licencia |
|---|---|---|---|---|---|---|---|
| `chronos-3-tiny` | 25M | 32.768 | 103 | 49.9 | 53.8 | 46.3 | Apache 2.0 |
| `chronos-3-mini` | 46M | 32.768 | 103 | 51.2 | 54.9 | 47.2 | Apache 2.0 |
| `chronos-3-small` | 156M | 32.768 | 103 | 52.6 | 55.9 | 48.1 | Apache 2.0 |
| `chronos-3-base` | 473M | 32.768 | 103 | 53.1 | 56.4 | 48.4 | Apache 2.0 |
| `chronos-3-large` | 1.5B | 32.768 | 103 | 53.5 | 56.9 | 48.5 | Apache 2.0 |
| `chronos-2` | 28M / 120M | 8.192 | 21 | 47.3 | 51.5 | 44.4 | Apache 2.0 |

Dentro de la propia familia, `chronos-3-mini` ofrece una mejora de precision de aproximadamente 1,3 puntos en fev-bench sobre tiny con solo 21M de parametros adicionales, por lo que la model card lo recomienda cuando el coste es similar. No se dispone en la informacion proporcionada de comparaciones con modelos de forecasting de otros proveedores (por ejemplo, TimesFM, Moirai o Lag-Llama).

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo numerico, el riesgo principal es la extrapolacion incorrecta ante regimenes no vistos en entrenamiento.
- Riesgo de alucinacion en el sentido de pronosticos poco realistas cuando el contexto es muy corto, hay cambios estructurales bruscos o las covariables futuras son erroneas.
- El steering por texto depende de un LLM externo (Claude en Amazon Bedrock), lo que introduce un coste adicional, dependencia de AWS y posibles errores de traduccion del texto a senales del modelo.
- El fine-tuning no esta disponible en Chronos-3 ("coming soon"), a diferencia de Chronos-2; para dominios muy especificos puede ser una limitacion.
- La model card no detalla la arquitectura interna ni el volumen de datos de entrenamiento, lo que dificulta auditar su comportamiento.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar las licencias de los datasets de entrenamiento citados por si imponen condiciones.
- No se publican cifras de latencia ni throughput, por lo que el dimensionamiento en produccion debe medirse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-tiny
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de steering con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Dataset de ejemplo (precios electricos): https://autogluon.s3.amazonaws.com/datasets/timeseries/electricity_price/train.parquet
