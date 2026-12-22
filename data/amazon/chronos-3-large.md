# amazon/chronos-3-large

## Resumen

Chronos-3 es una familia de modelos fundacionales de predicción de series temporales desarrollada por Amazon Science, publicada en Hugging Face bajo el identificador `amazon/chronos-3-large`. El modelo resuelve el problema del forecasting zero-shot: predice valores futuros de series temporales sin necesidad de reentrenamiento específico por dominio, cubriendo escenarios univariantes, multivariantes e informados por covariables. La versión `large` cuenta con 1.507.479.406 parámetros (aproximadamente 1,5 mil millones) y un tamaño de repositorio de 3,0 GB en formato safetensors.

La relevancia de esta versión radica en que amplía la longitud máxima de contexto hasta 32.768 pasos (frente a los 8.192 de Chronos-2), soporta 103 niveles de cuantil (de 0,001 a 0,999) para predicción probabilística y añade la capacidad de guiar los pronósticos mediante texto en lenguaje natural. Según la model card, alcanza el estado del arte zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME, y el modelo más pequeño de la familia ya supera a Chronos-2 en precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.507.479.406 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 32.768 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales; el guiado por texto depende de un LLM externo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (no se especifica si es un transformer, un modelo basado en parches o una arquitectura híbrida). Se sabe que Chronos-3 es una familia de modelos fundacionales preentrenados para forecasting de series temporales, disponible en cinco tamaños (tiny de 25M, mini de 46M, small de 156M, base de 473M y large de 1,5B parámetros). El modelo soporta predicción univariante, multivariante e informada por covariables, así como pronósticos agregados (suma, máximo y mínimo sobre el horizonte de predicción).

Los datasets de entrenamiento citados en la model card son `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se proporciona el número total de tokens ni la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. Como innovación destacable, el modelo incorpora el guiado de pronósticos mediante texto: un LLM traduce una descripción en lenguaje natural de eventos futuros a declaraciones que el modelo lee, y después `predict_df` genera el pronóstico condicionado por esas declaraciones. En el ejemplo de la model card se usa un traductor basado en Claude en Amazon Bedrock (`BedrockTranslator`).

## Capacidades

- Predicción zero-shot de series temporales univariantes, multivariantes e informadas por covariables.
- Predicción probabilística con 103 niveles de cuantil (de 0,001 a 0,999).
- Pronósticos agregados sobre el horizonte: suma, máximo y mínimo.
- Guiado de pronósticos mediante texto en lenguaje natural (requiere un LLM traductor externo, por ejemplo Claude en Amazon Bedrock).
- Contexto de hasta 32.768 pasos, adecuado para series históricas largas.
- API basada en pandas (`Chronos3Pipeline.predict_df`) con soporte de múltiples series mediante columnas de identificador y marca temporal.
- No dispone de fine-tuning en esta versión (la model card indica "coming soon").
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Predicción de demanda en retail: el modelo puede pronosticar ventas por producto y tienda usando series históricas y covariables futuras (por ejemplo, promociones o festivos), con cuantiles para dimensionar el stock de seguridad. El dataset FreshRetailNet-50K del entrenamiento refleja este dominio.
- Monitorización de infraestructura y capacidad: forecasting de métricas como CPU, memoria o tráfico de red con contexto de hasta 32.768 pasos, útil para planificación de capacidad y detección temprana de saturación.
- Guiado por eventos conocidos en operaciones: el guiado por texto permite incorporar eventos planificados (por ejemplo, el retorno de tráfico tras un failover, como en el ejemplo de la model card) sin reentrenar el modelo.
- Previsión de precios de energía: el ejemplo de la model card usa un dataset de precios de electricidad; el modelo puede pronosticar precios horarios y el pico diario mediante agregación `max`.
- Planificación financiera y presupuestaria: pronóstico probabilístico de ingresos o gastos con intervalos de confianza amplios (cuantiles extremos 0,001 y 0,999) para análisis de riesgo.
- Predicción de series multivariantes con covariables en entornos industriales: sensores de planta o telemetría donde varias series se predicen conjuntamente y se condicionan por variables exógenas conocidas.
- Evaluación comparativa de modelos de forecasting: al ser un modelo fundacional con resultados publicados en fev-bench, GIFT-Eval y TIME, sirve como baseline zero-shot en pipelines de investigación.

## Benchmarks y rendimiento

La model card publica la habilidad de pronóstico probabilístico en porcentaje relativo a la línea base Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53,5 | 57,0 | 48,3 |
| `chronos-3-base` | 53,1 | 56,5 | 48,1 |
| `chronos-3-small` | 52,6 | 55,9 | 47,8 |
| `chronos-3-mini` | 51,2 | 55,0 | 46,9 |
| `chronos-3-tiny` | 49 (dato truncado en la información disponible) | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks de propósito general como MMLU, HumanEval o GSM8K, que no aplican a un modelo de forecasting de series temporales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,0 GB en safetensors (pesos en precisión completa según metadatos); en fp16 el modelo rondaría los 3 GB de VRAM, y con cuantización a 8 bits aproximadamente 1,5 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: la model card indica que `chronos-3-large` "requiere una GPU" para su uso; no especifica modelos concretos. Por tamaño, cabe en GPU de consumo como RTX 4090 (24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, con 3,0 GB de pesos en precisión completa es viable en cualquier GPU con al menos 4-8 GB de VRAM, aunque la model card recomienda GPU para esta versión.
- Opciones de despliegue: la librería oficial es `chronos-forecasting>=3.0` (con `device_map="cuda"`); el tag del Hub incluye `deploy:sagemaker`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | Guiado por texto | Fine-tuning | Licencia |
|---|---|---|---|---|---|---|
| `chronos-3-large` | 1,5B | 32.768 | 103 | Sí | No (próximamente) | apache-2.0 |
| `chronos-3-base` | 473M | 32.768 | 103 | Sí | No (próximamente) | apache-2.0 |
| Chronos-2 | 28M y 120M | 8.192 | 21 | No | Sí | no disponible en la información |

Frente a Chronos-2, la versión large de Chronos-3 multiplica por cuatro la longitud de contexto, amplía los niveles de cuantil de 21 a 103, añade pronósticos agregados y guiado por texto, y ofrece cinco tamaños en lugar de dos. La model card afirma que incluso el modelo tiny de Chronos-3 supera a Chronos-2 en precisión. No se dispone de datos comparativos con otros modelos fundacionales de series temporales en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo numérico de series temporales, los sesgos relevantes dependerían de los datasets de entrenamiento, cuya composición detallada no se publica.
- Riesgo de alucinación en el sentido habitual de modelos de lenguaje: no aplica directamente, pero el guiado por texto depende de un LLM traductor externo cuyas salidas pueden ser incorrectas o mal interpretadas.
- Limitación de contexto: 32.768 pasos es el máximo; series más largas requerirán truncado o ventanas deslizantes.
- El guiado por texto requiere credenciales de AWS y un LLM en Amazon Bedrock (el ejemplo usa Claude), lo que introduce dependencia de un servicio externo.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución y sin garantías; conviene revisar los términos completos.
- En producción: esta versión no soporta fine-tuning (la model card indica que llegará próximamente), por lo que el ajuste a dominios específicos no es posible todavía.
- La versión large requiere GPU según la model card; para entornos sin GPU conviene usar tiny, mini o small.
- No se dispone de información sobre cuantización oficial ni sobre latencia/throughput, lo que dificulta dimensionar despliegues de alta concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-3-large
- Documentación: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rápido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Modelos de la familia: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-base
