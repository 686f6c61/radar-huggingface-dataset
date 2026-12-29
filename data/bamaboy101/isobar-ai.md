# bamaboy101/isobar-ai

## Resumen

Isobar AI es un sistema de correccion de pronosticos meteorologicos publicado por el usuario bamaboy101 (el autor de la model card se identifica como Faraz Malik). No es una red neuronal: es un conjunto de 525 modelos de gradient boosting entrenados con scikit-learn que predicen el error residual de los pronosticos globales de ECMWF, NOAA y DWD para 103 aeropuertos. El repositorio de Hugging Face contiene 525 modelos empaquetados en seis ficheros joblib, uno por variable objetivo, con un total de 681.634 parametros aprendidos (umbrales de particion y valores de hoja de 52.450 arboles de decision).

El modelo resuelve un problema concreto de sesgo local: los servicios meteorologicos globales cometen el mismo error repetidamente en la misma estacion. Isobar AI aprende ese sesgo por aeropuerto y lo resta del pronostico bruto de ECMWF. Segun la model card, en el periodo del 1 de junio al 29 de noviembre de 2026 mejoro el pronostico bruto de ECMWF en las maximas y minimas diarias en 103 de 110 aeropuertos, en viento en los 103 y en humedad en los 99 donde se pudo medir.

Es relevante porque demuestra que un aprende de errores con modelos tabulares pequenos y datos publicos (Open-Meteo con licencia CC BY 4.0 e Iowa Environmental Mesonet) puede superar la precision de un modelo numerico global, con una huella de computo minima y sin API keys.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (arboles de decision) sobre caracteristicas tabulares; no es una red neuronal |
| Parametros totales | 681.634 (umbrales de particion y valores de hoja; 52.450 arboles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular; 25 caracteristicas de entrada por aireporto en el objetivo `daily_high`) |
| Tipos de cuantizacion | No disponible (serializacion joblib de scikit-learn; sin cuantizacion) |
| Idiomas soportados | Ingles (`en`) en documentacion y etiquetas; los datos son numericos |
| Licencia | MIT |
| Formato de pesos | joblib (scikit-learn 1.6.1, Python 3.13) |
| Tipo de tarea | `tabular-regression` (clasificacion para probabilidad de lluvia) |
| Numero de modelos | 525 (aprox. 5 por aeropuerto: maxima, minima, lluvia, viento, humedad y presion) |
| Cobertura | 103 aeropuertos para maxima/minima/lluvia/viento; 99 para humedad; 14 para presion |

## Arquitectura y entrenamiento

El pipeline funciona en cuatro pasos: (1) descarga pronosticos de ECMWF IFS, ECMWF AIFS, NOAA GFS y DWD ICON; (2) anade observaciones de aeropuerto hasta las 18:00 hora local del dia anterior; (3) un modelo de gradient boosting entrenado por aeropuerto predice cuanto se equivocara ECMWF; (4) esa correccion se suma de vuelta al pronostico de ECMWF. Para probabilidad de lluvia se usa un clasificador en lugar de un regresor.

Los seis ficheros de pesos (`daily_high`, `daily_low`, `rain_chance`, `wind_max`, `humidity_mean` y `pressure_mean`) agrupan los 525 modelos. Cada modelo espera 25 caracteristicas tabulares (segun el ejemplo de Dubai en la model card) y no existe transformer, atencion ni esquema de alineacion por tokens. Los datos de entrenamiento provienen de Open-Meteo (CC BY 4.0) e Iowa Environmental Mesonet; la model card no especifica el numero de filas de entrenamiento ni si hubo validacion cruzada. Los modelos estan congelados y fueron entrenados con datos hasta el 31 de mayo de 2026.

## Capacidades

- Prediccion de maxima y minima diaria para 103 aeropuertos.
- Probabilidad de lluvia (clasificador) para 103 aeropuertos.
- Viento maximo para 103 aeropuertos.
- Humedad media para 99 aeropuertos.
- Presion media para 14 aeropuertos.
- Correccion de sesgo local sobre pronosticos numericos de ECMWF IFS, ECMWF AIFS, NOAA GFS y DWD ICON.
- Inferencia tabular pura con scikit-learn; integrable en scripts, pipelines de datos o APIs sin servidor de inferencia LLM.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- **Aviacion y operaciones en aeropuertos**: usar la correccion por estacion para afinar minimas/maximas y viento maximo en planificacion de turnos, procedimientos de deshielo o limitaciones operativas en los 103 aeropuertos cubiertos.
- **Generacion de pronosticos locales por API**: cargar los ficheros `daily_high.joblib` y `daily_low.joblib`, aplicar la correccion y servir predicciones diarias a una aplicacion web; la demo publica en GitHub Pages sirve de plantilla.
- **Analisis de sesgo regional en ciencias atmosfericas**: comparar errores brutos de ECMWF frente a errores corregidos por estacion para estudiar sesgos sistematicos por aeropuerto.
- **Aplicaciones agricolas y logistica en ciudades cubiertas**: usar la probabilidad de lluvia y humedad media para decidir riegos, rutas o ventanas de trabajo; la correccion de sesgo por ciudad reduce falsos positivos frente al pronostico bruto.
- **Investigacion sobre modelos residuales tabulares**: usar los 525 modelos y el conjunto de 25 caracteristicas como linea base empirica para comparar gradient boosting con redes neuronales o modelos de series temporales.
- **Integracion en pipelines de datos sin GPU**: el pipeline se ejecuta con `uv run python -m isobar.predict --airport OMDB --all` sin API key ni hardware especial, lo que permite ejecutarlo en contenedores baratos o cron en una maquina pequena.
- **Evaluacion continua de precision meteorologica**: la propia model card propone puntuar el historial de pronosticos frente a lo ocurrido, util para validacion externa de modelos de correccion.

