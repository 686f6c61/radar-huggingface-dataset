# angellopez/aquascan-open-science-model

## Resumen

AquaScan National Groundwater Depth Model v1 es un modelo de regresion tabular desarrollado por el usuario angellopez en el marco del proyecto AquaScan Open Science. Su objetivo es predecir la profundidad historica al agua subterranea (en metros) a partir de 21 variables documentales y contextuales de caracteristicas hidrogeologicas en Espana. No es un modelo de lenguaje ni una red neuronal: es un `RandomForestRegressor` de scikit-learn serializado con joblib, pensado como linea base de investigacion reproducible.

El modelo se entrenó sobre 16.722 registros READY de profundidad al agua, extraidos de una instantanea nacional de 139.697 registros que cubre 48 provincias y 401 dominios hidrogeologicos. Tras aplicar el firewall de la Fase 0 (exclusion de 10 sitios sellados de San Antonio), la poblacion de modelado final abarca 44 provincias y 323 dominios. Sustituye a la linea base anterior GeoAI Context v0, entrenada sobre solo 563 registros de cinco dominios.

Su relevancia es metodologica: implementa evaluacion con separacion por grupos (proximidad de 500 m, provincia y dominio) para evitar fuga de datos, e incorpora intervalos conformales de incertidumbre y una politica de confianza que permite abstenerse en dominios con soporte debil. Es una referencia para modelado geoespacial con leakage-safe evaluation, no una herramienta operativa de deteccion de agua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestRegressor (scikit-learn 1.9.0) |
| Parametros totales | no disponible (150 arboles, max_depth=20, min_samples_leaf=5) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 21 caracteristicas) |
| Tipos de cuantizacion | no aplica (modelo tabular, no cuantizable) |
| Idiomas soportados | en (documentacion y metadatos) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un bosque aleatorio de regresion con 150 estimadores, profundidad maxima de 20 y minimo de 5 muestras por hoja (`random_state=42`). El preprocesado combina imputacion por mediana y `StandardScaler` para variables numericas, e imputacion por moda junto con `OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=10)` para categoricas. La entrada son 21 caracteristicas documentales y contextuales; la salida es `TARGET_DEPTH_TO_WATER` en metros.

El entrenamiento usa 16.722 registros READY con objetivo de profundidad al agua, filtrados del snapshot nacional de 139.697 registros. La validacion es leakage-safe: el mismo cluster de proximidad de 500 m, provincia o dominio nunca se reparte entre train y test. El firewall de la Fase 0 excluye 10 sitios sellados de San Antonio antes del agrupamiento, la evaluacion y el entrenamiento. La incertidumbre se estima con residuos absolutos conformales partidos a `alpha = 0.1`, y una politica de confianza (`confidence_policy.json`) marca dominios y provincias con soporte debil o no vistos.

## Capacidades

- Regresion tabular: predice profundidad historica al agua subterranea en metros a partir de 21 caracteristicas documentales y contextuales.
- Evaluacion con separacion por grupos: soporta validacion cruzada agrupada por proximidad de 500 m, provincia y dominio.
- Cuantificacion de incertidumbre: intervalos conformales al 90% y bandera de confianza por dominio y provincia.
- Mecanismo de abstencion: la politica de confianza puede marcar una prediccion como RED (abstenerse) cuando el dominio o la provincia tienen soporte insuficiente.
- Cobertura nacional: 44 de 48 provincias y 323 de 401 dominios presentes en el snapshot nacional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente predictivo sobre datos tabulares.

## Casos de uso

- Linea base de investigacion reproducible: sirve para replicar la evaluacion nacional de profundidad al agua del proyecto AquaScan y comparar futuros modelos fisicos o de aprendizaje automatico contra una referencia publica con licencia Apache-2.0.
- Priorizacion de campanas de campo: dado un conjunto de registros documentales de una zona, el modelo genera una estimacion de profundidad con intervalo conformal que ayuda a decidir donde merece la pena invertir en mediciones ERT o sismica.
- Comparacion contra mediciones fisicas: actua como prior estadistico frente a mediciones directas (ERT, sismica, GNSS) en experimentos futuros, permitiendo cuantificar la discrepancia entre registro documental y medicion de campo.
- Analisis de soporte por dominio: la politica de confianza permite identificar dominios con menos de 30 registros de entrenamiento (201 de 323) y abstenerse en ellos, lo que es util para auditorias de cobertura de datos.
- Docencia y divulgacion en geo-ciencia de datos: el modelo, serializado en joblib y con dependencias minimas (scikit-learn), es facil de cargar en notebooks para ilustrar evaluacion leakage-safe en datos geoespaciales.
- Investigacion sobre incertidumbre en modelos ambientales: los intervalos conformales al 90% (±31,62 m) y la cobertura empirica del 90,0% sirven como caso de estudio de calibracion de incertidumbre en regresion tabular con dominios heterogeneos.

