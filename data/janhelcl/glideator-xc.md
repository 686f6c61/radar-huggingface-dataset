# janhelcl/glideator-xc

## Resumen

Glideator XC es un modelo de clasificación multi-etiqueta en formato ONNX desarrollado por janhelcl que estima el potencial de vuelo libre de parapente (cross-country, XC) para 248 zonas de despegue europeas a partir de perfiles meteorológicos GFS. El modelo predice once umbrales de probabilidad (XC0 a XC100) de que la puntuación máxima registrada en XContest para un despegue y una fecha concretos supere 0, 10, ..., 100 puntos.

Es un modelo tabular pequeño, diseñado para inferencia en CPU, que combina un embedding aprendido de la zona de despegue, características estáticas y de fecha, y tres perfiles meteorológicos (09, 12 y 15 UTC) mediante capas cross y dense. Se usa en producción en la aplicación Parra Glideator y se distribuye junto con un paquete Python y el catálogo de zonas.

Su relevancia radica en ser un ejemplo de modelo tabular especializado de dominio, con interfaz ONNX Runtime documentada, licencia MIT y un benchmark retrospectivo publicado sobre 82.584 días-zona de 2024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tabular con embedding de zona, características estáticas y de fecha, y tres perfiles meteorológicos procesados con capas cross y dense |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una red neuronal tabular que combina un embedding aprendido por zona de despegue (identificada por `site_id` de un catálogo de 248 zonas), características estáticas y de fecha (latitud, longitud, altitud, indicador de fin de semana, año y codificación seno/coseno del día del año) y tres perfiles meteorológicos GFS correspondientes a las 09, 12 y 15 UTC, cada uno con 77 variables en el orden definido por `weather_schema.json`. Estos perfiles se procesan mediante capas cross y dense.

Las etiquetas de entrenamiento provienen de registros de vuelo de XContest agregados por despegue y fecha. La salida son once probabilidades (XC0 a XC100) que estiman la probabilidad de que la puntuación XC máxima registrada supere cada umbral. El escalado de las variables está embebido en el modelo. No se dispone de información sobre el número de tokens, composición del dataset ni si hubo ajuste por RLHF o DPO (no aplica en un modelo tabular).

## Capacidades

- Clasificación multi-etiqueta tabular: predice once umbrales de probabilidad XC0 a XC100 para un despegue y una fecha.
- Procesamiento de perfiles meteorológicos GFS: acepta tres perfiles horarios (09, 12 y 15 UTC) con 77 variables cada uno en float32.
- Embedding de zona: representa 248 zonas de despegue europeas mediante un embedding aprendido; no puede inferir embeddings para zonas nuevas.
- Integración con datos NOAA GFS en vivo: el paquete Python incluye la opción `gfs` para obtener pronósticos en directo.
- Búsqueda de zonas: función `search_sites` sobre el catálogo de despegues.
- Inferencia en CPU mediante ONNX Runtime con interfaz de tensores documentada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no procesa texto).

## Casos de uso

- Planificación de vuelo de parapente: un piloto consulta las probabilidades XC para su zona y fecha antes de decidir si merece la pena desplazarse, usando la ventana de tres perfiles horarios (09, 12 y 15 UTC) que cubre la jornada de vuelo.
- Aplicación móvil o web de pronóstico: integrar el modelo ONNX en una app como Parra Glideator para mostrar un indicador de potencial XC por zona, aprovechando la inferencia en CPU y el tamaño reducido del repositorio.
- Análisis retrospectivo de condiciones: procesar series históricas de datos GFS y comparar las predicciones con registros reales de XContest para estudiar la relación entre meteorología y actividad de vuelo.
- Investigación en meteorología deportiva: usar el modelo como línea base para estudiar qué variables GFS (viento, humedad, agua precipitable, altura) influyen más en el potencial XC en cada zona.
- Priorización de zonas en temporada: ordenar las 248 zonas europeas por probabilidad XC para una fecha dada y planificar rutas o viajes de vuelo.
- Monitorización de sesgos de participación: analizar cómo la popularidad de una zona y los efectos de calendario influyen en las puntuaciones, útil para estudios de sesgo en datos de vuelo reportados voluntariamente.

## Benchmarks y rendimiento

Evaluación retrospectiva sobre 82.584 días-zona de enero a noviembre de 2024:

| Metrica | Valor |
|---|---|
| Macro ROC AUC | 0.9501 |
| Brier score | 0.04547 |
| Binary cross-entropy | 0.1477 |

El informe `evaluation.json` identifica los pesos ONNX exactos y las métricas por umbral. El corte de entrenamiento en producción no está verificado, por lo que estos números no establecen rendimiento fuera de muestra ni calibración en pronósticos futuros.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado explícitamente para ejecutarse en CPU mediante ONNX Runtime, sin necesidad de GPU.
- VRAM estimada: no disponible (no requiere GPU).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en consumer GPU: sí, aunque no es necesario; el modelo es tabular y de tamaño reducido (repositorio de 0.0 GB).
- Opciones de despliegue: ONNX Runtime (interfaz de tensores documentada) y el paquete Python `glideator_xc` con `XCModel.from_pretrained`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables de clasificación tabular de potencial XC de parapente en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glideator XC | no disponible | no aplica | Macro ROC AUC 0.9501 (retrospectivo 2024) | MIT | Hugging Face, ONNX |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las puntuaciones XC0 a XC100 son probabilidades de superar umbrales de puntuación XContest, no kilómetros, éxito personal ni seguridad de vuelo. No deben usarse para decisiones de ir/no ir.
- Las etiquetas provienen de registros de vuelo de XContest y están sesgadas por popularidad de la zona, efectos de calendario, participación y sesgo de reporte.
- Un día sin vuelos registrados contribuye con cero puntos, lo que introduce sesgo en los datos.
- Las salidas independientes pueden violar ocasionalmente el orden de los umbrales.
- Solo admite las 248 zonas listadas en `sites.csv`; no puede inferir un embedding para un despegue nuevo.
- Diferentes productos meteorológicos, regiones, plazos de pronóstico o cambios en el comportamiento de los pilotos pueden alterar el rendimiento.
- El corte de entrenamiento en producción no está verificado; la evaluación retrospectiva no garantiza calibración en pronósticos futuros.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/janhelcl/glideator-xc
- Aplicación Parra Glideator: https://www.parra-glideator.com/
- Paquete Python (README): python/README.md (en el repositorio)
- Notebook de inicio rápido: examples/quickstart.ipynb (en el repositorio)
- Predicciones esperadas: examples/predictions.json (en el repositorio)
- CSV de ejemplo: examples/weather.csv (en el repositorio)
- Entradas ONNX de ejemplo: examples/inputs.npz (en el repositorio)
- Informe de evaluación: evaluation.json (en el repositorio)
- Configuración: config.json (en el repositorio)
- Esquema meteorológico: weather_schema.json (en el repositorio)
- Catálogo de zonas: sites.csv (en el repositorio)
- Licencia: LICENSE (en el repositorio)
