# guilhermedaros/credit-card-fraud-rf

## Resumen

`guilhermedaros/credit-card-fraud-rf` es un proyecto personal de aprendizaje automatico centrado en la deteccion de fraude en tarjetas de credito, publicado por el autor guilhermedaros en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal, sino de un clasificador tabular basado en un `Pipeline` de scikit-learn que encapsula un bosque aleatorio (Random Forest) junto con un paso de ingenieria de caracteristicas. El modelo recibe las columnas crudas del conocido dataset `mlg-ulb/creditcardfraud` de Kaggle y devuelve una puntuacion de fraude; un umbral de decision almacenado en el propio artefacto convierte esa puntuacion en una etiqueta binaria.

El problema que aborda es el de la clasificacion extremadamente desbalanceada: en el conjunto de datos original el fraude representa aproximadamente el 0,173% de las transacciones. El autor emplea `class_weight="balanced_subsample"` en lugar de tecnicas de remuestreo, y evalua el modelo principalmente con una particion temporal (entrenamiento en el pasado, prueba en el 20% mas reciente), alcanzando un PR-AUC de 0,809 con un intervalo de confianza al 95% de 0,729 a 0,892.

Es relevante ahora como ejemplo reproducible y honesto de buenas practicas en clasificacion desbalanceada: separacion temporal, umbral elegido fuera del conjunto de prueba, intervalos de confianza por bootstrap y advertencia explicita de que se trata de un proyecto de aprendizaje y no de un sistema listo para produccion. No dispone de descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: ingenieria de caracteristicas + Random Forest |
| Parametros totales | no disponible (numero de arboles configurable entre 100 y 400) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, una fila por transaccion) |
| Tipos de cuantizacion | no aplica (modelo de arboles, sin cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | joblib (artefacto serializado de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un `Pipeline` de scikit-learn con dos etapas. La primera anade caracteristicas derivadas: `Amount_log = log1p(Amount)` y, opcionalmente, `Hour = (Time // 3600) % 24`, calculada respecto a la primera transaccion; despues elimina las columnas originales `Time` y `Amount`. La segunda etapa es un Random Forest con `class_weight="balanced_subsample"`. El pipeline acepta las columnas crudas, de modo que el usuario no necesita reconstruir las caracteristicas manualmente, y estas se calculan dentro de cada particion de validacion cruzada para evitar fuga de informacion.

El entrenamiento parte del dataset `mlg-ulb/creditcardfraud` (284.807 filas, 492 fraudos, 0,173%). Tras eliminar 1.081 duplicados exactos (19 de ellos fraudos) quedan 283.726 filas con 473 fraudos (0,167%). Las caracteristicas `V1`-`V28` son resultado de una transformacion PCA sobre datos originales no disponibles por confidencialidad. La particion por defecto es temporal: se entrena con las filas hasta el cuantil 80 de `Time` y se prueba con las posteriores. El ajuste de hiperparametros se realiza con Optuna (muestreo TPE, semilla fija, 20 ensayos) maximizando el PR-AUC sobre predicciones out-of-fold; el espacio de busqueda abarca `n_estimators` 100-400, `max_depth` 6-24, `min_samples_leaf` 1-10 y `max_features` en {`sqrt`, `log2`, 0,3}. La validacion temporal usa `TimeSeriesSplit` (entrenamiento en el pasado, prediccion del siguiente bloque). El umbral se fija maximizando F1 sobre las probabilidades out-of-fold del conjunto de entrenamiento, nunca sobre el de prueba, y se almacena en el fichero del modelo. El modelo final se reajusta sobre todo el conjunto de entrenamiento con los mejores parametros.

## Capacidades

- Clasificacion binaria tabular de transacciones como fraudulentas o legitimas.
- Computo interno de caracteristicas derivadas (`Amount_log`, `Hour`) a partir de columnas crudas.
- Salida de una puntuacion de probabilidad de fraude ademas de la etiqueta binaria.
- Umbral de decision calibrado sobre validacion cruzada e incluido en el artefacto.
- Manejo nativo de desbalanceo extremo mediante pesos de clase.
- Soporte de dos estrategias de particion configurables: temporal y aleatoria estratificada.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Deteccion de fraude en tiempo real en pasarelas de pago: el pipeline acepta las columnas crudas de una transaccion y devuelve una puntuacion, lo que permite integrarlo como paso de scoring previo a la autorizacion; su naturaleza de arboles lo hace rapido en inferencia por fila.
- Priorizacion de alertas en equipos de revision manual: dado su recall de 0,770 en la particion temporal, puede usarse para ordenar transacciones sospechosas y reducir el volumen de casos que llegan a analistas humanos.
- Prototipado academico y docencia: sirve como referencia reproducible de un flujo completo (validacion de esquema con pandera, limpieza, particion temporal, ajuste con Optuna, bootstrap) para cursos de machine learning aplicado.
- Linea base para comparar modelos mas complejos: al ser un Random Forest con caracteristicas minimas, constituye un punto de partida medible frente a gradient boosting o redes tabulares en el mismo dataset.
- Monitorizacion de deriva temporal: la particion temporal y la comparacion entre configuraciones permiten estudiar como evoluciona el rendimiento cuando la tasa de fraude cambia entre entrenamiento (0,176%) y prueba (0,130%).
- Analisis de coste de falsos positivos: con precision de 0,781 en la particion temporal, permite estimar el impacto operativo de las 16 falsas alarmas frente a 57 fraudos detectados en el conjunto de prueba, util para calibrar politicas de bloqueo.

## Benchmarks y rendimiento

Datos extraidos de `reports/metrics_*.json`, con intervalos de confianza al 95% calculados por bootstrap percentil (1.000 remuestras) sobre el conjunto de prueba. Precision, recall y F1 usan el umbral elegido por validacion cruzada.

| Configuracion | PR-AUC [IC 95%] | Precision [IC 95%] | Recall [IC 95%] | F1 [IC 95%] | Fraudos en prueba | Tasa de fraude train / test |
|---|---|---|---|---|---|---|
| random | 0,803 [0,722, 0,881] | 0,959 [0,913, 1,000] | 0,747 [0,660, 0,828] | 0,840 [0,777, 0,895] | 95 | 0,167% / 0,167% |
| temporal | 0,809 [0,729, 0,892] | 0,781 [0,687, 0,875] | 0,770 [0,672, 0,870] | 0,776 [0,702, 0,848] | 74 | 0,176% / 0,130% |
| temporal, sin `Hour` | 0,816 [0,735, 0,899] | 0,864 [0,776, 0,944] | 0,770 [0,672, 0,870] | 0,814 [0,742, 0,883] | 74 | 0,176% / 0,130% |

En la configuracion temporal, el modelo detecta 57 de 74 fraudos con 16 falsas alarmas entre 56.670 transacciones legitimas. La comparacion entre particion aleatoria y temporal muestra intervalos de PR-AUC solapados, por lo que este experimento no evidencia que la particion aleatoria sobreestime el rendimiento; al evaluarse sobre conjuntos de prueba distintos, la comparacion es solo aproximada. El efecto de la caracteristica `Hour` (bootstrap pareado de temporal menos sin `Hour`) arroja una diferencia de PR-AUC de -0,007 con intervalo [-0,019, +0,004], sin significacion estadistica.

## Requisitos de hardware

- Inferencia en CPU: al ser un Random Forest serializado con joblib, la inferencia no requiere GPU y puede ejecutarse en cualquier maquina con scikit-learn instalado.
- VRAM estimada: no aplica; no se requiere memoria de GPU.
- GPU recomendadas: no aplica para inferencia; el entrenamiento con Optuna puede acelerarse marginalmente con CPU multinucleo, pero no hay soporte GPU nativo en el pipeline.
- Cabe en GPU de consumo: no aplica; el cuello de botella es la memoria RAM para cargar el modelo, que es pequeno (el repositorio ocupa 0,0 GB).
- Opciones de despliegue: servidor HTTP con FastAPI o Flask envolviendo el `Pipeline` de scikit-learn, o exportacion a ONNX Runtime para reducir dependencias; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponible en la informacion proporcionada; en la practica, un Random Forest de este tamano suele resolver cada fila en el orden de microsegundos a pocos milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | PR-AUC reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| guilhermedaros/credit-card-fraud-rf | Random Forest (sklearn) | no disponible (100-400 arboles) | no aplica | 0,809 (temporal) | MIT | Hugging Face |
| XGBoost sobre `creditcardfraud` | Gradient boosting | no disponible | no aplica | no disponible | Apache 2.0 (libreria) | Requiere entrenamiento propio |
| LightGBM sobre `creditcardfraud` | Gradient boosting | no disponible | no aplica | no disponible | MIT (libreria) | Requiere entrenamiento propio |
| Regresion logistica sobre `creditcardfraud` | Modelo lineal | no disponible | no aplica | no disponible | depende de implementacion | Requiere entrenamiento propio |

No se dispone de resultados de benchmarks publicados para los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible. La comparacion se limita al tipo de modelo, licencia y forma de disponibilidad.

## Limitaciones y advertencias

- El propio autor declara que es un proyecto de aprendizaje, no un sistema de produccion; no debe desplegarse en un entorno real de deteccion de fraude sin validacion adicional.
- El conjunto de prueba contiene solo 74 fraudos, por lo que las metricas tienen una incertidumbre considerable, reflejada en intervalos de confianza amplios.
- El dataset subyacente corresponde a transacciones de tarjetas europeas en septiembre de 2013; el modelo puede no generalizar a otros mercados, epocas o patrones de fraude.
- Las caracteristicas `V1`-`V28` provienen de una PCA sobre datos originales no disponibles, lo que impide interpretar el modelo a nivel de variable original.
- Riesgo de deriva temporal: la tasa de fraude cae del 0,176% en entrenamiento al 0,130% en prueba, y el rendimiento podria degradarse con cambios en el comportamiento de los defraudadores.
- La particion aleatoria y la temporal se evaluan sobre conjuntos distintos, de modo que su comparacion es solo aproximada.
- La licencia MIT del artefacto no cubre necesariamente el dataset de origen, distribuido bajo Database Contents License (DbCL) v1.0, que impone sus propias condiciones.
- No se han documentado sesgos especificos ni evaluaciones de equidad; al tratarse de un dataset anonimizado por PCA, no es posible auditar sesgos por segmentos demograficos.
- El modelo no soporta lenguaje natural, vision ni otras modalidades; cualquier uso fuera de clasificacion tabular binaria queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guilhermedaros/credit-card-fraud-rf
- Repositorio de codigo: https://github.com/guiDaros/credit-card-fraud-detection
- Dataset en Kaggle: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
- Licencia del dataset (DbCL v1.0): https://opendatacommons.org/licenses/dbcl/1-0/
- Integracion continua (GitHub Actions): https://github.com/guiDaros/credit-card-fraud-detection/actions/workflows/ci.yml
- Articulo de referencia del dataset: Dal Pozzolo, Caelen, Johnson y Bontempi, "Calibrating Probability with Undersampling for Unbalanced Classification", IEEE CIDM 2015.
