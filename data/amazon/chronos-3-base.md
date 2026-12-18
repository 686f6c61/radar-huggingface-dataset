# amazon/chronos-3-base

## Resumen

Chronos-3 es una familia de modelos fundacionales de prediccion de series temporales desarrollada por Amazon Science, publicada en Hugging Face bajo el identificador `amazon/chronos-3-base`. La variante base cuenta con 473 millones de parametros y forma parte de un conjunto de cinco tamanos (de 25M a 1.5B) disenados para cubrir desde dispositivos edge hasta escenarios de alta precision con GPU. El modelo resuelve el problema de la prediccion zero-shot de series temporales, es decir, pronosticar sin entrenamiento especifico en el dominio objetivo, lo que lo hace aplicable a cualquier serie sin necesidad de reentrenamiento.

La relevancia de Chronos-3 radica en que amplia las capacidades de su predecesor, Chronos-2: incrementa la longitud de contexto maxima de 8.192 a 32.768 tokens, aumenta los niveles de cuantil de 21 a 103 (de 0.001 a 0.999), anade predicciones agregadas (suma, maximo y minimo sobre el horizonte de prediccion) y, de forma destacada, introduce la posibilidad de guiar los pronosticos mediante descripcion en lenguaje natural. Segun la model card, alcanza el estado del arte en precision zero-shot en los leaderboards fev-bench, GIFT-Eval y TIME, y el modelo mas pequeno de la familia ya supera a Chronos-2.

La ficha que sigue se centra en `amazon/chronos-3-base`, la variante recomendada para obtener una precision cercana a la mejor a aproximadamente la mitad del coste de la version large, con requisito de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; la model card no detalla la arquitectura interna) |
| Parametros totales | 473.358.766 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre series numericas; el texto de guiado se traduce mediante un LLM externo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Otros datos de interes: tamano del repositorio de 0.9 GB (947 MB segun la model card), libreria `chronos-forecasting`, pipeline `time-series-forecasting`, 17.184 descargas y 102 likes en el momento de la consulta. El modelo fue creado el 30 de noviembre de 2026 y actualizado el 17 de diciembre de 2026.

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo (tipo de backbone, mecanismo de atencion o si emplea alguna variante hibrida), por lo que este dato debe considerarse no disponible. Lo que si se especifica es el diseno funcional: Chronos-3 soporta prediccion univariante, multivariante y con covariables, con una ventana de contexto maxima de 32.768 pasos y 103 niveles de cuantil para generar pronosticos probabilisticos. Ademas, permite calcular directamente la suma, el maximo o el minimo de la serie sobre el horizonte de prediccion mediante el parametro `aggregation`.

En cuanto a los datos de entrenamiento, la model card lista los datasets utilizados: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se indica el numero total de tokens ni la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica mas destacable es el guiado mediante texto: un LLM traduce una descripcion en lenguaje natural de eventos futuros en afirmaciones que el modelo lee durante la prediccion. En el ejemplo de la model card, se utiliza `BedrockTranslator` con Claude en Amazon Bedrock para traducir el texto antes de llamar a `predict_df`. Esta funcionalidad requiere `pip install "chronos-forecasting[text]>=3.0"` y credenciales de AWS. La model card indica que el fine-tuning esta "coming soon" (proximamente) y no disponible en esta version.

## Capacidades

- Prediccion zero-shot de series temporales univariantes, multivariantes y con covariables (pasadas y futuras).
- Pronostico probabilistico con 103 niveles de cuantil, desde 0.001 hasta 0.999.
- Predicciones agregadas sobre el horizonte: suma, maximo y minimo.
- Guiado de pronosticos mediante texto en lenguaje natural, traducido por un LLM externo (por ejemplo, Claude en Amazon Bedrock).
- Ventana de contexto de hasta 32.768 pasos, adecuada para series de alta frecuencia o historicos extensos.
- Integracion con el ecosistema `chronos-forecasting` mediante la API de pandas (`predict_df`), con soporte para multiples series identificadas por `id_column` y marcas de tiempo.
- Capacidad de ejecucion en CPU (tamanos tiny, mini y small) y en GPU (base y large); la model card recomienda GPU para la variante base.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes; el modelo es especifico de series temporales.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede pronosticar ventas o demanda de productos a partir de historicos con covariables (precio, promociones, festivos) gracias a su soporte multivariante y de covariables, y generar intervalos de confianza con los 103 niveles de cuantil para planificar stock.
- Gestion de energia y precios electricos: la model card incluye un ejemplo con datos de precios de electricidad; el modelo puede predecir precios horarios con covariables futuras y calcular el maximo previsto del dia mediante `aggregation="max"`, util para estrategias de compra o despacho.
- Monitorizacion de infraestructura y capacidad: con una ventana de contexto de 32.768 pasos, puede modelar series de alta frecuencia (CPU, memoria, trafico de red) y anticipar saturaciones; el guiado por texto permite incorporar eventos conocidos como migraciones o retornos de trafico tras un failover, tal como se muestra en el ejemplo de la model card.
- Planificacion financiera y presupuestaria: prediccion de ingresos, gastos o flujos de caja con cuantiles extremos (0.001 y 0.999) para analisis de riesgo y escenarios pesimistas u optimistas.
- Mantenimiento predictivo industrial: el modelo puede pronosticar la evolucion de variables de sensores (temperatura, vibracion, consumo) y detectar desviaciones respecto a lo esperado, con la ventaja de no requerir entrenamiento especifico por maquina.
- Planificacion de capacidad en cloud: prediccion de demanda de recursos con incorporacion de eventos planificados mediante texto (lanzamientos, campanas, retornos de trafico), lo que reduce la necesidad de modelos ad-hoc por servicio.
- Investigacion y benchmarking: como modelo fundacional zero-shot, sirve como baseline en estudios comparativos de prediccion de series temporales y para evaluar el impacto del guiado por texto en dominios concretos.

