# AskarT/flight-delay-catboost

## Resumen

flight-delay-catboost es un clasificador binario tabular que estima la probabilidad de que un vuelo domestico estadounidense llegue con mas de 15 minutos de retraso, la definicion de la FAA. Lo desarrolla AskarT (Askar Turanazarov) como artefacto del servicio Flight Delay Prediction & Risk Analysis, publicado en Hugging Face con licencia MIT. No es un modelo de lenguaje: es un pipeline de scikit-learn compuesto por un transformador de caracteristicas propio (`FlightFeatureEngineer`) y un `CatBoostClassifier` de gradient boosting, empaquetado con joblib.

El modelo resuelve un problema de prediccion tabular con datos conocidos en el momento de la programacion: aerolinea, aeropuertos de origen y destino, fecha, hora de salida programada, distancia y duracion programada. La variante principal, denominada modelo meteorologico, incorpora ademas ocho variables categoricas derivadas de informes METAR horarios de 2015 (viento, visibilidad, precipitacion y fenomenos adversos en origen y destino). El repositorio ocupa 0,6 GB e incluye tres variantes (meteorologica, compacta y completa) mas un fichero de calibracion.

Su relevancia practica esta en la metodologia de evaluacion: el autor demuestra que los modelos entrenados con particiones aleatorias sobreestiman el rendimiento (ROC-AUC 0,78) frente a la evaluacion sobre dias completos no vistos (0,63-0,64), y documenta que la incorporacion de meteorologia eleva el ROC-AUC en dias retenidos de 0,659 a 0,699. Es un caso util para estudiar fuga temporal en datos tabulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: transformador `FlightFeatureEngineer` + `CatBoostClassifier` (gradient boosting sobre arboles de decision) |
| Parametros totales | no disponible (el modelo se define por hiperparametros, no por recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular: 13 columnas de vuelo; la variante meteorologica anade 8 columnas categoricas) |
| Tipos de cuantizacion | no aplica; se distribuyen artefactos joblib con compresion 3 |
| Idiomas soportados | en (etiquetas y variables en ingles; los datos son de vuelos de EE. UU.) |
| Licencia | MIT |
| Formato de pesos | `.pkl` (joblib) para los pipelines; `.json` para la calibracion isotonica |

Hiperparametros del modelo meteorologico: 2500 arboles, profundidad 7, `scale_pos_weight=4.2`, `max_ctr_complexity=2`. La variante completa usa `max_ctr_complexity=4` (valor por defecto) y la compacta `max_ctr_complexity=3`.

| Fichero | Tamano | Contenido |
|---|---|---|
| `model_pipeline_weather.pkl` | 40 MB | Modelo meteorologico (por defecto en la demo) |
| `calibration_weather.json` | 8 KB | Calibracion isotonica, umbral y bandas de riesgo |
| `model_pipeline_compact.pkl` | 114 MB | Variante compacta del diploma |
| `model_pipeline_main.pkl` | 433 MB | Variante completa de referencia |

## Arquitectura y entrenamiento

El modelo es un clasificador de gradient boosting CatBoost sobre caracteristicas tabulares, precedido de un transformador personalizado que deriva variables de vuelo (ruta, dia, mes, hora, distancia, duracion). CatBoost almacena tablas de contadores (CTR) para combinaciones de variables categoricas; la ruta por si sola ronda los 4200 valores, y limitar la complejidad de esas combinaciones reduce drasticamente el tamano del artefacto (de 433 MB y unos 1,5 GB de RAM a 114 MB y unos 0,6 GB de RAM con `max_ctr_complexity=3`).

