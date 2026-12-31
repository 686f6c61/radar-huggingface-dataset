# BNENGL/oddrow

## Resumen

OddRow es un modelo fundacional para deteccion de valores atipicos (outliers) en datos tabulares, desarrollado por BNENGL. Se trata de una red neuronal preentrenada de 1,95 millones de parametros (7,8 MB) que identifica filas anomalas en tablas que nunca ha visto, sin necesidad de reentrenamiento ni de etiquetas. El modelo se integra como un estimador compatible con la API de scikit-learn, por lo que sustituir `IsolationForest` por `OddRow` requiere cambiar solo dos lineas de codigo.

La propuesta resuelve el problema de la deteccion de anomalias zero-shot en tablas heterogeneas: acepta columnas numericas, textuales, fechas y valores ausentes, y ofrece cuatro modos de uso segun el escenario (tabla sin etiquetas, datos de referencia limpios, etiquetas parciales y explicabilidad por celda). Su relevancia actual radica en que compite con detectores clasicos y con modelos fundacionales tabulares mucho mayores (hasta 45,1 M de parametros en OutFormer) obteniendo un AUROC medio de 79,0 % con datos de referencia limpios sobre 1.502 datasets, con una huella de apenas 7,8 MB y licencia Apache 2.0.

El proyecto incluye una demo interactiva en el navegador que procesa el CSV localmente sin subirlo a servidores, y una libreria Python (`oddrow`) publicada en PyPI que descarga los pesos desde Hugging Face en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal preentrenada para deteccion de anomalias tabulares (detalle de capas no disponible) |
| Parametros totales | 1.947.265 (1,95 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre filas tabulares, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo tabular; no procesa lenguaje natural como tal) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del modelo | 7,8 MB |
| Pipeline | tabular-classification |
| Libreria | oddrow (compatible con la API de scikit-learn) |
| Entrada admitida | Arrays o DataFrames con numeros, textos, fechas y valores ausentes |
| Descargas en el Hub | 157 |
| Fecha de creacion | 2026-12-28 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de capas, mecanismo de atencion o codificador de columnas). Los metadatos indican que se trata de una red neuronal preentrenada de 1,95 millones de parametros y 7,8 MB, orientada a la deteccion de valores atipicos zero-shot en tablas. El modelo admite como entrada columnas heterogeneas: las columnas de texto se transforman en el rango de frecuencia de su valor, las fechas se convierten en segundos y los valores ausentes se imputan con la mediana de la columna. Las columnas de identificadores y numeros correlativos deben eliminarse manualmente.

No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento (numero de tokens o filas, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineacion). El modelo expone una API de explicabilidad (`model.explain(rows)`) que devuelve un valor por celda, indicando la contribucion de cada valor a la puntuacion de anomalia de la fila. Las puntuaciones de `score_samples` son monotonicamente decrecientes: cuanto menor es el valor, mas inusual es la fila. `fit_predict` devuelve -1 para outlier y 1 para normal, siguiendo la convencion de scikit-learn.

## Capacidades

- Deteccion de valores atipicos zero-shot en tablas nunca vistas, sin reentrenamiento.
- Cuatro modos de uso: tabla mixta sin etiquetas (`fit_predict`), datos de referencia limpios frente a filas nuevas (`fit` + `predict`), etiquetas parciales (-1 outlier conocido, 1 normal conocido, 0 desconocido) y explicabilidad por celda (`explain`).
- Soporte de columnas numericas, textuales, de fecha y con valores ausentes.
- API compatible con scikit-learn: acepta `contamination`, `random_state` y otros argumentos de `IsolationForest` (`n_estimators`, `max_samples`, etc., que se aceptan y se ignoran).
- Ejecucion en CPU o GPU: funciona sin GPU obligatoria.
- Demo interactiva en el navegador (Hugging Face Spaces) que procesa el CSV localmente sin subida de datos.
- Sin soporte de tool calling, agentes, vision, audio ni generacion de lenguaje natural: el modelo es exclusivamente tabular.

## Casos de uso

