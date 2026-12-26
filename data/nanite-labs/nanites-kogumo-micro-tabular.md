# Nanite-Labs/nanites-kogumo-micro-tabular

## Resumen

Kogumo micro es un modelo fundacional tabular de escala nano (3,67 millones de parametros) especializado en regresion, desarrollado por Nanite-Labs y derivado del modelo KumoTabular de NVIDIA (arXiv:2611.23001). Su proposito es resolver tareas de regresion sobre datos tabulares sin necesidad de entrenamiento por dataset: un codificador de tabla comprime cada fila en un embedding y un transformer de aprendizaje en contexto (ICL) predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en una sola pasada hacia delante.

El modelo se ha preentrenado exclusivamente con tablas sinteticas generadas por un prior de modelo causal estructural reducido (2 a 32 columnas), con aumentos de realismo y valores faltantes en la segunda etapa. Su relevancia actual radica en que ofrece un enfoque de inferencia en contexto para regresion tabular con un coste computacional minimo (0,72 a 3,67 millones de parametros segun la variante), compitiendo con lineas base clasicas como Random Forest en el subconjunto de regresion de TabArena (13 datasets, 222 particiones), donde logra una geo-RMSE relativa de 0,942 frente a RF por defecto y gana en 10 de 13 datasets.

La arquitectura combina un codificador de tabla con embeddings de celda basados en Fourier agrupado y atencion alternada de columnas y filas, con un transformer ICL de 256 dimensiones, 6 capas y 8 cabezas de atencion, mas una cabeza de cuantiles de dos capas. La licencia es Apache-2.0 para codigo y pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de aprendizaje en contexto (ICL) con codificador de tabla: embeddings de celda d64 mediante Fourier agrupado (grupos de 3 columnas), 3 etapas de codificador intercaladas (inducing 64, F16, K4 readout) con atencion inducida de columnas y filas, escalado de atencion dependiente de longitud (LogScale), transformer ICL 256 x 6 capas x 8 cabezas y cabeza de cuantiles de dos capas |
| Parametros totales | 3.668.331 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 filas en preentrenamiento; extrapolacion experimental hasta 16384 filas; limite de 100 columnas por estimador en la receta de inferencia |
| Tipos de cuantizacion | no disponible (pesos distribuidos en float32; safetensors y checkpoint PyTorch) |
| Idiomas soportados | no disponible (modelo tabular, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | model.pt (checkpoint de etapa 2), model.safetensors (espejo exacto en float32 con todas las claves y metadatos), stage1.pt (checkpoint de etapa 1) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos bloques. Primero, un codificador de tabla que transforma cada fila en un embedding: usa embeddings de celda de dimension 64 con caracteristicas de Fourier agrupadas en grupos de 3 columnas y tres etapas intercaladas de atencion inducida de columnas y filas (inducing 64, F16 y K4 readout). Despues, un transformer ICL de 256 dimensiones, 6 capas y 8 cabezas que, a partir de las filas de contexto etiquetadas, predice 99 cuantiles (`q001` a `q099`, niveles 0,01 a 0,99) del objetivo para las filas de consulta. La prediccion puntual se obtiene como media o mediana de los cuantiles. El escalado de atencion LogScale, proporcional a log n, junto con la ausencia de embeddings posicionales de fila, permite extender la longitud de contexto mas alla de las 4096 filas vistas en entrenamiento.

El preentrenamiento consta de dos etapas sobre extracciones frescas de un prior de modelo causal estructural reducido (2 a 32 columnas), unicamente con datos sinteticos. La etapa 1 usa 512 filas, 40.000 pasos por 64 tablas y tasa de aprendizaje 3e-4 con decaimiento coseno. La etapa 2 usa entre 256 y 4096 filas, 10.000 pasos, tasa de aprendizaje 4e-5 y aumentos de realismo activados. La funcion de perdida es la pinball promediada sobre los 99 cuantiles, aplicada sobre objetivos estandarizados por el contexto, y se optimiza con Muon y AdamW.

## Capacidades

- Regresion tabular con prediccion de 99 cuantiles (niveles 0,01 a 0,99), lo que permite obtener tanto predicciones puntuales (media o mediana) como intervalos de incertidumbre calibrados.
- Aprendizaje en contexto: predice sobre filas sin etiquetar usando filas de contexto etiquetadas en una sola pasada, sin entrenamiento ni ajuste fino por dataset.
- Soporte de estimadores multiples (`num_estimators`) para promediar predicciones y reducir varianza.
- Extrapolacion de contexto por encima de 4096 filas gracias al escalado LogScale y a la ausencia de embeddings posicionales de fila.
- Manejo de valores faltantes y aumentos de realismo incorporados en la segunda etapa de preentrenamiento.
- No dispone de cabeza de clasificacion, generacion de texto, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de precios o demanda en negocio: el modelo puede estimar el valor esperado y los intervalos de confianza (cuantiles 0,01 a 0,99) de una variable objetivo a partir de un historico etiquetado de menos de 4096 filas, sin entrenar un modelo nuevo por producto o region.
- Analisis de riesgo y scoring crediticio: la prediccion cuantilica permite obtener, ademas del valor central, cotas conservadoras (por ejemplo, el cuantil 0,9) para politicas de provision o aprobacion.
- Prototipado rapido de modelos tabulares: al no requerir entrenamiento, un equipo puede evaluar la viabilidad de una tarea de regresion en minutos con `NanoKumoTabular.from_pretrained` y decidir si merece la pena entrenar un modelo especifico.
- Evaluacion de incertidumbre en datos cientificos: en tablas como `physiochemical_protein` o `superconductivity`, el modelo obtiene mejoras de geo-RMSE de hasta el 11,8 % al ampliar el contexto a 16384 filas, lo que resulta util para experimentos con mas de 4096 muestras de entrenamiento.
- Sistemas de prevision en produccion con presupuesto computacional reducido: con 3,67 millones de parametros y tiempos de ajuste/inferencia de 45,6 s / 32,2 s totales para 222 particiones, puede desplegarse en CPU o en una GPU de consumo sin infraestructura dedicada.
- Estimacion de valores faltantes o imputacion probabilistica: al predecir la distribucion completa de la variable objetivo dado un contexto, se pueden construir distribuciones condicionales para filas incompletas o escenarios contrafactuales.
- Filtrado y priorizacion de candidatos en pipelines de descubrimiento: con predicciones cuantilicas se puede ordenar un conjunto de moleculas, materiales o configuraciones por percentiles de rendimiento estimado antes de pasar a simulacion o experimento.

## Benchmarks y rendimiento

Resultados en el subconjunto de regresion de TabArena (13 datasets, 222 particiones, metrica RMSE geometrica relativa frente a Random Forest por defecto de AutoGluon):

| Variante | Parametros | Geo-RMSE vs RF | Gana vs RF | Ajuste total / inferencia total (222 particiones) |
|---|---|---|---|---|
| micro (este checkpoint) | 3,67M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Protocolo: contexto limitado a 4096 filas, maximo de 100 columnas por estimador y 4 estimadores. RF corresponde a los valores por defecto de AutoGluon RandomForest sobre las mismas particiones.

Ablacion de extrapolacion de contexto (8 estimadores, 222 particiones):

| Configuracion | Geo vs RF | Gana vs RF | Ajuste | Inferencia | Total |
|---|---|---|---|---|---|
| e4, ctx 4096 (configuracion principal) | 0,942 | 10/13 | 45,6 s | 32,2 s | 77,8 s |
| e8, ctx 4096 | 0,936 | 10/13 | 65,3 s | 57,7 s | 123,0 s |
| e8, ctx 16384 | 0,914 | 12/13 | 148,2 s | 71,5 s | 219,7 s |

Ampliar el contexto de 4k a 16k con 8 estimadores reduce la geo-RMSE un 2,34 % y cambia dos victorias frente a RF, con mejoras concentradas en tablas de mas de 4096 filas de entrenamiento (`physiochemical_protein` -11,8 %, `superconductivity` -8,7 %, `diamonds` -3,5 %); las tablas de 4096 filas o menos no cambian (0,00 %). El coste es 2,27 veces el tiempo de ajuste y 1,79 veces el tiempo total frente a e8/ctx 4096, y 2,82 veces el tiempo total frente a la configuracion principal e4/ctx 4096.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,67 millones de parametros en float32 los pesos ocupan aproximadamente 15 MB, por lo que el consumo dominante sera la memoria de las activaciones del contexto (hasta 16.384 filas por 100 columnas).
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeno para ejecutarse en cualquier GPU moderna y los tiempos publicados se midieron en una GPU de portatil.
- Cabe en GPU de consumo: si, presumiblemente en cualquier GPU con suficiente memoria para el contexto; la model card no detalla el modelo concreto empleado en las mediciones.
- Opciones de despliegue: libreria `kogumo` (`NanoKumoTabular.from_pretrained`), PyTorch con carga via `safetensors` o `model.pt`, y `sdm` para las estructuras `TableTensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,6 s de ajuste y 32,2 s de inferencia totales para 222 particiones con 4 estimadores y contexto de 4096 filas; 148,2 s y 71,5 s respectivamente con 8 estimadores y contexto de 16.384 filas. Las velocidades son mediciones de reloj de pared en una sola GPU de portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (geo-RMSE vs RF, TabArena) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo micro (este) | 3,67M | 4096 filas (hasta 16.384 en extrapolacion) | 0,942, gana 10/13 | Apache-2.0 | Hugging Face, `kogumo` |
| Kogumo nano | 2,22M | 4096 filas | 0,943, gana 10/13 | Apache-2.0 | misma familia |
| Kogumo pico | 0,72M | 4096 filas | 0,974, gana 8/13 | Apache-2.0 | misma familia |
| Kumo-Small (KumoTabular upstream) | 28,5M | no disponible | 0,859, gana 12/13 | OpenMDW-1.1 (pesos upstream; no redistribuidos) | NVIDIA |
| Random Forest por defecto (AutoGluon) | n/a | n/a (limite 100 columnas) | linea base de referencia | n/a | AutoGluon |

## Limitaciones y advertencias

- Solo regresion (99 cuantiles); no dispone de cabeza de clasificacion.
- Preentrenado con tablas sinteticas iid de 4096 filas o menos y 32 columnas o menos; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribucion agrupados o temporales quedan fuera de alcance, en linea con las limitaciones declaradas de KumoTabular upstream.
- Un unico seed de preentrenamiento por variante; los tiempos son mediciones de reloj de pared en una sola GPU de portatil y pueden variar segun hardware.
- Riesgo de extrapolacion incierta fuera del dominio del prior sintetico: los datos de entrenamiento no provienen de tablas reales, por lo que el comportamiento sobre dominios muy alejados del prior no esta garantizado.
- Licencia Apache-2.0 para codigo y pesos, sin restricciones comerciales conocidas; el backbone deriva del codigo de NVIDIA structured-data-models (Apache-2.0) con avisos conservados, y no redistribuye pesos upstream de KumoTabular (OpenMDW-1.1).
- No dispone de capacidades linguisticas, de vision ni de generacion de texto; cualquier uso fuera de regresion tabular no esta soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-micro-tabular
- Repositorio de la libreria kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): arXiv:2611.23001
