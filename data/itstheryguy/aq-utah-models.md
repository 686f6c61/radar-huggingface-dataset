# itstheryguy/aq-utah-models

## Resumen

`aq-utah-models` es un paquete de modelos de predicción horaria de PM2.5 para las 26 estaciones de monitorización regulatoria de calidad del aire de Utah, publicado por el usuario de Hugging Face `itstheryguy`. No es un modelo de lenguaje: es un conjunto de tres familias de modelos de series temporales (LightGBM por horizonte con objetivo Tweedie, una GRU entrenada desde cero en PyTorch y una regresión Ridge de cinco entradas) que generan pronósticos a 24, 48 y 72 horas de PM2.5 en µg/m³.

El repositorio recoge los "campeones" actuales de un pipeline de reentrenamiento programado (semanal para LightGBM y Ridge, mensual para la GRU) con una puerta de promoción basada en MAE sobre los 28 días etiquetados más recientes. Los pronósticos se ejecutan en lote dos veces al día y se publican en el dataset `itstheryguy/aq-utah-forecasts` y en el Space `itstheryguy/aq-utah`.

Es relevante porque muestra un caso de uso completo y reproducible de MLOps aplicado a calidad del aire: features de la tabla `gold_features`, seguimiento con MLflow, versionado de campeones y validación contra persistencia. El repo de pesos ocupa 0.0 GB según los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tres familias: LightGBM (gradient boosting por horizonte, objetivo Tweedie), GRU en PyTorch (secuencia de 72 h, tres salidas) y Ridge (regresión lineal por horizonte con 5 entradas) |
| Parámetros totales | No disponible (no se reportan tamaños de modelo) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 72 h para la GRU y features tabulares de la tabla `gold_features` |
| Tipos de cuantización | No disponible (no procede para este tipo de modelo) |
| Idiomas soportados | No disponible (modelo numérico de series temporales) |
| Licencia | MIT |
| Formato de pesos | Modelos MLflow pyfunc (`MLmodel`, artefactos en `artifacts/` y código en `code/`); `joblib` en las etiquetas del repo |

## Arquitectura y entrenamiento

El paquete contiene tres carpetas, cada una con un modelo MLflow pyfunc: `lightgbm/` (un modelo gradient-boosted por horizonte con objetivo Tweedie), `gru/` (una GRU entrenada desde cero que toma las últimas 72 horas como secuencia más el pronóstico meteorológico y emite tres salidas) y `linear/` (Ridge por horizonte sobre cinco entradas: PM2.5 actual, media de PM2.5 de 24 h, inversión térmica pronosticada, viento y precipitación).

Las entradas son filas de la tabla `gold_features`, una por estación-hora: PM2.5 y NO₂ recientes, estadísticas móviles, una media regional, features de calendario y pronósticos meteorológicos tal como se emitieron 1-3 días antes (Open-Meteo, `gfs_seamless`), incluyendo un proxy de inversión térmica valle-montaña basado en la diferencia de temperatura.

Los datos de entrenamiento abarcan desde el 22 de enero de 2024: histórico de PM2.5 y NO₂ de AirNow vía OpenAQ (excluyendo de las etiquetas las horas eliminadas por la revisión de calidad de la EPA en EPA AirData), el feed en vivo de Utah DAQ a partir de ese momento y los pronósticos de Open-Meteo tal como se emitieron (Previous Runs API). En total, 26 estaciones y aproximadamente 635k registros estación-hora.

## Capacidades

- Pronóstico horario de PM2.5 en µg/m³ a 24, 48 y 72 horas para estaciones de monitorización de Utah.
- Tres implementaciones con compromisos distintos entre precisión y simplicidad: LightGBM, GRU y Ridge.
- Reentrenamiento programado con puerta de promoción (el candidato sustituye al campeón solo si mejora el MAE en los 28 días etiquetados más recientes no usados en entrenamiento).
- Ejecución en lote y publicación automática de resultados en un dataset y un Space de Hugging Face.
- Integración con MLflow: carga mediante `mlflow.pyfunc.load_model` y predicción con `predict(gold_rows)` devolviendo `station_id`, `hour_utc`, `pred_t24`, `pred_t48` y `pred_t72`.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües por ser un modelo numérico de forecasting.

## Casos de uso

