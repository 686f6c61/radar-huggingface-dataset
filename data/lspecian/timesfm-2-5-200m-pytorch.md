# lspecian/timesfm-2.5-200m-pytorch

## Resumen

TimesFM (Time Series Foundation Model) es un modelo fundacional preentrenado para el pronostico de series temporales, desarrollado por Google Research. El checkpoint `timesfm-2.5-200m` es el tercer modelo abierto de la familia y esta disenado para realizar predicciones zero-shot sobre series temporales univariantes sin necesidad de reentrenamiento especifico por dominio. Resuelve el problema de tener que construir y ajustar un modelo distinto para cada serie temporal, ofreciendo una alternativa generalista.

La arquitectura es un transformer decoder-only adaptado al dominio temporal, con 231.289.280 parametros totales (aproximadamente 200M activos segun la denominacion comercial). El modelo opera con una ventana de contexto maxima de 1024 puntos temporales y un horizonte maximo de prediccion de 256 pasos, y genera tanto pronosticos puntuales como cuantiles (deciles del 10 al 90).

Es relevante porque democratiza el forecasting de series temporales: un unico checkpoint Apache 2.0 permite pronosticar trafico web, ventas, metricas de infraestructura o senales de sensores sin pipeline de entrenamiento. La version 2.5 incorpora mejoras de velocidad (fusion de matrices QKV) y una cabeza de cuantiles continua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptado a series temporales) |
| Parametros totales | 231.289.280 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 puntos temporales (`max_context`) |
| Horizonte de prediccion | 256 pasos (`max_horizon`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `timesfm`, PyTorch) |
| Tamano del repo | 0.9 GB |
| Salidas | pronostico puntual + 10 cuantiles (media, deciles 10-90) |

## Arquitectura y entrenamiento

TimesFM es un transformer decoder-only que trata las series temporales como secuencias de tokens continuos, aplicando atencion causal sobre la ventana de contexto. La version 2.5 fusiona las matrices QKV en una sola para optimizar la velocidad de inferencia (cambio de octubre de 2025), manteniendo resultados equivalentes. El modelo incorpora normalizacion de entradas, invarianza a la inversion de signo (`force_flip_invariance`), restriccion de positividad (`infer_is_positive`) y correccion de cruce de cuantiles (`fix_quantile_crossing`), ademas de una cabeza de cuantiles continua (`use_continuous_quantile_head`).

El preentrenamiento combina el dataset GiftEvalPretrain (Salesforce), datos de pageviews de Wikimedia con corte en noviembre de 2023, consultas top de Google Trends con corte a finales de 2022, y datos sinteticos y aumentados. El paper de referencia es "A decoder-only foundation model for time-series forecasting" (ICML 2024). No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplico RLHF o DPO (no procede en este dominio).

## Capacidades

- Pronostico zero-shot de series temporales univariantes sin entrenamiento adicional.
- Prediccion puntual y probabilistica mediante 10 cuantiles (media y deciles 10 a 90).
- Manejo de contexto de hasta 1024 puntos y horizontes de hasta 256 pasos.
- Normalizacion automatica de entradas y correccion de cruce de cuantiles.
- Invarianza a la inversion de signo y restriccion de positividad configurable.
- Procesamiento por lotes de multiples series en una sola llamada (`inputs` como lista).
- Compilacion con `torch_compile` para acelerar la inferencia.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas (es un modelo puramente numerico).

## Casos de uso

- Pronostico de trafico web: usar pageviews historicos (hasta 1024 puntos) para predecir los proximos 256 periodos y planificar capacidad de servidores; encaja por su entrenamiento directo con datos de Wikimedia.
- Prevision de ventas minoristas: alimentar series de demanda por producto o tienda y obtener intervalos de confianza con los cuantiles para gestion de inventario y stock de seguridad.
- Planificacion de capacidad cloud: pronosticar metricas de CPU, memoria o latencia por servicio para escalado proactivo, aprovechando el procesamiento por lotes de muchas series.
- Monitorizacion de sensores industriales: predecir el valor esperado de sensores y detectar desviaciones respecto al intervalo cuantil como senal de anomalia.
- Demanda energetica: pronosticar consumo electrico horario o diario por region para ajustar generacion y compra en mercados mayoristas.
- Analitica financiera: proyectar series de metricas de negocio (ingresos, usuarios activos, conversion) con bandas de incertidumbre para reporting ejecutivo.
- Forecasting en BigQuery: integracion con la oferta oficial de Google (TimesFM en BigQuery) para pipelines SQL sin gestion de infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en fp32 para los 231M de parametros, mas overhead de activaciones segun tamano de lote y contexto; muy por debajo de 4 GB en la mayoria de configuraciones.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para cargas moderadas.
- GPU recomendadas para produccion de alto throughput: A100, H100 o L4 para servir muchas series en paralelo.
- Opciones de despliegue: libreria oficial `timesfm` (PyTorch) con soporte de `torch_compile`; integracion gestionada via BigQuery. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplica a este dominio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| timesfm-2.5-200m | 231M | 1024 | 256 | Apache 2.0 | Hugging Face (este repo) |
| TimesFM versiones anteriores (1.0 / 2.0) | ~200M | no disponible | no disponible | Apache 2.0 | Hugging Face (google/timesfm) |
| Otros modelos fundacionales de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo puramente numerico: no procesa texto, imagenes ni audio; no soporta tool calling ni agentes.
- Ventana de contexto limitada a 1024 puntos y horizonte a 256; series mas largas requieren troceado o estrategias de ventana deslizante.
- Riesgo de pronosticos erroneos en series con regimenes no vistos en el preentrenamiento (cambios estructurales, eventos atipicos, dominios muy especificos).
- El checkpoint no es un producto oficialmente soportado por Google; para soporte oficial se remite a TimesFM en BigQuery.
- La model card advierte de que la estructura del modelo cambio en octubre de 2025 (fusion QKV), por lo que es necesario reinstalar la version reciente del paquete `timesfm` para cargarlo correctamente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de las fuentes de datos de entrenamiento (Wikimedia, Google Trends) si se redistribuye.
- No se documentan sesgos especificos ni metricas de calibracion de cuantiles; validar con datos propios antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un espejo no oficial (`lspecian`), no el repositorio canonico de Google.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/lspecian/timesfm-2.5-200m-pytorch
- Repositorio canonico en Hugging Face: https://huggingface.co/google/timesfm-2.5-200m-pytorch
- Paper (arXiv 2310.10688): https://arxiv.org/abs/2310.10688
- Blog de Google Research: https://research.google/blog/a-decoder-only-foundation-model-for-time-series-forecasting/
- Repositorio GitHub: https://github.com/google-research/timesfm
- TimesFM en BigQuery: https://cloud.google.com/bigquery/docs/timesfm-model
- Dataset GiftEvalPretrain: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Wikimedia Pageviews: https://meta.wikimedia.org/wiki/Pageviews_Analysis
- Google Trends: https://trends.google.com/trends/
