# amazon/chronos-3-large

## Resumen

Chronos-3 es una familia de modelos fundacionales preentrenados para predicción de series temporales, desarrollada por Amazon Science y publicada bajo licencia Apache 2.0. La variante `chronos-3-large` es la de mayor tamano de la familia, con 1.507.479.406 parametros (1,5B) y un peso en disco de aproximadamente 3,0 GB en formato safetensors. El modelo resuelve el problema de la prediccion zero-shot de series temporales sin necesidad de entrenamiento especifico por dominio, cubriendo escenarios univariantes, multivariantes y con covariables.

Su relevancia actual radica en que amplia la longitud maxima de contexto hasta 32.768 tokens (frente a los 8.192 de Chronos-2), eleva el numero de niveles de cuantil a 103 (de 0,001 a 0,999) para prediccion probabilistica, incorpora agregaciones de pronostico (suma, maximo, minimo) y anade la capacidad de guiar el pronostico mediante texto en lenguaje natural. Segun la model card, alcanza el estado del arte zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME, y todos los tamanos de la familia superan en precision a Chronos-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.507.479.406 (1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; admite guiado con texto en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo de 3,0 GB, libreria `chronos-forecasting`, pipeline `time-series-forecasting`, 8.162 descargas y 34 likes en el momento de la consulta. Fechas de creacion y actualizacion: 2026-11-30 y 2026-12-17.

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo (tipo de bloque, mecanismo de atencion, tokenizacion de series o estrategia de escalado). Tampoco se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Lo que si se documenta es el conjunto de datasets utilizados en el preentrenamiento: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`.

Las innovaciones tecnicas destacadas en la documentacion son: soporte nativo de prediccion univariante, multivariante y con covariables; contexto de hasta 32.768 pasos; 103 niveles de cuantil para pronostico probabilistico; agregaciones de pronostico sobre el horizonte (suma, maximo, minimo); y guiado del pronostico mediante texto, implementado en dos etapas donde un LLM traduce la descripcion textual en lenguaje natural a declaraciones que el modelo de series temporales consume. La model card indica que el fine-tuning no esta disponible en esta version ("coming soon"), a diferencia de Chronos-2.

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables (pasadas y futuras).
- Pronostico probabilistico con 103 niveles de cuantil (de 0,001 a 0,999).
- Agregaciones de pronostico sobre el horizonte: suma, maximo y minimo (por ejemplo, pronosticar el precio pico del dia siguiente).
- Guiado del pronostico con texto en lenguaje natural mediante un traductor LLM (la model card muestra integracion con Claude en Amazon Bedrock).
- Manejo de contexto largo de hasta 32.768 pasos.
- API basada en pandas (`predict_df`) con columnas de identificador de serie, timestamp y target.
- Integracion con SageMaker (tag `deploy:sagemaker`).
- No es un modelo de lenguaje general: no genera texto libre, codigo ni razonamiento conversacional.

## Casos de uso

- Pronostico de demanda en retail: el modelo puede predecir ventas por producto y tienda usando series multivariantes con covariables como promociones o festivos, aprovechando el contexto de 32.768 pasos para capturar estacionalidad anual.
- Gestion de capacidad en infraestructura cloud: prediccion de demanda de CPU o trafico de red con guiado textual para incorporar eventos conocidos (por ejemplo, el retorno de trafico tras un failover), como ilustra el ejemplo de la model card.
- Planificacion energetica: pronostico de precios de electricidad o carga de red con intervalos de cuantil (0,001 a 0,999) para cuantificar riesgo en decisiones de compra y despacho.
- Gestion de inventario y cadena de suministro: prediccion de series de stock con agregaciones de maximo y suma para estimar picos de demanda y volumen total del horizonte.
- Monitorizacion y alerta temprana: deteccion de anomalias y prediccion de metricas operativas (latencia, errores) en sistemas de observabilidad, usando pronosticos probabilisticos para definir umbrales.
- Analisis financiero y de riesgo: generacion de escenarios probabilisticos de variables de mercado con cuantiles extremos (0,001 y 0,999) para stress testing.
- Prediccion de series con eventos externos descritos en texto: integracion en pipelines donde un LLM traduce notas operativas o calendarios a declaraciones que guian el pronostico.

## Benchmarks y rendimiento

La model card reporta skill de pronostico probabilistico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53,5 | 56,9 | 48,5 |
| `chronos-3-base` | 53,1 | 56,4 | 48,4 |
| `chronos-3-small` | 52,6 | 55,9 | 48,1 |
| `chronos-3-mini` | 51,2 | 54,9 | 47,2 |
| `chronos-3-tiny` | 49 (dato truncado en la informacion disponible) | no disponible | no disponible |

La model card afirma que la familia alcanza el estado del arte zero-shot en fev-bench, GIFT-Eval y TIME, y que incluso el modelo mas pequeno supera a Chronos-2. No se han publicado en la informacion disponible resultados numericos de Chronos-2 ni de otros modelos comparables para estas mismas metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso del modelo es de 3,02 GB en safetensors; en precision completa se requiere aproximadamente 3 GB solo para pesos, mas memoria para activaciones y el contexto de hasta 32.768 pasos, que puede incrementar sustancialmente el consumo.
- GPU recomendadas: la model card indica que `chronos-3-large` "requiere una GPU" y lo recomienda para maxima precision. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano de pesos (3 GB) es plausible en GPUs de consumo con suficiente VRAM, pero la model card no lo confirma.
- Opciones de despliegue: libreria `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`; despliegue en Amazon SageMaker (tag `deploy:sagemaker`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Para contextos o cargas donde la precision no sea critica, la model card sugiere alternativas de menor coste: `chronos-3-base` (473M, 947 MB, "casi la mejor precision a la mitad del coste de large"), `chronos-3-small` (156M, 311 MB, para CPU con muchos nucleos o GPU de alto rendimiento), `chronos-3-mini` (46M, 92,9 MB) y `chronos-3-tiny` (25M, 49,5 MB, la mas rapida en CPU y para dispositivos edge).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | Guiado con texto | Fine-tuning | Licencia |
|---|---|---|---|---|---|---|
| `chronos-3-large` | 1,5B | 32.768 | 103 (0,001-0,999) | Si | No (proximamente) | Apache 2.0 |
| `chronos-3-base` | 473M | 32.768 | 103 | Si | No (proximamente) | Apache 2.0 |
| `chronos-3-tiny` | 25M | 32.768 | 103 | Si | No (proximamente) | Apache 2.0 |
| Chronos-2 | 28M y 120M | 8.192 | 21 (0,01-0,99) | No | Si | no disponible en la informacion |

La comparativa con Chronos-2 proviene de la tabla de la propia model card. No se dispone de datos de otros modelos fundacionales de series temporales (por ejemplo, de otros proveedores) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un modelo de series temporales, el riesgo de sesgo depende de la distribucion de los datasets de preentrenamiento (`chronos_datasets`, `GiftEvalPretrain`, `BOOM`, `FreshRetailNet-50K`, `quito-corpus`), cuya composicion detallada no se especifica.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los pronosticos son probabilisticos y pueden desviarse en regimenes no vistos durante el preentrenamiento; la evaluacion debe hacerse con metricas de calibracion.
- Limitaciones de contexto: el maximo es de 32.768 pasos; series mas largas requeriran truncado o agregacion. El consumo de memoria crece con el contexto.
- El fine-tuning no esta disponible en Chronos-3 ("coming soon"), lo que limita la adaptacion a dominios especificos frente a Chronos-2.
- El guiado con texto requiere un LLM traductor externo (el ejemplo usa Claude en Amazon Bedrock con credenciales de AWS) y el extra `chronos-forecasting[text]`; no es una capacidad autonoma del modelo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los datasets de preentrenamiento si se redistribuyen derivados.
- `chronos-3-large` requiere GPU segun la model card; para entornos sin GPU deben considerarse las variantes tiny, mini o small.
- Los datos de benchmarks de `chronos-3-tiny` estan truncados en la informacion disponible (solo se conoce el valor 49 en fev-bench).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-large
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Variantes de la familia: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-base
