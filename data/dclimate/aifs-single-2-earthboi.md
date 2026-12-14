# dClimate/aifs-single-2-earthboi

## Resumen

`dClimate/aifs-single-2-earthboi` es un envoltorio de despliegue (wrapper) publicado por dClimate para ejecutar AIFS Single 2.0, el modelo de predicción meteorológica por IA del ECMWF que desde el 12 de mayo de 2026 alimenta los pronósticos operativos AIFS del centro. El repositorio no contiene pesos: declara el repositorio oficial de ECMWF, que la plataforma earthboi monta en modo lectura en `/weights`, y aporta el código necesario para adaptar las condiciones iniciales del sistema IFS a la rejilla N320 que espera el modelo.

El problema que resuelve es de integración: AIFS Single 2.0 requiere un preprocesado muy concreto (14 niveles de presión para z, t, u, v y q, 13 campos de superficie y suelo, 11 campos de oleaje y 4 constantes, con interpolación a N320 y transformación de la dirección media de oleaje en coseno y seno). Este wrapper encapsula ese pipeline con `anemoi-inference`, ejecuta la predicción hasta +168 h y devuelve la temperatura a 2 m interpolada a una rejilla de 0,25 grados para su evaluación contra observaciones de estación.

Es relevante porque demuestra que un modelo operativo de escala global puede ejecutarse en una GPU de 24 GB con un pico de unos 6 GB, lo que rebaja enormemente la barrera de entrada para reproducir pronósticos del ECMWF. El repositorio, sin embargo, tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB, coherente con la ausencia de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AIFS Single 2.0 (modelo de IA del ECMWF, inferido con `anemoi-inference`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica; horizonte de prediccion de hasta +168 h |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico de prediccion meteorologica) |
| Licencia | CC BY 4.0 (modelo y condiciones iniciales); codigo del wrapper Apache 2.0; matrices de interpolacion Apache 2.0 |
| Formato de pesos | no incluidos en el repo; se montan en lectura desde el repositorio de ECMWF en `/weights` |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de AIFS Single 2.0 ni su proceso de entrenamiento; solo indica que es el modelo que sustenta los pronósticos operativos AIFS del ECMWF desde el 12 de mayo de 2026 y que la inferencia se realiza con la librería `anemoi-inference`. No se dispone de informacion sobre numero de parametros, tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La innovacion tecnica documentada esta en el pipeline de preprocesado e inferencia: lectura de los estados T-6h y T0 con 14 niveles de presion de geopotencial, temperatura, viento zonal y meridional y humedad especifica (esta ultima desde 100 hPa), 13 campos de superficie y suelo (incluida profundidad de nieve), 11 campos de oleaje y 4 constantes; interpolacion a la rejilla N320 con la misma matriz que usa earthkit-regrid 0.5.1; conversion de la direccion media de oleaje en coseno y seno; asignacion de NaN a profundidad de nieve y agua del suelo sobre el mar usando `lsm.grib` del ECMWF; y ejecucion de la prediccion hasta +168 h. Como la red esta cerrada durante la ejecucion, las dos matrices de interpolacion se incluyen en `regrid/` y se verifican con `regrid/SHA256SUMS`.

## Capacidades

- Prediccion meteorologica global determinista hasta +168 h (7 dias) sobre la rejilla N320 de AIFS.
- Prediccion de variables atmosfericas en 14 niveles de presion: geopotencial, temperatura, viento zonal y meridional y humedad especifica.
- Prediccion de 13 campos de superficie y suelo, incluida la profundidad de nieve.
- Prediccion de 11 campos de oleaje, con tratamiento trigonometrico de la direccion media.
- Interpolacion de la temperatura a 2 m a una rejilla de 0,25 grados para evaluacion contra estaciones.
- Evaluacion integrada contra observaciones de estaciones METAR.
- Requiere obligatoriamente condiciones iniciales del IFS; no admite ERA5 porque este no incluye profundidad de nieve ni campos de oleaje.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo numerico de prediccion, no un modelo de lenguaje.

## Casos de uso

