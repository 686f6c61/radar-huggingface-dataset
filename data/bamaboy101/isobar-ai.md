# bamaboy101/isobar-ai

## Resumen

Isobar AI es un conjunto de modelos de correccion de pronostico meteorologico publicado por el usuario bamaboy101 (Faraz Malik) en Hugging Face. No es una red neuronal de lenguaje ni un transformer: es un ensemble de modelos de gradient boosting de scikit-learn, serializados con joblib, que predicen el error cometido por el modelo numerico ECMWF en aeropuertos concretos. La idea es que los servicios meteorologicos globales cometen errores sistematicos en los mismos lugares dia tras dia, y un modelo pequeno por estacion puede aprender y restar ese sesgo local.

El paquete contiene 239 modelos pequenos empaquetados en seis ficheros (uno por variable objetivo: maxima diaria, minima diaria, probabilidad de lluvia, viento maximo, humedad media y presion media), cubriendo 46 ciudades para las cuatro primeras variables y 9 para la presion. Cada prediccion se construye a partir de las salidas de ECMWF IFS, ECMWF AIFS, NOAA GFS y DWD ICON, mas observaciones de aeropuerto hasta las 18:00 del dia anterior, y solo usa informacion disponible en ese corte temporal.

Es relevante ahora porque muestra un patron de uso practico y de bajo coste de machine learning tabular en un dominio cientifico: modelos de pocos KB que corrigen a un GFS/IFS de escala planetaria, con codigo abierto y despliegue sin clave de API. La ficha debe leerse con cautela: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor reconoce que las 46 ciudades son las que pasaron el periodo de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre datos tabulares (scikit-learn), un modelo por aeropuerto y variable objetivo |
| Parametros totales | No disponible en cifras de parametros; el paquete contiene 239 modelos pequenos en 6 ficheros `joblib` (tamano del repo: 0.0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular; 25 caracteristicas de entrada por prediccion) |
| Tipos de cuantizacion | No aplica; los ficheros son `joblib` de scikit-learn (no hay pesos en safetensors ni GGUF) |
| Idiomas soportados | Ingles (etiqueta `language: en` de la model card) |
| Licencia | MIT |
| Formato de pesos | Joblib (serializacion de scikit-learn), con `scikit-learn==1.6.1` y Python 3.13 |

## Arquitectura y entrenamiento

La arquitectura es de gradient boosting sobre caracteristicas tabulares, entrenada con scikit-learn. El pipeline descrito en la model card recibe pronosticos de cuatro fuentes numericas (ECMWF IFS, ECMWF AIFS, NOAA GFS y DWD ICON), anade observaciones de aeropuerto hasta las 18:00 hora local del dia anterior y aplica un modelo de boosting especifico por aeropuerto que predice cuanto se equivocara ECMWF. Esa correccion se suma de vuelta al pronostico de ECMWF; para la variable de lluvia se usa un clasificador en lugar de un regresor. Las entradas esperadas son 25 caracteristicas por prediccion, segun el campo `features` de cada modelo.

No se dispone de informacion sobre numero de tokens (no aplica), composicion del dataset de entrenamiento mas alla de las fuentes citadas, ni sobre tecnicas de RLHF o DPO. El autor indica que los modelos se entrenaron con datos hasta el 31 de mayo de 2026 y que son fijos (no se reentrenan automaticamente). Los datos de pronostico proceden de Open-Meteo (licencia CC BY 4.0, con modelos de ECMWF, NOAA y DWD) y las observaciones de aeropuerto del Iowa Environmental Mesonet. No se detalla el numero de filas de entrenamiento, el esquema de validacion temporal ni los hiperparametros del boosting.

## Capacidades

- Regresion tabular para maxima diaria y minima diaria de temperatura en 46 ciudades.
- Clasificacion de probabilidad de lluvia en 46 ciudades.
- Regresion de viento maximo y humedad media en 46 ciudades.
- Regresion de presion media del aire en 9 ciudades.
- Correccion de sesgo local sobre las salidas de ECMWF: el modelo predice el error y no la magnitud absoluta, por lo que hay que volver a sumar el pronostico crudo de ECMWF.
- Corte temporal estricto: cada pronostico usa solo informacion disponible hasta las 18:00 hora local del dia anterior.
- Cobertura geografica: 46 aeropuertos, entre ellos Madrid, Londres, Tokio, Singapur, Dubao, Nueva York, Sao Paulo, Seul (Incheon), Pekin, Shangai y Ciudad de Mexico.
- No incluye tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un modelo tabular puro.

## Casos de uso

- Correccion de pronosticos operativos en aeropuertos: el modelo reduce el error de maxima y minima diaria respecto a ECMWF en 46 de los 50 aeropuertos evaluados, por lo que es adecuado para alimentar paneles locales de temperatura en estaciones concretas.
- Prediccion de maxima y minima para planificacion de operaciones en tierra: con el corte de las 18:00 del dia anterior, permite publicar la prevision de madrugada para turnos de manana, logistica de pista y gestion de equipos de frio o calefaccion.
- Estimacion de probabilidad de lluvia por ciudad: util para avisos de mantenimiento exterior, gestion de drenaje urbano o planificacion de eventos al aire libre, aunque el autor advierte de que en Dubai, Jeddah, Tel Aviv y Los Angeles hay muy pocos dias de lluvia en el historico.
- Planificacion de viento maximo en instalaciones expuestas: el modelo mejora a ECMWF en viento en los 46 aeropuertos, lo que sirve para decidir ventanas de trabajo en gruas, parques eolicos o cubiertas.
- Analisis de humedad y presion para agricultura y logistica sensible a condiciones ambientales: la humedad media cubre 46 ciudades y la presion media 9, con el mismo esquema de correccion sobre ECMWF.
- Investigacion academica sobre correccion de sesgo de modelos numericos: sirve como referencia reproducible de un ensemble de gradient boosting por estacion frente a un modelo global, con codigo MIT en GitHub.
- Integracion en pipelines de datos sin clave de API: el comando `uv run python -m isobar.predict --airport OMDB --all` descarga las entradas en vivo y ejecuta el pipeline completo, lo que facilita la reejecucion periodica en cron o CI.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al error medio absoluto desde el 1 de junio hasta el 29 de noviembre de 2026 (menor es mejor), comparando ECMWF frente a Isobar AI:

