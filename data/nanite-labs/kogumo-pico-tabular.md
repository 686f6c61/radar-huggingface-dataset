# Nanite-Labs/kogumo-pico-tabular

## Resumen

Kogumo pico es un modelo fundacional tabular de escala nano (0,72 M de parametros) especializado en regresion, desarrollado por Nanite-Labs como version reducida de NVIDIA KumoTabular (arXiv:2611.23001). Su proposito es predecir la distribucion del target de filas sin etiquetar a partir de filas de contexto etiquetadas, en un unico forward pass y sin entrenamiento por dataset: un encoder de tabla comprime cada fila en un embedding y un transformer de aprendizaje en contexto (ICL) devuelve 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99).

El modelo se ha preentrenado exclusivamente con tablas sinteticas generadas por un prior estructural-causal reducido, con entre 2 y 32 columnas y aumentos de realismo y valores faltantes en la segunda etapa. La prediccion puntual se obtiene como media o mediana de los cuantiles. Su relevancia radica en que ofrece inferencia tabular sin ajuste por dataset con un coste computacional minimo (0,72 M de parametros, 32,4 s de ajuste y 17,7 s de inferencia acumulados en 222 splits de TabArena), lo que permite ejecutarlo en CPU o en GPU de consumo.

La libreria asociada es `kogumo`, el formato de pesos es `model.pt` (checkpoint de etapa 2) y `stage1.pt` (checkpoint de etapa 1), y la licencia es Apache-2.0 tanto para codigo como para pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de tabla con atencion de columnas y filas inducida (celda d48, 2 etapas intercaladas, inducing 48, F12, K2 readout) + transformer ICL de 128 de ancho, 4 capas y 4 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas); atencion con escalado LogScale; cabeza de cuantiles de dos capas |
| Parametros totales | 0,72 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto de hasta 4096 filas en el protocolo de evaluacion (hasta 8192 filas recomendado para la variante zepto); hasta 100 columnas por estimador |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo tabular numerico, no linguistico) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `model.pt` (checkpoint de etapa 2) y `stage1.pt` (etapa 1), cargados con `kogumo.NanoKumoTabular.from_pretrained` |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de tabla y un transformer de aprendizaje en contexto. El encoder procesa cada fila con embeddings de celda basados en Fourier agrupado (grupos de 3 columnas) y dos etapas intercaladas de atencion de columnas y de filas inducida (inducing 48, F12, K2 readout), con escalado de atencion sensible a la longitud (LogScale). La salida alimenta un transformer ICL de 128 de ancho, 4 capas y 4 cabezas que predice 99 cuantiles mediante una cabeza de dos capas. La prediccion puntual es la media o la mediana de los cuantiles.

El preentrenamiento se realizo en dos etapas sobre extracciones frescas del prior sintetico. La etapa 1 uso 512 filas, 40 000 pasos con 64 tablas por paso y learning rate 3e-4 con decaimiento coseno. La etapa 2 uso entre 256 y 4096 filas, 10 000 pasos, learning rate 4e-5 y aumentos de realismo activados. La funcion de perdida es el pinball promediado sobre los 99 cuantiles con targets estandarizados por el contexto, y se emplearon los optimizadores Muon y AdamW. El entrenamiento se hizo desde cero sobre datos sinteticos, sin redistribuir los pesos originales de KumoTabular (OpenMDW-1.1); el codigo del backbone deriva de NVIDIA structured-data-models (Apache-2.0) conservando los avisos.

## Capacidades

