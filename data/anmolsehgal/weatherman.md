# anmolsehgal/weatherman

## Resumen

Weatherman es un conjunto de cuatro modelos de series temporales basados en Prophet (la librería de forecasting de Meta) para predecir temperatura y humedad relativa en dos ciudades indias, Delhi y Kolkata. No es un modelo de lenguaje ni una red neuronal profunda: son modelos estadísticos aditivos serializados en formato pickle, entrenados sobre datos horarios de Meteostat entre 2000 y 2024. Lo desarrolla Anmol Sehgal y se distribuye bajo licencia Apache 2.0 a través de Hugging Face.

El proyecto resuelve un problema acotado de predicción meteorológica local: dado un timestamp futuro, devuelve un valor puntual y un intervalo de confianza para temperatura (en grados Celsius) o humedad relativa (en porcentaje). La interfaz es una API FastAPI con un único endpoint (`POST /weatherpredictor`) que acepta ciudad, variable y marca temporal, y devuelve la predicción con cotas inferior y superior.

Su relevancia es la de un ejemplo reproducible de pipeline de forecasting estacional: descomposición de estacionalidad diaria, semanal y anual sobre 438.290 filas de datos horarios, con métricas de error publicadas y un servicio listo para desplegar en Docker. No compite con modelos meteorológicos numéricos ni con LLM; es una herramienta de pronóstico estadístico para horizontes cortos (tres días a intervalos de seis horas) en dos ubicaciones concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prophet (modelo aditivo de series temporales con estacionalidad y tendencia) |
| Parametros totales | no disponible (no es un modelo neuronal; no aplica el concepto de parametros) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica; horizonte de pronostico de 3 dias a intervalos de 6 horas |
| Tipos de cuantizacion | no disponible (modelos serializados en pickle, sin cuantizacion) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la API usa cadenas en ingles para `type` y `city`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pkl` (pickle de Python), cuatro ficheros: `temp_delhi.pkl`, `temp_kolkata.pkl`, `rhum_delhi.pkl`, `rhum_kolkata.pkl` |

## Arquitectura y entrenamiento

Cada uno de los cuatro modelos es un Prophet independiente, es decir, un modelo aditivo que descompone la serie en tendencia, estacionalidad y efectos de días festivos (aunque la model card no menciona festivos). La configuración activa estacionalidad diaria, semanal y anual (`daily_seasonality`, `weekly_seasonality`, `yearly_seasonality` a `true`), lo que permite capturar el ciclo día-noche, el patrón semanal y la variación estacional anual típica del clima monzónico del norte y este de India.

Los datos de entrenamiento provienen de Meteostat en frecuencia horaria, para Delhi y Kolkata, cubriendo del 1 de enero de 2000 al 31 de diciembre de 2024. El conjunto contiene 438.290 filas y ocho variables: `temp`, `dwpt`, `rhum`, `prcp`, `wdir`, `wspd`, `pres` y `coco`. Los valores faltantes se trataron con imputación guiada por dominio, según se detalla en el notebook `weatherman.ipynb`. No se menciona uso de RLHF, DPO ni técnicas de aprendizaje profundo; el ajuste es el clásico de Prophet por máxima verosimilitud con regularización de estacionalidades.

## Capacidades

- Predicción de temperatura horaria para Delhi y Kolkata con intervalo de confianza.
- Predicción de humedad relativa horaria para las mismas dos ciudades con intervalo de confianza.
- Pronóstico a tres días vista en intervalos de seis horas.
- Descomposición explícita de estacionalidad diaria, semanal y anual (útil para análisis exploratorio).
- Servicio HTTP mediante FastAPI con endpoint `POST /weatherpredictor`.
- Carga remota de modelos desde Hugging Face Hub mediante `huggingface_hub`.
- Aplicación de demostración en Streamlit (`app.py`).
- Empaquetado en Docker con puerto 10000.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- **Pronóstico meteorológico local para aplicaciones móviles**: la API devuelve temperatura y humedad con cotas de confianza para una marca temporal concreta, lo que permite mostrar un widget de "próximas 72 horas" en apps de Delhi o Kolkata sin depender de un proveedor externo de pago.
- **Planificación agrícola de corto plazo**: agricultores y cooperativas del cinturón periurbano de Delhi pueden consultar humedad relativa prevista a seis horas para decidir ventanas de riego o de pulverización, usando los intervalos inferior y superior como indicador de riesgo.
- **Gestión energética de edificios**: los operadores de HVAC en Kolkata pueden anticipar la carga de refrigeración a partir de la temperatura y humedad previstas, ajustando consignas de climatización con 24-72 horas de antelación.
- **Logística y cadena de frío**: empresas de distribución de productos perecederos pueden integrar la API en su planificador para estimar exposición térmica en trayectos urbanos y decidir rutas o ventanas horarias de reparto.
- **Investigación y docencia en series temporales**: el repositorio incluye notebook de EDA, gráficos de componentes estacionales y comparativa de estacionalidad anual entre ambas ciudades, lo que lo convierte en un caso de estudio reproducible para cursos de forecasting.
- **Prototipado rápido de servicios meteorológicos**: al estar dockerizado y expuesto con FastAPI, un equipo puede desplegarlo en un contenedor de 512 MB de RAM y validar una integración interna en horas, sustituyéndolo después por un proveedor comercial si necesita cobertura geográfica mayor.
- **Sistemas de alerta temprana de confort térmico**: combinando temperatura y humedad relativas se puede calcular un índice de bochorno aproximado y emitir avisos para poblaciones vulnerables en olas de calor, siempre con las cautelas de un modelo entrenado solo con datos históricos hasta 2024.

## Benchmarks y rendimiento

La model card publica métricas de backtest agregado diario sobre un conjunto de test reservado de 90 días (MAE y RMSE):

| Ciudad | Variable | MAE | RMSE | Unidad |
|---|---|---|---|---|
| Delhi | Temperatura | 1,073 | 1,330 | °C |
| Delhi | Humedad relativa | 6,099 | 6,922 | % |
| Kolkata | Temperatura | 1,474 | 1,732 | °C |
| Kolkata | Humedad relativa | 4,917 | 6,477 | % |

No se han publicado resultados frente a otros modelos (persistencia, ARIMA, LSTM, modelos meteorológicos numéricos) en la información disponible, por lo que no es posible establecer una comparación de rendimiento relativo.

## Requisitos de hardware

- **VRAM**: no aplica; no hay inferencia en GPU. Los modelos Prophet son objetos de CPU.
- **RAM estimada**: cada pickle de Prophet ocupa del orden de decenas de megabytes; el servicio completo cabe holgadamente en 512 MB–1 GB de RAM.
- **CPU**: cualquier CPU x86-64 moderna es suficiente; el cuello de botella es el tiempo de carga inicial del pickle y de las dependencias de Prophet (Stan/CmdStanPy).
- **GPU recomendadas**: ninguna; no se aprovecha GPU.
- **Consumer GPU**: irrelevante para este modelo.
- **Opciones de despliegue**: `uvicorn main:app --host 0.0.0.0 --port 10000`, contenedor Docker incluido (`docker build -t weatherman .`), y demo Streamlit con `app.py`. No aplican vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada. Por la naturaleza de Prophet, la inferencia por petición es de milisegundos una vez cargado el modelo, pero no se han publicado cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, alternativas de la misma categoría serían otros modelos Prophet ajustados a series meteorológicas, ARIMA/SARIMAX o modelos de gradient boosting para regresión tabular de series temporales; sin embargo, no se han publicado métricas cruzadas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| weatherman (este) | no aplica (Prophet) | horizonte 3 días / 6 h | MAE 1,07–1,47 °C; 4,9–6,1 % HR | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Cobertura geográfica mínima**: solo Delhi y Kolkata. Cualquier otra ciudad no está soportada y la API rechazará la petición o devolverá resultados sin sentido.
- **Horizonte corto**: el pronóstico se limita a tres días a intervalos de seis horas; no es adecuado para planificación semanal o estacional.
- **Datos hasta 2024**: el modelo no incorpora información posterior al 31 de diciembre de 2024, por lo que no captura cambios de régimen climático recientes ni anomalías posteriores.
- **Riesgo de deriva**: Prophet asume estacionalidad estable; episodios extremos (olas de calor, monzones atípicos) pueden quedar fuera de los intervalos de confianza publicados.
- **Formato pickle**: cargar ficheros `.pkl` de origen remoto implica riesgo de ejecución de código arbitrario; conviene verificar la integridad y la procedencia antes de deserializar en producción.
- **Sin benchmarks comparativos**: las métricas publicadas son de backtest propio y no se han contrastado con líneas base externas, lo que impide evaluar su ventaja real.
- **Idioma y documentación**: la API y la documentación están en inglés; no hay soporte multiidioma ni localización de mensajes de error.
- **Licencia**: Apache 2.0 permite uso comercial y modificación, pero exige conservar el aviso de licencia y no ofrece garantías; el autor no asume responsabilidad por decisiones tomadas a partir de las predicciones.
- **Madurez del proyecto**: 31 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento activo ni de comunidad, por lo que el soporte es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anmolsehgal/weatherman
- Repositorio GitHub: https://github.com/sehgalanmol/weatherman.git
- Documentación de Prophet: https://facebook.github.io/prophet/
- Fuente de datos Meteostat: https://meteostat.net/
