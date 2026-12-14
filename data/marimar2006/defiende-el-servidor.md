# Marimar2006/defiende-el-servidor

## Resumen

Defiende el servidor v2 (E6_hgb_complejo) es un clasificador binario tabular de deteccion de intrusiones que distingue entre trafico de red normal (clase 0) y ataque (clase 1). Lo desarrolla Marimar2006 como proyecto academico de MLOps de la Universidad Externado de Colombia (2026-II), y se publica en Hugging Face dentro del pipeline `tabular-classification` de scikit-learn.

El modelo se entrena sobre las particiones oficiales del dataset UNSW-NB15 (175.341 filas de entrenamiento y 82.332 de test) y su objetivo operativo es priorizar alertas para un equipo de seguridad: maximizar los ataques detectados manteniendo la tasa de falsos positivos por debajo del 5 % en validacion. La version v2 cambia la familia de modelo de lineal a arboles (HistGradientBoosting) con 500 iteraciones maximas, 63 hojas y tasa de aprendizaje 0,05, manteniendo el mismo preprocesamiento y la misma politica de umbral.

Es relevante como ejemplo reproducible de trazabilidad MLOps (versionado con DVC, registro en MLflow, hashes SHA-256 de artefactos y particiones agrupadas con `StratifiedGroupKFold`), no como detector listo para produccion: el propio autor advierte que no esta validado sobre una red real y que el umbral debe recalibrarse con trafico normal del entorno de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HistGradientBoostingClassifier (arboles de decision con boosting de gradiente) dentro de un pipeline de scikit-learn con preprocesamiento integrado |
| Parametros totales | no disponible (modelo de arboles; no se reporta numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular; 42 variables de entrada por fila) |
| Tipos de cuantizacion | no aplica (modelo tabular de scikit-learn, no red neuronal) |
| Idiomas soportados | no disponible (no procesa texto libre; entradas tabulares de red) |
| Licencia | other (hereda las condiciones de uso academico del dataset UNSW-NB15) |
| Formato de pesos | artefacto MLflow con `model.skops` (SHA-256 `24b3db2a677a40333f04ae24a3368dabea72ed7f963954301f1c749f42132673`) |
| Umbral de decision | 0.667379 (`y_pred = 1` si `predict_proba[:, 1] >= umbral`) |
| Clase positiva | 1 = ataque |
| Tamano del repositorio | 0.0 GB |
| Libreria | sklearn (carga via MLflow) |

## Arquitectura y entrenamiento

El estimador es un `HistGradientBoostingClassifier` de scikit-learn configurado con un maximo de 500 iteraciones, 63 hojas por arbol y tasa de aprendizaje 0,05. El pipeline incluye el preprocesamiento ajustado exclusivamente con el conjunto de entrenamiento: transformacion `log1p` seguida de `StandardScaler` sobre las variables numericas, y `OneHotEncoder` sobre las variables categoricas `proto`, `service` y `state`, agrupando las categorias raras (frecuencia inferior al 0,1 %) y las ineditas en una categoria "infrecuente". Se usan 42 variables de entrada; se excluyen `id`, `label` y `attack_cat`.

Los datos proceden de UNSW-NB15: `UNSW_NB15_training-set.csv` (175.341 filas) y `UNSW_NB15_testing-set.csv` (82.332 filas). El entrenamiento (140.779 filas) y la validacion (34.562 filas) se derivan unicamente del archivo de entrenamiento mediante `StratifiedGroupKFold` agrupado por filas de variables identicas, con semilla 42, de modo que ningun grupo repetido queda a ambos lados de la particion. El umbral se selecciona en validacion para lograr una tasa de falsos positivos igual o inferior al 5 %. No se menciona uso de RLHF, DPO ni tecnicas de aprendizaje por refuerzo; es un entrenamiento supervisado clasico sobre etiquetas binarias.

## Capacidades

- Clasificacion binaria tabular de conexiones de red: normal (0) frente a ataque (1) a partir de 42 variables de flujo.
- Salida de probabilidad calibrada mediante `predict_proba`, lo que permite aplicar umbrales ajustables segun la politica de alertas.
- Preprocesamiento integrado en el propio artefacto (escalado de numericas y codificacion one-hot de categoricas), de modo que la inferencia recibe el dataframe bruto con las columnas esperadas.
- Evaluacion orientada a coste asimetrico: prioriza recall de ataque con restriccion de FPR en validacion.
- Trazabilidad reproducible: hashes SHA-256 de datos y modelo, versionado con DVC y registro de experimentos en MLflow.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es un clasificador tabular, no un modelo de lenguaje.

## Casos de uso