- Regresion tabular en contexto: predice 99 cuantiles del target para filas sin etiquetar a partir de filas de contexto etiquetadas, en un unico forward pass y sin entrenamiento por dataset.
- Prediccion puntual derivada de los cuantiles (media o mediana).
- Aprendizaje en contexto (ICL) con contexto de hasta 4096 filas y hasta 100 columnas por estimador.
- Soporte de multiples estimadores por inferencia (`num_estimators`), con 4 estimadores en el protocolo de evaluacion.
- Manejo de valores faltantes y aumentos de realismo incorporados durante el preentrenamiento.
- No dispone de cabeza de clasificacion; solo regresion.
- No se documentan capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Prediccion de demanda y series de negocio: el modelo puede estimar la distribucion completa de una variable objetivo (por ejemplo, ventas o consumo) a partir de un contexto de filas historicas etiquetadas, devolviendo 99 cuantiles utiles para planificacion con intervalos de incertidumbre.
- Estimacion de precios o valoraciones: con un contexto de transacciones etiquetadas, se obtienen cuantiles del precio para nuevas filas, lo que permite fijar rangos de valoracion y detectar valores atipicos mediante los cuantiles extremos.
- Analisis de riesgo y scoring continuo: la salida de 99 cuantiles permite calcular probabilidades de superar umbrales (por ejemplo, impago o siniestro) sin necesidad de reentrenar el modelo para cada cartera.
- Prototipado rapido en ciencia de datos: al no requerir ajuste por dataset, sirve para obtener una linea base de regresion en segundos (32,4 s de ajuste y 17,7 s de inferencia acumulados en 222 splits) antes de entrenar modelos especificos como Random Forest o gradient boosting.
- Inferencia en entornos con recursos limitados: con 0,72 M de parametros y ejecucion en CPU o GPU de consumo, es adecuado para pipelines embebidos, notebooks o servicios donde no hay GPU dedicada.
- Evaluacion de incertidumbre en tablas medicas o experimentales: los cuantiles permiten cuantificar la dispersion de una medicion predicha a partir de cohortes etiquetadas, siempre que los datos no presenten desplazamientos temporales o agrupados.
- Filtrado y priorizacion en pipelines de datos: la prediccion cuantilica puede usarse para ordenar filas por probabilidad de un evento y priorizar su revision manual.

## Benchmarks y rendimiento

Resultados en el subconjunto de regresion de TabArena (13 datasets, 222 splits, metrica RMSE). RF = Random Forest por defecto de AutoGluon con los mismos splits.

| Tier | Parametros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia totales (222 splits) |
|---|---|---|---|---|
| micro | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico (este checkpoint) | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small upstream (referencia) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Protocolo: contexto limitado a 4096 filas (8192 recomendado para zepto), hasta 100 columnas por estimador y 4 estimadores (8 recomendados para zepto). El ratio geo pico/nano es 1,032, el primer tier con una degradacion medible frente a nano.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,72 M de parametros el peso del modelo es de unos pocos megabytes, por lo que la memoria dominante sera la del contexto tabular (hasta 4096 filas y 100 columnas por estimador).
- GPU recomendadas: no se especifican; el codigo selecciona CUDA si esta disponible y CPU en caso contrario.
- Cabe en GPU de consumo: si, y tambien en CPU; los tiempos publicados son mediciones en un unico portatil con GPU.
- Opciones de despliegue: libreria `kogumo` (instalable con `pip install kogumo`), con carga mediante `NanoKumoTabular.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32,4 s de ajuste y 17,7 s de inferencia acumulados sobre 222 splits en el protocolo de TabArena; no se publican cifras por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Geo-RMSE vs RF | Victorias vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kogumo pico | 0,72 M | 4096 filas, 100 columnas/estimador | 0,974 | 8/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo nano | 2,22 M | 4096 filas, 100 columnas/estimador | 0,943 | 10/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo micro | 3,67 M | 4096 filas, 100 columnas/estimador | 0,942 | 10/13 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kumo-Small upstream | 28,5 M | No disponible | 0,859 | 12/13 | OpenMDW-1.1 | NVIDIA (upstream) |
| Random Forest (AutoGluon) | No aplica | No aplica | 1,000 (referencia) | — | No disponible | AutoGluon |

## Limitaciones y advertencias

- Solo regresion: no dispone de cabeza de clasificacion.
- Preentrenado con tablas sinteticas iid de hasta 4096 filas y 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los desplazamientos de distribucion agrupados o temporales quedan fuera del alcance del modelo, en linea con las limitaciones declaradas de KumoTabular upstream.
- Un unico seed de preentrenamiento por tier, por lo que la variabilidad entre ejecuciones no esta caracterizada.
- Los tiempos publicados son mediciones de reloj de un unico portatil con GPU y no deben extrapolarse a otros entornos.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo numerico, el riesgo principal es la extrapolacion fuera del dominio sintetico de preentrenamiento.
- Licencia Apache-2.0 para codigo y pesos, permisiva para uso comercial; el backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos conservados y no redistribuye pesos de KumoTabular (OpenMDW-1.1).
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB, lo que sugiere que los pesos pueden no estar publicados o ser de muy pequeno tamano; conviene verificar la disponibilidad de `model.pt` antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/kogumo-pico-tabular
- Repositorio de la libreria kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): arXiv:2611.23001
- Backbone upstream (NVIDIA structured-data-models): no disponible como enlace en la informacion proporcionada
