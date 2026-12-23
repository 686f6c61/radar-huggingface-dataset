# Nanite-Labs/nanites-kogumo-zepto-tabular

## Resumen

Nanites Kogumo zepto tabular es un modelo fundacional de regresión para datos tabulares de escala nano, con 0,18 millones de parámetros, desarrollado por Nanite-Labs. Se trata de una versión reducida (destilada) del modelo KumoTabular de NVIDIA (arXiv:2611.23001): un codificador de tablas comprime cada fila en un embedding y un transformer de aprendizaje en contexto (ICL) predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en un único pase hacia delante y sin entrenamiento por conjunto de datos.

El modelo se entrena exclusivamente con tablas sintéticas generadas a partir de un prior de modelo causal estructural reducido (2-32 columnas), con aumentos de realismo y valores faltantes en la segunda etapa. Su relevancia radica en que demuestra que un modelo de 0,18M de parámetros puede acercarse al rendimiento de un RandomForest por defecto (razón geométrica de RMSE 1,025, y 1,000 con la configuración de inferencia recomendada) con tiempos de ajuste e inferencia muy bajos (26,1 s y 11,2 s en 222 particiones), lo que lo hace viable en CPU o GPU de consumo.

La arquitectura combina un codificador de atención por columnas y filas con atención inducida intercalada, embeddings de celda con Fourier agrupado, escalado de atención sensible a la longitud (LogScale) y una cabeza de cuantiles de dos capas. La licencia es Apache-2.0 y los pesos se distribuyen en formato PyTorch (`model.pt`, `stage1.pt`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de tablas con atención por columnas/filas inducida intercalada + transformer ICL (64 de ancho, 3 capas, 4 cabezas) + cabeza de cuantiles de dos capas |
| Parámetros totales | 0,18M (tier zepto) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 4096 filas en preentrenamiento (etapa 2); receta recomendada de inferencia: 8192 filas (extrapolación); límite de 100 columnas por estimador |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo numérico tabular, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | PyTorch (`model.pt`, `stage1.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de KumoTabular adaptada a escala nano: dimensión de celda 32, dos etapas de codificador intercaladas con atención inducida (inducing 16, F6, K2 readout), embeddings de celda con Fourier agrupado en grupos de 3 columnas, escalado de atención sensible a la longitud (LogScale) y un transformer ICL de 64 unidades de ancho, 3 capas y 4 cabezas. La predicción puntual se obtiene como media o mediana de los 99 cuantiles predichos (`q001`..`q099`, niveles 0,01..0,99).

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintético: la etapa 1 usa 512 filas, 40K pasos con 64 tablas por paso y tasa de aprendizaje 3e-4 con decaimiento coseno; la etapa 2 usa entre 256 y 4096 filas, 10K pasos, tasa 4e-5 y aumentos de realismo activados. La función de pérdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por contexto, optimizada con Muon y AdamW. El checkpoint zepto se obtiene por destilación de conocimiento desde un profesor congelado de tier nano (pérdida = pinball-99 + 1,0 × MSE entre cuantiles del estudiante y del profesor), lo que mejora la razón geométrica frente a RandomForest de ~1,07 (extrapolación por encogimiento simple) a 1,025 en la configuración estándar.

## Capacidades

- Regresión tabular en contexto (in-context learning): predice el objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, sin reentrenamiento por conjunto de datos.
- Predicción cuantílica: devuelve 99 cuantiles por fila de consulta, lo que permite construir intervalos de predicción calibrados.
- Predicción puntual derivada: media o mediana sobre los cuantiles.
- Manejo de tablas con hasta 100 columnas por estimador y hasta 8192 filas de contexto en la receta recomendada.
- Aumentos de realismo y valores faltantes incorporados durante el preentrenamiento (etapa 2).
- Capacidad de extrapolación a longitudes de contexto superiores a las vistas en preentrenamiento (8192 filas frente a 4096 de entrenamiento).
- No soporta clasificación (solo regresión), ni tool calling, ni capacidades de lenguaje, visión o audio.

## Casos de uso

- Predicción de demanda y series de negocio: el modelo puede estimar la distribución completa de una variable objetivo (por ejemplo, ventas diarias) a partir de un contexto de filas históricas etiquetadas, devolviendo 99 cuantiles útiles para planificación de inventario y escenarios de riesgo.
- Estimación de precios o valoraciones inmobiliarias: con un contexto de transacciones previas, el modelo predice el rango de precio de nuevas propiedades en un único pase, sin reentrenar, lo que simplifica la puesta en producción cuando cambian los conjuntos de datos.
- Detección de anomalías y control de calidad industrial: los cuantiles extremos (q001, q099) permiten marcar lecturas de sensores fuera de rango esperado, usando filas de referencia etiquetadas como contexto.
- Priorización de riesgos en seguros o crédito: la salida cuantílica permite construir intervalos de confianza para puntuaciones de riesgo, útil cuando el coste de un error asimétrico exige trabajar con colas de la distribución.
- Experimentación académica y prototipado en CPU: con 0,18M de parámetros y tiempos de ajuste de ~26 s en 222 particiones, es adecuado para validar pipelines de modelos fundacionales tabulares en portátiles o máquinas sin GPU dedicada.
- Evaluación comparativa de métodos tabulares: sirve como línea base de bajo coste frente a RandomForest o AutoGluon en estudios de benchmark, gracias a su protocolo reproducible y a su licencia permisiva.
- Sistemas de forecasting embebidos: al caber en memoria y ejecutarse en inferencia rápida (~11 s en 222 particiones), puede integrarse en servicios que necesitan recalcular predicciones con frecuencia sobre tablas pequeñas o medianas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el subconjunto de regresión de TabArena (13 conjuntos de datos, 222 particiones, RMSE):

| Tier | Parámetros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia total (222 particiones) |
|---|---|---|---|---|
| micro | 3,67M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small upstream (referencia) | 28,5M | 0,859 | 12/13 | 272,8 s / 209,1 s |

El checkpoint zepto obtiene geo vs RF = 1,025 con la configuración estándar (6/13 victorias) y geo = 1,000 con la configuración recomendada de inferencia (8/13 victorias, 8 estimadores y contexto de 8192 filas). Protocolo: contexto limitado a 4096 filas (8192 en la receta recomendada de zepto), hasta 100 columnas por estimador y 4 estimadores (8 en la receta recomendada). La referencia RF corresponde a los valores por defecto de AutoGluon RandomForest sobre las mismas particiones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,18M de parámetros el peso del modelo es del orden de megabytes, por lo que la memoria dominante será la de los tensores de contexto (hasta 8192 filas × 100 columnas).
- GPU recomendadas: no se especifican; el modelo se ejecuta en CUDA si está disponible y en CPU en caso contrario, según el ejemplo de uso de la model card.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, dado el tamaño del modelo; los tiempos publicados se midieron en un único portátil con GPU.
- Opciones de despliegue: librería `kogumo` (instalable con `pip install kogumo`), con carga mediante `NanoKumoTabular.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 26,1 s de ajuste y 11,2 s de inferencia acumulados sobre 222 particiones en el benchmark (mediciones de reloj de pared en un único portátil con GPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (geo-RMSE vs RF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo zepto (este modelo) | 0,18M | 4096 filas (8192 recomendado) | 1,025 (1,000 recomendado) | Apache-2.0 | Hugging Face |
| Kogumo femto | 0,40M | 4096 filas | 1,017 | Apache-2.0 (según la familia) | Hugging Face |
| Kogumo nano | 2,22M | 4096 filas | 0,943 | Apache-2.0 (según la familia) | Hugging Face |
| Kumo-Small (NVIDIA, upstream) | 28,5M | 4096 filas | 0,859 | OpenMDW-1.1 (pesos upstream) | No redistribuido en este repo |

## Limitaciones y advertencias

- Solo regresión: no dispone de cabeza de clasificación.
- Preentrenado con tablas sintéticas iid de hasta 4096 filas y 32 columnas; la receta de inferencia permite hasta 100 columnas por estimador, pero los cambios de distribución agrupados o temporales quedan fuera del alcance declarado (coherente con las limitaciones de KumoTabular).
- La ventana de 8192 filas de la receta recomendada excede la longitud vista en preentrenamiento y constituye extrapolación, aunque se haya evaluado por separado.
- Un único seed de preentrenamiento por tier y tiempos medidos en un solo portátil con GPU, lo que limita la robustez estadística de las cifras de velocidad.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones mal calibradas fuera del dominio sintético de entrenamiento.
- Licencia Apache-2.0 para código y pesos, permisiva para uso comercial; el backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos y no redistribuye pesos upstream de KumoTabular (OpenMDW-1.1).
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se reporta como 0.0 GB, lo que puede indicar que los pesos no están publicados o que la metadata no está actualizada.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-zepto-tabular
- Repositorio de la librería kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): arXiv:2611.23001