- Triaje de alertas en un SOC: el modelo puntua cada conexion con `predict_proba` y el equipo aplica el umbral 0.667379 para ordenar las conexiones candidatas a revision manual, reduciendo el volumen de alertas que llegan a los analistas.
- Ejercicio academico de MLOps end-to-end: sirve como referencia de pipeline reproducible con DVC, MLflow y Hugging Face Hub, incluyendo versionado de datos, modelo y umbral.
- Evaluacion comparativa de familias de modelos sobre UNSW-NB15: la propia model card documenta que el cambio de lineal a arboles aporta +4,2 puntos de recall frente a E1 con la misma FPR y +0,5 puntos adicionales en E6.
- Calibracion de umbrales por entorno: al exponer `predict_proba`, permite recalibrar el punto de corte con trafico normal de la red concreta donde se despliegue, algo necesario porque la FPR sube del 5 % en validacion al 18,2 % en test.
- Docencia en deteccion de intrusiones: ilustra artefactos del dataset (TTL que identifica maquinas atacantes, filas duplicadas, etiquetas contradictorias) y como detectarlos con agrupacion estratificada.
- Prototipado de filtros de red en laboratorio: util para construir un primer pipeline de scoring sobre capturas exportadas al esquema de UNSW-NB15 antes de invertir en un detector en produccion.
- Auditoria de sesgo de prevalencia: permite estudiar como cambia la precision cuando la proporcion de ataques pasa del 68 % del entrenamiento a una prevalencia realista mucho menor.

## Benchmarks y rendimiento

Metricas de validacion (34.562 filas, umbral 0.667379, clase positiva = ataque):

| Recall ataque | Precision ataque | Tasa de falsos positivos | Macro-F1 | ROC-AUC |
|---:|---:|---:|---:|---:|
| 0.9522 | 0.9759 | 0.0499 | 0.9452 | 0.9932 |

Matriz de confusion en validacion (filas = real, columnas = predicho): normal -> [10538 | 553], ataque -> [1121 | 22350].

Resultado final en test (82.332 filas, evaluado una sola vez, revision `cab4044d0e3ae66a06ed1227bd4f5384e7808271`, tag `v2`):

| Recall ataque | Precision ataque | Tasa de falsos positivos | Macro-F1 | ROC-AUC |
|---:|---:|---:|---:|---:|
| 0.9688 | 0.8673 | 0.1816 | 0.8984 | 0.9845 |

Matriz de confusion en test: normal -> [30280 | 6720], ataque -> [1415 | 43917]. Excluyendo las 8.541 filas cuyas entradas tambien aparecen en entrenamiento: recall 0.9634 y FPR 0.1773.

La model card explica que la FPR sube del 5 % en validacion al 18,2 % en test porque el trafico normal del archivo de test difiere del de entrenamiento (41 % con `sttl=254` frente a 20 %). La capacidad de ordenar se mantiene (ROC-AUC 0.984), pero el umbral debe recalibrarse con trafico normal de la red donde se use. No se publican comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo de arboles de scikit-learn que se ejecuta en CPU y memoria RAM, no en GPU.
- GPU recomendadas: no aplica; no requiere GPU ni para entrenamiento ni para inferencia.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el estimador es un `HistGradientBoostingClassifier` de 500 iteraciones y 63 hojas.
- Opciones de despliegue: carga mediante `mlflow.sklearn.load_model` sobre el directorio `model/` descargado con `snapshot_download`, o mediante el CLI del repositorio de codigo (`python -m src.predict --model hf://Marimar2006/defiende-el-servidor@<SHA> --input ... --output ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota operativa de la model card: usar `local_dir` en `snapshot_download`, porque MLflow no carga modelos cuyos archivos son enlaces a la cache.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. La model card solo menciona una comparacion interna con la version anterior del propio proyecto (E1, familia lineal), en la que el cambio a arboles aporta +4,2 puntos de recall con la misma FPR y +0,5 puntos adicionales en E6.

## Limitaciones y advertencias

- Dataset sintetico de laboratorio de 2015 (UNSW-NB15): no demuestra eficacia sobre una red actual.
- Prevalencia de ataque irreal (68 % en entrenamiento y 55 % en test): en una red donde el ataque es raro, la precision seria mucho menor.
- Artefactos del laboratorio: el TTL identifica las maquinas atacantes, hay un 42 % de filas repetidas en entrenamiento y 229 grupos de entradas identicas con etiqueta contradictoria.
- El umbral se calibro con el trafico normal de validacion; si ese trafico cambia, la tasa de falsas alarmas cambia. En test la FPR pasa del 5 % al 18,2 %.
- Licencia "other" que hereda las condiciones de uso academico del dataset UNSW-NB15: el uso comercial no esta autorizado de forma explicita y debe revisarse.
- El proyecto es un ejercicio de versionado y trazabilidad; no esta validado para una red real.
- Denominadores cero en metricas: la model card indica que la metrica se reporta como 0 en esos casos.
- Riesgo de alucinacion: no aplica, porque no es un modelo generativo; el riesgo equivalente es el de falsos positivos y falsos negativos en la clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marimar2006/defiende-el-servidor
- Repositorio de codigo: https://github.com/mjcastano29-tech/defiende-el-servidor (tag `v2`, commit de entrenamiento `80cdc9925e7af1d1c1aef0696b019995923ab0c5`)
- Datos versionados con DVC: https://huggingface.co/datasets/Marimar2006/defiende-el-servidor-dvc
- Dataset UNSW-NB15: https://research.unsw.edu.au/projects/unsw-nb15-dataset
- Referencia: Moustafa, N. & Slay, J. (2015). UNSW-NB15: a comprehensive data set for network intrusion detection systems. MilCIS, IEEE.
