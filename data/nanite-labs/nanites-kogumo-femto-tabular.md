# Nanite-Labs/nanites-kogumo-femto-tabular

## Resumen

Nanites-kogumo-femto-tabular es un modelo fundacional tabular de escala nano (0,40M de parámetros) desarrollado por Nanite-Labs para tareas de regresión sobre datos tabulares. Deriva de la arquitectura KumoTabular de NVIDIA (arXiv:2611.23001) y aplica aprendizaje en contexto (ICL): un codificador de tabla comprime cada fila en un embedding y un transformer ICL predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en una sola pasada hacia delante y sin entrenamiento por dataset.

El modelo se ha preentrenado exclusivamente con tablas sintéticas generadas a partir de un prior de modelo causal estructural reducido (2-32 columnas), con aumentos de realismo y valores faltantes en la segunda etapa. Su relevancia radica en que ofrece inferencia de regresión por cuantiles sin ajuste específico por dataset con un coste computacional mínimo (26,5 s de ajuste y 11,9 s de inferencia acumulados sobre 222 splits de TabArena), lo que lo hace adecuado para entornos con recursos muy limitados o para prototipado rápido.

La arquitectura combina un encoder de tabla con atención de columnas y filas inducida, embeddings de celda con Fourier agrupado por grupos de 3 columnas, escalado de atención consciente de longitud (LogScale) y una cabeza de cuantiles de dos capas sobre un transformer ICL de 96 de ancho, 4 capas y 4 cabezas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de tabla (celda d32, 2 etapas intercaladas, inducing 32, F8, K3 readout) + transformer ICL (96 ancho x 4 capas x 4 cabezas) con atención de columnas/filas inducida y LogScale; cabeza de cuantiles de 2 capas |
| Parámetros totales | 0,40M (tier femto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto de hasta 4096 filas (protocolo de benchmark); <=100 columnas por estimador |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo tabular, no lingüístico) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | PyTorch (`model.pt` checkpoint de etapa 2, `stage1.pt` checkpoint de etapa 1) |

## Arquitectura y entrenamiento

El modelo sigue un diseño en dos bloques. Primero, un encoder de tabla con dimensión de celda 32 y dos etapas intercaladas que aplica atención de columnas y de filas inducida, con embeddings de celda basados en Fourier agrupado en grupos de 3 columnas y escalado de atención consciente de longitud (LogScale). Después, un transformer ICL de 96 de ancho, 4 capas y 4 cabezas que recibe las filas de contexto etiquetadas y las filas de consulta, y una cabeza de cuantiles de dos capas que produce 99 cuantiles (`q001`..`q099`, niveles 0,01..0,99). La predicción puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento se realizó con entrenamiento plano sobre el calendario compartido, sin destilación (la destilación desde un profesor solo se usó para el tier zepto). Se aplicaron dos etapas sobre extracciones frescas del prior: la etapa 1 con 512 filas, 40K pasos x 64 tablas y lr 3e-4 con decaimiento coseno; la etapa 2 con 256-4096 filas, 10K pasos, lr 4e-5 y aumentos de realismo activados. La función de pérdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por contexto, y se emplearon los optimizadores Muon y AdamW. El prior sintético cubre tablas de 2 a 32 columnas generadas mediante un modelo causal estructural reducido.

## Capacidades

- Regresión tabular con predicción por cuantiles: 99 cuantiles (niveles 0,01 a 0,99) por fila de consulta en una sola pasada.
- Aprendizaje en contexto (ICL): predice filas sin etiquetar a partir de filas de contexto etiquetadas, sin entrenamiento por dataset.
- Predicción puntual derivada de los cuantiles (media o mediana).
- Manejo de valores faltantes y aumentos de realismo aprendidos en la etapa 2 del preentrenamiento.
- Escalado a tablas de hasta 100 columnas por estimador y contexto de hasta 4096 filas.
- No dispone de cabeza de clasificación (solo regresión).
- No dispone de capacidades de generación de texto, código, visión, audio ni tool calling.

## Casos de uso