## Benchmarks y rendimiento

Error medio (menor es mejor), del 1 de junio al 29 de noviembre de 2026, segun la model card:

| Ciudad | Maxima diaria ECMWF | Maxima diaria Isobar AI | Minima diaria ECMWF | Minima diaria Isobar AI |
|---|---:|---:|---:|---:|
| Dubai | 1,46 °C | 0,79 °C | 2,74 °C | 0,75 °C |
| Singapur | 1,70 °C | 0,68 °C | 1,30 °C | 0,91 °C |
| Tokio | 1,50 °C | 1,17 °C | 1,54 °C | 0,79 °C |
| Londres | 1,18 °C | 1,02 °C | 0,68 °C | 0,60 °C |
| Nueva York | 2,42 °F | 1,79 °F | 3,30 °F | 1,57 °F |

Resumen agregado declarado: mejora en maxima y minima diaria en 103 de 110 aeropuertos, en viento en 103 de 103 y en humedad en 99 de 99. La tabla completa, incluidos los siete aeropuertos en los que no mejoro, esta en el README de GitHub. No se publican metricas de MMLU, HumanEval, GSM8K ni equivalentes, ya que el modelo no es generativo.

## Requisitos de hardware

- **VRAM**: no aplica; la inferencia es en CPU.
- **GPU**: no se requiere ni se recomienda ninguna (A100, H100, RTX 4090 fuera de alcance; no aportarian ventaja significativa).
- **Memoria y CPU**: los seis ficheros joblib son pequenos (repositorio de ~0,0 GB segun Hugging Face); basta con un entorno Python 3.13 y scikit-learn 1.6.1.
- **Despliegue**: carga directa con `joblib.load` y `huggingface_hub.hf_hub_download`; pipeline completo con `uv sync --frozen` y `python -m isobar.predict`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- **Latencia y throughput**: no disponible en la model card; por el tamano (0,68 millones de parametros en 52.450 arboles) la inferencia por consulta es minima en CPU.

## Comparativa con modelos similares

| Sistema | Enfoque | Cobertura | Precision declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Isobar AI | Gradient boosting por aeropuerto sobre error residual de ECMWF | 103 aeropuertos, 6 objetivos | Mejora en 103/110 en maxima/minima, 103/103 en viento | MIT | Hugging Face y GitHub |
| ECMWF IFS | Modelo numerico global | Global | Linea base comparada | Servicio | Open-Meteo / ECMWF |
| ECMWF AIFS | Modelo de IA global de ECMWF | Global | Usado como entrada, no como base comparativa en la model card | Servicio | Open-Meteo / ECMWF |
| NOAA GFS | Modelo numerico global | Global | Entrada del pipeline | Dominio publico | NOAA / Open-Meteo |
| DWD ICON | Modelo numerico regional/global | Global/regional | Entrada del pipeline | Abierto | DWD / Open-Meteo |

No se identifican en la informacion disponible otros modelos tabulares de correccion por aeropuerto directamente comparables; la comparacion relevante es frente a los propios pronosticos numericos que corrige.

## Limitaciones y advertencias

- Las 103 ciudades son las que pasaron el periodo de test mostrado (1 de junio a 29 de noviembre de 2026); la precision futura puede ser menor.
- Los modelos estan congelados y entrenados con datos hasta el 31 de mayo de 2026; no se actualizan automaticamente.
- Los intervalos del 80% mostrados en el sitio en vivo tienden a ser ligeramente estrechos (no cubren realmente el 80%).
- Las puntuaciones de lluvia en ciudades secas como Dubai y Jeddah se apoyan en muy pocos dias de lluvia.
- Son estimaciones, no recomendaciones de seguridad; no deben usarse como unica fuente en decisiones criticas.
- Los ficheros joblib pueden ejecutar codigo al cargarse; solo deben cargarse desde una fuente de confianza.
- Restriccion de licencia: MIT para el codigo; los datos de terceros tienen sus propias condiciones (Open-Meteo CC BY 4.0, ECMWF y DWD, Iowa Environmental Mesonet), que deben respetarse al redistribuir.
- El modelo solo cubre las 103 ciudades listadas; no hay soporte para estaciones fuera de ese conjunto.
- Sesgos conocidos especificos del modelo no se documentan en la informacion disponible; la model card si advierte del sobreajuste implícito en la seleccion de aeropuertos que superaron el test.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bamaboy101/isobar-ai
- Codigo en GitHub: https://github.com/Bamaboy101/isobar-ai
- Tabla completa de test en GitHub: https://github.com/Bamaboy101/isobar-ai#test-results
- Demo de pronosticos en vivo: https://bamaboy101.github.io/isobar-ai/
- Open-Meteo (datos de pronostico, CC BY 4.0): https://open-meteo.com/
- Iowa Environmental Mesonet (observaciones de aeropuerto): https://mesonet.agron.iastate.edu/
