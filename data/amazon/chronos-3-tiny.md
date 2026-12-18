# amazon/chronos-3-tiny

## Resumen
Chronos-3 es una familia de modelos fundacionales de predicción de series temporales desarrollada por Amazon Science y publicada en Hugging Face bajo el identificador `amazon/chronos-3-tiny`. La variante tiny es la más pequeña de las cinco disponibles (25M, 46M, 156M, 473M y 1.5B de parámetros) y está pensada para inferencia rápida en CPU, dispositivos de borde o escenarios con límites estrictos de latencia. Su pipeline es `time-series-forecasting` y se distribuye mediante la librería `chronos-forecasting`.

El modelo resuelve predicción zero-shot de series temporales en modalidad univariante, multivariante y con covariables, sin necesidad de reentrenamiento por serie. Incorpora además capacidad de "steering" mediante texto: un LLM traduce una descripción en lenguaje natural de eventos futuros a declaraciones que el modelo lee para ajustar el pronóstico. Frente a Chronos-2 amplía la longitud de contexto de 8.192 a 32.768 tokens, aumenta los niveles de cuantil de 21 a 103 (de 0,001 a 0,999) y añade pronósticos agregados (suma, máximo y mínimo) sobre el horizonte de predicción.

Es relevante ahora porque, según la model card, la familia Chronos-3 alcanza el estado del arte zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME, y la propia variante tiny supera en precisión a Chronos-2, lo que justifica la actualización incluso en el extremo más ligero de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; no se detalla en la informacion proporcionada) |
| Parametros totales | 24.742.254 (aprox. 25M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales; el texto opcional se procesa mediante un LLM externo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Otros metadatos: tamano del repositorio 0,0 GB (metadatos del Hub), tamano de fichero indicado en la model card de 49,5 MB para `chronos-3-tiny`, 21.926 descargas, 6 likes, despliegue indicado en SageMaker.

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion, tokenizacion de series, etc.); solo se indica que es un modelo fundacional preentrenado de prediccion de series temporales dentro de la familia Chronos-3 y que la variante tiny tiene aproximadamente 25M de parametros. Tampoco se especifica el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

