# ArielGiamportone/mararg-forecast

## Resumen

MarArg es un conjunto de modelos estadísticos de pronóstico mensual de los desembarques de la pesca marítima argentina, desagregados por puerto, especie y tipo de flota. Lo desarrolla Ariel Giamportone y se publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje ni una red neuronal: son objetos de Python serializados con `joblib` que encapsulan ajustes de `statsmodels` (suavizado exponencial ETS y SARIMA estacional), seleccionados automáticamente por serie según la métrica MASE.

El problema que resuelve es acotado y operativo: producir previsiones a 12 meses de toneladas desembarcadas para 26 series (1 total, 9 puertos, 8 especies y 9 flotas), con reentrenamiento mensual automatizado en GitHub Actions sobre datos oficiales del Ministerio de Agricultura, Ganadería y Pesca (2010-2019, CC BY 4.0) y de la Subsecretaría de Pesca y Acuicultura (2020 en adelante). La versión publicada es la 2026.11, con datos hasta el 1 de noviembre de 2026 y entrenamiento del 13 de diciembre de 2026.

Su relevancia radica en la transparencia metodológica y en la honestidad del resultado: en 9 de las 26 series ningún modelo supera al pronóstico ingenuo estacional (repetir el mismo mes del año anterior), y el autor publica igualmente ese ingenuo cuando es el mejor. Es una pieza de infraestructura de datos abiertos para el sector pesquero argentino, no un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos estadísticos univariados: ETS amortiguado sobre log y SARIMA(1,0,1)(0,1,1)₁₂ sobre log; selección por MASE con origen móvil |
| Parametros totales | no disponible (no es una red neuronal; los ajustes se serializan como objetos `statsmodels`) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica; horizonte de pronóstico de 12 meses |
| Tipos de cuantizacion | no aplica; serialización `joblib` |
| Idiomas soportados | es, en (metadatos y documentación) |
| Licencia | MIT |
| Formato de pesos | `.joblib` (objetos Python serializados de `statsmodels`) |

## Arquitectura y entrenamiento

Cada serie se modela de forma independiente y univariada. Para cada una se comparan tres candidatos mediante validación con origen móvil (36 orígenes, horizonte de 12 meses): un pronóstico ingenuo estacional, un ETS amortiguado ajustado sobre logaritmo y un SARIMA(1,0,1)(0,1,1)₁₂ también sobre log. Las series de flota usan solo datos desde 2020, porque las dos fuentes oficiales clasifican las flotas de forma distinta, y por tanto tienen menos orígenes de evaluación. La métrica de selección es el MASE; se publica el modelo con menor MASE, incluso si es el ingenuo.

Los datos de entrada son desembarques en toneladas. Los meses de noviembre y diciembre de 2019 están incompletos en el archivo oficial y se estiman replicando el mismo mes de 2018 escalado por la variación enero-octubre. El reentrenamiento es mensual y automatizado en GitHub Actions, con versiones fijadas de dependencias (numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, statsmodels 0.15.0, joblib 1.6.0). Los pronósticos emitidos se archivan y se comparan con lo observado en `data/monitoreo/` del repositorio de código, lo que permite auditar la deriva del modelo.

## Capacidades

- Pronóstico mensual a 12 meses de desembarques pesqueros en toneladas, por serie individual.
- Cobertura de 26 series: total nacional, 9 puertos (Mar del Plata, Puerto Madryn, Rawson, Puerto Deseado, Caleta Olivia/Paula, Ushuaia, Comodoro Rivadavia, Bahía Blanca/Ing. White, entre otros), 8 especies (Merluza hubbsi, Langostino, Calamar Illex, Corvina blanca, Polaca, Anchoíta, Merluza de cola, Caballa) y 9 tipos de flota (Altura, Arrastreros, Costeros, Palangreros, Poteros, Rada o ría, Surimeros, Tangoneros, Tramperos).
- Intervalos de predicción al 80 %, con cobertura real documentada en `catalogo.json`.
- Selección automática de modelo por serie y reporte explícito del MASE de cada candidato.
- Interfaz de consumo vía `joblib.load` y método `predecir(12)`; servicio HTTP a través del Space `ArielGiamportone/mararg-api`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un artefacto de series temporales.

