# ayanjawed/transitpulse-planning-model

## Resumen

TransitPulse planning model es un modelo de regresion tabular desarrollado por ayanjawed como proyecto del curso CT-378 Machine Learning. Predice la afluencia horaria de pasajeros en rutas de autobus (pasajeros por ruta-hora) a partir de informacion conocida de antemano: ruta, fecha, hora, horario programado y meteorologia. No es un modelo de lenguaje ni una red neuronal: es un pipeline de scikit-learn que combina codificacion one-hot con un `HistGradientBoostingRegressor`.

El modelo esta pensado para planificacion hipotetica ("what-if") sobre las 24 rutas de autobus de la MTA de Nueva York con las que fue entrenado, usando datos de enero a septiembre de 2025. Su relevancia es practica y acotada: ofrece una linea base ligera (por debajo de 50 MB) para estimar demanda de transporte publico sin necesidad de datos recientes de afluencia, algo que las aplicaciones de demostracion publicadas explotan directamente.

La arquitectura es un `sklearn.pipeline.Pipeline` con `HistGradientBoostingRegressor` (learning_rate 0,05, max_iter 500, max_leaf_nodes 63), seleccionado por MAE de validacion entre modelos cuyo fichero guardado no superase los 50 MB. El contexto, en el sentido de ventana de tokens, no aplica: se trata de un modelo tabular que consume una fila de 19 caracteristicas por prediccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: one-hot encoding de `bus_route` y `borough` + `HistGradientBoostingRegressor` (learning_rate 0,05, max_iter 500, max_leaf_nodes 63) |
| Parametros totales | no disponible (modelo de arboles, no aplica el concepto de parametros de red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; consume una fila de 19 caracteristicas por prediccion) |
| Tipos de cuantizacion | no disponible (no aplica; serializacion via joblib) |
| Idiomas soportados | no disponible (no procesa texto libre; las entradas categoricas son identificadores de ruta y borough) |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | joblib (`planning_model.joblib`), requiere scikit-learn 1.9.1 |

## Arquitectura y entrenamiento

El modelo es un pipeline supervisado de regresion tabular. La primera etapa aplica codificacion one-hot a las variables categoricas `bus_route` y `borough`; la segunda es un `HistGradientBoostingRegressor` con `learning_rate` 0,05, `max_iter` 500 y `max_leaf_nodes` 63. La seleccion se hizo por MAE de validacion entre candidatos cuyo artefacto serializado no superase los 50 MB; un Random Forest obtenia una precision similar pero pesaba unos 110 MB. Las 19 columnas de entrada son: `bus_route`, `borough`, `gtfs_n_stops`, `gtfs_max_stops_per_trip`, `sched_trips_hr`, `sched_headway_min`, `sched_trips_day`, `temperature_2m`, `precipitation`, `snowfall`, `wind_speed_10m`, `hour`, `day_of_week`, `is_weekend`, `hour_sin`, `hour_cos`, `is_am_peak`, `is_pm_peak`, `is_holiday`, `is_school_day`.

Los datos proceden de cuatro fuentes: MTA Bus Hourly Ridership (NY Open Data, dataset `gxb3-akrn`) agregado a una fila por ruta y hora; los horarios estaticos GTFS de la MTA (snapshot de 2026, no el servicio de 2025 que genero la afluencia); meteorologia historica de Open-Meteo para las coordenadas de Nueva York (un valor horario para toda la ciudad, licencia CC BY 4.0); y festivos federales de EE. UU. (paquete `holidays`) mas un calendario escolar aproximado de NYC escrito a mano. El conjunto final son ocho ventanas de dos semanas entre enero y septiembre de 2025, 24 rutas y 64.512 filas ruta-hora; las horas ausentes se rellenan con 0 pasajeros. La particion es temporal por dias completos: entrenamiento del 2025-01-13 al 2025-07-14, validacion del 2025-07-15 al 2025-09-04 y test del 2025-09-05 al 2025-09-28 (17 dias, evaluado una sola vez); el modelo final se reajusta con entrenamiento mas validacion antes del test. No se documenta RLHF, DPO ni ninguna innovacion de decodificacion, por no tratarse de un modelo generativo.

## Capacidades

- Prediccion de afluencia horaria de pasajeros (pasajeros por ruta-hora) para las 24 rutas de autobus de la MTA incluidas en el entrenamiento.
- Regresion tabular supervisada sobre 19 caracteristicas conocidas de antemano (ruta, borough, horario programado, meteorologia, calendario y codificaciones ciclicas de la hora).
- Planificacion hipotetica ("what-if"): permite variar entradas como la meteorologia o la fecha para explorar escenarios de demanda.
- Acepta fechas posteriores al periodo de entrenamiento (hasta 2027-06-30 en las aplicaciones) usando previsiones meteorologicas de Open-Meteo, con la advertencia de que son estimaciones toscas.
- Las aplicaciones de demostracion muestran cada prediccion con un intervalo de ±56 pasajeros (el MAE de validacion).
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades de agente, vision, audio ni modo de pensamiento; no es un modelo generativo.

## Casos de uso