Los datos de entrenamiento proceden del dataset 2015 Flight Delays and Cancellations del US DOT. El modelo completo se entrena sobre las primeras 2,1 millones de filas con un 20 % de retencion; el modelo meteorologico se entrena con todo 2015 excepto 73 dias completos reservados para evaluacion. Las variables meteorologicas se extraen de informes METAR horarios de 2015 del Iowa Environmental Mesonet (IEM ASOS): condiciones mas adversas de la hora en origen durante la hora de salida y en destino durante la hora de llegada. Las categorias son viento (ligero <10 kt, moderado 10-19, fuerte 20-33, temporal >=34), visibilidad (buena >=5 mi, reducida 1-5, pobre <1), precipitacion (ninguna, lluvia, nieve, engelante) y fenomenos (ninguno, niebla, tormenta, engelante, otro). La salida cruda esta inflada por el peso de clase (media 0,41) y se corrige con calibracion isotonica (ECE de 0,233 a 0,012).

## Capacidades

- Clasificacion binaria tabular: probabilidad de retraso en llegada superior a 15 minutos.
- Prediccion con informacion disponible en el momento de la programacion (sin datos de vuelo en tiempo real).
- Variante meteorologica con condiciones METAR esperadas en origen y destino.
- Calibracion de probabilidades mediante regresion isotonica, con umbral ajustable y bandas de riesgo (baja, moderada, alta, critica).
- Explicabilidad mediante SHAP en el servicio asociado.
- Estimacion de perdida esperada basada en criterios de la FAA en la aplicacion de demostracion.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador tabular.

## Casos de uso

- Priorizacion de asistencia en aeropuertos: el modelo asigna una banda de riesgo a cada vuelo programado; en la banda critica (p >= 0,35) se observo un 48,5 % de retrasos reales, lo que permite dirigir personal de atencion al pasajero hacia esos vuelos.
- Planificacion de tripulaciones y rotaciones: con probabilidades calibradas por ruta y hora, los operadores pueden anadir margen en las conexiones con mayor riesgo y reducir el efecto en cadena de un retraso.
- Gestion de inventario de catering y combustible: la probabilidad de retraso por vuelo permite ajustar consumos y stocks con antelacion, usando solo datos de programacion y pronostico meteorologico.
- Comunicacion proactiva al pasajero: la banda de riesgo alta o critica puede disparar avisos y opciones de reubicacion antes de que el retraso se materialice, con la ventaja de que la prediccion no requiere datos en vivo.
- Analisis de riesgo para aseguradoras y agregadores de viaje: el modelo produce una probabilidad calibrada y una estimacion de perdida esperada, adecuadas para tarificar coberturas de retraso por ruta y temporada.
- Investigacion sobre validacion temporal: el repositorio documenta el contraste entre particion aleatoria (ROC-AUC 0,786) y dias completos no vistos (0,63-0,64), y sirve como referencia metodologica para proyectos de prediccion tabular con dependencia temporal.
- Docencia y prototipado: el pipeline completo con transformador y calibracion es un ejemplo reproducible de CatBoost con variables categoricas de alta cardinalidad y ajuste de umbral por coste asimetrico.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Tarea y conjunto | Metrica | Valor |
|---|---|---|
| Retraso en llegada >15 min, 73 dias no vistos (modelo meteorologico) | ROC-AUC | 0,698 |
| Retraso en llegada >15 min, 73 dias no vistos (modelo meteorologico) | Recall @ umbral calibrado 0,20 | 0,545 |
| Retraso en llegada >15 min, 73 dias no vistos (modelo meteorologico) | Precision @ umbral calibrado 0,20 | 0,309 |
| Retraso en llegada >15 min, 73 dias no vistos (modelo meteorologico) | PR-AUC | 0,368 |
| Retraso en llegada >15 min, 20 % retencion de las primeras 2,1 M filas (modelo completo) | ROC-AUC | 0,786 |
| Retraso en llegada >15 min, 20 % retencion (modelo completo) | Recall @ umbral 0,37 | 0,818 |
| Retraso en llegada >15 min, 20 % retencion (modelo completo) | Precision @ umbral 0,37 | 0,306 |
| Retraso en llegada >15 min, 20 % retencion (modelo compacto) | ROC-AUC | 0,779 |
| Retraso en llegada >15 min, 20 % retencion (modelo compacto) | Recall @ umbral 0,37 | 0,822 |
| Retraso en llegada >15 min, 20 % retencion (modelo compacto) | Precision @ umbral 0,37 | 0,297 |

