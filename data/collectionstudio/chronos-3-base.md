# CollectionStudio/chronos-3-base

## Resumen

Chronos-3 es una familia de modelos fundacionales de predicción de series temporales publicada por Amazon Science (el repositorio de referencia es `amazon/chronos-3-base`; esta ficha concreta se aloja bajo el identificador `CollectionStudio/chronos-3-base`). Los modelos resuelven el problema del *forecasting* cero-disparo (*zero-shot*) sobre series temporales arbitrarias, sin necesidad de reentrenamiento por serie, y cubren escenarios univariantes, multivariantes y con covariables. La variante `base` que nos ocupa tiene 473.358.766 parámetros y un tamaño de repositorio de aproximadamente 0,9 GB.

La relevancia de Chronos-3 frente a su predecesor (Chronos-2) es sustancial: amplía la longitud máxima de contexto de 8.192 a 32.768 pasos, eleva el número de niveles de cuantil de 21 a 103 (de 0,001 a 0,999), incorpora predicciones agregadas (suma, máximo y mínimo sobre el horizonte) y añade la posibilidad de guiar el pronóstico mediante descripción textual de eventos futuros. La familia se ofrece en cinco tamaños (25M, 46M, 156M, 473M y 1,5B parámetros), y el modelo `base` se posiciona como el punto de equilibrio entre precisión y coste: según el autor, ofrece precisión casi máxima a aproximadamente la mitad del coste del modelo `large`.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, y se consume a través de la librería `chronos-forecasting` (versión 3.0 o superior). Está pensado para integrarse en pipelines de previsión de demanda, capacidad, precios o métricas operativas, y declara resultados estado del arte en los leaderboards fev-bench, GIFT-Eval y TIME.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales basado en transformer (detalles internos de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 473.358.766 |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 32.768 pasos (máximo de la familia Chronos-3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre series numéricas; el guiado textual depende de un LLM externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB |
| Libreria | chronos-forecasting (>= 3.0) |
| Pipeline | time-series-forecasting |
| Niveles de cuantil | 103 (de 0,001 a 0,999) |
| Predicciones agregadas | Suma, máximo y mínimo sobre el horizonte |
| Fine-tuning | No soportado en esta versión (anunciado como "coming soon") |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna más allá de su naturaleza de modelo fundacional preentrenado para series temporales, con soporte nativo para entradas univariantes, multivariantes y con covariables (pasadas y futuras). El modelo genera distribuciones predictivas probabilísticas mediante 103 niveles de cuantil, lo que permite construir intervalos de confianza muy finos en los extremos (hasta 0,001 y 0,999). La ventana de contexto de 32.768 pasos es cuatro veces mayor que la de Chronos-2 y habilita el modelado de estacionalidades largas y dependencias de largo plazo.

El preentrenamiento se apoya en un conjunto de datasets declarados en la model card: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se especifica en la información disponible el número total de tokens ni la composición exacta del corpus, ni si hubo etapas de RLHF o DPO (poco probables en un modelo de forecasting). La innovación destacable es el *steering* textual: un LLM externo (por ejemplo, Claude en Amazon Bedrock) traduce una descripción en lenguaje natural de eventos futuros a un conjunto de sentencias que el modelo lee para ajustar el pronóstico, sin reentrenamiento.

## Capacidades

- Predicción cero-disparo de series temporales univariantes, multivariantes y con covariables pasadas y futuras.
- Pronóstico probabilístico con 103 niveles de cuantil (0,001 a 0,999).
- Predicción de agregados sobre el horizonte: suma, máximo y mínimo de la serie (útil para picos de demanda o totales diarios).
- Guiado del pronóstico mediante texto en lenguaje natural, con traducción previa por un LLM externo.
- Manejo de contextos largos de hasta 32.768 pasos.
- Soporte de múltiples series en una misma llamada mediante columnas de identificador y marca temporal (API `predict_df` sobre pandas).
- Integración con los leaderboards fev-bench, GIFT-Eval y TIME para evaluación comparativa.
- No soporta *tool calling*, agentes ni razonamiento multi-paso en el sentido de los LLM conversacionales; su ámbito es exclusivamente el forecasting numérico.
- Capacidades multilingües: no aplicables al núcleo del modelo; el guiado textual depende del LLM traductor.

## Casos de uso

- Previsión de demanda minorista: el modelo puede pronosticar ventas por producto y tienda usando covariables como promociones o calendario, gracias a su ventana de 32.768 pasos y a la API multivariante.
- Gestión de capacidad en infraestructura cloud: predicción de CPU, memoria o tráfico por despliegue; el ejemplo de la model card (retorno de tráfico tras un *failover*) ilustra el uso del guiado textual para incorporar eventos planificados.
- Previsión de precios de la energía o de mercados: la predicción de máximos y mínimos sobre el horizonte permite estimar picos de precio diarios con intervalos de cuantil extremos.
- Planificación financiera y presupuestaria: pronóstico de ingresos o gastos agregados por periodo usando la predicción de suma sobre el horizonte.
- Monitorización y alerta temprana (AIOps): detección de anomalías mediante comparación de valores observados con la distribución predictiva generada por el modelo.
- Previsión de series con eventos conocidos (lanzamientos, campañas, mantenimientos): el *steering* textual permite incorporar información cualitativa que los modelos puramente numéricos no capturan.
- Investigación en series temporales: evaluación comparativa contra baselines en fev-bench, GIFT-Eval y TIME, y experimentación con contextos largos.

## Benchmarks y rendimiento

Habilidad probabilística de pronóstico en porcentaje relativo al baseline Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| chronos-3-large | 53,5 | 56,9 | 48,5 |
| chronos-3-base | 53,1 | 56,4 | 48,4 |
| chronos-3-small | 52,6 | 55,9 | 48,1 |
| chronos-3-mini | 51,2 | 54,9 | 47,2 |
| chronos-3-tiny | 49,9 | 53,8 | 46,3 |
| chronos-2 | 47,3 | 51,5 | 44,4 |

El modelo `base` queda a menos de medio punto del `large` en las tres métricas, lo que respalda la recomendación del autor de usarlo cuando el coste computacional importa. No se han publicado en la información disponible resultados desglosados por tarea ni comparaciones con modelos de otros fabricantes.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp32/bf16): en torno a 1-2 GB para los pesos de 473M parámetros, más memoria para activaciones y contexto; el autor indica que el modelo `base` requiere GPU.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para uso interactivo; para alto rendimiento, A100, H100 o L40S. Una RTX 4090 es sobradamente suficiente para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090, entre otras.
- Opciones de despliegue: la librería oficial `chronos-forecasting` con `Chronos3Pipeline` y `device_map="cuda"`; el guiado textual requiere `chronos-forecasting[text]` y credenciales de AWS para Amazon Bedrock. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor solo indica que `base` cuesta aproximadamente la mitad que `large` y que las variantes `tiny` y `mini` están optimizadas para CPU y dispositivos edge.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Cuantiles | Guiado textual | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chronos-3-base | 473M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face (amazon/chronos-3-base) |
| chronos-3-large | 1,5B | 32.768 | 103 | Si | Apache 2.0 | Hugging Face (amazon/chronos-3-large) |
| chronos-3-small | 156M | 32.768 | 103 | Si | Apache 2.0 | Hugging Face (amazon/chronos-3-small) |
| chronos-2 | 28M y 120M | 8.192 | 21 | No | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos de forecasting de otros fabricantes (por ejemplo, TimesFM, Moirai o Lag-Llama); por tanto, esa comparativa cruzada se considera no disponible.

## Limitaciones y advertencias

- El fine-tuning no está soportado en esta versión (anunciado como "coming soon"); los usuarios que necesiten ajuste por dominio deberán esperar o recurrir a Chronos-2.
- El guiado textual depende de un LLM externo (Claude en Amazon Bedrock) y de credenciales de AWS; introduce latencia adicional y un punto de fallo externo.
- Riesgo de alucinación en el sentido de pronósticos mal calibrados fuera de la distribución de entrenamiento; la evaluación zero-shot no garantiza buen rendimiento en dominios muy específicos.
- La ventana de 32.768 pasos es amplia pero finita; series con estacionalidades más largas o dependencias superiores requerirán agregación o truncado.
- No se documentan sesgos conocidos ni cobertura idiomática; el modelo opera sobre datos numéricos y su comportamiento depende de la calidad y representatividad de las series de entrada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de preentrenamiento si se redistribuye el modelo o se alega procedencia de datos.
- El identificador de esta ficha (`CollectionStudio/chronos-3-base`) no coincide con el repositorio oficial (`amazon/chronos-3-base`); para producción se recomienda usar la referencia oficial de Amazon.
- El modelo requiere GPU para la variante `base`; en entornos sin GPU conviene evaluar `tiny`, `mini` o `small`.

## Enlaces

- Modelo en Hugging Face (esta ficha): https://huggingface.co/CollectionStudio/chronos-3-base
- Modelo oficial: https://huggingface.co/amazon/chronos-3-base
- Repositorio GitHub: https://github.com/amazon-science/chronos-forecasting
- Notebook de inicio rápido: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-quickstart.ipynb
- Notebook de guiado textual: https://github.com/amazon-science/chronos-forecasting/blob/main/notebooks/chronos-3-text.ipynb
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-leaderboard
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