## Benchmarks y rendimiento

La model card proporciona resultados de habilidad de pronostico probabilistico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53.5 | 56.9 | 48.5 |
| `chronos-3-base` | 53.1 | 56.4 | 48.4 |
| `chronos-3-small` | 52.6 | 55.9 | 48.1 |
| `chronos-3-mini` | 51.2 | 54.9 | 47.2 |
| `chronos-3-tiny` | 49. (dato truncado en la informacion disponible) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con modelos de otras familias (por ejemplo, MMLU, HumanEval o GSM8K no aplican a este tipo de modelo). La model card afirma que Chronos-3 alcanza el estado del arte zero-shot en fev-bench, GIFT-Eval y TIME, y que el modelo mas pequeno supera a Chronos-2, pero no se incluyen las cifras de Chronos-2 en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el repositorio ocupa 0.9 GB en safetensors (947 MB), por lo que la carga en precision completa requiere aproximadamente 1 GB de memoria mas el overhead de activaciones y contexto; con contexto de 32.768 pasos el consumo de memoria de activaciones puede ser significativo.
- GPU recomendadas: la model card indica que `chronos-3-base` requiere GPU. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU consumer: no se confirma en la informacion disponible; por tamano de pesos (menos de 1 GB) es plausible en GPUs consumer con suficiente VRAM, pero la model card no lo detalla.
- Opciones de despliegue: la libreria oficial `chronos-forecasting>=3.0` con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`; el tag de Hugging Face incluye `deploy:sagemaker`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica cualitativamente que `chronos-3-base` ofrece precision cercana a la mejor a aproximadamente la mitad del coste de `chronos-3-large`, y que `chronos-3-tiny` es la opcion mas rapida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `chronos-3-base` | 473M | 32.768 | apache-2.0 | Hugging Face, SageMaker | Precision casi identica a large (53.1 vs 53.5 en fev-bench) |
| `chronos-3-large` | 1.5B | 32.768 | apache-2.0 | Hugging Face | Mejor precision de la familia; requiere GPU |
| `chronos-3-small` | 156M | 32.768 | apache-2.0 | Hugging Face | Apto para CPU con muchos nucleos o GPU de alto rendimiento |
| `chronos-3-mini` | 46M | 32.768 | apache-2.0 | Hugging Face | Edge y CPU con pocos nucleos |
| `chronos-3-tiny` | 25M | 32.768 | apache-2.0 | Hugging Face | Mas rapido en CPU; precision inferior |
| `chronos-2` | 28M y 120M | 8.192 | no disponible en la informacion | Hugging Face | Predecesor; sin guiado por texto ni predicciones agregadas; soporta fine-tuning |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, TimesFM, Moirai o Lag-Llama), por lo que no se incluyen.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al operar sobre series numericas, el riesgo de sesgo depende de los datos de entrenamiento, que no se detallan en composicion ni volumen.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de pronosticos poco fiables en series con patrones fuera de la distribucion de entrenamiento o con cambios estructurales no reflejados en el contexto.
- Limitaciones de contexto: la ventana maxima es de 32.768 pasos; series mas largas requeriran truncado o estrategias de ventana deslizante.
- El guiado por texto depende de un LLM externo (en el ejemplo, Claude en Amazon Bedrock) y de credenciales de AWS; la calidad del pronostico guiado dependera de la traduccion realizada por ese LLM.
- Restricciones de licencia: apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; conviene revisar las condiciones completas de la licencia.
- El fine-tuning no esta disponible en esta version ("coming soon" segun la model card), lo que limita la adaptacion a dominios especificos.
- La variante base requiere GPU segun la model card; no se recomienda para entornos solo CPU.
- No se especifican los idiomas soportados; el modelo no procesa texto de forma nativa, solo series numericas y, opcionalmente, afirmaciones traducidas por un LLM.
- Los resultados de benchmark de `chronos-3-tiny` aparecen truncados en la informacion disponible, por lo que no se puede evaluar su rendimiento completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-base
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado por texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Variantes de la familia: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-small, https://huggingface.co/amazon/chronos-3-large
