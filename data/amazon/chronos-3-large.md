# amazon/chronos-3-large

## Resumen

Chronos-3 es una familia de modelos fundacionales de previsión de series temporales desarrollada por Amazon Science, publicada en cinco tamanos que van desde 25 millones hasta 1.500 millones de parametros. La version `chronos-3-large` que documenta esta ficha es el miembro mas grande de la familia, con 1.507.479.406 parametros y un repositorio de 3,0 GB en formato safetensors. El modelo resuelve el problema de la previsión zero-shot de series temporales: predice valores futuros sin necesidad de entrenamiento especifico sobre el dominio, cubriendo escenarios univariantes, multivariantes y con covariables.

La relevancia de Chronos-3 radica en que amplia de forma sustancial las capacidades de su predecesor, Chronos-2. Duplica la longitud maxima de contexto (de 8.192 a 32.768 tokens), aumenta el numero de niveles de cuantil de 21 a 103 (rango 0,001 a 0,999), incorpora previsiones agregadas (suma, maximo y minimo sobre el horizonte) y anade la posibilidad de guiar la previsión mediante texto en lenguaje natural. Segun la model card, alcanza el estado del arte zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME, y el modelo mas pequeno de la familia ya supera a Chronos-2 en precision.

El modelo se distribuye bajo licencia Apache 2.0 y se consume a traves de la libreria `chronos-forecasting` (version 3.0 o superior), con una API basada en pandas que acepta DataFrames con columnas de identificador, marca temporal y valor objetivo. La version large esta pensada para obtener la maxima precision y requiere GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de previsión de series temporales (detalles de arquitectura interna no disponibles en la informacion proporcionada) |
| Parametros totales | 1.507.479.406 (1,5B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 (maximo de la familia Chronos-3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre series numericas; el guiado por texto delega la traduccion en un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,0 GB |
| Libreria | chronos-forecasting (>= 3.0) |
| Pipeline | time-series-forecasting |
| Niveles de cuantil | 103 (de 0,001 a 0,999) |
| Prevision agregada | Suma, maximo y minimo sobre el horizonte |
| Guiado por texto | Si (opcional, mediante traductor LLM externo) |
| Fine-tuning | No disponible en esta version (anunciado como proximo) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion ni innovaciones como atencion lineal o decodificacion especulativa). Lo que si se documenta es su interfaz funcional: acepta contexto historico de la serie objetivo, valores pasados de covariables y, opcionalmente, valores futuros conocidos de covariables, y produce previsiones probabilisticas en los 103 niveles de cuantil configurados, ademas de agregados (suma, maximo, minimo) sobre el horizonte de prediccion.

El entrenamiento se apoya en un conjunto de datasets publicos citados en la model card: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La capacidad de guiado por texto no forma parte del entrenamiento del propio modelo de series: un LLM externo (por ejemplo, Claude en Amazon Bedrock) traduce la descripcion textual en enunciados que el modelo lee como entrada adicional.

## Capacidades

- Prevision zero-shot de series temporales univariantes, multivariantes y con covariables, sin reentrenamiento por dominio.
- Prevision probabilistica con 103 niveles de cuantil (0,001 a 0,999), lo que permite construir intervalos de confianza muy finos.
- Prevision de agregados sobre el horizonte: suma, maximo y minimo de la serie (por ejemplo, el pico de precio del dia siguiente).
- Contexto largo de hasta 32.768 pasos, util para series con estacionalidad anual o patrones de largo plazo.
- Guiado por texto: descripciones en lenguaje natural de eventos futuros (por ejemplo, la vuelta de trafico tras un failover) se incorporan como senal de previsión mediante un traductor LLM externo.
- Soporte de covariables pasadas y futuras conocidas, lo que permite incorporar calendarios, festivos o variables exogenas.
- API pandas (`predict_df`) con columnas de identificador, timestamp y objetivo, adecuada para lotes de muchas series.
- No se documentan capacidades de tool calling, agentes, vision ni audio; el modelo esta especializado exclusivamente en previsión de series temporales.

## Casos de uso

- Prevision de demanda energetica: con contexto de hasta 32.768 pasos y covariables de calendario, el modelo puede anticipar la curva de carga horaria con intervalos probabilisticos finos para planificacion de red.
- Gestion de inventario en retail: usando los datasets de FreshRetailNet-50K como referencia de dominio, `chronos-3-large` predice ventas por producto y tienda en modo zero-shot, sin entrenar un modelo por SKU.
- Prevision de precios de electricidad: el ejemplo oficial de la model card carga un dataset de precios de electricidad y genera predicciones a 24 pasos con cuantiles 0,001, 0,1, 0,5, 0,9 y 0,999, util para estrategias de compra y cobertura.
- Capacidad y autoescalado de infraestructura: el caso de guiado por texto del ejemplo (trafico que vuelve tras un failover en una fecha concreta) permite incorporar eventos operativos planificados que las series historicas por si solas no capturarian.
- Prevision de picos para planificacion de capacidad: con `aggregation="max"` se obtiene directamente el maximo previsto sobre el horizonte, adecuado para dimensionar picos de trafico o de consumo.
- Monitorizacion y alerta temprana: los intervalos de cuantil extremos (0,001 y 0,999) permiten definir umbrales de anomalia y disparar alertas cuando la observacion real cae fuera de la banda prevista.
- Analisis financiero y de series macroeconomicas: prevision multivariante con covariables para indicadores que se mueven conjuntamente, con cuantiles para evaluacion de riesgo.

## Benchmarks y rendimiento

Resultados de skill probabilistico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor). Metrica SQL en fev-bench y WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53,5 | 56,9 | 48,5 |
| `chronos-3-base` | 53,1 | 56,4 | 48,4 |
| `chronos-3-small` | 52,6 | 55,9 | 48,1 |
| `chronos-3-mini` | 51,2 | 54,9 | 47,2 |
| `chronos-3-tiny` | 49,9 | 53,8 | 46,3 |
| `chronos-2` | 47,3 | 51,5 | 44,4 |

