# CollectionStudio/chronos-3-tiny

## Resumen

Chronos-3-tiny es el miembro mas pequeno de la familia Chronos-3, un conjunto de modelos fundacionales para prediccion de series temporales desarrollados por Amazon Science. Resuelve el problema del forecasting zero-shot sobre series univariantes y multivariantes, incluyendo escenarios con covariables, sin necesidad de entrenamiento especifico por dominio. Con 24,7 millones de parametros, es la variante orientada a inferencia en CPU, dispositivos edge y entornos con restricciones estrictas de latencia.

La relevancia de esta version radica en que, segun la model card, incluso el modelo mas pequeno de la familia supera en precision a Chronos-2, lo que permite desplegar forecasting de alta calidad en hardware modesto. Frente a su predecesor, Chronos-3 amplia la longitud de contexto de 8.192 a 32.768 pasos, eleva el numero de niveles de cuantil de 21 a 103 (de 0,001 a 0,999), anade agregaciones de pronostico (suma, maximo, minimo) y permite dirigir los pronosticos mediante descripcion textual de eventos futuros.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y una libreria propia (`chronos-forecasting>=3.0`), lo que facilita su integracion en pipelines de datos existentes mediante una API basada en pandas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo fundacional para series temporales; detalles no especificados en la model card) |
| Parametros totales | 24.742.254 (aproximadamente 25M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos temporales |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (acepta direccionamiento textual via LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano de fichero | 49,5 MB |
| Niveles de cuantil | 103 (0,001 a 0,999) |
| Pipeline | time-series-forecasting |
| Libreria | chronos-forecasting >= 3.0 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion o diseno de la cabeza de prediccion). Se sabe que pertenece a la familia Chronos-3, que soporta forecasting zero-shot univariante, multivariante y con covariables, y que emplea una representacion probabilistica con 103 niveles de cuantil. El contexto maximo es de 32.768 pasos, cuatro veces superior al de Chronos-2.

El entrenamiento se realizo sobre un conjunto de datasets publicos: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el fine-tuning no esta disponible en el lanzamiento inicial ("coming soon"), a diferencia de Chronos-2.

Como innovacion destacable, Chronos-3 incorpora direccionamiento mediante texto: un LLM externo (por ejemplo, Claude via Amazon Bedrock) traduce una descripcion en lenguaje natural de eventos futuros a declaraciones que el modelo lee durante la prediccion, permitiendo ajustar el pronostico ante cambios conocidos (por ejemplo, el retorno de trafico tras un failover).

## Capacidades

- Forecasting zero-shot univariante y multivariante sin entrenamiento especifico por dominio.
- Forecasting informado por covariables, incluyendo valores futuros conocidos de las mismas.
- Prediccion probabilistica con 103 niveles de cuantil (0,001 a 0,999).
- Agregaciones de pronostico sobre el horizonte: suma, maximo y minimo.
- Direccionamiento con texto en lenguaje natural mediante traduccion con un LLM externo.
- Contexto largo de hasta 32.768 pasos temporales.
- API basada en pandas (`predict_df`) con soporte de multiples series identificadas por columna.
- No soporta tool calling, agentes ni capacidades multimodales en sentido general; su ambito es exclusivamente la prediccion de series temporales.

## Casos de uso

- Prediccion de demanda energetica en tiempo real: con 32.768 pasos de contexto, el modelo puede capturar estacionalidades anuales y semanales en series de consumo electrico, generando cuantiles para gestion de riesgos en mercados mayoristas.
- Gestion de inventario en retail: usando covariables como promociones o festivos futuros, el modelo produce pronosticos probabilisticos por SKU y tienda, adecuado para planificacion de reposicion con horizonte de dias o semanas.
- Monitorizacion de infraestructura y capacidad: prediccion de demanda de CPU o memoria de un despliegue, con la posibilidad de incorporar texto sobre eventos planificados (failovers, migraciones) para ajustar el pronostico.
- Forecasting financiero de alta frecuencia en CPU: con solo 25M de parametros y 49,5 MB, puede ejecutarse en servidores sin GPU para generar pronosticos de precios o volumenes con latencia baja.
- Analitica de series IoT en dispositivos edge: su tamano reducido permite desplegarlo en gateways o dispositivos con recursos limitados para predecir metricas de sensores localmente.
- Planificacion de capacidad cloud con agregaciones: uso de `aggregation="max"` para pronosticar el pico de demanda de un servicio en las proximas 24 horas, util para autoescalado preventivo.
- Prediccion de trafico y logistica: modelado de series de trafico con covariables meteorologicas o de calendario para optimizar rutas y ventanas de entrega.

## Benchmarks y rendimiento

Habilidad de pronostico probabilistico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor); SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

Chronos-3-tiny supera a Chronos-2 en los tres leaderboards pese a ser el modelo mas pequeno de la familia. No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, MASE o RMSE por dataset concreto).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (49,5 MB de pesos mas overhead de activaciones y contexto); en la practica puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia, pero el modelo esta disenado para CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos edge sin GPU dedicada.
- Opciones de despliegue: libreria oficial `chronos-forecasting>=3.0` con `Chronos3Pipeline`; soporta `device_map="cuda"` o ejecucion en CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; la model card lo describe como la opcion "mas rapida en CPU" de la familia, adecuada para limites estrictos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantiles | fev-bench | Licencia | Fine-tuning |
|---|---|---|---|---|---|---|
| chronos-3-tiny | 25M | 32.768 | 103 | 49,9 | Apache 2.0 | No (proximamente) |
| chronos-3-mini | 46M | 32.768 | 103 | 51,2 | Apache 2.0 | No (proximamente) |
| chronos-3-small | 156M | 32.768 | 103 | 52,6 | Apache 2.0 | No (proximamente) |
| chronos-2 | 28M | 8.192 | 21 | 47,3 | No disponible en la informacion | Si |

Dentro de la propia familia, chronos-3-mini ofrece mayor precision (51,2 frente a 49,9 en fev-bench) con un coste casi identico, por lo que la model card lo recomienda para dispositivos edge con pocos nucleos de CPU. chronos-3-tiny queda reservado para escenarios donde la latencia o el espacio son criticos. No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tuning no esta disponible en el lanzamiento inicial, lo que limita la adaptacion a dominios especificos.
- El direccionamiento mediante texto requiere un LLM externo (por ejemplo, Claude via Amazon Bedrock) y credenciales de AWS, anadiendo dependencia y coste.
- No se documentan sesgos conocidos ni riesgos de alucinacion en la model card; como modelo probabilistico, sus cuantiles son estimaciones y deben validarse en el dominio de aplicacion.
- La precision depende de la calidad y representatividad de los datos historicos; series con regimenes no vistos pueden degradar el rendimiento.
- No se especifican los idiomas soportados para el direccionamiento textual; la traduccion la realiza el LLM externo, no el modelo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datasets de entrenamiento si se redistribuye el modelo.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el identificador de Hugging Face corresponde a `CollectionStudio/chronos-3-tiny`, no al repositorio oficial de Amazon; conviene verificar la procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face (copia consultada): https://huggingface.co/CollectionStudio/chronos-3-tiny
- Hugging Face (repositorio oficial referenciado en la model card): https://huggingface.co/amazon/chronos-3-tiny
- GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rapido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de direccionamiento con texto: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
