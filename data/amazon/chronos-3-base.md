# amazon/chronos-3-base

## Resumen

Chronos-3 es una familia de modelos fundacionales de predicción de series temporales desarrollada por Amazon, publicada en cinco tamanos que van de 25M a 1.5B de parametros. La variante `chronos-3-base`, objeto de esta ficha, cuenta con 473.358.766 parametros y esta disenada para realizar predicciones zero-shot sobre series univariantes, multivariantes y con covariables, sin necesidad de reentrenamiento especifico por dominio.

El modelo resuelve el problema de la previsión de series temporales en escenarios donde no se dispone de historicos suficientes para entrenar un modelo ad hoc. Frente a su predecesor Chronos-2, amplia la longitud de contexto de 8.192 a 32.768 pasos, eleva el numero de niveles de cuantil de 21 a 103 (de 0,001 a 0,999), incorpora previsiones agregadas (suma, maximo y minimo sobre el horizonte) y anade la posibilidad de dirigir la prediccion mediante texto en lenguaje natural.

La relevancia actual del modelo radica en su rendimiento zero-shot: segun la model card, alcanza el estado del arte en las clasificaciones fev-bench, GIFT-Eval y TIME, y el modelo mas pequeno de la familia ya supera a Chronos-2. Se distribuye bajo licencia Apache 2.0 y con pesos en formato safetensors, lo que facilita su integracion en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; detalles no especificados en la informacion proporcionada) |
| Parametros totales | 473.358.766 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre series numericas; el texto de direccionamiento se procesa mediante un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo mas alla de identificarlo como un modelo fundacional de prediccion de series temporales preentrenado. La model card no especifica si emplea un transformer, un modelo de espacio de estados o una arquitectura hibrida, ni el numero de tokens de entrenamiento o la composicion exacta del dataset.

Los conjuntos de datos declarados en la model card incluyen `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se indica si el entrenamiento incorporo RLHF, DPO u otras tecnicas de alineacion. Como innovacion destacable, el modelo admite direccionamiento mediante texto: un LLM traduce una descripcion en lenguaje natural de eventos futuros a enunciados que el modelo lee para ajustar la prediccion, en un proceso de dos etapas. Tambien soporta previsiones agregadas sobre el horizonte (suma, maximo, minimo).

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables.
- Prediccion probabilistica con 103 niveles de cuantil (de 0,001 a 0,999).
- Previsiones agregadas sobre el horizonte: suma, maximo y minimo de la serie.
- Direccionamiento mediante texto en lenguaje natural (requiere un LLM traductor, por ejemplo Claude en Amazon Bedrock).
- Manejo de contextos largos de hasta 32.768 pasos.
- API basada en pandas (`predict_df`) con soporte para multiples series identificadas por columna de ID y marca temporal.
- No soporta fine-tuning en esta version (anunciado como proximo).
- No se documentan capacidades de tool calling, agentes, vision ni audio, por tratarse de un modelo especializado en series temporales.

## Casos de uso

- Prevision de demanda minorista: el modelo puede predecir ventas por producto y tienda a partir de historicos y covariables como promociones o festivos, aprovechando su contexto de 32.768 pasos para capturar estacionalidades anuales.
- Gestion de capacidad en infraestructura cloud: predice la demanda de CPU o red de un despliegue y permite anticipar picos; el direccionamiento por texto resulta util para incorporar eventos planificados como la vuelta de trafico tras un failover.
- Prevision de precios de electricidad: con la API de pandas y covariables futuras, genera distribuciones probabilisticas de precios horarios para estrategias de compra y venta de energia.
- Planificacion financiera y presupuestaria: la prevision por cuantiles permite construir escenarios pesimistas y optimistas sobre ingresos o gastos con niveles de confianza granulares.
- Monitorizacion y alerta temprana: al predecir el maximo o el minimo de una metrica en el horizonte, el modelo sirve para detectar umbrales de riesgo antes de que se superen.
- Investigacion en series temporales: como baseline zero-shot de referencia en las clasificaciones fev-bench, GIFT-Eval y TIME para comparar metodos propios.
- Prediccion en dispositivos con recursos limitados: aunque `chronos-3-base` requiere GPU, las variantes tiny y mini de la misma familia cubren despliegues en CPU y edge.

## Benchmarks y rendimiento

Habilidad de prediccion probabilistica en porcentaje relativo al baseline Seasonal Naive (mayor es mejor); SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

La model card menciona tambien resultados de prediccion puntual (MASE, %) para los mismos benchmarks, pero los datos disponibles estan truncados y no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 947 MB (0,9 GB en el repositorio); con precision completa se recomienda al menos 2-3 GB de VRAM para margen operativo. No se dispone de cifras oficiales de VRAM por cuantizacion.
- GPU recomendadas: la model card indica que `chronos-3-base` requiere GPU para su uso previsto; no se especifican modelos concretos. Por tamano, una RTX 4090 o una A100/H100 son suficientes y sobradas.
- Cabe en GPU de consumo: si, por el tamano de los pesos (menos de 1 GB), cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojarlo; no se confirma oficialmente.
- Opciones de despliegue: libreria `chronos-forecasting` (version >= 3.0) con `Chronos3Pipeline.from_pretrained` y `device_map="cuda"`. Para el direccionamiento por texto se requiere `chronos-forecasting[text]>=3.0` y credenciales de AWS para Amazon Bedrock.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto maximo | Cuantiles | fev-bench | GIFT-Eval | TIME | Licencia |
|---|---|---|---|---|---|---|---|
| chronos-3-base | 473M | 32.768 | 103 | 53,1 | 56,4 | 48,4 | Apache 2.0 |
| chronos-3-large | 1,5B | 32.768 | 103 | 53,5 | 56,9 | 48,5 | Apache 2.0 |
| chronos-3-small | 156M | 32.768 | 103 | 52,6 | 55,9 | 48,1 | Apache 2.0 |
| chronos-2 | 28M / 120M | 8.192 | 21 | 47,3 | 51,5 | 44,4 | no disponible |

No se dispone de informacion sobre otros modelos fundacionales de series temporales de la competencia en la documentacion proporcionada.

## Limitaciones y advertencias

- No soporta fine-tuning en esta version; la model card lo anuncia como proximo, lo que limita la adaptacion a dominios muy especificos.
- El direccionamiento mediante texto depende de un LLM externo (por ejemplo, Claude en Amazon Bedrock) y de credenciales de AWS, lo que anade coste y una dependencia de terceros.
- No se documentan sesgos conocidos ni tasas de alucinacion; al tratarse de un modelo de regresion sobre series numericas, el riesgo de alucinacion en el sentido generativo no aplica, pero las predicciones pueden desviarse en regimenes no vistos durante el preentrenamiento.
- La longitud de contexto de 32.768 pasos, aunque amplia, puede ser insuficiente para series de muy alta frecuencia con historicos extensos.
- No se especifican los idiomas soportados para el texto de direccionamiento; depende de las capacidades del LLM traductor.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento declarados.
- El modelo se publico recientemente (noviembre de 2026) y cuenta con muy pocas descargas y likes, por lo que la comunidad y el soporte son todavia limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-base
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de direccionamiento por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Clasificacion fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Clasificacion GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Clasificacion TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Variantes: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-large
- Blog de Amazon Science: no disponible (la model card enlaza a una URL pendiente de publicacion)