La model card menciona ademas una tabla de skill de previsión puntual (MASE) que no aparece completa en la informacion proporcionada. No se han publicado en la informacion disponible resultados de benchmarks genericos tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 3,0 GB en safetensors; en precision completa (fp32) los 1,5B parametros ocuparian aproximadamente 6 GB, y en bf16/fp16 unos 3 GB, a los que hay que sumar el estado de inferencia y los tensores de contexto.
- GPU recomendadas: la model card indica que `chronos-3-large` requiere GPU. Una RTX 4090 (24 GB) es suficiente para el modelo en bf16; para lotes grandes o contextos de 32.768 pasos conviene una A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM en bf16, aunque el rendimiento con lotes grandes dependera de la memoria disponible.
- Opciones de despliegue: la via oficial es la libreria `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. La model card solo indica cualitativamente que `chronos-3-tiny` es el mas rapido en CPU y que `chronos-3-base` ofrece precision casi maxima a la mitad del coste de large.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto maximo | Cuantiles | Guiado por texto | Fine-tuning | Licencia |
|---|---|---|---|---|---|---|
| `chronos-3-large` | 1,5B | 32.768 | 103 | Si | No (proximo) | Apache 2.0 |
| `chronos-3-base` | 473M | 32.768 | 103 | Si | No (proximo) | Apache 2.0 |
| `chronos-3-small` | 156M | 32.768 | 103 | Si | No (proximo) | Apache 2.0 |
| `chronos-2` | 28M / 120M | 8.192 | 21 | No | Si | No disponible en la informacion |

Dentro de la propia familia, `chronos-3-large` ofrece la mejor precision (53,5 en fev-bench frente a 53,1 de base y 47,3 de Chronos-2) a cambio de requerir GPU y un repositorio de 3,0 GB. No se dispone en la informacion proporcionada de datos de modelos comparables de otros fabricantes (por ejemplo, TimesFM, Moirai o Lag-Llama) para ampliar la comparativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al tratarse de un modelo de series temporales, el riesgo principal es la extrapolacion incorrecta ante regimenes no vistos en el entrenamiento.
- Riesgo de alucinacion en sentido estricto no aplica, pero si el riesgo de previsiones erroneas con apariencia de alta confianza; los cuantiles extremos pueden estrecharse indebidamente en series con cambios estructurales.
- La ventana de contexto es de 32.768 pasos; series mas largas requieren truncado o agregacion previa.
- El guiado por texto depende de un LLM externo (Claude en Amazon Bedrock en el ejemplo oficial) y de credenciales AWS, lo que anade coste, latencia y una dependencia de terceros.
- El fine-tuning no esta disponible en esta version (anunciado como proximo), lo que limita la adaptacion a dominios muy especificos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de los datasets de entrenamiento citados si se redistribuye el modelo.
- No se documentan los idiomas soportados ni el comportamiento multilingue del guiado por texto; la traduccion recae en el LLM externo.
- El modelo esta especializado en previsión de series temporales; no debe emplearse para generacion de texto, codigo u otras tareas genericas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-large
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Blog de Amazon Science: TODO (enlace pendiente en la model card)
- Modelos hermanos: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-base