- Predicción de demanda o ventas en series tabulares agregadas: el modelo puede estimar la distribución completa del objetivo (99 cuantiles) a partir de un histórico etiquetado de hasta 4096 filas, lo que permite construir intervalos de predicción sin reentrenar por producto o región.
- Estimación de riesgo o scoring en entornos con pocos datos: al funcionar por ICL, basta con disponer de un conjunto de filas etiquetadas como contexto para obtener predicciones calibradas por cuantiles, útil en dominios donde no hay volumen para entrenar un modelo supervisado propio.
- Prototipado rápido de modelos tabulares en recursos muy limitados: con 0,40M de parámetros y tiempos de ajuste e inferencia de decenas de segundos en 222 splits, es adecuado para validar pipelines de features antes de invertir en modelos mayores.
- Sistemas de decisión con aversión al riesgo: los 99 cuantiles permiten calcular valores en riesgo (VaR) o escenarios pesimistas/optimistas directamente desde la salida del modelo, sin suponer normalidad en la distribución del objetivo.
- Rellenado y análisis exploratorio de tablas sintéticas o simuladas: al haberse preentrenado sobre tablas sintéticas con faltantes, puede emplearse para evaluar la sensibilidad de un pipeline a datos incompletos antes de pasar a datos reales.
- Evaluación comparativa de baselines tabulares: sirve como referencia de bajo coste frente a RandomForest o modelos tabulares mayores en experimentos de TabArena u otros conjuntos de regresión, gracias a su protocolo reproducible de 4 estimadores y contexto acotado.
- Inferencia en dispositivos sin GPU dedicada: el tamaño reducido permite ejecutar el modelo en CPU o en GPU de portátil, lo que facilita su integración en entornos de desarrollo y en validaciones locales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el subconjunto de regresión de TabArena (13 datasets, 222 splits, métrica RMSE):

| Tier | Parámetros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia total (222 splits) |
|---|---|---|---|---|
| micro | 3,67M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto (este checkpoint) | 0,40M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small upstream (referencia) | 28,5M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Protocolo: contexto limitado a 4096 filas (zepto recomienda 8192), <=100 columnas por estimador, 4 estimadores (zepto recomienda 8). RF corresponde a los valores por defecto de AutoGluon RandomForest sobre los mismos splits. El checkpoint femto queda ligeramente por debajo del geo-mean de RandomForest por defecto (1,017) y la curva de degradación se acelera respecto a pico (relación femto/pico = 1,044).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,40M de parámetros el peso en fp32 ocupa aproximadamente 1,6 MB, por lo que la VRAM vendrá dominada por las activaciones del contexto (hasta 4096 filas x 100 columnas).
- GPU recomendadas: no se especifican modelos concretos; el autor reporta mediciones en una GPU de portátil ("single-laptop-GPU wall-clocks").
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido del modelo y los tiempos reportados; también se ejecuta en CPU (el ejemplo de uso selecciona CUDA si está disponible y, si no, CPU).
- Opciones de despliegue: librería `kogumo` (instalable con `pip install kogumo`), con `NanoKumoTabular.from_pretrained` sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,5 s de ajuste y 11,9 s de inferencia acumulados sobre 222 splits en el protocolo de benchmark; no se reportan latencias por consulta ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Geo-RMSE vs RF | Victorias vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kogumo femto (este) | 0,40M | 4096 filas, <=100 cols/estimador | 1,017 | 7/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo pico | 0,72M | 4096 filas, <=100 cols/estimador | 0,974 | 8/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo nano | 2,22M | 4096 filas, <=100 cols/estimador | 0,943 | 10/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kumo-Small (upstream NVIDIA) | 28,5M | No disponible | 0,859 | 12/13 | OpenMDW-1.1 | No redistribuido en este repo |
| RandomForest-default (AutoGluon) | No aplica | No aplica | 1,000 (referencia) | — | No aplica | AutoGluon |

La comparativa se limita a los tiers de la misma familia Kogumo y a la referencia upstream, ya que la model card no incluye otros modelos tabulares fundacionales.

## Limitaciones y advertencias

- Solo regresión: no dispone de cabeza de clasificación.
- Preentrenado sobre tablas sintéticas iid de hasta 4096 filas y 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribución agrupados o temporales quedan fuera del alcance del modelo, en línea con las limitaciones declaradas de KumoTabular upstream.
- Un único seed de preentrenamiento por tier, por lo que la variabilidad entre ejecuciones no está caracterizada.
- Los tiempos reportados son mediciones en una GPU de portátil, no comparables directamente con entornos de servidor.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de extrapolación incorrecta fuera del rango de tablas sintéticas visto en preentrenamiento.
- Licencia Apache-2.0 para código y pesos, con avisos de NVIDIA structured-data-models retenidos; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0,0 GB, lo que sugiere que los pesos pueden no estar publicados o son de tamaño despreciable; conviene verificar la disponibilidad real de `model.pt` antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-femto-tabular
- Repositorio de la librería kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia KumoTabular: arXiv:2611.23001
- Backbone de NVIDIA structured-data-models: no disponible como enlace en la información proporcionada