- Reproduccion de pronosticos operativos del ECMWF: permite regenerar localmente la prediccion AIFS Single 2.0 a partir de las mismas condiciones iniciales del IFS y compararla con la salida operativa, util para auditoria y validacion de versiones.
- Evaluacion de modelos meteorologicos contra observaciones: el wrapper incluye la interpolacion de temperatura a 2 m a 0,25 grados y el pipeline de comparacion con estaciones METAR, lo que facilita calcular RMSE por estacion y por plazo de prediccion.
- Investigacion en prediccion por IA: al ejecutarse en una GPU de 24 GB con un pico de unos 6 GB, permite a grupos academicos sin clústeres grandes experimentar con un modelo operativo de escala global.
- Generacion de pronosticos de temperatura y geopotencial a medio plazo: la salida hasta +168 h cubre planificacion energetica, agrícola y de transporte con horizonte semanal.
- Analisis de oleaje: los 11 campos de oleaje permiten estudiar condiciones marinas y alimentar modelos costeros o de navegacion.
- Integracion en plataformas de datos climaticos: el formato de declaracion (`earthboi.yaml`) y el script `predict.py` sirven de plantilla para publicar otros modelos meteorologicos en la plataforma earthboi con pesos montados externamente.
- Validacion de pipelines de preprocesado: las matrices de interpolacion fijadas por SHA256 permiten verificar la reproducibilidad del regridding entre ejecuciones.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son comparaciones con la ejecucion operativa del propio ECMWF, no benchmarks estandar de la literatura:

| Metrica | Resultado | Referencia |
|---|---|---|
| RMS de temperatura a 2 m frente al pronostico operativo del ECMWF (init 2026-09-14T00Z) | 0,18–0,24 K en todos los plazos hasta +168 h | Pronostico operativo ECMWF |
| Geopotencial a 500 hPa a +168 h frente al operativo | dentro de 3,6 m | Pronostico operativo ECMWF |
| RMSE de temperatura a 2 m en 8 estaciones METAR de EE. UU. | 1,68 °C | 1,66 °C del operativo ECMWF |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni serian aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM: pico de aproximadamente 6 GB durante la ejecucion; se indica una GPU de 24 GB como entorno de referencia.
- Runtime: `torch-2.7`.
- GPU recomendadas: cualquier GPU con al menos 24 GB (el autor cita ese tamano como entorno de ejecucion); una RTX 4090 (24 GB) encaja en ese perfil.
- Cabe en GPU de consumo: si, siempre que disponga de 24 GB de VRAM; no se documenta el comportamiento en GPUs con menos memoria.
- Opciones de despliegue: plataforma earthboi con `anemoi-inference`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Almacenamiento: los pesos no se incluyen en el repo (0,0 GB); se montan desde el repositorio de ECMWF, cuyo tamano no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Horizonte | Contexto / rejilla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dClimate/aifs-single-2-earthboi (wrapper) | no disponible | +168 h | N320, salida a 0,25 grados | CC BY 4.0 (modelo), Apache 2.0 (codigo) | Hugging Face, sin pesos |
| ECMWF AIFS Single 2.0 | no disponible | no disponible en la informacion | no disponible | CC BY 4.0 | Hugging Face (ecmwf/aifs-single-2.0) |
| Otros modelos meteorologicos por IA (GraphCast, Pangu-Weather, FourCastNet) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra la ejecucion operativa del propio ECMWF, con diferencias de 0,18–0,24 K RMS en temperatura a 2 m y de 3,6 m en geopotencial a 500 hPa a +168 h. No se dispone de datos para comparar con otros modelos de prediccion por IA.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende del repositorio de ECMWF montado en `/weights` y fijado a un commit concreto, por lo que la reproducibilidad a largo plazo depende de que ese commit siga disponible.
- Solo acepta condiciones iniciales del IFS. Una ejecucion desde ERA5 falla de forma explicita porque faltan la profundidad de nieve y los campos de oleaje.
- El pipeline asume la disponibilidad de `lsm.grib` del ECMWF para enmascarar nieve y agua del suelo sobre el mar.
- Las matrices de interpolacion estan congeladas y verificadas por SHA256; cualquier cambio de version de earthkit-regrid requeriria regenerarlas con `make_regrid.py`.
- El modelo es determinista y de un solo miembro: no proporciona incertidumbre por ensemble.
- No se documentan sesgos, tasas de alucinacion ni limitaciones por idioma, al no ser un modelo de lenguaje.
- La licencia CC BY 4.0 permite uso comercial con atribucion a ECMWF; el codigo del wrapper es Apache 2.0 y las matrices de interpolacion, Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes y fue creado en septiembre de 2026; no hay evidencia de uso en produccion por terceros.
- Los benchmarks publicados se limitan a una unica fecha de inicializacion (2026-09-14T00Z) y 8 estaciones METAR, una muestra muy reducida.

## Enlaces

- Repositorio del wrapper: https://huggingface.co/dClimate/aifs-single-2-earthboi
- Modelo original de ECMWF: https://huggingface.co/ecmwf/aifs-single-2.0
- Notebook de referencia de ECMWF: https://huggingface.co/ecmwf/aifs-single-2.0/blob/main/run_AIFS_v2.0.ipynb
- earthkit-regrid: https://github.com/ecmwf/earthkit-regrid
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
