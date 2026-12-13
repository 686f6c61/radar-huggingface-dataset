# aerostratospheric/uogw-weather-forecast

## Resumen

UOGW Weather Forecast Suite es un conjunto de cabezas de regresión tabular entrenadas con scikit-learn para el pronóstico meteorológico a corto plazo en Casey, Illinois, y su contexto superficial UOGW. No es un modelo fundacional ni un transformer: son artefactos `.joblib` que se cargan con `joblib.load` y se invocan mediante `predict` sobre filas de características tabulares. Lo publica Aerostratospheric / Midwest Stratospheric Data Systems bajo licencia CC BY 4.0.

El modelo resuelve un problema acotado: ofrecer un cribado abierto de pronóstico (temperatura, ocurrencia de precipitación, racha de viento, presión a nivel del mar, humedad relativa y régimen superficial) para una ubicación concreta, a partir del archivo horario de Open-Meteo y de variables de contexto UOGW. Cubre horizontes de 1, 3, 6 y 24 horas según la cabeza, y se apoya en características de lag y rolling.

Es relevante ahora por su carácter reproducible y su cadencia de reentrenamiento declarada (aproximadamente a las 12:15 UTC tras la sincronización del paquete UOGW), y porque ejemplifica un patrón de publicación de modelos meteorológicos ligeros en el Hub, separado de los productos operativos oficiales de NWS/NOAA. El repositorio ocupa 0.0 GB, lo que confirma su naturaleza de artefactos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos tabulares de scikit-learn (cabezas de regresión y clasificación), serializados en joblib |
| Parametros totales | No disponible (no es una red neuronal; no se publica recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular con listas de caracteristicas de lag y rolling; no hay ventana de tokens) |
| Tipos de cuantizacion | No disponible (artefactos joblib; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.joblib` (un fichero por cabeza en `models/`), mas `config.json`, `metrics.json`, `inference.py` y `FRESHNESS.md` |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de aprendizaje profundo. Se compone de cabezas independientes de scikit-learn: regresores para temperatura (`temp_1h`, `temp_3h`, `temp_6h`, `temp_24h`), racha de viento (`gust_1h`), presión a nivel del mar (`mslp_3h`) y humedad relativa (`rh_3h`); clasificadores para ocurrencia de precipitación (`precip_1h`, `precip_6h`); y un agrupamiento de régimen superficial en 5 clústeres (`surface_regime`). Cada cabeza define su propia lista de características, documentada en `metrics.json`.

El entrenamiento se realizó el 2026-09-18T15:34:31Z sobre el archivo horario de Open-Meteo para Casey (aproximadamente 60 días) más contexto superficial UOGW, con características de lag y rolling. No se documentan fases de RLHF, DPO ni ajuste por preferencias, ni innovaciones como decodificación especulativa o atención lineal, dado que no hay componente neuronal ni generativo. La cadencia de reentrenamiento prevista es de aproximadamente 12:15 UTC tras la sincronización del paquete UOGW; el re-toque del Hub del 2026-09-23 no implicó reentrenamiento de pesos.

## Capacidades

- Regresión de temperatura a horizontes de 1, 3, 6 y 24 horas en grados Celsius.
- Clasificación de ocurrencia de precipitación a 1 y 6 horas.
- Regresión de racha de viento a 1 hora.
- Regresión de presión a nivel del mar y humedad relativa a 3 horas.
- Clasificación de régimen superficial en 5 clústeres.
- Entrada exclusivamente tabular: requiere construir una fila de características conforme a la lista publicada en `metrics.json` para cada cabeza.
- Carga mediante `snapshot_download` de `huggingface_hub` y `joblib.load`, o mediante el helper `inference.py` incluido.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Sin capacidades multilingües más allá del inglés en la documentación.

## Casos de uso

- Cribado de pronóstico local para Casey, Illinois: usar `temp_1h` y `temp_3h` para obtener estimaciones rápidas de temperatura a partir de las últimas observaciones y variables de lag, útil como primera capa de contraste frente a fuentes oficiales.
- Aviso temprano de precipitación: `precip_1h` y `precip_6h` permiten clasificar la ocurrencia de precipitación en ventanas cortas, adecuado para paneles internos o prototipos de alerta no operativos.
- Monitorización de rachas de viento: `gust_1h` sirve para estimar rachas a una hora vista, por ejemplo en la planificación de actividades al aire libre o en la validación de sensores de una estación.
- Seguimiento de presión y humedad: `mslp_3h` y `rh_3h` aportan variables de contexto para análisis de tendencias barométricas y de confort ambiental a tres horas.
- Segmentación de régimen superficial: `surface_regime` agrupa las condiciones de superficie en 5 clústeres, útil para etiquetar periodos históricos o para alimentar visualizaciones de estado del tiempo.
- Investigación reproducible y docencia: al ser artefactos scikit-learn pequeños y con licencia CC BY 4.0, permiten reproducir el pipeline completo en un portátil y comparar metodologías tabulares frente a modelos neuronales.
- Integración en pipelines de datos: el helper `inference.py` y el `config.json` facilitan el despliegue en un job programado que reconstruya características desde Open-Meteo y ejecute las cabezas.
- Validación cruzada con datos de vuelo UOGW: el contexto superficial y las referencias a vuelos de globo estratosférico permiten usar el modelo como capa de contraste en estudios de atmósfera superior.

## Benchmarks y rendimiento

La model card indica que las métricas de holdout (MAE, R² y exactitud) están en `metrics.json`, pero no se han incluido sus valores en la información disponible. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; los artefactos joblib se ejecutan en CPU y el repositorio ocupa 0.0 GB.
- GPU recomendadas: ninguna; no se requiere acelerador.
- GPU de consumo: irrelevante, cabe en cualquier equipo con CPU moderna y memoria RAM suficiente para cargar los modelos de scikit-learn.
- Despliegue: Python con `scikit-learn`, `joblib` y `huggingface_hub`; no se contemplan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles; al tratarse de `predict` sobre modelos tabulares, la latencia esperada es de milisegundos por fila, pero no se publica una medición.
- Almacenamiento: el snapshot completo es inferior a 1 GB según el tamaño del repositorio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UOGW Weather Forecast Suite | Cabezas tabulares scikit-learn | No disponible | No aplica | CC BY 4.0 | Hugging Face |
| Modelos meteorológicos operativos NWS/NOAA | Sistemas fisicos y de asimilacion | No disponible | No aplica | Dominio publico (EE. UU.) | Servicios oficiales |
| Modelos fundacionales meteorologicos tipo transformer | Redes neuronales | No disponible en esta ficha | No disponible | Variable | Repositorios de investigacion |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un producto oficial de NWS ni de NOAA; no debe usarse como pronóstico operativo ni para decisiones de seguridad.
- Entrenado con aproximadamente 60 días de archivo horario de Open-Meteo, una ventana corta que limita la generalización estacional.
- Cobertura geográfica restringida a Casey, Illinois y su contexto UOGW; no se documenta validez fuera de esa ubicación.
- Entrada estrictamente tabular: un desajuste en el orden o la composición de las características respecto a `metrics.json` invalida las predicciones.
- La fuente de radiación `gmc-800/latest.json` figura como obsoleta (2026-09-16) y no se usa como entrada de pronóstico en vivo.
- Riesgo de deriva: el re-toque del Hub del 2026-09-23 no reentrenó pesos, por lo que las métricas pueden no reflejar el estado actual de los datos.
- No se documentan sesgos específicos, pero al depender de una única fuente de archivo y de una localización concreta, los sesgos de muestreo geográfico y temporal son plausibles.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio atribuir a Open-Meteo y a las fuentes de agencia en trabajos derivados.
- No hay garantías de soporte, mantenimiento ni exactitud por parte del editor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerostratospheric/uogw-weather-forecast
- Dataset UOGW: https://huggingface.co/datasets/aerostratospheric/uogw
- Dataset Casey Open-Meteo horario: https://huggingface.co/datasets/aerostratospheric/casey-openmeteo-hourly
- Suite científica UOGW: https://huggingface.co/aerostratospheric/uogw-scientific-suite
- Tendencias de tornados UOGW: https://huggingface.co/aerostratospheric/uogw-tornado-trends
- Índice de modelos abiertos: https://huggingface.co/aerostratospheric/msds-open-models
- Repositorio Git UOGW: https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather
- Sitio del editor: https://midwestsds.com
- Data Hub: https://www.midwestsds.com/msds-data-hub.html
- Descripción para desarrolladores UOGW: https://midwestsds.com/contact/knowledgebase.php?article=93
- Marco de referencia de vuelos: https://midwestsds.com/contact/knowledgebase.php?article=94
- Archivo de vuelos: https://www.midwestsds.com/flights.html
- Cita: Aerostratospheric / Midwest Stratospheric Data Systems (2026). UOGW Weather Forecast Suite. Hugging Face.