- Planificacion de frecuencias en las 24 rutas de la MTA: el modelo estima pasajeros por ruta-hora a partir del horario programado (`sched_trips_hr`, `sched_headway_min`), lo que permite comparar escenarios de headway antes de publicar un cambio de servicio.
- Analisis de sensibilidad meteorologica: variando `temperature_2m`, `precipitation`, `snowfall` y `wind_speed_10m` se puede explorar como cambia la demanda prevista, util para planes de contingencia invernal, con la cautela de que el autor advierte que la meteorologia actua en parte como indicador de estacion.
- Evaluacion de impacto de festivos y calendario escolar: las columnas `is_holiday` e `is_school_day` permiten cuantificar la demanda esperada en dias atipicos y ajustar refuerzos de flota.
- Herramienta docente y de demostracion: las dos aplicaciones publicas (Hugging Face Space y Streamlit) ejecutan el modelo en el navegador, lo que sirve como ejemplo reproducible de un flujo completo de datos, entrenamiento y despliegue para cursos de machine learning.
- Linea base para modelos de demanda mas complejos: con MAE 65,4 frente a 78,0 de la linea base de medias historicas, sirve como referencia contra la que medir modelos que si usan afluencia reciente (el modelo de historial separado alcanza MAE 39,0).
- Estimacion rapida sin datos recientes: al no requerir afluencia observada reciente, es adecuado para escenarios donde no se dispone de esa telemetria, a costa de una precision menor.

## Benchmarks y rendimiento

| Modelo | MAE (pasajeros) | RMSE | R2 |
|---|---|---|---|
| Planning model (este modelo) | 65,4 | 113,3 | 0,92 |
| Linea base: media de entrenamiento por ruta, hora y laborable/fin de semana | 78,0 | 129,4 | 0,89 |

La ruta-hora media del periodo de test tiene 450 pasajeros, por lo que el error equivale a aproximadamente el 14,5 %. Un modelo de historial separado (que usa afluencia reciente) alcanza MAE 39,0 pero no se despliega por necesitar datos recientes. Otras comprobaciones: MAE 53,0 frente a 68,9 de la linea base en validacion leave-one-window-out, y MAE 111 frente a 132 de la linea base en rutas no vistas.

## Requisitos de hardware

- Inferencia en CPU: el artefacto es un fichero joblib por debajo de 50 MB; no requiere GPU.
- VRAM estimada: no aplica (modelo de arboles tabular, no hay inferencia en GPU).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo: el limite practico es la memoria RAM para cargar scikit-learn y el modelo, no la GPU.
- Opciones de despliegue: carga directa con `joblib.load("planning_model.joblib")` usando scikit-learn 1.9.1; las demostraciones publicas usan un Hugging Face Space y una aplicacion Streamlit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TransitPulse planning model | no aplica (arboles) | no aplica | MAE 65,4; R2 0,92 en test | other | Hugging Face + demo |
| Random Forest del mismo proyecto | no aplica (arboles) | no aplica | precision similar, fichero de unos 110 MB | no disponible | no desplegado |
| Modelo de historial del mismo proyecto | no aplica | no aplica | MAE 39,0 | no disponible | no desplegado (requiere datos recientes) |
| Linea base de medias por ruta, hora y laborable/fin de semana | no aplica | no aplica | MAE 78,0; R2 0,89 | no disponible | referencia interna |

No se dispone de comparacion con modelos externos de prediccion de demanda de transporte en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura muy reducida: solo 24 rutas y ocho ventanas de dos semanas en un ano; el test son 17 dias, por lo que las diferencias pequenas no son significativas.
- Cambios de nivel de servicio no modelados: algunas rutas cambiaron de nivel durante el ano (Q58, Q10 y Q65 alrededor de un 35 % menos; Q25 alrededor de un 32 % mas desde el verano); el error en esas rutas es aproximadamente tres veces mayor.
- La meteorologia aporta poco y en parte como indicio de estacion; no es evidencia de causalidad sobre la afluencia.
- La meteorologia es un unico valor para toda la ciudad y el test uso datos registrados, no previsiones, por lo que el uso real tendra mayor error.
- El horario GTFS es un snapshot de 2026, no el servicio de 2025 que genero la afluencia; el calendario escolar es aproximado y la redaccion de la licencia no se verifico de forma independiente.
- Solo datos de Nueva York; el autor no hace ninguna afirmacion sobre Karachi.
- Licencia "other" sin terminos detallados: verificar antes de cualquier uso comercial. Los datos de MTA no declaran licencia y se rigen por los terminos de uso de NY Open Data.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de extrapolacion: las predicciones para fechas fuera del periodo de entrenamiento (especialmente marzo y de octubre a diciembre, no vistos) son estimaciones toscas.
- No soporta otras rutas ni otras ciudades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayanjawed/transitpulse-planning-model
- Demo en Hugging Face Space: https://huggingface.co/spaces/ayanjawed/TransitPulse
- Demo en Streamlit: https://ml-project-wuwhhjv3aqsnuxh5x5tdwi.streamlit.app/
- Codigo, constructor de datos y notebooks: https://github.com/ayanmirza99/ML-Project
- MTA Bus Hourly Ridership (NY Open Data, dataset `gxb3-akrn`): https://data.ny.gov/
- Horarios GTFS de la MTA: https://www.mta.info/developers
- Open-Meteo: https://open-meteo.com/
