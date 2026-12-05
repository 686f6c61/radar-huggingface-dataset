# amazon/chronos-3-small

## Resumen

Chronos-3-small es un modelo fundacional de predicción de series temporales desarrollado por Amazon, segundo miembro de la familia Chronos-3 (la quinta generación de la línea Chronos) y posicionado en el tramo medio-bajo de la gama. Con 155,6 millones de parámetros, ofrece predicción zero-shot univariante, multivariante y con covariables, además de una novedad destacable: la posibilidad de dirigir el pronóstico mediante descripciones en lenguaje natural de eventos futuros conocidos. Su ventana de contexto alcanza los 32.768 pasos temporales, cuatro veces la de Chronos-2.

El modelo resuelve el problema de generar pronósticos probabilísticos sin entrenamiento específico por dominio, algo especialmente útil cuando no hay histórico suficiente o cuando el coste de ajustar un modelo por serie es prohibitivo. Frente a Chronos-2, amplía el número de niveles de cuantil de 21 a 103 (de 0,001 a 0,999), incorpora pronósticos agregados (suma, máximo y mínimo sobre el horizonte) y admite condicionamiento textual. Amazon declara que incluso el modelo más pequeño de la familia supera a Chronos-2 en precisión.

La relevancia actual radica en que la familia Chronos-3 se presenta como estado del arte zero-shot en tres leaderboards de referencia (fev-bench, GIFT-Eval y TIME). Chronos-3-small está pensado para CPU con muchos núcleos o para inferencia de alto rendimiento en GPU, con un equilibrio entre coste y precisión que lo hace atractivo para despliegues de producción a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer fundacional para series temporales (no se detalla en la model card) |
| Parametros totales | 155.645.134 (156M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 pasos temporales |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el condicionamiento textual se delega a un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,3 GB (311 MB de pesos) |
| Niveles de cuantil | 103 (de 0,001 a 0,999) |
| Modalidades | Univariante, multivariante y con covariables |
| Libreria | chronos-forecasting >= 3.0 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de describirla como un modelo fundacional preentrenado para series temporales. Se sabe que procesa secuencias de hasta 32.768 pasos, admite múltiples series simultáneas (multivariante) y acepta covariables pasadas y futuras. La salida es probabilística, con 103 niveles de cuantil, y permite agregaciones sobre el horizonte de predicción (suma, máximo y mínimo) en una sola pasada.

El preentrenamiento se realizó sobre un conjunto de datasets públicos: autogluon/chronos_datasets, Salesforce/GiftEvalPretrain, Datadog/BOOM, Dingdong-Inc/FreshRetailNet-50K y hq-bench/quito-corpus. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica más destacable es el condicionamiento textual: un LLM externo (por ejemplo, Claude en Amazon Bedrock) traduce una descripción en lenguaje natural a una serie de afirmaciones que el modelo lee para ajustar el pronóstico, sin necesidad de reentrenar. La model card indica que el fine-tuning aún no está disponible en Chronos-3 (llegará próximamente).

## Capacidades

- Predicción zero-shot de series temporales univariantes.
- Predicción multivariante (varias series relacionadas a la vez).
- Predicción con covariables pasadas y futuras (covariate-informed forecasting).
- Pronóstico probabilístico con 103 niveles de cuantil (0,001 a 0,999).
- Pronósticos agregados sobre el horizonte: suma, máximo y mínimo.
- Condicionamiento mediante texto: descripciones de eventos futuros traducidas por un LLM externo.
- Manejo de contextos largos de hasta 32.768 pasos temporales.
- API basada en pandas (`predict_df`) para integración con pipelines de datos.
- No incluye tool calling, agentes ni capacidades multimodales de visión o audio.

## Casos de uso

- Predicción de precio de la electricidad: el ejemplo oficial de la model card usa un contexto histórico y covariables futuras para pronosticar 24 pasos con cuantiles seleccionados, útil en mercados energéticos donde importa la incertidumbre.
- Planificación de capacidad en infraestructura cloud: con el condicionamiento textual se puede indicar que el tráfico volverá tras un failover en una fecha concreta, y el modelo ajusta la curva de demanda de CPU para ese escenario.
- Previsión de demanda minorista: con series multivariantes y covariables (promociones, calendario), el modelo genera pronósticos por producto o tienda sin entrenamiento específico, apoyándose en datasets como FreshRetailNet-50K.
- Gestión de inventario y picos: el pronóstico agregado de máximo sobre el horizonte permite estimar la demanda punta de un periodo, útil para dimensionar stock de seguridad.
- Monitorización y alertas (observabilidad): sobre métricas de Datadog/BOOM, el modelo puede anticipar desviaciones y alimentar sistemas de alerta temprana con intervalos de confianza.
- Pronóstico financiero y de series macroeconómicas: la ventana de 32.768 pasos permite incorporar varios años de histórico con estacionalidades largas.
- Alto rendimiento en producción: al estar pensado para CPU con muchos núcleos o GPU de alta concurrencia, encaja en servicios que generan miles de pronósticos por lote.

## Benchmarks y rendimiento

Habilidad de pronóstico probabilístico en porcentaje relativo a la línea base Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

La model card menciona además una tabla de habilidad de pronóstico puntual (MASE, %) que aparece truncada en la información disponible, por lo que no se reproducen sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 311 MB en safetensors; en FP32 se requieren aproximadamente 0,6 GB solo para pesos, más memoria para activaciones y contexto largo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre puede ejecutarlo; A100, H100 o RTX 4090 ofrecen margen de sobra para lotes grandes y contexto de 32.768 pasos.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- En CPU: es una de las opciones recomendadas por Amazon para CPU con muchos núcleos o para inferencia de alto rendimiento en GPU.
- Opciones de despliegue: librería oficial `chronos-forecasting >= 3.0` con `Chronos3Pipeline.from_pretrained`; el condicionamiento textual requiere `chronos-forecasting[text]>=3.0` y credenciales de AWS para Amazon Bedrock.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | fev-bench | GIFT-Eval | TIME | Licencia | Fine-tuning |
|---|---|---|---|---|---|---|---|---|
| chronos-3-small | 156M | 32.768 | 103 | 52,6 | 55,9 | 48,1 | Apache 2.0 | No (proximamente) |
| chronos-3-mini | 46M | 32.768 | 103 | 51,2 | 54,9 | 47,2 | Apache 2.0 | No (proximamente) |
| chronos-3-base | 473M | 32.768 | 103 | 53,1 | 56,4 | 48,4 | Apache 2.0 | No (proximamente) |
| chronos-2 | 28M / 120M | 8.192 | 21 | 47,3 | 51,5 | 44,4 | No disponible | Sí |

Chronos-3-small se sitúa a 0,5 puntos de chronos-3-base en fev-bench y a 1,0 en GIFT-Eval, con un tercio de los parámetros, lo que lo convierte en la opción de compromiso de la familia. Frente a chronos-2, la mejora es de más de 5 puntos en las tres métricas.

## Limitaciones y advertencias

- El fine-tuning no está disponible en Chronos-3 (la model card indica que llegará próximamente); quien necesite ajuste específico por dominio debe usar Chronos-2 o esperar.
- El condicionamiento textual depende de un LLM externo (Claude en Amazon Bedrock) y de credenciales de AWS, lo que añade coste, latencia y una dependencia de terceros.
- No se especifican sesgos conocidos ni composición detallada del dataset de entrenamiento, lo que limita la auditoría de sesgos por dominio.
- Riesgo de alucinación en el sentido de pronósticos mal calibrados en series muy distintas a la distribución de entrenamiento; la validación con datos propios es imprescindible.
- El rendimiento se mide en leaderboards con métricas relativas a Seasonal Naive; no hay garantía de que se traslade a dominios de nicho.
- Los idiomas soportados no están documentados; el texto de entrada se procesa vía LLM externo, no de forma nativa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (Datadog/BOOM, Salesforce/GiftEvalPretrain) si se redistribuye el modelo.
- La model card está incompleta en la información disponible (tabla de MASE truncada, enlace al blog de Amazon Science marcado como TODO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-small
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rápido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de condicionamiento textual: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Blog de Amazon Science: no disponible (marcado como TODO en la model card)
- Modelos hermanos: https://huggingface.co/amazon/chronos-3-tiny, https://huggingface.co/amazon/chronos-3-mini, https://huggingface.co/amazon/chronos-3-base, https://huggingface.co/amazon/chronos-3-large