## Casos de uso

- Planificación portuaria: un gestor de Mar del Plata puede cargar `puerto-mar-del-plata.joblib` y obtener 12 meses de desembarques previstos (MASE 0,61 con SARIMA) para dimensionar muelles, frío y turnos de descarga.
- Gestión de cuotas y vedas: las previsiones por especie permiten anticipar presión sobre Merluza hubbsi o Calamar Illex y ajustar calendarios, aunque el propio autor advierte que los choques de cuota no son anticipables por modelos univariados.
- Cuadro de mando sectorial: la app Streamlit y la API permiten a periodistas y analistas consultar la previsión vigente sin instalar dependencias.
- Investigación reproducible: el pipeline con versiones fijadas y el archivo de monitorización permiten replicar y auditar cada pronóstico mensual.
- Docencia en series temporales: el catálogo con MASE de tres candidatos por serie es un caso de estudio realista sobre selección de modelos y sobre cuándo el ingenuo estacional es imbatible.
- Integración en pipelines de datos: el reentrenamiento en GitHub Actions y la serialización `joblib` facilitan el consumo desde notebooks, servicios Python o informes automatizados.
- Análisis de flotas: las series por tipo de flota (Altura, Costeros, Poteros, etc.) sirven para estudiar desplazamientos de esfuerzo pesquero, con la cautela de que solo hay datos homogéneos desde 2020.

## Benchmarks y rendimiento

Resultados de MASE con origen móvil (36 orígenes, horizonte 12; menor es mejor, por debajo de 1 mejora al ingenuo estacional):

| Dimensión | Serie | Elegido | MASE ingenuo | MASE ETS | MASE SARIMA |
|---|---|---|---|---|---|
| total | Total | ets | 1,26 | 1,05 | 1,07 |
| puerto | Mar del Plata | sarima | 0,94 | 0,75 | 0,61 |
| puerto | Puerto Madryn | ingenuo_estacional | 3,20 | 3,30 | 3,22 |
| puerto | Rawson | sarima | 2,86 | 3,44 | 2,84 |
| puerto | Puerto Deseado | sarima | 2,08 | 2,87 | 1,88 |
| puerto | Caleta Olivia / Paula | ingenuo_estacional | 0,44 | 0,50 | 0,46 |
| puerto | Ushuaia | ets | 2,59 | 1,70 | 1,71 |
| puerto | Comodoro Rivadavia | ingenuo_estacional | 0,34 | 0,43 | 0,44 |
| puerto | Bahía Blanca / Ing. White | sarima | 0,73 | 0,73 | 0,73 |
| especie | Merluza hubbsi | ingenuo_estacional | 0,80 | 1,15 | 1,06 |
| especie | Langostino | ingenuo_estacional | 2,19 | 3,28 | 2,60 |
| especie | Calamar Illex | ets | 2,21 | 1,77 | 2,03 |
| especie | Corvina blanca | ingenuo_estacional | 0,48 | 0,61 | 0,60 |
| especie | Polaca | ets | 1,74 | 1,33 | 1,34 |
| especie | Anchoíta | sarima | 1,25 | 1,11 | 1,03 |
| especie | Merluza de cola | sarima | 0,99 | 0,58 | 0,57 |
| especie | Caballa | sarima | 0,45 | 0,39 | 0,34 |
| flota | Altura | ets | 1,07 | 0,66 | 0,75 |
| flota | Arrastreros | ets | 0,91 | 0,77 | 0,94 |
| flota | Costeros | sarima | 1,01 | 0,58 | 0,48 |
| flota | Palangreros | ets | 1,69 | 1,59 | 1,66 |
| flota | Poteros | ingenuo_estacional | 1,00 | 1,28 | 1,07 |
| flota | Rada o ría | ingenuo_estacional | 0,71 | 0,95 | 0,91 |
| flota | Surimeros | ets | 1,05 | 0,56 | 0,72 |
| flota | Tangoneros | ets | 2,35 | 1,75 | 2,21 |
| flota | Tramperos | ingenuo_estacional | 0,73 | 0,91 | 1,01 |