Los conjuntos de datos declarados en los metadatos del modelo son `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. Como innovaciones destacables, la model card menciona el soporte de prediccion univariante, multivariante y con covariables, la capacidad de steering con texto (mediante un traductor LLM externo, por ejemplo Claude en Amazon Bedrock) y la generacion de pronosticos agregados (suma, maximo, minimo) sobre el horizonte de prediccion. No se indica si la variante tiny dispone ya de soporte de fine-tuning; la tabla comparativa de la model card senala que el fine-tuning de Chronos-3 esta "coming soon".

## Capacidades
- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables pasadas y futuras.
- Pronostico probabilistico con 103 niveles de cuantil (de 0,001 a 0,999).
- Pronosticos agregados sobre el horizonte: suma, maximo y minimo (`aggregation="sum"`, `"max"`, `"min"`).
- Steering con texto en lenguaje natural: un traductor LLM convierte la descripcion de eventos futuros en declaraciones que el modelo utiliza para ajustar el pronostico.
- Contexto maximo de 32.768 pasos.
- API basada en pandas (`predict_df`) con columnas de identificador de serie, marca temporal y objetivo.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Prediccion de demanda en retail: con contexto de hasta 32.768 pasos y soporte de covariables (por ejemplo, calendario o promociones), el modelo puede generar pronosticos probabilisticos por SKU y tienda sin entrenamiento especifico por serie, usando `predict_df` con `id_column` para procesar muchas series en una sola llamada.
- Prevision de precios de electricidad: el ejemplo de la model card carga un dataset de precios de electricidad y genera predicciones a 24 pasos con covariables futuras y cuantiles; el modo `aggregation="max"` permite estimar directamente el pico de precio del dia siguiente.
- Gestion de capacidad y planificacion de infraestructura: el ejemplo de failover de la model card muestra como describir en texto un evento futuro (retorno de trafico programado) y obtener un pronostico de demanda de CPU ajustado a ese evento, util para dimensionar recursos.
- Monitorizacion y alertas en observabilidad: con series de metricas (por ejemplo, las del dataset BOOM de Datadog en el entrenamiento), el modelo puede producir intervalos de prediccion con cuantiles extremos (0,001 y 0,999) para detectar anomalias y disparar alertas.
- Planificacion financiera y presupuestaria: pronosticos probabilisticos multi-horizonte de ingresos o gastos por unidad de negocio, aprovechando el contexto largo para capturar estacionalidad anual y el soporte multivariante para series correlacionadas.
- Despliegue en dispositivos de borde: al ser la variante mas ligera (25M de parametros, 49,5 MB), es adecuada para inferencia en CPU o entornos con latencia estricta, por ejemplo pronosticos locales en pasarelas IoT o sistemas embebidos.
- Evaluacion comparativa de modelos de forecasting: util como linea base rapida en pipelines de investigacion sobre fev-bench, GIFT-Eval o TIME, dado que la model card reporta su rendimiento relativo a Seasonal Naive.

## Benchmarks y rendimiento
La model card reporta el skill probabilistico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor): SQL en fev-bench y WQL en GIFT-Eval y TIME. Para `chronos-3-tiny` el valor de fev-bench aparece truncado en la informacion proporcionada ("49."), por lo que no se puede citar completo.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53,5 | 56,9 | 48,5 |
| `chronos-3-base` | 53,1 | 56,4 | 48,4 |
| `chronos-3-small` | 52,6 | 55,9 | 48,1 |
| `chronos-3-mini` | 51,2 | 54,9 | 47,2 |
| `chronos-3-tiny` | 49,x (truncado) | no disponible | no disponible |

La model card afirma que incluso el modelo Chronos-3 mas pequeno es mas preciso que Chronos-2, pero no se incluyen en la informacion disponible los valores numericos de Chronos-2 para verificarlo en tabla.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 25M de parametros en precision completa (fp32) el peso ronda los 100 MB, y el fichero safetensors indicado es de 49,5 MB.
- GPU recomendadas: la model card recomienda `chronos-3-tiny` para "fastest on CPU; edge devices or strict latency limits"; no se especifican GPU concretas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: si, por el tamano reducido (25M de parametros), aunque no se detallan modelos concretos.
- Opciones de despliegue: libreria `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`; despliegue en Amazon SageMaker segun los tags del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card solo indica cualitativamente que es la variante mas rapida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantiles | Steering con texto | Licencia | Fine-tuning |
|---|---|---|---|---|---|---|
| `chronos-3-tiny` | 25M | 32.768 | 103 (0,001-0,999) | Si | apache-2.0 | No (proximamente) |
| `chronos-3-mini` | 46M | 32.768 | 103 | Si | apache-2.0 | No (proximamente) |
| `chronos-3-small` | 156M | 32.768 | 103 | Si | apache-2.0 | No (proximamente) |
| `chronos-3-base` | 473M | 32.768 | 103 | Si | apache-2.0 | No (proximamente) |
| `chronos-3-large` | 1,5B | 32.768 | 103 | Si | apache-2.0 | No (proximamente) |
| Chronos-2 | 28M y 120M | 8.192 | 21 (0,01-0,99) | No | no disponible en la informacion | Si |

La model card indica que `chronos-3-tiny` es mas preciso que Chronos-2 pese a su menor tamano, pero no se aportan cifras concretas de Chronos-2 en los benchmarks. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos; al tratarse de un modelo de series temporales, los sesgos dependerian de la distribucion de los datasets de entrenamiento declarados.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero si existe riesgo de pronosticos poco fiables fuera de la distribucion de los datos de entrenamiento; la informacion disponible no cuantifica este riesgo.
- Limitacion de contexto: 32.768 pasos maximo; las series mas largas requieren truncado o ventaneo.
- El steering con texto depende de un LLM externo (en el ejemplo, Claude en Amazon Bedrock) y de credenciales AWS, lo que anade una dependencia y un coste adicionales.
- El fine-tuning no esta disponible todavia en Chronos-3 ("coming soon"), a diferencia de Chronos-2; para ajuste especifico por dominio habria que esperar o usar la version anterior.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento declarados si se requiere trazabilidad completa.
- Los valores de benchmark de `chronos-3-tiny` aparecen truncados en la informacion disponible, por lo que no se puede verificar su rendimiento exacto en fev-bench, GIFT-Eval ni TIME.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-tiny
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de steering con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Variantes de la familia: https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-base, https://huggingface.co/amazon/chronos-3-large