- Control de calidad de datos en pipelines ETL: tras cargar una tabla en el data warehouse, `OddRow().fit_predict(df)` marca las filas anomalas antes de que lleguen a produccion, sin necesidad de etiquetas ni de definicion manual de reglas.
- Monitorizacion de sensores industriales: el modelo aprende el comportamiento normal de una maquina (caudal, temperatura, potencia) con datos de referencia limpios y detecta lecturas nuevas que se desvian aunque ningun valor individual salga de su rango. La model card muestra un caso con bombas en el que OddRow detecto las 60 anomalias sobre 1.140 lecturas normales con 14 falsos positivos.
- Validacion de pedidos y transacciones: en una tabla de pedidos e-commerce, el modelo aislaria filas como un portatil a 11,49 dolares, un cable USB de 5,3 kg o unos auriculares a 1.189 dolares, y `explain` señala la celda responsable.
- Enriquecimiento de modelos de fraude: dado un pequeno conjunto de fraudes conocidos, el modo de etiquetas parciales (y = -1, 1, 0) incorpora esa senal sin un pipeline supervisado completo.
- Exploracion de datos cientificos: con miles de datasets tabulares de origen variado (como los 1.502 de ADBench, OddBench y OvRBench), el modelo proporciona una lineas base de deteccion de anomalias de forma acustica antes de disenar experimentos especificos.
- Auditoria de registros medicos o administrativos: `explain` asigna un score por celda, lo que permite documentar y justificar la revision de una fila concreta ante un auditor, algo que metodos como IsolationForest no ofrecen.
- Etiquetado asistido para entrenamiento: el ranking de `score_samples` permite priorizar la revision manual de las filas mas sospechosas, reduciendo el coste de etiquetado.

## Benchmarks y rendimiento

Todos los numeros son AUROC medio en porcentaje (sobre 3 semillas; 50 equivale a adivinar) y todas las tecnicas vieron las mismas filas, con un maximo de 10.000 por dataset. p corresponde a un test de Wilcoxon emparejado de dos colas entre datasets.

Conjunto ADBench + OddBench + OvRBench (1.502 datasets):

| Metodo | Sin etiquetas (%) | Rango medio | Con datos de referencia limpios (%) | Rango medio |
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

OddRow supera a los 14 detectores clasicos comparados (incluidos COPOD, MCD, PCA, CBLOF, GMM y HBOS) con p < 0,0001. Sin etiquetas gana a IsolationForest en el 55 % de los datasets; con datos limpios de referencia, en el 74 %.

Por suite:

| Suite | Datasets | Sin etiquetas: OddRow | Mejor otro | Con datos limpios: OddRow | Mejor otro |
|---|---|---|---|---|---|
| ADBench | 57 | 72,2 (7.º de 15) | INNE 74,0 | 83,8 | DTE-NP 83,3 |
| OddBench | 690 | 69,2 | IsolationForest 68,2 | 81,1 | DTE-NP 76,5 |
| OvRBench | 755 | 69,0 | IsolationForest 67,2 | 76,8 | DTE-NP 74,4 |

En ADBench solo, sin etiquetas, ninguna diferencia es significativa tras la correccion de Holm; con datos limpios OddRow empata con DTE-NP (p = 0,50) y k-NN (p = 0,20).

ADBench con el protocolo de la literatura (datos de referencia limpios, 57 datasets, cifras publicadas por los demas):

| Metodo | AUROC (%) | p frente a OddRow |
|---|---|---|
| OddRow (1,95 M parametros) | 82,8 | - |
| OutFormer (45,1 M parametros) | 82,4 | 0,61 |
| DTE-NP | 81,5 | 0,29 |
| TabPFN-OD | 81,0 | 0,22 |
| k-NN | 80,9 | 0,12 |
| FoMo-0D | 79,9 | 0,03 |
| IsolationForest | 75,8 | 0,0001 |

OddRow y OutFormer estan igualados en este protocolo.

## Requisitos de hardware

