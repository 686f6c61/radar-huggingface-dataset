# amazon/chronos-3-large

## Resumen

Chronos-3-large es la variante de mayor tamaño de la familia Chronos-3, un conjunto de cinco modelos fundacionales de predicción de series temporales desarrollados por Amazon Science. El modelo resuelve el problema del forecasting zero-shot sobre series temporales, cubriendo escenarios univariantes, multivariantes y con covariables, sin necesidad de reentrenamiento específico por dominio. Su relevancia actual radica en que alcanza el estado del arte en zero-shot sobre los leaderboards fev-bench, GIFT-Eval y TIME, superando a su predecesor Chronos-2 en todas las métricas publicadas.

Con 1.507.479.406 parámetros (aproximadamente 1,5 mil millones) y un peso en safetensors de 3,02 GB, Chronos-3-large amplía la ventana de contexto máxima de 8.192 a 32.768 pasos temporales respecto a Chronos-2, y eleva el número de niveles de cuantil de 21 a 103 (de 0,001 a 0,999), lo que permite forecasts probabilísticos mucho más granulares. Además incorpora agregación de forecasts (suma, máximo, mínimo sobre el horizonte) y una capacidad novedosa de direccionamiento mediante texto en lenguaje natural, que permite incorporar eventos conocidos de antemano al pronóstico.

La familia se distribuye bajo licencia Apache 2.0 y se integra en la librería `chronos-forecasting` (versión >= 3.0). Está pensada para equipos que necesitan pronósticos de alta precisión sin entrenamiento específico, con un modelo grande que requiere GPU para su mejor rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; detalles de arquitectura no especificados en la información disponible) |
| Parametros totales | 1.507.479.406 (~1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos temporales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la entrada de texto para direccionamiento se traduce vía LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su naturaleza de modelo fundacional de series temporales preentrenado, capaz de forecasting zero-shot univariante, multivariante y con covariables. El modelo opera sobre ventanas de contexto de hasta 32.768 pasos y produce forecasts probabilísticos con 103 niveles de cuantil entre 0,001 y 0,999. Soporta además la predicción de agregados (suma, máximo y mínimo) sobre el horizonte de pronóstico.

El preentrenamiento se realizó sobre múltiples datasets de series temporales: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica más destacable es el direccionamiento mediante texto: un LLM traduce una descripción en lenguaje natural de eventos futuros a declaraciones que el modelo lee para ajustar el pronóstico (implementado mediante `BedrockTranslator` sobre Amazon Bedrock). No se ha publicado información sobre técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Forecasting zero-shot de series temporales univariantes, multivariantes y con covariables.
- Pronóstico probabilístico con 103 niveles de cuantil (0,001 a 0,999).
- Predicción de agregados sobre el horizonte: suma, máximo y mínimo de la serie.
- Direccionamiento de forecasts mediante texto en lenguaje natural (eventos futuros conocidos), con traducción vía LLM externo.
- Manejo de contexto largo: hasta 32.768 pasos temporales.
- API pandas (`predict_df`) con soporte de columnas de identificador, timestamp, target y covariables pasadas y futuras.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-step en el sentido de modelos de lenguaje.

## Casos de uso

- Previsión de precios de la electricidad: el modelo puede pronosticar series horarias con covariables exógenas (por ejemplo, variables meteorológicas o de calendario) usando `predict_df` con `prediction_length=24` y covariables futuras, gracias a su ventana de contexto de 32.768 pasos.
- Gestión de capacidad e infraestructura: pronóstico de la demanda de CPU de un despliegue que recupera tráfico tras un failover, usando direccionamiento por texto para incorporar el evento conocido ("el tráfico vuelve el 31-01 a las 12:00 durante unas 3 horas") y un horizonte de 576 pasos, tal como muestra el ejemplo de la model card.
- Planificación de picos de demanda: uso de la agregación `max` sobre el horizonte para estimar la carga máxima del día siguiente por serie, útil en dimensionamiento de recursos y compras de energía.
- Previsión de ventas en retail: entrenamiento zero-shot sobre series de ventas con patrones estacionales, apoyándose en los datasets de retail del preentrenamiento (FreshRetailNet-50K) y en la predicción probabilística para cuantificar incertidumbre en la planificación de stock.
- Monitorización y alertas de métricas operativas: pronóstico de series de telemetría (latencia, errores, tráfico) con cuantiles extremos (0,001 y 0,999) para definir umbrales de alerta dinámicos y detectar desviaciones.
- Planificación financiera y presupuestaria: generación de escenarios probabilísticos de ingresos o gastos con bandas de cuantiles amplias, sin necesidad de ajustar un modelo por serie.
- Pronóstico de series múltiples en lote: procesamiento de muchas series simultáneamente mediante la columna `id_column`, adecuado para paneles de control con cientos o miles de series.

## Benchmarks y rendimiento

Habilidad predictiva probabilística en porcentaje relativo a la baseline Seasonal Naive (más alto es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | **53,5** | **56,9** | **48,5** |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

No se han publicado en la información disponible resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K), dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 3,02 GB en safetensors; en precisión completa se requiere algo más de 3 GB de VRAM más el overhead de activaciones y contexto (no se especifica la cifra exacta).
- GPU recomendadas: la model card indica que chronos-3-large "requiere una GPU"; no se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- No se especifica si cabe en GPU de consumo; por tamaño de pesos (3 GB) es plausible en GPUs de consumo con suficiente VRAM, pero este dato no está confirmado en la información disponible.
- Opciones de despliegue: librería `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`; el direccionamiento por texto requiere `chronos-forecasting[text]>=3.0` y credenciales de AWS para Amazon Bedrock.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto máx. | Cuantiles | GIFT-Eval | Licencia |
|---|---|---|---|---|---|
| chronos-3-large | 1,5B | 32.768 | 103 | 56,9 | Apache 2.0 |
| chronos-3-base | 473M | 32.768 | 103 | 56,4 | Apache 2.0 |
| chronos-3-small | 156M | 32.768 | 103 | 55,9 | Apache 2.0 |
| chronos-2 | 120M (variante mayor) | 8.192 | 21 | 51,5 | no disponible en la información |

La model card indica que incluso el modelo más pequeño de Chronos-3 (tiny, 25M) supera en precisión a Chronos-2. No se dispone de datos de otros modelos fundacionales de series temporales de terceros en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado sobre datasets de series temporales diversos, puede heredar sesgos de esos datos, pero no se detalla.
- Riesgo de alucinación en el sentido de forecasts plausibles pero incorrectos; la naturaleza probabilística del modelo exige validación con datos reales.
- El direccionamiento por texto depende de un LLM externo (Claude en Amazon Bedrock) y de credenciales de AWS, lo que añade dependencia de terceros y posibles errores de traducción del texto a declaraciones.
- El fine-tuning no está disponible en Chronos-3 ("coming soon" según la model card), a diferencia de Chronos-2.
- No se especifican los idiomas soportados; el texto de direccionamiento se procesa vía LLM externo, no directamente por el modelo.
- Requiere GPU para el mejor rendimiento (chronos-3-large); las variantes pequeñas están pensadas para CPU y dispositivos edge.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de preentrenamiento si se redistribuye el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-3-large
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rápido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de direccionamiento por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Variantes: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-base