## Benchmarks y rendimiento

| Regimen de evaluacion | RF MAE | Dummy (mediana) MAE | RF RMSE | RF R² |
|---|---:|---:|---:|---:|
| CV agrupada 5-fold (proximidad 500 m) | 11,52 m | 26,34 m | 23,28 m | 0,706 |
| Holdout por provincia (5 folds; 44 provincias) | 16,33 m | 27,26 m | 31,30 m | 0,502 |
| Holdout por dominio (21 dominios >=150 registros; ponderado) | 12,82 m | 23,14 m | 25,23 m | mediana 0,441 |

Las cifras son medianas entre folds, salvo la fila de holdout por dominio, donde MAE y RMSE se ponderan por el numero de registros de test de cada dominio y el R² es la mediana entre dominios. El RandomForest supera al dummy de mediana en los tres regimenes. En el holdout por dominio, el modelo supera al dummy en 20 de 21 dominios evaluados; el unico donde no lo hace es `Vega Media y Baja del Segura`. Los errores mas altos por dominio son `Campo de Cartagena` (36,30 m MAE, n=243), `Madrid-Talavera` (26,91 m MAE, n=174), `Peñón-Montgó-Bernia` (25,67 m MAE, n=164), `Campo de Dalías` (23,98 m MAE, n=972) y `Cresta del Gallo` (20,61 m MAE, n=150).

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU. Se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el modelo es un bosque de 150 arboles serializado en joblib.
- Memoria RAM: suficiente con unos pocos cientos de MB para cargar el modelo y preprocesadores en scikit-learn; no se especifica un minimo oficial.
- Opciones de despliegue: carga directa con `joblib.load` en Python con scikit-learn 1.9.0; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos neuronales.
- Latencia y throughput: no disponibles; al ser un bosque de 150 arboles sobre 21 caracteristicas, la inferencia por muestra es del orden de milisegundos en CPU, pero no se publican cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AquaScan National Groundwater Depth Model v1 | RandomForestRegressor (scikit-learn) | 150 arboles, max_depth=20 | no aplica (tabular) | MAE 11,52 m (CV agrupada) | Apache-2.0 | Hugging Face |
| AquaScan GeoAI Context v0 (tag `v0-5domain`) | Linea base tabular previa | no disponible | no aplica (tabular) | no disponible | Apache-2.0 | Hugging Face (tag) |
| Alternativas de regresion tabular para hidrogeologia | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de terceros en la misma categoria (regresion tabular de profundidad al agua a escala nacional) en la documentacion proporcionada.

## Limitaciones y advertencias

- Sin validacion de campo: no se ha realizado validacion con ERT, sismica ni GNSS; el modelo predice a partir de registros documentales historicos.
- Objetivo historico: la prediccion es la mediana de observaciones fechadas, no el nivel actual del agua; no debe interpretarse como nivel presente.
- No discrimina pozos secos: no predice presencia de agua ni clasifica pozos secos; no es un detector de agua subterranea.
- Soporte desigual por dominio: de los 323 dominios de modelado, 122 tienen al menos 30 registros y 201 tienen entre 1 y 29; el holdout por dominio solo evalua los 21 dominios con al menos 150 registros. Las predicciones en dominios con soporte debil no tienen validacion a nivel de dominio.
- Intervalo de incertidumbre amplio: el intervalo conformal al 90% es de ±31,62 m (anchura 63,25 m) y es marginal sobre la poblacion nacional, no una garantia por sitio; el objetivo abarca de 0,00 a 542,50 m.
- Holdout por provincia es el regimen mas dificil (R² de 0,502): el rendimiento depende fuertemente de la provincia retenida.
- Politica de confianza: una bandera RED implica abstenerse, no que la prediccion puntual sea valida.
- Restricciones de uso: la model card prohibe explicitamente el uso operativo, comercial o en decisiones criticas de seguridad, inversion o perforacion; no sustituye un estudio hidrogeologico ni una campana de campo.
- Idiomas: la documentacion y metadatos estan solo en ingles.
- Licencia: Apache-2.0 permite uso comercial del codigo y los pesos, pero la model card restringe el uso comercial del modelo por motivos de validez cientifica, no por licencia.

## Enlaces

- Hugging Face: https://huggingface.co/angellopez/aquascan-open-science-model
- Tag de la version anterior v0-5domain: https://huggingface.co/angellopez/aquascan-open-science-model/tree/v0-5domain
- Repositorio del proyecto AquaScan Open Science: https://github.com/angelopezvpb/aquascan-open-science
