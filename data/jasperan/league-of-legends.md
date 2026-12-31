# jasperan/league-of-legends

## Resumen

`jasperan/league-of-legends` es un repositorio de Hugging Face publicado por el usuario jasperan que documenta una ejecución de AutoML para un problema de regresión tabular: predecir el rendimiento de un jugador de League of Legends a partir de las estadísticas de la partida. No es un modelo de lenguaje ni una red neuronal profunda empaquetada: el repositorio no contiene pesos entrenados, sino el registro completo de la búsqueda (configuración, métricas de 29 modelos candidatos y gráficas de diagnóstico).

El artefacto principal es `leaderboard.csv`, con el RMSE de validación de cada modelo, junto con `params.json`, `data_info.json` y los índices de partición train/validation. El mejor resultado lo obtiene un ensamblado apilado (stacked ensemble) con un RMSE de 0,321, frente a 22,3 de un baseline que siempre predice la media. La relevancia es acotada: sirve como referencia metodológica de AutoML tabular aplicado a esports, no como modelo desplegable.

El repositorio ocupa 15,0 GB, lo que sugiere que incluye artefactos de entrenamiento pesados (posiblemente los modelos serializados o los datos procesados), aunque la model card solo documenta CSV, JSON, NPY y PNG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: AutoML tabular con 9 familias de modelos (baseline, decision tree, LightGBM, XGBoost, CatBoost, neural network, random forest, extra trees, ensemble) |
| Parametros totales | No disponible (no hay pesos publicados como modelo único) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (regresión tabular) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No hay pesos; artefactos en CSV, JSON, NPY y PNG |

## Arquitectura y entrenamiento

El repositorio recoge una búsqueda AutoML sobre nueve tipos de modelo para regresión, evaluados por RMSE. La mejor configuración es un `Ensemble_Stacked` que combina CatBoost, LightGBM y XGBoost con features derivadas (GoldenFeatures, KMeansFeatures y BoostOnErrors). El entrenamiento del ensemble final es muy rápido (2,98 s), mientras que los modelos base tardan entre ~3.500 s y ~60.000 s.

No se documenta el número de filas del dataset, la composición de features ni el esquema de validación más allá de que existe una partición train/validation guardada en `split_train_indices.npy` y `split_validation_indices.npy`. No hay información sobre ingeniería de características, preprocesado ni búsqueda de hiperparámetros más allá de las variantes listadas en el leaderboard.

## Capacidades

- Regresión tabular: predice una variable continua (rendimiento del jugador) a partir de estadísticas de partida.
- Comparación de modelos: el leaderboard permite evaluar 29 configuraciones bajo la misma métrica (RMSE).
- Diagnóstico: incluye gráficas de rendimiento, boxplot, importancia de features y correlación de Spearman entre modelos.
- Reproducibilidad parcial: se publican parámetros, columnas de datos e índices de partición.
- No soporta generación de texto, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Análisis post-partida en esports: usar el leaderboard como referencia para estimar qué familia de modelos (CatBoost o ensembles apilados) conviene para predecir rendimiento a partir de estadísticas de partida.
- Benchmark metodológico de AutoML: comparar el coste/rendimiento de LightGBM, XGBoost y CatBoost en un dataset real de esports antes de lanzar una búsqueda propia.
- Estudio de ingeniería de features: las variantes GoldenFeatures, KMeansFeatures y BoostOnErrors del leaderboard sirven para evaluar el impacto de features derivadas en RMSE.
- Docencia en machine learning tabular: el repositorio ilustra el flujo completo de AutoML con métricas, gráficas de correlación e importancia de variables.
- Reproducción de experimentos: los índices de partición permiten replicar la validación y comparar resultados con los publicados.
- Selección de modelos para pipelines de analítica de juego: el RMSE de 0,321 del ensemble apilado da una cota de referencia para decidir si merece la pena integrar un modelo de este tipo en un pipeline de análisis.

## Benchmarks y rendimiento

Resultados de validación (RMSE) publicados en la model card:

| Modelo | Tipo | RMSE | Tiempo de entrenamiento (s) |
|---|---|---|---|
| Baseline | Baseline | 22,3189 | 27,94 |
| Decision Tree | Decision Tree | 10,8007 | 3.568,62 |
| Default LightGBM | LightGBM | 0,6115 | 5.923,24 |
| Default XGBoost | XGBoost | 0,6337 | 5.824,88 |
| Default CatBoost | CatBoost | 0,3466 | 41.347,00 |
| Default Neural Network | Neural Network | 1,5070 | 4.638,86 |
| Default Random Forest | Random Forest | 9,8315 | 4.801,50 |
| Default Extra Trees | Extra Trees | 10,4325 | 4.744,49 |
| LightGBM + GoldenFeatures | LightGBM | 0,5219 | 6.676,63 |
| XGBoost categorical mix + GoldenFeatures | XGBoost | 0,5746 | 8.348,49 |
| CatBoost (57) | CatBoost | 0,5099 | 30.362,90 |
| Ensemble | Ensemble | 0,3240 | 2,36 |
| Ensemble_Stacked (mejor) | Ensemble | 0,3212 | 2,98 |

La mejora del ensemble apilado frente al mejor modelo individual (CatBoost con 0,3466) es de aproximadamente un 7,3 % en RMSE.

## Requisitos de hardware

- No hay inferencia de un modelo único: el repositorio no publica pesos desplegables.
- El tamaño del repositorio es de 15,0 GB, por lo que se necesita ese espacio en disco para clonarlo completo.
- Para reproducir el entrenamiento AutoML se requiere una máquina capaz de ejecutar búsquedas de hasta ~60.000 s por modelo (CatBoost), lo que implica varias horas o días de CPU/GPU según la configuración.
- No se especifican GPU recomendadas ni requisitos de VRAM en la información disponible.
- Opciones de despliegue: no aplica (no hay modelo servible vía vLLM, llama.cpp, Ollama ni TGI).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de regresión tabular para League of Legends. Como referencia interna del propio repositorio, el ensemble apilado (RMSE 0,3212) supera a CatBoost (0,3466) y a LightGBM con GoldenFeatures (0,5219).

## Limitaciones y advertencias

- Las métricas provienen del conjunto de validación que también se usó para seleccionar los modelos; no hay conjunto de test independiente, por lo que el RMSE de 0,321 puede estar optimistamente sesgado.
- El autor advierte de que el juego ha cambiado desde la fecha de los datos, lo que reduce la vigencia de cualquier modelo entrenado sobre ellos.
- No hay licencia declarada, lo que impide asumir derechos de uso comercial o redistribución.
- No se documenta el tamaño del dataset, la composición de features ni el origen de los datos, lo que dificulta evaluar sesgos y representatividad.
- El repositorio no contiene pesos: no se puede desplegar directamente como modelo de inferencia.
- El tamaño de 15,0 GB no está justificado en la model card; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jasperan/league-of-legends
- Perfil del autor: https://huggingface.co/jasperan
- Proyecto relacionado (detección en minimapa): https://huggingface.co/jasperan/leagueoflegends-minimap-detection-yolo
- Proyecto relacionado (detección de mascarillas): https://huggingface.co/jasperan/mask-detection-yolo
- Proyecto relacionado (segmentación de corales): https://huggingface.co/jasperan/coral-segmentation-yolo
- Dataset relacionado (Fórmula 1): https://huggingface.co/datasets/jasperan/redbull-analytics-hol