En 9 de 26 series ningún modelo mejora al ingenuo estacional. Varias series presentan MASE muy por encima de 1 (Puerto Madryn 3,20; Rawson 2,86; Ushuaia 2,59; Tangoneros 2,35), lo que indica alta volatilidad no capturada. No se han publicado resultados de benchmarks frente a modelos de terceros en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: los ajustes ETS y SARIMA sobre 26 series mensuales son triviales de evaluar; no requieren GPU.
- VRAM: no aplica; no hay pesos neuronales.
- GPU recomendadas: ninguna. Cualquier CPU moderna basta para cargar los `.joblib` y llamar a `predecir(12)`.
- Cabe en cualquier equipo de consumo, incluidos portátiles de gama baja y entornos serverless.
- Despliegue: Python con `huggingface_hub` y `joblib`, respetando las versiones de `version.json` (numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, statsmodels 0.15.0, joblib 1.6.0); API servida en el Space `ArielGiamportone/mararg-api`; app en Streamlit Community Cloud.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo, el ajuste y la predicción son de orden de milisegundos a segundos por serie.
- Almacenamiento: el repositorio ocupa 0,0 GB según Hugging Face, es decir, pocos megabytes.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Horizonte | Métrica publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MarArg forecast (este) | ETS / SARIMA univariado por serie | 26 series de pesca argentina | 12 meses | MASE con origen móvil, por serie | MIT | Hugging Face + API + app |
| statsmodels (ETS/SARIMA genérico) | Librería estadística | Cualquier serie | Configurable | Ninguna por defecto | BSD-3 | PyPI |
| Prophet (Meta) | Modelo aditivo con estacionalidad | Cualquier serie | Configurable | Ninguna por defecto | MIT | PyPI |
| Modelos de fundación de series (p. ej. Chronos, TimesFM) | Redes neuronales preentrenadas | Multidominio | Variable | Benchmarks generales | Variable | Hugging Face |

No se dispone de comparaciones directas publicadas entre MarArg y estos modelos sobre el mismo conjunto de datos; la comparativa es estructural, no de rendimiento.

## Limitaciones y advertencias

- Series afectadas por choques de cuota, vedas y conflictos laborales que ningún modelo univariado puede anticipar; el propio autor lo señala como límite principal.
- En 9 de 26 series el mejor resultado es el ingenuo estacional, lo que implica que para esas series el modelo no aporta valor sobre repetir el año anterior.
- MASE muy elevados en varias series (Puerto Madryn 3,20; Rawson 2,86; Ushuaia 2,59; Tangoneros 2,35), señal de error alto en términos relativos.
- Los intervalos son al 80 %; su cobertura real debe consultarse en `catalogo.json` antes de usarlos en decisiones críticas.
- Las series de flota solo usan datos desde 2020 por incompatibilidad de clasificación entre fuentes, con menos orígenes de evaluación y menor fiabilidad.
- Noviembre y diciembre de 2019 son estimaciones, no observaciones oficiales, lo que introduce incertidumbre en el tramo histórico.
- Los `.joblib` son objetos Python serializados: cargarlos solo desde este repositorio y con las versiones exactas de `version.json`; no son portables entre versiones de `statsmodels` y suponen un riesgo de seguridad si provienen de fuentes no confiables.
- Licencia MIT: permite uso comercial con atribución, pero no hay garantía de exactitud; no debe usarse como única base para decisiones regulatorias o económicas de alto impacto.
- Cobertura limitada a la pesca marina argentina y a las 26 series publicadas; no generaliza a otras geografías ni a datos no mensuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArielGiamportone/mararg-forecast
- API (Space): https://huggingface.co/spaces/ArielGiamportone/mararg-api
- Código fuente: https://github.com/arielgiamportone/MarArg_Navigating_Data_public
- Aplicación Streamlit: https://mararg.streamlit.app
- Datos históricos (datos.gob.ar, CC BY 4.0): https://datos.gob.ar
- Subsecretaría de Pesca y Acuicultura: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
