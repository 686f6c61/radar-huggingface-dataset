# amazon/chronos-3-small

## Resumen

Chronos-3-small es un modelo fundacional de predicción de series temporales desarrollado por Amazon, tercer miembro de la familia Chronos y segundo de la generación Chronos-3 (tras Chronos-2). Con 155.645.134 parámetros (aproximadamente 156M), 311 MB de pesos en safetensors y una ventana de contexto máxima de 32.768 pasos temporales, está diseñado para realizar predicciones zero-shot sobre series univariantes, multivariantes e informadas por covariables, sin necesidad de entrenamiento específico por tarea.

La relevancia de Chronos-3-small radica en que ocupa el punto medio-bajo de la familia (entre mini y base) y, aun así, supera en precisión a Chronos-2 completo según los datos publicados por el autor. Además, introduce dos capacidades nuevas respecto a su predecesor: la posibilidad de dirigir las predicciones con texto en lenguaje natural (steering with text) y la generación de predicciones agregadas (suma, máximo, mínimo) sobre el horizonte de predicción, junto con una salida probabilística de 103 niveles de cuantil (de 0,001 a 0,999).

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y se integra en el ecosistema `chronos-forecasting` (versión >= 3.0) con una API basada en pandas. Está pensado para despliegues en CPU con muchos núcleos o para inferencia de alto rendimiento en GPU, y forma parte de una familia de cinco tamaños que va de 25M a 1.5B de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales (detalles de la arquitectura interna no disponibles en la informacion proporcionada) |
| Parametros totales | 155.645.134 (aprox. 156M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos temporales (maximo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible (modelo de series temporales; el steering con texto se delega a un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB (311 MB de pesos) |
| Pipeline | time-series-forecasting |
| Libreria | chronos-forecasting (>= 3.0) |
| Niveles de cuantil | 103 (0,001 a 0,999) |
| Descargas | 997 |
| Fecha de creacion | 2026-11-30 |
| Fecha de actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna de Chronos-3-small (no se especifica si es un transformer encoder-only, decoder-only, un modelo basado en parches temporales u otra variante). Lo que si se documenta es su comportamiento funcional: soporta prediccion univariante, multivariante e informada por covariables, con una ventana de contexto de hasta 32.768 pasos y salida probabilistica de 103 cuantiles. Respecto a Chronos-2, la longitud de contexto se cuadruplica (de 8.192 a 32.768) y la granularidad de cuantiles pasa de 21 a 103 niveles.

En cuanto a los datos de entrenamiento, la model card referencia los siguientes conjuntos: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se especifica el numero total de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco probables en un modelo de series temporales). La innovacion tecnica mas destacable es el steering con texto: un LLM externo (por ejemplo, Claude en Amazon Bedrock) traduce una descripcion en lenguaje natural de eventos futuros a una serie de "statements" que el modelo lee para modular la prediccion. Tambien es novedad la prediccion agregada (suma, maximo, minimo) directamente sobre el horizonte. La model card indica que el fine-tuning no esta disponible todavia ("coming soon").

## Capacidades

- Prediccion zero-shot de series temporales univariantes.
- Prediccion zero-shot de series multivariantes.
- Prediccion informada por covariables (pasadas y futuras).
- Prediccion probabilistica con 103 niveles de cuantil (0,001 a 0,999).
- Prediccion agregada sobre el horizonte: suma, maximo y minimo de la serie.
- Steering con texto en lenguaje natural: un LLM traduce eventos descritos en texto a statements que el modelo usa para ajustar la prediccion.
- Contexto largo de hasta 32.768 pasos temporales.
- API de alto nivel basada en pandas (`predict_df`) con soporte de `id_column`, `timestamp_column` y multiples columnas objetivo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM; es un modelo especializado en prevision.

## Casos de uso

- Prevision de demanda energetica: el modelo puede predecir el consumo electrico horario a partir de contexto historico y covariables (temperatura, calendario) con cuantiles para gestion de riesgo; su contexto de 32.768 pasos permite cubrir varios anos de historia horaria.
- Prediccion de precios de electricidad: la model card incluye un ejemplo con `electricity_price` y prediccion a 24 pasos con cuantiles 0,001, 0,1, 0,5, 0,9 y 0,999, adecuado para mercados mayoristas y cobertura financiera.
- Planificacion de capacidad en infraestructura cloud: el ejemplo de failover de la model card muestra como predecir la demanda de CPU de un despliegue cuando el trafico retorna tras una conmutacion por error, usando steering con texto para incorporar el evento planificado.
- Prevision de picos (peak forecasting): mediante `aggregation="max"` se puede predecir directamente el maximo de la serie en el horizonte (por ejemplo, el pico de precio del dia siguiente), lo que simplifica pipelines de alerta y aprovisionamiento.
- Retail y gestion de inventario: con datasets como FreshRetailNet-50K en el entrenamiento, el modelo es adecuado para predecir ventas por producto y tienda con covariables de promociones y calendario, generando cuantiles para politicas de stock de seguridad.
- Monitorizacion y observabilidad (SRE): con BOOM en el corpus de entrenamiento, puede predecir metricas de sistemas (latencia, throughput, errores) y detectar desviaciones mediante bandas de cuantiles, integrándose en pipelines de alerta.
- Agregacion financiera o logistica: predecir la suma de una magnitud (ingresos totales, unidades enviadas) sobre el horizonte evita tener que sumar predicciones individuales y reduce la propagacion de error.

## Benchmarks y rendimiento

Habilidad de prevision probabilistica en % relativo a la baseline Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

Chronos-3-small supera a Chronos-2 en las tres benchmarks (52,6 frente a 47,3 en fev-bench; 55,9 frente a 51,5 en GIFT-Eval; 48,1 frente a 44,4 en TIME) y queda a menos de un punto porcentual de chronos-3-large en las tres. La model card no incluye resultados de benchmarks de tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 156M de parametros y 311 MB en safetensors, cabe holgadamente en cualquier GPU consumer; en fp32 ocuparia aproximadamente 0,6 GB y en fp16 alrededor de 0,3 GB, sin contar activaciones (cifras estimadas a partir del tamano de pesos, no publicadas por el autor).
- GPU recomendadas: segun la model card, chronos-3-small esta pensado para "CPUs con muchos nucleos o inferencia de alto rendimiento en GPU"; no requiere GPU dedicada, a diferencia de base y large.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) e incluso en CPU.
- Opciones de despliegue: libreria `chronos-forecasting` (>= 3.0) con `Chronos3Pipeline.from_pretrained(..., device_map="cuda")`; el steering con texto requiere `chronos-forecasting[text]>=3.0` y credenciales de AWS para Amazon Bedrock. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica cualitativamente que tiny es el mas rapido en CPU y que small es adecuado para alto throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | Steering con texto | Licencia | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|---|---|---|---|---|
| chronos-3-small | 156M | 32.768 | 103 | Si | Apache 2.0 | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 46M | 32.768 | 103 | Si | Apache 2.0 | 51,2 | 54,9 | 47,2 |
| chronos-3-base | 473M | 32.768 | 103 | Si | Apache 2.0 | 53,1 | 56,4 | 48,4 |
| chronos-2 | 28M / 120M | 8.192 | 21 | No | No disponible en la informacion | 47,3 | 51,5 | 44,4 |

Dentro de la familia, chronos-3-small ofrece un equilibrio entre coste y precision: mejora a mini en las tres benchmarks y se queda a 0,5 puntos de base en fev-bench y GIFT-Eval y a 0,3 en TIME, con un tercio de los parametros de base. Frente a chronos-2, la mejora es de entre 3,7 y 5,3 puntos porcentuales segun la benchmark. No se dispone de datos de otros modelos fundacionales de series temporales (por ejemplo, TimesFM, Moirai o Lag-Llama) en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; al entrenarse con datasets de dominios concretos (retail, observabilidad, energia), puede tener un rendimiento desigual en dominios poco representados.
- Riesgo de alucinacion en el sentido de predicciones poco realistas cuando el contexto es muy corto, muy ruidoso o cae fuera de la distribucion de entrenamiento; la salida es probabilistica y debe interpretarse con sus cuantiles, no como un valor puntual garantizado.
- El fine-tuning no esta disponible en esta version ("coming soon" segun la model card), lo que limita la adaptacion a dominios muy especificos.
- El steering con texto depende de un LLM externo (Claude en Amazon Bedrock en el ejemplo) y de credenciales de AWS; no es una capacidad autocontenida del modelo y anade latencia y coste.
- La longitud de contexto es de 32.768 pasos, pero no se documenta el comportamiento mas alla de ese limite ni el coste computacional con contextos maximos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento referenciados, que no se detallan en la informacion proporcionada.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni generacion de texto; usarlo fuera de tareas de prevision de series temporales no es adecuado.
- El numero de descargas (997) y de likes (3) es bajo, lo que sugiere un ecosistema de validacion externa aun limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-small
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de steering con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Modelos relacionados: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-base, https://huggingface.co/amazon/chronos-3-large
