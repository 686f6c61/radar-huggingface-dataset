# Nanite-Labs/kogumo-femto-tabular

## Resumen

Kogumo femto es un modelo fundacional tabular de escala nano (0,40M de parámetros) para regresión, desarrollado por Nanite-Labs como versión reducida de KumoTabular de NVIDIA (arXiv:2611.23001). Un codificador de tablas comprime cada fila en un embedding y un transformer de aprendizaje en contexto (ICL) predice 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99) del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en un único pase hacia delante y sin entrenamiento por conjunto de datos.

El modelo se preentrenó exclusivamente con tablas sintéticas generadas a partir de un prior de modelo causal estructural reducido (2-32 columnas, con aumentaciones de realismo y valores faltantes en la segunda etapa). Es relevante porque demuestra que un modelo de 0,40M de parámetros puede acercarse al rendimiento de un RandomForest por defecto en la subconjunto de regresión de TabArena (geo-RMSE 1,017 frente a RF, 7/13 victorias) con tiempos de ajuste e inferencia muy bajos (26,5 s / 11,9 s totales en 222 particiones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de tablas con atención intercalada de columnas y filas (inducing 32, F8, K3 readout) + transformer ICL de 96 de ancho x 4 capas x 4 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas); escalado de atención sensible a longitud (LogScale); cabeza de cuantiles de dos capas |
| Parametros totales | 0,40M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto (receta de inferencia); tablas de preentrenamiento de hasta 4096 filas y 32 columnas; límite de 100 columnas por estimador en inferencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico tabular, sin procesamiento de lenguaje natural) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | PyTorch (`model.pt` checkpoint de etapa 2, `stage1.pt` checkpoint de etapa 1) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de tablas y un transformer de aprendizaje en contexto. El codificador usa embeddings de celda con Fourier agrupado (grupos de 3 columnas), dos etapas de codificador intercaladas con atención inducida de columnas y filas (inducing 32, F8, K3 readout) y escalado de atención LogScale sensible a la longitud. La salida alimenta un transformer ICL de 96 de ancho, 4 capas y 4 cabezas, con una cabeza de cuantiles de dos capas que produce 99 cuantiles; la predicción puntual es la media o mediana sobre los cuantiles.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintético: etapa 1 con 512 filas, 40K pasos x 64 tablas, lr 3e-4 con decaimiento coseno; etapa 2 con 256-4096 filas, 10K pasos, lr 4e-5 y aumentaciones de realismo activadas. La pérdida es pinball promediada sobre los 99 cuantiles en objetivos estandarizados por contexto, con optimizadores Muon y AdamW. El modelo se entrenó de forma independiente desde cero sobre datos sintéticos, sin redistribuir pesos de KumoTabular; el código del backbone deriva de NVIDIA structured-data-models (Apache-2.0).

## Capacidades

- Regresión tabular con predicción de 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99) en unidades originales del objetivo.
- Aprendizaje en contexto: predice filas sin etiquetar a partir de filas de contexto etiquetadas en un único pase hacia delante, sin entrenamiento por conjunto de datos.
- Predicción puntual derivada como media o mediana sobre los cuantiles.
- Soporte de múltiples estimadores (`num_estimators`, 4 en el protocolo de benchmark).
- Manejo de tablas con valores faltantes (aumentaciones de missingness en etapa 2).
- Soporte de hasta 4096 filas de contexto y hasta 100 columnas por estimador en la receta de inferencia.
- No dispone de cabeza de clasificación; no hay capacidades de texto, visión, audio, tool calling ni agentes.

## Casos de uso