Evaluacion sobre los 73 dias retenidos (1.116.989 vuelos, proporcion de retraso 0,179) por bandas de riesgo calibradas:

| Banda de riesgo (p calibrada) | Vuelos | Retrasados en realidad |
|---|---|---|
| Baja, < 0,12 | 35,8 % | 8,3 % |
| Moderada, 0,12-0,20 | 32,1 % | 16,1 % |
| Alta, 0,20-0,35 | 24,9 % | 25,4 % |
| Critica, >= 0,35 | 7,2 % | 48,5 % |

El autor indica que el mismo esquema sin meteorologia obtiene ROC-AUC 0,659 en los 73 dias retenidos, frente a 0,699 con meteorologia.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. Consumo de RAM tras carga de aproximadamente 0,4 GB para el modelo meteorologico, 0,6 GB para el compacto y 1,5 GB para el completo.
- GPU: no necesaria; CatBoost puede usar GPU para entrenamiento, pero la inferencia de este pipeline es viable en CPU.
- Cabe en cualquier equipo de consumo: los requisitos de memoria son inferiores a 1 GB en las variantes meteorologica y compacta.
- Despliegue: el artefacto es un `.pkl` de joblib que se carga con scikit-learn y CatBoost en Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje. La demo publica usa Streamlit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrada | ROC-AUC reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flight-delay-catboost (meteorologico) | CatBoost tabular | Vuelo + METAR | 0,698 en 73 dias no vistos | MIT | Hugging Face |
| flight-delay-catboost (completo) | CatBoost tabular | Vuelo | 0,786 en particion aleatoria; 0,63-0,64 en fechas nuevas segun el autor | MIT | Hugging Face |
| Alternativas publicas de prediccion de retrasos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio autor.

## Limitaciones y advertencias

- Ambito geografico y temporal: entrenado exclusivamente con vuelos domesticos de EE. UU. de 2015; el rendimiento en otras regiones o anos no esta evaluado.
- Fuga temporal: las particiones aleatorias inflan el ROC-AUC (0,78 frente a 0,63-0,64 en fechas nuevas); cualquier evaluacion debe hacerse con dias completos retenidos.
- Uso con pronostico: el modelo aprendio de meteorologia observada; con pronostico el rendimiento es inferior, segun el propio autor.
- Precision limitada: en el umbral calibrado 0,20 la precision es 0,309, es decir, aproximadamente dos tercios de las alertas son falsos positivos.
- Calibracion obligatoria: la salida cruda esta inflada por `scale_pos_weight=4.2`; sin aplicar `calibration_weather.json` las probabilidades no son interpretables.
- Umbral dependiente del coste: el umbral 0,20 asume que un retraso no detectado cuesta unas cuatro falsas alarmas; otro perfil de coste exige recalibrar.
- Sesgos: pueden aparecer sesgos por aerolinea, aeropuerto o ruta derivados de la distribucion del dataset de 2015, no documentados por el autor.
- Riesgo de alucinacion: no aplica en el sentido de los modelos generativos, pero el modelo puede producir probabilidades erroneas fuera de la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Mantenimiento: el repositorio registra 0 descargas y 0 likes, y los resultados del model-index figuran como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AskarT/flight-delay-catboost
- Demo en vivo: https://flight-delay-askar.streamlit.app
- Pagina del proyecto (Space): https://huggingface.co/spaces/AskarT/flight-delay-risk
- Repositorio del servicio: https://github.com/Askar-Turanazarov/FlightDelay-Service
- Scripts de entrenamiento del modelo meteorologico: https://github.com/Askar-Turanazarov/FlightDelay-Service/tree/main/training/weather
- Dataset US DOT Flight Delays: https://huggingface.co/datasets/usdot/flight-delays
