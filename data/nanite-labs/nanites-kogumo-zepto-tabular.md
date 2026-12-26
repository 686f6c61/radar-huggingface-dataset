# Nanite-Labs/nanites-kogumo-zepto-tabular

## Resumen

Kogumo zepto es un modelo fundacional tabular de escala nano (0,18 M de parámetros) desarrollado por Nanite-Labs para regresión sobre datos tabulares. Deriva de KumoTabular de NVIDIA (arXiv:2611.23001) y aplica aprendizaje en contexto: un codificador de tabla comprime cada fila en un embedding y un transformer ICL predice 99 cuantiles (`q001`..`q099`, niveles 0,01..0,99) del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en una sola pasada y sin entrenamiento por conjunto de datos.

El modelo se ha preentrenado exclusivamente con tablas sintéticas generadas a partir de un prior de modelos estructurales-causales reducido (2-32 columnas), con aumentos de realismo y valores ausentes en la segunda etapa. Se ha destilado a partir de un profesor de la gama nano y se distribuye con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que ofrece un enfoque de predicción tabular sin ajuste por conjunto de datos con huella mínima (0,18 M de parámetros, repo de 0,0 GB), lo que lo hace viable en CPU o GPU de consumo para prototipado rápido y pipelines ligeros, a cambio de una precisión cercana pero ligeramente inferior a la de un RandomForest por defecto (geo-RMSE 1,025× RF en la configuración de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de aprendizaje en contexto (ICL) con codificador de tabla intercalado: celda d32, 2 etapas de codificador (inducing 16, F6, K2 readout) con atención de columna inducida y atención de fila intercaladas; transformer ICL de 64 de ancho × 3 capas × 4 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas); escalado de atención consciente de longitud (LogScale); cabeza de cuantiles de dos capas |
| Parametros totales | 178.939 (≈0,18 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Preentrenamiento hasta 4096 filas; inferencia recomendada con tope de 8192 filas (extrapolación); tope de 100 columnas por estimador |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo numérico tabular, no lingüístico) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `model.pt` (checkpoint PyTorch etapa 2), `model.safetensors` (espejo exacto float32 con todas las claves y metadatos), `stage1.pt` (checkpoint etapa 1) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de tabla con un transformer de aprendizaje en contexto. El codificador procesa cada fila con celdas de dimensión 32 y dos etapas intercaladas de atención de columna inducida y atención de fila, con embeddings de celda basados en Fourier agrupado en bloques de 3 columnas. El transformer ICL (64 de ancho, 3 capas, 4 cabezas) recibe las filas de contexto etiquetadas y las filas de consulta sin etiquetar, y una cabeza de cuantiles de dos capas produce 99 cuantiles. La predicción puntual se obtiene como media o mediana de los cuantiles. El escalado de atención LogScale (proporcional a log n) y la ausencia de embeddings posicionales de fila permiten extrapolar a contextos mayores que los vistos en preentrenamiento.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintético: etapa 1 con 512 filas, 40.000 pasos × 64 tablas y lr 3e-4 con decaimiento coseno; etapa 2 con 256-4096 filas, 10.000 pasos, lr 4e-5 y aumentos de realismo activados. La pérdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por el contexto, optimizada con Muon + AdamW. El checkpoint zepto se destiló de un profesor congelado de gama nano con pérdida pinball-99 + 1,0 × MSE entre cuantiles del estudiante y del profesor; frente a una extrapolación por reducción simple (≈1,07× RF), la destilación mejora el resultado a 1,025× RF.

## Capacidades