- Predicción de demanda y series de negocio: el modelo puede estimar cuantiles de demanda para filas nuevas usando filas históricas etiquetadas como contexto, lo que permite obtener intervalos de predicción (no solo un punto) sin reentrenar por producto o región.
- Estimación de precios o valoraciones: con un conjunto de contexto de hasta 4096 filas etiquetadas, se pueden predecir cuantiles de precio para inmuebles, vehículos o activos, útil para fijar rangos de oferta y detectar valores atípicos.
- Evaluación de riesgo crediticio o siniestralidad: la salida de 99 cuantiles permite construir distribuciones condicionales del objetivo y derivar medidas de riesgo (percentiles altos) en un único pase, sin ajuste específico por cartera.
- Prototipado rápido en entornos con pocos recursos: al ser un modelo de 0,40M de parámetros con tiempos de ajuste e inferencia de 26,5 s y 11,9 s en 222 particiones, es adecuado para experimentación en portátiles con GPU de consumo o incluso CPU.
- Automatización de pipelines de análisis tabular: puede integrarse como estimador dentro de flujos de AutoML o validación cruzada, sustituyendo o complementando a RandomForest en tareas de regresión donde se requieran intervalos de confianza.
- Detección de anomalías en datos tabulares: comparar el valor observado de una fila con los cuantiles predichos por el modelo permite marcar observaciones fuera de rango esperado sin entrenamiento supervisado adicional.
- Educación e investigación en modelos fundacionales tabulares: su tamaño reducido y su entrenamiento exclusivamente sintético lo hacen útil para estudiar el comportamiento del aprendizaje en contexto en tablas y reproducir experimentos con bajo coste computacional.

## Benchmarks y rendimiento

Subconjunto de regresión de TabArena (13 conjuntos de datos, 222 particiones, RMSE):

| Tier | Parámetros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia total (222 particiones) |
|---|---|---|---|---|
| micro | 3,67M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto (este checkpoint) | 0,40M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small upstream (referencia) | 28,5M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Protocolo: contexto limitado a 4096 filas (zepto recomienda 8192), hasta 100 columnas por estimador, 4 estimadores (zepto recomienda 8). RF corresponde a los valores por defecto de AutoGluon RandomForest sobre las mismas particiones. El checkpoint femto queda ligeramente por debajo del geo-mean de RandomForest por defecto; la curva de rendimiento se acelera al pasar de femto a pico (ratio femto/pico = 1,044).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB para los pesos (0,40M de parámetros) más el coste de memoria del contexto (hasta 4096 filas x 100 columnas); no se han publicado cifras exactas de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, con margen amplio; también es viable en CPU (el código de ejemplo selecciona `cuda` si está disponible y `cpu` en caso contrario).
- Opciones de despliegue: librería `kogumo` (instalable con `pip install kogumo`), con `NanoKumoTabular.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 26,5 s de ajuste y 11,9 s de inferencia totales sobre 222 particiones en un único portátil con GPU (mediciones wall-clock del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Geo-RMSE vs RF (TabArena regresión) | Victorias vs RF | Licencia |
|---|---|---|---|---|---|
| Kogumo femto (este) | 0,40M | 4096 filas | 1,017 | 7/13 | Apache-2.0 |
| Kogumo pico | 0,72M | 4096 filas | 0,974 | 8/13 | Apache-2.0 |
| Kogumo nano | 2,22M | 4096 filas | 0,943 | 10/13 | Apache-2.0 |
| Kogumo micro | 3,67M | 4096 filas | 0,942 | 10/13 | Apache-2.0 |
| Kumo-Small (upstream) | 28,5M | no disponible | 0,859 | 12/13 | OpenMDW-1.1 (pesos upstream) |
| AutoGluon RandomForest (referencia) | no aplica | no aplica | 1,000 (línea base) | — | Apache-2.0 (AutoGluon) |

Dentro de la familia Kogumo, femto es el segundo tier más pequeño: sacrifica algo de precisión frente a pico, nano y micro a cambio de menores tiempos de ajuste e inferencia. Frente a Kumo-Small upstream, la diferencia de rendimiento es notable (1,017 frente a 0,859) pero con un coste computacional aproximadamente diez veces menor en ajuste e inferencia.

## Limitaciones y advertencias

- Solo regresión (99 cuantiles); no dispone de cabeza de clasificación.
- Preentrenado con tablas sintéticas iid de hasta 4096 filas y 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribución agrupados o temporales quedan fuera del alcance del modelo, en línea con las limitaciones declaradas de KumoTabular upstream.
- Un único seed de preentrenamiento por tier; los tiempos publicados son mediciones wall-clock de un único portátil con GPU, no mediciones controladas de throughput.
- Riesgo de menor precisión que RandomForest por defecto en el geo-mean (1,017), aunque gana en 7 de 13 conjuntos.
- Licencia Apache-2.0 para código y pesos, lo que permite uso comercial; el backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos.
- No se han publicado datos sobre sesgos, alucinación o comportamiento fuera de las condiciones de preentrenamiento; al ser un modelo numérico tabular, no aplican riesgos de generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/kogumo-femto-tabular
- Repositorio de la librería kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): arXiv:2611.23001
