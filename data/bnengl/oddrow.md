# BNENGL/oddrow

## Resumen

OddRow es una red neuronal preentrenada de pequeno tamano (1,95 millones de parametros, 7,8 MB) desarrollada por BNENGL para deteccion de valores atipicos (outliers), anomalias y novedades en datos tabulares. Su propuesta principal es ofrecer un modelo fundacional tabular en modo zero-shot: no requiere entrenamiento ni ajuste de hiperparametros y se aplica directamente sobre tablas que el modelo nunca ha visto.

El modelo replica la interfaz de `IsolationForest` de scikit-learn (`fit_predict`, `score_samples`, `predict`), lo que facilita su sustitucion en pipelines existentes. Acepta arrays o DataFrames con numeros, textos, fechas y valores ausentes, transformando automaticamente textos a su rango de frecuencia, fechas a segundos y huecos al valor mediano de la columna. Ademas incorpora un metodo `explain(rows)` que devuelve una puntuacion por celda para justificar por que una fila se considera atipica.

La relevancia actual del modelo radica en su relacion rendimiento/tamano: con menos de 2 millones de parametros y una licencia Apache 2.0 permisiva, se situa a la altura de detectores clasicos y de modelos mucho mayores como OutFormer (45,1 millones de parametros) en los benchmarks publicados por el autor, con un coste de inferencia minimo que permite ejecutarlo en CPU o GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal basada en atencion softmax reinterpretada como estimador de densidad kernel (log Z) |
| Parametros totales | 1.947.265 (1,95 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors de 7,8 MB) |
| Idiomas soportados | No disponible (modelo tabular, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

OddRow se basa en una interpretacion de la atencion softmax convencional. En lugar de descartar el factor de normalizacion `Z = sum(exp(l))`, el modelo conserva `log Z` y lo compara con los valores de los vecinos. Si los logits representan distancias negativas, `Z` equivale a una estimacion de densidad kernel de la fila, que es precisamente la magnitud necesaria para detectar atipicos. Segun el autor, la densidad kernel, la distancia k-NN y el factor de outlier local (LOF) son casos particulares de este esquema, y la red aprende por si misma la distancia y el ancho de banda adecuados para cada fila. El resultado es invariante al orden y a la escala de las columnas.

El entrenamiento utiliza un procedimiento auto-supervisado: se parte de una tabla publica real, se oculta una columna, se hace raro uno de sus valores y la red debe identificar las filas afectadas. Este proceso genero 13.523 tareas a partir de 2.321 tablas. Las fuentes de datos incluyen Rdatasets, los datasets de plotly, TidyTuesday, FiveThirtyEight, SurvSet, CORGIS, la parte de regresion de PMLB y algunos repositorios menores de GitHub. La seleccion del modelo se realizo con dos conjuntos de desarrollo separados que nunca se usaron como conjuntos de test. No se menciona el uso de RLHF o DPO, algo coherente con la naturaleza tabular del modelo. Los datos no se redistribuyen por las licencias heterogeneas de las tablas originales.

## Capacidades

- Deteccion de outliers y anomalias en tablas sin etiquetas mediante `fit_predict(X)` y `score_samples(X)`.
- Deteccion de novedades con datos de referencia limpios: `fit(X_ok, ones).predict(X_new)`.
- Aprendizaje con pocos ejemplos etiquetados: acepta etiquetas parciales (`-1` atipico conocido, `1` normal conocido, `0` desconocido).
- Explicabilidad a nivel de celda con `explain(rows)`, que devuelve una puntuacion por cada celda de la fila.
- Soporte de tipos heterogeneos en la misma tabla: numeros, textos, fechas y valores ausentes.
- Invariancia al orden y a la escala de las columnas.
- Inferencia en CPU por defecto, con uso opcional de GPU si esta disponible.
- Compatibilidad de interfaz con `IsolationForest` de scikit-learn, incluyendo parametros aceptados e ignorados como `n_estimators` y `max_samples`.
- Control del numero de filas marcadas mediante el parametro `contamination`.
- No dispone de capacidades de generacion de texto, vision, audio ni tool calling al no ser un modelo linguistico.

## Casos de uso

- Auditoria de datos de ventas: detectar pedidos con importes o pesos imposibles (como un portatil por 11,49 dolares o un cable USB de 5,3 kg) antes de que entren en sistemas de facturacion, usando `fit_predict` sobre el lote diario sin etiquetas.
- Control de calidad en lineas de produccion: puntuar cada registro de sensores industriales y aplicar un umbral fijo o ajustado con `contamination` para marcar lecturas fuera de rango operativo.
- Deteccion de fraude transaccional en entidades con datos tabulares: combinar filas historicas normales y un pequeno conjunto de fraudes conocidos con etiquetado parcial (`-1`/`1`/`0`) para elevar el AUROC respecto al modo sin etiquetas.
- Validacion de datos en pipelines ETL: integrar `OddRow` como paso previo a la carga en el data warehouse para detectar filas anomalas introducidas por errores de integracion o cambios de proveedor.
- Monitorizacion de deriva de datos (data drift): usar `fit` sobre un periodo de referencia limpio y `predict` sobre los datos nuevos para alertar de registros que se alejan de la distribucion conocida.
- Sistemas de alerta temprana en salud o seguros: puntuar registros clinicos o siniestros y usar `explain` para que el equipo de negocio vea que celda concreta provoca la puntuacion anomala.
- Exploracion de datos en notebooks: sustituir rapidamente `IsolationForest` por `OddRow` en scripts de analisis exploratorio sin reentrenamiento, aprovechando la misma interfaz de scikit-learn.
- Analisis forense de registros: localizar filas atipicas en tablas de logs convertidas a formato tabular, con explicabilidad por columna.

## Benchmarks y rendimiento

Todas las cifras son AUROC medio en porcentaje, sobre 3 semillas, cuanto mayor mejor, con 50 equivalente a adivinar. Todos los metodos vieron las mismas filas, con un maximo de 10.000 por dataset. El valor p corresponde a una prueba de Wilcoxon pareada bilateral sobre los datasets.

**ADBench, OddBench y OvRBench juntos (1.502 datasets)**

| Metodo | Sin etiquetas | Rango medio | Con datos limpios de referencia | Rango medio |
|---|---|---|---|---|
| OddRow | 69,2 | 6,64 | 79,0 | 4,78 |
| IsolationForest | 67,9 | 7,04 | 70,8 | 8,16 |
| INNE | 67,5 | 7,42 | 72,4 | 7,24 |
| ECOD | 66,8 | 8,37 | 66,9 | 10,77 |
| One-class SVM | 66,7 | 7,85 | 71,0 | 7,94 |
| LODA | 66,3 | 7,84 | 69,8 | 8,67 |
| k-NN | 64,7 | 7,46 | 74,9 | 5,77 |
| DTE-NP | 64,4 | 7,73 | 75,7 | 4,97 |
| LOF | 59,8 | 9,71 | 73,3 | 7,30 |

El autor indica que se compararon 14 detectores clasicos (incluyendo COPOD, MCD, PCA, CBLOF, GMM y HBOS) y que OddRow supera a cada uno de ellos en ambas columnas con p < 0,0001. Sin etiquetas, OddRow gana a IsolationForest en el 55% de los datasets; con datos limpios de referencia, en el 74%.

**Cada suite por separado**

| Suite | Datasets | Sin etiquetas: OddRow | Mejor otro | Con datos limpios: OddRow | Mejor otro |
|---|---|---|---|---|---|
| ADBench | 57 | 72,2 (7.o de 15) | INNE 74,0 | 83,8 | DTE-NP 83,3 |
| OddBench | 690 | 69,2 | IsolationForest 68,2 | 81,1 | DTE-NP 76,5 |
| OvRBench | 755 | 69,0 | IsolationForest 67,2 | 76,8 | DTE-NP 74,4 |

En ADBench por separado, ninguna diferencia sin etiquetas es significativa tras correccion de Holm, y con datos limpios el modelo esta al nivel de DTE-NP (p = 0,50) y de k-NN (p = 0,20).

**ADBench con el protocolo de la literatura (datos limpios de referencia, 57 datasets, cifras publicadas por otros autores)**

| Metodo | AUROC | p frente a OddRow |
|---|---|---|
| OddRow, 1,95 M parametros | 82,8 | |
| OutFormer, 45,1 M parametros | 82,4 | 0,61 |
| DTE-NP | 81,5 | 0,29 |
| TabPFN-OD | 81,0 | 0,22 |
| k-NN | 80,9 | 0,12 |
| FoMo-0D | 79,9 | 0,03 |
| IsolationForest | 75,8 | 0,0001 |

El autor senala que OddRow y OutFormer estan al mismo nivel, y que OutFormer no fue ejecutado por ellos.

**Atipicos conocidos como pistas.** En los dos conjuntos de desarrollo propios, el AUROC sube de 72,6 y 72,4 sin etiquetas a 88,0 y 83,6 con hasta 5 atipicos conocidos. Como esos conjuntos se usaron tambien para seleccionar el modelo, las cifras pueden ser ligeramente optimistas.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el modelo pesa 7,8 MB y tiene 1,95 millones de parametros, por lo que cabe en cualquier maquina moderna y no requiere acelerador.
- VRAM estimada: no disponible de forma explicita; por el tamano de los pesos, inferior a unos pocos cientos de MB incluso con estado de inferencia.
- GPU recomendadas: no se especifican; el autor indica que se usa GPU si esta disponible, pero no es obligatoria.
- GPU consumer: cualquier GPU consumer moderna con CUDA puede ejecutarlo, dado el reducido tamano del modelo y el limite de 10.000 filas por dataset usado en los benchmarks.
- Opciones de despliegue: paquete `oddrow` de Python (`pip install oddrow`), que descarga los pesos de `BNENGL/oddrow` en el primer uso. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | ADBench AUROC (datos limpios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OddRow | 1,95 M | Red de atencion + densidad kernel | 82,8 | Apache 2.0 | Paquete `oddrow` y Hugging Face |
| OutFormer | 45,1 M | Transformer para deteccion de outliers | 82,4 | No disponible | No disponible |
| DTE-NP | No disponible | Ensemble con redes tabulares | 81,5 | No disponible | No disponible |
| TabPFN-OD | No disponible | Adaptacion de TabPFN | 81,0 | No disponible | No disponible |
| IsolationForest | No aplica (algoritmo) | Ensamble de arboles de aislamiento | 75,8 | BSD (scikit-learn) | scikit-learn |

En deteccion tabular clasica, OddRow se compara con IsolationForest, ECOD, One-class SVM, LODA, k-NN, LOF y DTE-NP en las tablas anteriores. Frente a OutFormer, ofrece un rendimiento equivalente con una fraccion del tamano (1,95 M frente a 45,1 M de parametros).

## Limitaciones y advertencias

- Sesgos: el autor no documenta sesgos especificos; al entrenarse con tablas publicas de colecciones heterogeneas, el rendimiento puede variar fuera de esas distribuciones.
- Riesgo de falsos positivos y negativos: sin etiquetas, la ventaja frente a IsolationForest es moderada (gana en el 55% de los datasets) y en ADBench por separado ninguna diferencia sin etiquetas es significativa tras correccion de Holm.
- Umbral: `predict` usa un umbral fijo salvo que se configure `contamination`; si importa el numero de filas marcadas, debe fijarse ese parametro.
- Preprocesado manual: las columnas de identificadores y numeros correlativos deben eliminarse a mano antes de llamar al modelo, y los textos se reemplazan por el rango de frecuencia de su valor, lo que puede perder informacion semantica.
- Limitacion de contexto y filas: los benchmarks se realizaron con un maximo de 10.000 filas por dataset, por lo que el comportamiento en tablas mucho mayores no esta documentado.
- Idiomas: no disponible, al operar sobre valores tabulares y no sobre texto libre.
- Licencia: Apache 2.0 permite uso comercial, pero las tablas de entrenamiento originales no se redistribuyen por sus licencias heterogeneas.
- Cifras de desarrollo potencialmente optimistas: los resultados con atipicos conocidos (88,0 y 83,6) provienen de conjuntos usados para seleccionar el modelo.
- Modelo recien publicado: 0 descargas y 0 likes en Hugging Face en el momento de la ficha, con soporte de libreria limitado al paquete `oddrow`.
- Parametros de la interfaz ignorados: `n_estimators`, `max_samples` y similares se aceptan pero no tienen efecto, lo que puede confundir a quien migra desde `IsolationForest`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BNENGL/oddrow
- Notebook de inicio rapido: https://huggingface.co/BNENGL/oddrow/blob/main/quickstart.ipynb
- Fuentes de datos: https://huggingface.co/BNENGL/oddrow/blob/main/DATA_SOURCES.md
- Logotipo del proyecto: https://huggingface.co/BNENGL/oddrow/resolve/main/logo.png
- Demo animada: https://huggingface.co/BNENGL/oddrow/resolve/main/demo.gif
- Referencia OutFormer: https://arxiv.org/abs/2602.03018
- Referencias arxiv adicionales listadas en los tags: https://arxiv.org/abs/2409.05672, https://arxiv.org/abs/2603.19497, https://arxiv.org/abs/2602.09329, https://arxiv.org/abs/2206.09426