- Regresión tabular en contexto: predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas etiquetadas de contexto, sin entrenamiento por conjunto de datos.
- Predicción puntual derivada de los cuantiles (media o mediana) y estimación de incertidumbre mediante la distribución de cuantiles.
- Inferencia en una sola pasada del modelo (`model.eval()` con `torch.inference_mode()`).
- Soporte de múltiples estimadores por llamada (`num_estimators`, recomendado 8) para promediar predicciones.
- Manejo de valores ausentes y aumentos de realismo aprendidos en la etapa 2 de preentrenamiento.
- Extrapolación de contexto más allá de 4096 filas gracias a LogScale y a la ausencia de embeddings posicionales de fila (hasta 8192 filas recomendadas y 16384 evaluadas).
- No soporta clasificación (solo regresión), tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Predicción de demanda y series tabulares agregadas: el modelo puede estimar cuantiles de demanda por producto o región usando filas históricas como contexto, aprovechando la ventana de hasta 8192 filas para capturar estacionalidad y obtener intervalos de confianza directamente de los 99 cuantiles.
- Valoración inmobiliaria o de activos: con un conjunto pequeño de transacciones etiquetadas como contexto, se obtienen predicciones puntuales y rangos de precio sin reentrenar, útil para exploraciones rápidas donde no se justifica ajustar un modelo por conjunto de datos.
- Modelado de riesgo y scoring crediticio en prototipos: la salida de 99 cuantiles permite construir intervalos de pérdida esperada y escenarios adversos; su tamaño de 0,18 M permite ejecutarlo en CPU dentro de un servicio ligero.
- Rellenado de datos faltantes y análisis exploratorio: al condicionar sobre filas completas de contexto, el modelo puede predecir el valor de una columna ausente en filas nuevas, facilitando la imputación en pipelines de ciencia de datos.
- Ajuste de precios y elasticidad en comercio electrónico: usando registros de transacciones como contexto, se estiman distribuciones de precio o conversión para nuevas combinaciones de atributos, con la ventaja de no requerir un ciclo de entrenamiento por campaña.
- Evaluación rápida de conjuntos tabulares en investigación: al ser un modelo fundacional sin ajuste, sirve como línea base instantánea para comparar contra RandomForest o modelos específicos en experimentos con muchas tablas pequeñas (hasta 4096 filas y 32 columnas dentro de la distribución de preentrenamiento).
- Integración en pipelines de CI/CD de modelos tabulares: su huella mínima (repo de 0,0 GB, decenas de segundos de ajuste/inferencia total en 222 splits) permite incluirlo en pruebas automáticas de regresión de rendimiento sin aprovisionar GPU dedicada.

## Benchmarks y rendimiento

Subconjunto de regresión de TabArena (13 conjuntos de datos, 222 splits, RMSE; RF = RandomForest por defecto de AutoGluon con los mismos splits):

| Gama | Parametros | Geo-RMSE vs RF | Victorias vs RF | Ajuste / inferencia totales (222 splits) |
|---|---|---|---|---|
| micro | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Ablación de contexto y número de estimadores para zepto (222 splits):

| Configuracion | Geo vs RF | Victorias vs RF | Ajuste | Inferencia | Total |
|---|---:|---:|---:|---:|---:|
| e4, ctx 4096 (configuración principal) | 1,025 | 6/13 | 26,1 s | 11,2 s | 37,4 s |
| e8, ctx 4096 | 1,018 | 6/13 | 34,5 s | 19,5 s | 53,9 s |
| e8, ctx 8192 (recomendada) | 1,000 | 8/13 | 41,7 s | 20,4 s | 62,1 s |
| e8, ctx 16384 | 0,991 | 8/13 | 55,1 s | 22,6 s | 77,6 s |