- **Alertas de calidad del aire en Utah:** los tres horizontes (24/48/72 h) permiten emitir avisos anticipados para 26 estaciones regulatorias; el coste de inferencia es bajo (modelo tabular o GRU pequeña).
- **Publicación diaria de pronósticos:** el pipeline batch dos veces al día alimenta el dataset `itstheryguy/aq-utah-forecasts` y el Space de Hugging Face, un flujo listo para reutilizar como referencia de MLOps.
- **Selección de modelo por recurso disponible:** Ridge con cinco entradas sirve para despliegues mínimos (o como línea base interpretable); LightGBM y GRU cubren escenarios con más presupuesto de cómputo y de features.
- **Investigación en forecasting de contaminación:** el backtest público de un año (noviembre 2025 a octubre 2026) con modelos y persistencia como referencia permite reproducir comparaciones y estudiar estacionalidad (invierno frente a verano en el horizonte de 72 h).
- **Integración con datos meteorológicos abiertos:** el uso de pronósticos `gfs_seamless` de Open-Meteo "tal como se emitieron" (Previous Runs API) evita fuga de información, por lo que el esquema es directamente adaptable a otras regiones con estaciones de monitorización.
- **Monitorización de deriva:** al registrar versiones (lightgbm v11, gru v6, linear v11) y el periodo de entrenamiento, se puede auditar cuándo y por qué se promocionó cada campeón.

## Benchmarks y rendimiento

Puerta de promoción (MAE en µg/m³ sobre los 28 días etiquetados más recientes, no usados en entrenamiento):

| Modelo | Versión | Entrenado hasta | 24 h | 48 h | 72 h | Persistencia 24 h | Persistencia 48 h | Persistencia 72 h |
|---|---|---|---|---|---|---|---|---|
| LightGBM | v11 | 2026-11-17 | 2.39 | 2.48 | 2.72 | 3.58 | 4.41 | 5.01 |
| GRU | v6 | 2026-10-13 | 1.98 | 2.07 | 2.29 | 2.74 | 3.20 | 3.48 |
| Ridge (lineal) | v11 | 2026-11-17 | 3.03 | 3.39 | 3.72 | 3.58 | 4.41 | 5.01 |

Backtest (entrenado hasta octubre de 2025, evaluado de noviembre de 2025 a octubre de 2026), MAE en µg/m³, todas las estaciones:

| Modelo | 24 h | 48 h | 72 h | Invierno 72 h | Verano 72 h |
|---|---|---|---|---|---|
| Persistencia | 3.30 | 3.80 | 4.07 | 5.20 | 4.89 |
| LightGBM | 2.50 | 2.66 | 2.80 | 3.19 | 3.74 |
| GRU | 2.57 | 2.67 | 2.78 | 3.05 | 3.70 |
| Ridge, 5 entradas | 2.78 | 3.02 | 3.11 | 4.00 | 3.84 |

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explícita; por el tipo de modelo (LightGBM tabular, Ridge y una GRU pequeña sobre secuencias de 72 h), la inferencia no requiere GPU dedicada en la práctica.
- **GPU recomendadas:** no disponible. El entrenamiento de LightGBM en CPU es viable; la GRU en PyTorch se beneficia de cualquier GPU, aunque no se detallan modelos concretos.
- **Consumer GPU:** previsiblemente cabe en cualquier GPU de consumo e incluso puede ejecutarse solo en CPU; no se aportan requisitos concretos.
- **Opciones de despliegue:** carga mediante MLflow (`mlflow.pyfunc.load_model`), con ejecución batch. No se mencionan servidores de inferencia como vLLM, TGI, Ollama o llama.cpp, que no aplican a este tipo de modelo.
- **Latencia y throughput:** no disponible; la ejecución es en lote dos veces al día.

## Comparativa con modelos similares

No disponible: no se han proporcionado referencias a otros paquetes de modelos de forecasting de calidad del aire comparables. Los únicos términos de comparación internos son las tres implementaciones del propio repositorio y la línea base de persistencia, reflejadas en las tablas de benchmarks.

## Limitaciones y advertencias

- **Los picos no se predicen.** En horas con PM2.5 ≥ 35,5 µg/m³, todos los modelos (y la persistencia) se desvían en torno a 30-35 µg/m³, casi siempre por defecto. La pirotecnia y el humo de incendios forestales de fuera de la región no aparecen en las features.
- **Etiquetas provisionales:** las etiquetas de los últimos meses son provisionales porque la revisión de calidad de la EPA se retrasa unos seis meses.
- **Ámbito geográfico restringido:** entrenado solo con los monitores de Utah; no es un pronóstico oficial de ninguna agencia.
- **Datos de entrada requeridos:** los modelos esperan filas conformes a la tabla `gold_features` del proyecto (features de calendario, meteorología emitida con 1-3 días de antelación, estadísticas móviles), por lo que la portabilidad fuera de ese esquema exige reingenería de features.
- **Licencia:** MIT; sin restricciones conocidas para uso comercial, aunque la exactitud y la validez regulatoria de los pronósticos no están garantizadas por el autor.
- **Soporte del repositorio:** 0 descargas y 0 likes en el momento de la consulta, con actualización del 21 de diciembre de 2026; el mantenimiento depende de un único autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/itstheryguy/aq-utah-models
- Dataset de pronósticos: https://huggingface.co/datasets/itstheryguy/aq-utah-forecasts
- Space con visualización de pronósticos: https://huggingface.co/spaces/itstheryguy/aq-utah
- Código y diseño del proyecto: https://github.com/itstheryguy/aq_utah_project