- Huella del modelo: 7,8 MB en disco; 1,95 millones de parametros. Cabe con holgura en cualquier GPU consumer, incluida una RTX 3060 o inferior, y funciona correctamente en CPU.
- GPU recomendadas: no se requiere ninguna GPU; para lotes grandes o tablas de decenas de miles de filas conviene una GPU consumer o una GPU de datacenter (A100, H100) para acelerar el procesamiento por lotes.
- La libreria usara GPU si esta disponible, pero no es obligatoria.
- Opciones de despliegue: paquete Python `oddrow` instalable con `pip install oddrow`; los pesos se descargan desde `BNENGL/oddrow` en el primer uso. Tambien existe espacio interactivo en Hugging Face Spaces que ejecuta el modelo en el navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo admite hasta 10.000 filas por dataset en los benchmarks del autor.

## Comparativa con modelos similares

| Modelo | Parametros | AUROC ADBench (datos limpios, %) | Licencia | Disponibilidad |
|---|---|---|---|---|
| OddRow | 1,95 M | 82,8 | Apache 2.0 | Hugging Face + PyPI + demo web |
| OutFormer | 45,1 M | 82,4 | No disponible | Referencia arXiv 2602.03018 |
| TabPFN-OD | No disponible | 81,0 | No disponible | No disponible en esta ficha |
| FoMo-0D | No disponible | 79,9 | No disponible | No disponible en esta ficha |
| IsolationForest | N/A (metodo clasico) | 75,8 | BSD-3-Clause (scikit-learn) | scikit-learn |
| DTE-NP | N/A (metodo clasico) | 81,5 | No disponible | No disponible en esta ficha |

OddRow obtiene prestaciones equivalentes a OutFormer con unas 23 veces menos parametros (1,95 M frente a 45,1 M) y supera con claridad a IsolationForest con datos de referencia limpios. Frente a detectores clasicos como k-NN y DTE-NP, la diferencia no es significativa estadisticamente en ADBench. En el agregado de 1.502 datasets OddRow lidera tanto sin etiquetas como con datos de referencia.

## Limitaciones y advertencias

- Las columnas de identificadores y numeros correlativos deben eliminarse manualmente; el modelo no las detecta ni las ignora por si solo.
- El preprocesado es fijo y poco configurable: los textos se sustituyen por su rango de frecuencia, las fechas por segundos y los valores ausentes por la mediana. No hay soporte documentado para embeddings aprendidos de texto o fechas.
- Sin datos de referencia limpios, la ventaja sobre IsolationForest es moderada (AUROC 69,2 frente a 67,9; gana en el 55 % de los datasets). El usuario debe calibrar `contamination` si quiere controlar el numero de filas marcadas.
- Los argumentos de `IsolationForest` como `n_estimators` o `max_samples` se aceptan pero se ignoran, lo que puede confundir en migraciones.
- En ADBench solo, sin etiquetas, OddRow queda en el puesto 7 de 15 y no supera de forma significativa a los metodos clasicos.
- No se han publicado datos sobre sesgos, composicion del entrenamiento ni comportamiento en dominios concretos (medico, financiero, legal).
- Licencia Apache 2.0: uso comercial permitido con atribucion y conservacion del aviso de licencia.
- No hay resultados documentados sobre idiomas porque el modelo procesa datos tabulares, no lenguaje natural.
- Riesgo de falsos positivos relevante en produccion: en el ejemplo de las bombas, sobre 1.140 lecturas normales se generaron 14 falsos positivos (tasa ~1,2 %); conviene validar los umbrales sobre datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/BNENGL/oddrow
- Demo interactiva: https://huggingface.co/spaces/BNENGL/oddrow
- Cuaderno de inicio rapido: https://huggingface.co/BNENGL/oddrow/blob/main/quickstart.ipynb
- Codigo, benchmark e incidencias: https://github.com/Benedikts-stuff/oddrow
- OutFormer (arXiv 2602.03018): https://arxiv.org/abs/2602.03018
- Referencias bibliograficas adicionales citadas en las etiquetas: arxiv:2409.05672, arxiv:2603.19497, arxiv:2602.09329, arxiv:2206.09426
