# ArielGiamportone/mararg-forecast

## Resumen

MarArg es un conjunto de modelos estadísticos de pronóstico mensual de desembarques pesqueros marítimos en Argentina, desglosados por puerto, especie y tipo de flota. Lo desarrolla Ariel Giamportone y se publica en Hugging Face como un repositorio de objetos `joblib` entrenados con `statsmodels`, orientado a la pipeline `time-series-forecasting`. No es un modelo de lenguaje ni una red neuronal: es una colección de 26 series temporales con un modelo seleccionado por serie (ingenuo estacional, ETS amortiguado sobre log o SARIMA estacional sobre log).

El sistema se reentrena mensualmente mediante GitHub Actions con datos oficiales de la Subsecretaría de Pesca y Acuicultura (desde 2014) y del Ministerio de Agricultura, Ganadería y Pesca para el total 2010-2013, y se sirve a través de una API FastAPI en Render y una aplicación Streamlit. La selección de modelo se hace por serie minimizando el MASE en una evaluación con origen móvil (36 orígenes, horizonte de 12 meses), publicando el ingenuo estacional cuando ningún modelo lo supera, lo que ocurre en 4 de las 26 series.

Su relevancia radica en la trazabilidad metodológica y en la infraestructura de monitorización: cada pronóstico emitido se archiva y se compara con lo observado, y cada serie publica un intervalo del 80 % cuya cobertura se mide empíricamente. Es un ejemplo de pronóstico estadístico reproducible con datos abiertos, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos estadisticos univariados: ingenuo estacional, ETS amortiguado sobre log y SARIMA(1,0,1)(0,1,1)12 sobre log |
| Parametros totales | No aplica (modelos estadisticos, no redes neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; horizonte de pronostico de 12 meses, con 36 origenes moviles en evaluacion |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | es, en (documentacion y catalogos) |
| Licencia | MIT |
| Formato de pesos | Objetos `joblib` (serializacion de `statsmodels`), mas ficheros CSV de catalogo comun |

## Arquitectura y entrenamiento

Cada una de las 26 series (1 total, 9 puertos, 8 especies y 8 flotas) se modela de forma independiente con tres candidatos: un ingenuo estacional (repetir el mismo mes del año anterior), un ETS amortiguado ajustado sobre el logaritmo de los desembarques y un SARIMA(1,0,1)(0,1,1) con periodo estacional 12, tambien sobre log. La seleccion se realiza por MASE en validacion con origen movil de 36 origenes y horizonte de 12 meses; las series de puertos, especies y flotas usan datos desde 2014 y la serie total desde 2010.

Los datos provienen de la Subsecretaría de Pesca y Acuicultura (desembarques en toneladas por puerto, especie y flota desde 2014) y del Ministerio de Agricultura, Ganadería y Pesca para el total 2010-2013 (datos.gob.ar, CC BY 4.0). El desglose del archivo ministerial 2010-2019 se descarta porque, aunque sus totales anuales son correctos, las toneladas estan cruzadas entre filas. Los intervalos del 80 % se eligen entre el intervalo propio del modelo y uno calibrado con los cuantiles 10 y 90 % del error en escala logaritmica por horizonte, seleccionando el de menor *interval score* calculado sin mirar el futuro; el calibrado se usa en 9 de las 26 series.

## Capacidades

- Pronostico mensual de desembarques pesqueros con horizonte de 12 meses, por puerto, especie y tipo de flota, mas una serie agregada total.
- Seleccion automatica del modelo por serie segun MASE, incluyendo la opcion de no mejorar sobre el ingenuo estacional.
- Intervalos de prediccion del 80 % con cobertura medida empiricamente por serie.
- Reentrenamiento mensual automatizado en GitHub Actions con datos oficiales actualizados.
- Servicio via API FastAPI (`/docs` y endpoint `/catalog`) y aplicacion Streamlit.
- Catalogo comun de codigos estables por especie, puerto y flota, con nombre cientifico y codigo Alfa-3 de la FAO segun la SSPyA y la lista ASFIS, mas `equivalencias.csv` para traducir codigos de otros proyectos.
- Monitorizacion de pronosticos emitidos frente a lo observado en `data/monitoreo/`.
- Documentacion en castellano e ingles.

## Casos de uso

- Planificacion de la cadena de suministro pesquera: un operador de planta puede consultar el pronostico mensual de una especie concreta (por ejemplo, merluza hubbsi, con MASE 0.82 en ETS) para dimensionar compras y turnos de procesado con 12 meses de antelacion.
- Gestion de flota y logistica portuaria: los pronosticos por puerto permiten estimar volumen de descarga en Mar del Plata, Puerto Madryn o Ushuaia y planificar capacidad de frio, transporte y personal portuario.
- Analisis de politica pesquera: el intervalo del 80 % y la cobertura medida sirven a analistas de la Subsecretaría para contextualizar cuotas y vedas, sabiendo que los cambios de regimen no estan cubiertos.
- Integracion en cuadros de mando: la API FastAPI en Render permite consumir `/catalog` y las predicciones desde un dashboard o un ETL sin reentrenar nada localmente.
- Investigacion reproducible en economia pesquera: el repositorio de codigo y los pronosticos archivados en `data/monitoreo/` permiten replicar la evaluacion con origen movil y auditar el MASE de cada serie.
- Normalizacion de datos entre proyectos: el catalogo comun y `equivalencias.csv` facilitan mapear codigos de especie y puerto de distintas fuentes a un identificador estable (`merluza-hubbsi`, etc.).
- Prototipado rapido en Streamlit: la app publica permite a usuarios no tecnicos explorar pronosticos e intervalos sin escribir codigo.

## Benchmarks y rendimiento

Metrica: MASE en evaluacion con origen movil (36 origenes, horizonte 12 meses). Valores por debajo de 1 mejoran al ingenuo estacional.

| Dimension | Serie | Elegido | MASE ingenuo | MASE ETS | MASE SARIMA |
|---|---|---|---|---|---|
| total | Total | ets | 1.30 | 1.09 | 1.11 |
| puerto | Mar del Plata | sarima | 1.51 | 0.90 | 0.86 |
| puerto | Puerto Madryn | ets | 2.06 | 1.87 | 1.93 |
| puerto | Rawson | sarima | 1.91 | 1.77 | 1.64 |
| puerto | Puerto Deseado | sarima | 1.09 | 0.96 | 0.93 |
| puerto | Caleta Olivia / Paula | ingenuo_estacional | 1.32 | 1.35 | 1.56 |
| puerto | Ushuaia | ets | 1.03 | 0.63 | 0.64 |
| puerto | Comodoro Rivadavia | sarima | 0.93 | 0.97 | 0.87 |
| puerto | Bahia Blanca / Ing. White | sarima | 2.79 | 2.86 | 2.69 |
| especie | Merluza hubbsi | ets | 1.05 | 0.82 | 0.85 |
| especie | Langostino | sarima | 1.88 | 1.71 | 1.66 |
| especie | Calamar Illex | sarima | 1.57 | 4.49 | 1.24 |
| especie | Corvina blanca | sarima | 1.22 | 1.11 | 1.08 |
| especie | Polaca | ets | 1.40 | 0.94 | 0.97 |
| especie | Anchoita | sarima | 0.78 | 0.78 | 0.67 |
| especie | Merluza de cola | ets | 0.53 | 0.31 | 0.38 |
| especie | Caballa | sarima | 0.89 | 0.62 | 0.61 |
| flota | Altura | ets | 1.47 | 1.08 | 1.25 |
| flota | Arrastreros | ets | 0.63 | 0.62 | 0.64 |
| flota | Costeros | ets | 1.44 | 1.08 | 1.16 |
| flota | Palangreros | ingenuo_estacional | 0.02 | 0.03 | 0.03 |
| flota | Poteros | sarima | 1.60 | 7.93 | 1.24 |
| flota | Rada o ria | ingenuo_estacional | 1.20 | 1.30 | 1.32 |
| flota | Surimeros | ets | 0.95 | 0.63 | 0.69 |
| flota | Tangoneros | sarima | 1.62 | 1.65 | 1.54 |
| flota | Tramperos | ingenuo_estacional | 0.56 | 0.78 | 0.75 |

Cobertura medida del intervalo del 80 % (432 pronosticos evaluados por serie):

| Dimension | Serie | Intervalo | Cobertura medida |
|---|---|---|---|
| total | Total | modelo | 78% |
| puerto | Mar del Plata | modelo | 81% |
| puerto | Puerto Madryn | modelo | 69% |
| puerto | Rawson | calibrado | 56% |
| puerto | Puerto Deseado | calibrado | 83% |
| puerto | Caleta Olivia / Paula | calibrado | 76% |
| puerto | Ushuaia | calibrado | 80% |
| puerto | Comodoro Rivadavia | modelo | 76% |
| puerto | Bahia Blanca / Ing. White | modelo | 74% |
| especie | Merluza hubbsi | modelo | 68% |
| especie | Langostino | modelo | 56% |
| especie | Calamar Illex | modelo | 87% |
| especie | Corvina blanca | modelo | 80% |
| especie | Polaca | modelo | 51% |
| especie | Anchoita | modelo | 84% |
| especie | Merluza de cola | modelo | 48% |
| especie | Caballa | modelo | 84% |
| flota | Altura | modelo | 67% |
| flota | Arrastreros | calibrado | 81% |
| flota | Costeros | modelo | 68% |
| flota | Palangreros | calibrado | 80% |
| flota | Poteros | calibrado | 82% |
| flota | Rada o ria | modelo | 73% |
| flota | Surimeros | calibrado | 75% |
| flota | Tangoneros | calibrado | 77% |
| flota | Tramperos | modelo | 93% |

## Requisitos de hardware

- No requiere GPU: los modelos son objetos `joblib` de `statsmodels` y la inferencia es aritmetica de series temporales.
- Uso de CPU y memoria minimos; el repositorio ocupa 0.0 GB, por lo que cabe en cualquier portatil o contenedor pequeno.
- Despliegue recomendado: API FastAPI (ya desplegada en Render) o ejecucion local con Python y `statsmodels` + `joblib`; la app Streamlit cubre el uso interactivo.
- No aplican vLLM, llama.cpp, Ollama ni TGI: no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser modelos estadisticos, el coste por prediccion es despreciable frente a un LLM.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, los candidatos internos evaluados por el propio proyecto son el ingenuo estacional, ETS amortiguado sobre log y SARIMA(1,0,1)(0,1,1)12 sobre log, con los MASE de la tabla anterior. No hay datos de modelos externos de pronostico pesquero con los que comparar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Series sujetas a choques de cuota, vedas y conflictos laborales que ningun modelo univariado anticipa; ningun intervalo cubre bien un cambio de regimen.
- La cobertura medida del intervalo del 80 % queda lejos del 80 % en varias series (por ejemplo, 48 % en merluza de cola, 51 % en polaca, 56 % en langostino y Rawson).
- En 4 de 26 series ningun modelo mejora al ingenuo estacional (Caleta Olivia / Paula, Palangreros, Rada o ria y Tramperos); en esos casos el pronostico es deliberadamente trivial.
- Con menos de 120 pronosticos evaluados (las flotas) se mantiene el intervalo del modelo y la cobertura es solo orientativa.
- El desglose del archivo ministerial 2010-2019 no se usa por errores de cruce de filas; solo se emplean sus totales anuales.
- Modelos univariados: no incorporan variables exogenas como precio, esfuerzo pesquero, clima o regulacion.
- Licencia MIT: permite uso comercial y modificacion con atribucion; los datos de origen tienen su propia licencia (CC BY 4.0 para datos.gob.ar).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopcion externa.
- La version documentada es 2026.11, con datos hasta 2026-11-01 y entrenamiento 2026-12-15; versiones posteriores pueden cambiar los modelos seleccionados por serie.

## Enlaces

- Hugging Face: https://huggingface.co/ArielGiamportone/mararg-forecast
- Codigo: https://github.com/arielgiamportone/MarArg_Navigating_Data_public
- Aplicacion Streamlit: https://mararg.streamlit.app
- API FastAPI (documentacion): https://mararg-api-dogx.onrender.com/docs
- Datos abiertos de origen: datos.gob.ar (Ministerio de Agricultura, Ganaderia y Pesca, CC BY 4.0) y Subsecretaria de Pesca y Acuicultura
