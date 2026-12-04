# aidancoit9203/tennis-elo-match-predictor

## Resumen

`tennis-elo-match-predictor` es un clasificador binario tabular, no un modelo de lenguaje, desarrollado por el usuario de Hugging Face aidancoit9203. Predice el resultado de partidos de tenis individuales del circuito ATP y WTA a partir de variables estrictamente previas al partido: rating Elo general, Elo por superficie, estadisticas rodantes de saque, diferencias de ranking oficial, forma reciente y historial de enfrentamientos directos. Su interes practico reside en que aborda un problema de prediccion deportiva con una construccion de caracteristicas libre de fuga de informacion (zero-leakage) y con calibracion de probabilidades, algo que muchos modelos de apuestas y analitica deportiva descuidan.

Tecnicamente es un `XGBClassifier` regularizado envuelto en un `CalibratedClassifierCV` con calibracion sigmoide de Platt, implementado sobre scikit-learn y serializado con joblib. No dispone de parametros en el sentido de un transformer ni de ventana de contexto: opera sobre un vector de caracteristicas tabulares de tamano fijo definido en `feature_schema.json`. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia actual deriva de la evaluacion cronologica fuera de muestra sobre 21.274 partidos de 2026, donde supera a las lineas base de Elo logistico, Elo por superficie y ranking oficial en exactitud, ROC-AUC, log-loss y Brier score, con un error de calibracion esperado (ECE) de 0.0090. La licencia MIT facilita su reutilizacion comercial, aunque el rendimiento debe interpretarse dentro del dominio concreto del tenis profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (`XGBClassifier` regularizado) con calibracion sigmoide de Platt (`CalibratedClassifierCV`) |
| Parametros totales | no disponible (modelo de arboles; numero de arboles y profundidad no declarados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de vector fijo; esquema en `feature_schema.json`) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; etiquetas de entrada en ingles segun la model card) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (serializacion joblib de scikit-learn); incluye `feature_schema.json` y `metrics.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador de gradient boosting sobre arboles (XGBoost) con regularizacion, cuya salida de probabilidad se recalibra mediante un `CalibratedClassifierCV` con sigmoide de Platt ajustado sobre un conjunto de calibracion independiente. La construccion de caracteristicas es estrictamente cronologica: los ratings Elo generales y por superficie, los conteos de head-to-head, la forma de los ultimos 10 partidos y las estadisticas de saque con ponderacion exponencial (porcentaje de primeros saques, puntos ganados con primer y segundo saque, tasa de aces, tasa de dobles faltas y porcentaje de bolas de break salvadas) se calculan solo con informacion anterior a cada partido. El periodo 2019-2021 se usa como calentamiento del estado Elo y de saque y queda excluido del ajuste.

El conjunto de entrenamiento cubre del 2 de enero de 2022 al 30 de junio de 2025 con 62.276 partidos; la calibracion usa del 1 de julio al 14 de diciembre de 2025 con 9.289 partidos; y el test fuera de muestra abarca del 2 de enero al 1 de diciembre de 2026 con 21.274 partidos. El universo incluye partidos completados de nivel tour y Challenger (Grand Slams, Masters 1000, ATP/WTA 500/250/125, Finals y Challengers). Las etiquetas Jugador A / Jugador B se balancean de forma determinista 50/50 mediante un hash del identificador de partido para evitar sesgo hacia la columna del ganador. No se documenta uso de RLHF ni de datos sinteticos.

## Capacidades

- Prediccion binaria del resultado de un partido de tenis individual con probabilidad calibrada.
- Integracion de Elo general y Elo especifico por superficie (tierra batida, hierba, dura).
- Uso de estadisticas rodantes de saque: primer saque, puntos ganados con primer y segundo saque, aces, dobles faltas y bolas de break salvadas.
- Incorporacion de diferencias de ranking oficial, puntos de ranking en escala logaritmica, edad, dias de descanso y partidos jugados.
- Modelado de forma reciente (ultimos 10 partidos) y de historial head-to-head.
- Soporte de contexto de partido: superficie, formato al mejor de 3 o 5 sets y circuito (ATP o WTA).
- Inferencia standalone mediante `inference.py` con la funcion `predict_match`.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto: es un modelo tabular de clasificacion.

## Casos de uso

- Analisis previo de partidos para medios y blogs especializados: dado un enfrentamiento concreto, el modelo devuelve una probabilidad calibrada que puede citarse como referencia cuantitativa junto al analisis cualitativo, gracias a su ECE de 0.0090 en el test de 2026.
- Investigacion en analitica deportiva: sirve como linea base solida frente a modelos Elo logisticos y de ranking oficial, con metricas reproducibles en `metrics.json` y un notebook de entrenamiento y evaluacion incluido.
- Evaluacion de estrategias de apuestas y trading deportivo: la calibracion de Platt permite comparar la probabilidad del modelo con las cuotas implicitas del mercado y detectar desviaciones, siempre con las advertencias de riesgo financiero correspondientes.
- Herramientas de scouting y previsualizacion para aficionados: integracion en una web o aplicacion que reciba los atributos de ambos jugadores y la superficie y muestre un porcentaje de victoria, usando el modulo `inference.py`.
- Segmentacion por circuito y superficie: el rendimiento documentado por segmentos (ATP, WTA, tierra, hierba, dura) permite construir paneles comparativos o informes automaticos por torneo.
- Docencia y prototipado de pipelines de machine learning tabular: el repositorio ilustra construccion de caracteristicas sin fuga temporal, calibracion y evaluacion cronologica, reutilizable como plantilla para otros deportes.
- Monitorizacion de forma y saque: al ponderar exponencialmente las estadisticas de saque recientes, el modelo puede emplearse para detectar jugadores cuyo rendimiento reciente se desvia de lo que su Elo sugiere.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split fuera de muestra cronologico de 2026 (N=21.274). No verificados de forma independiente.

| Modelo | N test | Accuracy | ROC-AUC | Log-loss | Brier | ECE (10 bins) |
|---|---:|---:|---:|---:|---:|---:|
| XGBoost calibrado (este modelo) | 21.274 | 0.6715 | 0.7361 | 0.6025 | 0.2079 | 0.0090 |
| Elo general, regresion logistica | 21.274 | 0.6472 | 0.7054 | 0.6255 | 0.2181 | 0.0159 |
| Elo por superficie, regresion logistica | 21.274 | 0.6421 | 0.6950 | 0.6339 | 0.2216 | 0.0208 |
| Ranking oficial | 21.274 | 0.6319 | 0.6858 | 0.6390 | 0.2242 | 0.0204 |

Rendimiento por segmento en el test de 2026:

| Segmento | N | Accuracy | ROC-AUC | Log-loss | Brier |
|---|---:|---:|---:|---:|---:|
| tour=ATP | 15.094 | 0.6706 | 0.7335 | 0.6048 | 0.2088 |
| tour=WTA | 6.180 | 0.6738 | 0.7423 | 0.5968 | 0.2056 |
| surface=Tierra batida | 8.681 | 0.6752 | 0.7426 | 0.5976 | 0.2057 |
| surface=Hierba | 1.367 | 0.6496 | 0.7104 | 0.6197 | 0.2159 |
| surface=Dura | 11.226 | 0.6714 | 0.7340 | 0.6041 | 0.2086 |

Importancia de caracteristicas por ganancia relativa (top 5): `elo_expected_prob` 0.2992, `elo_diff` 0.2578, `surface_elo_expected_prob` 0.0733, `rank_points_log_diff` 0.0576, `surface_elo_diff` 0.0504.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU; el modelo es un conjunto de arboles XGBoost serializado en joblib y se ejecuta en CPU. El tamano del repositorio es de 0.0 GB, por lo que la huella en memoria es minima (del orden de decenas o pocos cientos de MB, no cuantificado en la model card).
- GPU recomendadas: no necesarias. XGBoost puede acelerarse con GPU, pero para inferencia por lotes pequenos o puntual no aporta ventaja.
- Cabe en cualquier equipo consumer: portatil convencional, Raspberry Pi o contenedor ligero, siempre que se instalen las dependencias de `requirements.txt` (scikit-learn, xgboost, joblib).
- Opciones de despliegue: ejecucion directa con Python mediante `inference.py`; servicio HTTP envolviendo `predict_match` con FastAPI o Flask; integracion en notebooks o pipelines de scikit-learn. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la model card. Para un XGBoost tabular de este tipo se espera latencia de milisegundos por prediccion en CPU, pero no se ha publicado una medicion concreta.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrada | Accuracy (test 2026) | ROC-AUC | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| XGBoost calibrado (este modelo) | Gradient boosting calibrado | Elo, saque, ranking, forma, H2H | 0.6715 | 0.7361 | MIT | Hugging Face |
| Elo general, regresion logistica | Regresion logistica | Elo general | 0.6472 | 0.7054 | no disponible | Linea base del autor |
| Elo por superficie, regresion logistica | Regresion logistica | Elo por superficie | 0.6421 | 0.6950 | no disponible | Linea base del autor |
| Ranking oficial | Regla/heuristica | Ranking ATP/WTA | 0.6319 | 0.6858 | no disponible | Linea base del autor |

Las tres alternativas son lineas base definidas por el propio autor en la model card, no modelos publicos independientes. No se dispone de informacion sobre otros modelos comparables de terceros con los que contrastar parametros, contexto o licencia.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo predice partidos de tenis individual ATP/WTA y Challenger; no es transferible a otros deportes ni a tareas de lenguaje.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); no han sido replicados de forma independiente.
- El rendimiento en hierba es notablemente inferior (accuracy 0.6496, ROC-AUC 0.7104) que en tierra batida o dura, probablemente por el menor volumen de partidos (1.367 en el test).
- Depende de la calidad y puntualidad de las estadisticas de entrada; valores ausentes o mal calculados degradan la prediccion. El esquema de valores faltantes esta en `feature_schema.json`, pero no se detalla su tratamiento en la model card.
- Riesgo de deriva temporal: los ratings Elo y las estadisticas rodantes deben recalcularse cronologicamente; reutilizar valores desactualizados o introducir informacion posterior al partido invalida la prediccion.
- No se documentan sesgos demograficos ni analisis de equidad; el modelo se entrena con datos historicos de circuitos profesionales, lo que puede reflejar sesgos presentes en esos datos.
- Uso comercial permitido por la licencia MIT, pero sin garantias; el autor no ofrece soporte ni mantenimiento y el repositorio registra 0 descargas.
- No debe interpretarse como recomendacion de apuestas: la calibracion ayuda a estimar probabilidades, pero no garantiza rentabilidad frente a casas de apuestas con margen.
- No se especifican hiperparametros, numero de arboles ni profundidad, lo que limita la reproducibilidad completa del ajuste a partir de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidancoit9203/tennis-elo-match-predictor
- Dataset de prediccion con Elo: https://huggingface.co/datasets/aidancoit9203/tennis-match-prediction-elo-dataset
- Dataset de tenis: https://huggingface.co/datasets/aidancoit9203/tennis-dataset
- Cito Tennis API (datos en vivo y archivo historico): https://citoapi.com/tennis-api/
- TennisDataset.com (hub de datasets de investigacion): https://tennisdataset.com/
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio de codigo independiente: no disponible (el codigo de inferencia y el notebook estan dentro del repositorio del modelo)