| Ciudad | Maxima diaria: ECMWF | Maxima diaria: Isobar AI | Minima diaria: ECMWF | Minima diaria: Isobar AI |
|---|---:|---:|---:|---:|
| Dubai | 1.46 °C | 0.79 °C | 2.74 °C | 0.75 °C |
| Singapur | 1.70 °C | 0.68 °C | 1.30 °C | 0.91 °C |
| Tokio | 1.50 °C | 1.17 °C | 1.54 °C | 0.79 °C |
| Londres | 1.18 °C | 1.02 °C | 0.68 °C | 0.60 °C |
| Nueva York | 2.42 °F | 1.79 °F | 3.30 °F | 1.57 °F |

Segun el autor, el modelo supera a ECMWF en maxima y minima diaria en 46 de los 50 aeropuertos, y tambien en viento y humedad en los 46 aeropuertos. La tabla completa, incluidos los cuatro aeropuertos en los que no gano, esta en el README de GitHub. No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni similares porque no es un modelo de lenguaje; no hay datos de intervalo de confianza ni de desviacion entre temporadas.

## Requisitos de hardware

- VRAM: no aplica. Los modelos son ficheros `joblib` de scikit-learn orientados a CPU; el tamano del repositorio completo es de 0.0 GB.
- GPU: no se requiere GPU. Cualquier CPU moderna puede ejecutar la inferencia de 239 modelos de boosting tabular en milisegundos por prediccion.
- GPU de consumo: no relevante; el cuello de botella es la descarga de datos meteorologicos, no el calculo.
- Despliegue: ejecucion directa con Python 3.13 y `scikit-learn==1.6.1`; el pipeline se lanza con `uv sync --frozen` y `uv run python -m isobar.predict`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponible; no se publican mediciones, aunque por la naturaleza del modelo (boosting tabular de pocos arboles) no se espera un cuello de botella de inferencia.
- Carga segura: los ficheros `joblib` pueden ejecutar codigo al cargarse, por lo que debe limitarse la carga al repositorio oficial o a una fuente de confianza.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Mejora frente a ECMWF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Isobar AI | Gradient boosting tabular por aeropuerto | 46 ciudades (4 variables), 9 (presion) | Si, en 46 de 50 aeropuertos en el test del autor | MIT | Hugging Face y GitHub |
| ECMWF IFS | Modelo numerico global | Cobertura planetaria | Referencia base | Uso sujeto a terminos de ECMWF | Servicios ECMWF / Open-Meteo |
| ECMWF AIFS | Modelo de IA global | Cobertura planetaria | No disponible en la informacion | No disponible | No disponible |
| NOAA GFS | Modelo numerico global | Cobertura planetaria | No disponible en la informacion | Dominio publico (EE. UU.) | Servicios NOAA / Open-Meteo |
| DWD ICON | Modelo numerico global | Cobertura planetaria | No disponible en la informacion | No disponible | Servicios DWD / Open-Meteo |

No hay una comparativa publicada de Isobar AI frente a otros modelos estadisticos de correccion de sesgo (por ejemplo, MOS o SAMOS), por lo que esa comparacion figura como no disponible.

## Limitaciones y advertencias

- Las 46 ciudades incluidas son precisamente las que superaron el periodo de test mostrado, por lo que la precision futura puede ser inferior a la reportada.
- Los rangos del 80 % publicados en el sitio en vivo suelen quedar algo estrechos, segun el propio autor.
- Las puntuaciones de lluvia en Dubai, Jeddah, Tel Aviv y Los Angeles se apoyan en muy pocos dias de lluvia, por lo que la probabilidad de lluvia en esas ciudades es poco fiable.
- Los modelos son fijos y estan entrenados con datos hasta el 31 de mayo de 2026; no se reentrenan ni reciben retroalimentacion automatica.
- Son estimaciones estadisticas, no recomendaciones de seguridad: no deben usarse como unica fuente en decisiones criticas.
- El tamano del paquete y la cobertura de presion media (solo 9 ciudades) limitan su uso fuera de los aeropuertos listados.
- Los ficheros `joblib` pueden ejecutar codigo al cargarse; cargarlos solo desde el repositorio oficial o fuentes verificadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de validacion independiente ni de resultados de terceros.
- El modelo no procesa texto ni lenguaje natural; no es adecuado para tareas de NLP, y la etiqueta de idioma `en` se refiere solo a la documentacion y al soporte en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamaboy101/isobar-ai
- Codigo en GitHub: https://github.com/Bamaboy101/isobar-ai
- Resultados completos del test: https://github.com/Bamaboy101/isobar-ai#test-results
- Pronosticos en vivo: https://bamaboy101.github.io/isobar-ai/
- Open-Meteo (fuente de pronosticos, CC BY 4.0): https://open-meteo.com/
- Iowa Environmental Mesonet (observaciones de aeropuerto): https://mesonet.agron.iastate.edu/
