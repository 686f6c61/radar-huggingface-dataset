# DAG-UPB/chronos-2-heat-demand-aalborg

## Resumen

Chronos-2 fine-tuned for heat demand (Aalborg smart heat meters) es un modelo de series temporales obtenido mediante ajuste fino completo de `amazon/chronos-2`, el modelo fundacional de previsión de Amazon basado en arquitectura T5. Lo desarrolla el grupo DAG-UPB de la Universidad de Paderborn y está especializado en la previsión horaria de demanda de calor en edificios residenciales conectados a red de distrito en Aalborg (Dinamarca). El modelo predice tanto edificios individuales como agregados (pseudo-distritos y la suma de toda la red), utilizando temperatura exterior y un indicador de día laborable como covariables futuras conocidas.

El modelo resuelve un problema concreto de operación de redes de calefacción de distrito: anticipar la demanda con 24 horas de antelación para ajustar la generación y el almacenamiento. Con 119,5 millones de parámetros y una ventana de contexto de 2.048 horas (unos 85 días), el ajuste fino permitió mejorar la precisión frente a Chronos-2 en modo zero-shot con las mismas entradas meteorológicas, según el artículo asociado de Meyer, Albers y Müller.

Es relevante ahora porque demuestra empíricamente que el ajuste fino de modelos fundacionales de series temporales sobre contadores inteligentes aporta ganancias medibles en un dominio de infraestructura crítica, y porque publica tanto los pesos como el procedimiento completo bajo licencia Apache-2.0, lo que facilita su reproducción y su uso como referencia metodológica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) adaptada a previsión de series temporales, base `amazon/chronos-2` |
| Parametros totales | 119.477.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 horas de histórico por serie |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el pipeline `chronos-forecasting` no documenta cuantizaciones en la model card) |
| Idiomas soportados | no aplica (modelo numérico de series temporales, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Horizonte de predicción | configurable; el ejemplo de la model card usa 24 horas |
| Covariables futuras | `t_ambient_c` (temperatura exterior, ERA5, °C) e `is_working_day` (0/1) |
| Niveles de cuantil | configurables; ejemplo con 0.1 a 0.9 |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `amazon/chronos-2`, un transformer de tipo T5 con 119,5 millones de parámetros adaptado al pronóstico de series temporales. El ajuste fino se realizó con `Chronos2Pipeline.fit` de la librería `chronos-forecasting` 2.3.2, entrenando todos los pesos. Los datos proceden de 3.021 contadores inteligentes de calor de Aalborg (dataset de Schaffer et al. 2022, CC BY 4.0), con resolución horaria. A partir de ellos se construyeron 4.033 series de entrenamiento: los 3.021 contadores individuales, 11 pseudo-distritos, la suma de todos los contadores y 1.000 sumas de subconjuntos aleatorios de contadores (entre 10 y el total, con distribución log-uniforme). El periodo de entrenamiento es 2018-2019, con corte en 2020-01-01, y 2020 se reserva como año de test.

El esquema de entrenamiento consistió en 16.000 pasos con tasa de aprendizaje 1e-5 y decaimiento lineal, semilla 20261022, sobre una única NVIDIA TITAN RTX durante 9,3 horas. El número de pasos se seleccionó sobre 2019 como validación y después el modelo se reentrenó sobre 2018-2019 con el mismo esquema. Las covariables futuras (`t_ambient_c` procedente de ERA5 e `is_working_day`) se proporcionan conocidas para las horas de pronóstico, lo que condiciona el escenario de uso: en el artículo se emplea tiempo observado, no predicción meteorológica.

## Capacidades

- Previsión probabilística de demanda de calor horaria con intervalos de cuantiles configurables (por ejemplo, 0.1 a 0.9).
- Pronóstico multi-serie en una sola llamada, con identificadores por serie (`id_column`) y marcas temporales.
- Predicción de agregados: edificios individuales, pseudo-distritos y la suma de toda la red, gracias a las series de suma incluidas en el entrenamiento.
- Uso de covariables futuras conocidas (temperatura exterior y día laborable) para condicionar el pronóstico.
- Contexto largo de 2.048 horas, adecuado para capturar estacionalidad semanal y patrones de calefacción.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo puramente numérico de series temporales.
- Capacidades multilingües: no aplica.

## Casos de uso

- Programación diaria de generación en red de distrito: con 2.048 horas de histórico y la previsión de temperatura exterior, el modelo genera la demanda esperada para las próximas 24 horas y permite ajustar la producción de calderas y el despacho de acumuladores.
- Gestión de agregados a nivel de distrito: las series de suma incluidas en el entrenamiento permiten pronosticar la demanda conjunta de grupos de edificios, útil para planificar compras de combustible o energía a escala de red.
- Detección de anomalías en contadores: comparar la demanda medida con la predicción del modelo por contador ayuda a identificar lecturas erróneas, fugas o fallos de comunicación.
- Planificación de mantenimiento estacional: el contexto de 85 días permite analizar tendencias de demanda por edificio y priorizar inspecciones antes de picos de invierno.
- Investigación metodológica en ajuste fino de modelos fundacionales: sirve como referencia reproducible (pesos, hiperparámetros, dataset) para estudiar transferencia entre redes de calefacción.
- Prototipado de sistemas de previsión en otras redes: aunque la transferencia medida es baja, el pipeline `chronos-forecasting` y el esquema de covariables documentado sirven de plantilla para reentrenar con datos locales.
- Evaluación de incertidumbre en decisiones operativas: los cuantiles permiten cuantificar el riesgo de sobre- o subproducción, siempre que se calibren previamente (ver limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica únicamente que, en el año de test 2020, el ajuste fino mejoró la precisión frente a Chronos-2 zero-shot con la misma entrada meteorológica, y remite al artículo de Meyer, Albers y Müller para las cifras concretas. No se reproducen números porque no se proporcionan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 119,5 millones de parámetros, por lo que en fp32 ocupa aproximadamente 0,48 GB de pesos; en fp16 unos 0,24 GB. Con overhead del pipeline y lotes multi-serie, una GPU con 4-8 GB es suficiente en la práctica.
- GPU recomendadas: cualquier GPU moderna con al menos 8 GB; el entrenamiento original se hizo en una NVIDIA TITAN RTX (24 GB), pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs de portátil con suficiente memoria.
- Opciones de despliegue: librería `chronos-forecasting` (versión 2.3.2 usada en el entrenamiento) mediante `Chronos2Pipeline.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El coste dominante es el procesamiento de 2.048 pasos de contexto por serie; lotes grandes de series pueden aumentar los requisitos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-2-heat-demand-aalborg (este) | 119,5 M | 2.048 h | Demanda de calor, Aalborg | Apache-2.0 | Hugging Face |
| amazon/chronos-2 | no disponible en la informacion | no disponible en la informacion | Modelo fundacional general de series temporales | Apache-2.0 | Hugging Face |
| Chronos-2 zero-shot (uso del base) | igual que el base | igual que el base | Prevision generica sin ajuste | Apache-2.0 | Hugging Face |

La comparación relevante que documenta la model card es contra Chronos-2 zero-shot con las mismas covariables meteorológicas: el ajuste fino gana en las series de Aalborg, pero la ventaja no se traslada a otras redes (Flensburg, Helsinki). No se dispone de datos de benchmarks de otros modelos de previsión de demanda de calor en la información proporcionada.

## Limitaciones y advertencias

- Intervalos demasiado estrechos en agregados: en las sumas de contadores, que el modelo vio en entrenamiento, los intervalos del 80 % cubren claramente menos del 80 % real; es necesario calibrarlos antes de usarlos para decisiones.
- Poca transferencia: la mejora no se mantiene en otras redes de calefacción (Flensburg, Helsinki); en esos casos debe usarse Chronos-2 zero-shot o reentrenar con datos locales.
- Entrenado en una sola red y una sola ciudad danesa, con edificios residenciales y tres años de datos (2018-2020); la generalización geográfica y climática es limitada.
- Covariables meteorológicas de oráculo: en el artículo se usan observaciones de temperatura, no predicciones; en producción la incertidumbre de la previsión meteorológica se suma a la del modelo.
- Riesgo de alucinación en sentido estricto no aplica (modelo numérico), pero sí existe riesgo de pronósticos poco fiables fuera del dominio de entrenamiento o con series con huecos y valores atípicos.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene citar el artículo y el dataset de Schaffer et al. (2022) según indica la model card.
- Dependencia de la librería `chronos-forecasting` 2.3.2 para reproducir el comportamiento exacto; cambios de versión podrían alterar resultados.
- No se documentan sesgos sociales ni de idioma porque el modelo no procesa texto; el sesgo relevante es de representatividad de la red de Aalborg.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAG-UPB/chronos-2-heat-demand-aalborg
- Modelo base: https://huggingface.co/amazon/chronos-2
- Dataset de contadores de calor de Aalborg (Zenodo): https://zenodo.org/records/6563114
- Artículo del dataset: Schaffer et al. (2022), Scientific Data, https://doi.org/10.1038/s41597-022-01502-3
- Artículo de referencia del ajuste fino: Meyer, Albers, Müller, *Does Fine-Tuning Time Series Foundation Models on Smart Heat Meters Pay Off for Heat Demand Forecasting?*, Universidad de Paderborn (preprint; enlace no disponible en la información proporcionada).