Pasar de contexto 4096 a 16384 con 8 estimadores reduce el geo-RMSE un 2,65 % y cambia el resultado de dos conjuntos (por ejemplo, `wine_quality` mejora un 1,1 % al pasar de 4k a 8k), a costa de 1,60× tiempo de ajuste y 1,44× tiempo total frente a e8/ctx 4096. Las tablas de ≤4096 filas no cambian (0,00 %). Los tiempos son relojes de pared de un único portátil con GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 178.939 parámetros en float32 el peso ocupa menos de 1 MB, por lo que el consumo dominante es el de las activaciones dependientes de la longitud de contexto (hasta 8192 filas) y del número de estimadores.
- GPU recomendadas: no se especifican modelos concretos; el modelo se ejecuta tanto en CPU como en GPU (`cuda` si está disponible). Por su tamaño cabe en cualquier GPU de consumo (por ejemplo, RTX 4090) y previsiblemente en GPUs de gama media o integradas.
- Cabe en GPU de consumo: sí, con gran margen; también en CPU.
- Opciones de despliegue: paquete `kogumo` (`NanoKumoTabular.from_pretrained`), PyTorch con `torch.inference_mode()`, y el paquete auxiliar `sdm` (`sdm.TableTensors`) para preparar la entrada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular de este tipo).
- Latencia y throughput: en la configuración principal (4 estimadores, contexto 4096), 26,1 s de ajuste y 11,2 s de inferencia acumulados en 222 splits; en la configuración recomendada (8 estimadores, contexto 8192), 41,7 s y 20,4 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Geo-RMSE vs RF | Victorias vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kogumo zepto (este) | 0,18 M | Preentrenamiento 4096 filas; recomendado 8192; evaluación 16384 | 1,025 (1,000 en config. recomendada) | 6/13 (8/13 en config. recomendada) | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo femto | 0,40 M | no disponible | 1,017 | 7/13 | no disponible | misma familia (Nanite-Labs) |
| Kogumo pico | 0,72 M | no disponible | 0,974 | 8/13 | no disponible | misma familia (Nanite-Labs) |
| Kogumo nano | 2,22 M | no disponible | 0,943 | 10/13 | no disponible | misma familia (Nanite-Labs) |
| Kogumo micro | 3,67 M | no disponible | 0,942 | 10/13 | no disponible | misma familia (Nanite-Labs) |
| Kumo-Small (upstream NVIDIA) | 28,5 M | no disponible (tope de protocolo 4096 filas) | 0,859 | 12/13 | OpenMDW-1.1 (según la model card) | upstream KumoTabular |
| RandomForest por defecto (AutoGluon) | no disponible | no aplica | 1,000 (referencia) | — | no disponible | línea base del benchmark |

## Limitaciones y advertencias

- Solo regresión: no dispone de cabeza de clasificación; las tareas de clasificación tabular quedan fuera de su alcance.
- Rendimiento ligeramente inferior a RandomForest en la configuración principal (geo-RMSE 1,025× RF, 6/13 victorias); solo alcanza paridad (1,000× RF, 8/13 victorias) en la configuración recomendada de 8 estimadores con contexto 8192.
- Preentrenado con tablas sintéticas i.i.d. de hasta 4096 filas y 32 columnas; la receta de inferencia admite hasta 100 columnas por estimador, pero el comportamiento más allá de la distribución de entrenamiento (más filas, más columnas, desplazamientos de distribución agrupados o temporales) queda fuera de alcance, en línea con las limitaciones declaradas de KumoTabular upstream.
- La ventana recomendada de 8192 filas es extrapolación respecto al preentrenamiento (que termina en 4096) y tiene coste mayor de tiempo y memoria; el uso de contextos de 16384 filas está evaluado pero no es la configuración recomendada.
- Un solo semilla de preentrenamiento por gama; los tiempos reportados son de un único portátil con GPU, no mediciones reproducidas en infraestructura variada.
- La evaluación se limita a 13 conjuntos de datos y 222 splits del subconjunto de regresión de TabArena, con 4 u 8 estimadores y contexto acotado; no hay datos publicados sobre otros benchmarks (MMLU, HumanEval, GSM8K no aplican a un modelo tabular).
- La destilación introduce dependencia del profesor de gama nano para igualar su comportamiento; los cuantiles del estudiante pueden no estar tan bien calibrados como los del profesor.
- Licencia Apache-2.0 sin restricciones comerciales conocidas; el código de backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos, y los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen.
- No hay idiomas, tool calling, capacidades de agente ni módulos multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-zepto-tabular
- Repositorio del paquete `kogumo`: https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): arXiv:2611.23001
- Backbone de NVIDIA structured-data-models: no disponible en la información proporcionada (citado como base Apache-2.0 con avisos retenidos)
- Dataset de preentrenamiento: sintético (no disponible URL)
