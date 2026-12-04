# bthdonohue/aeroflex-windsock

## Resumen

Aeroflex Windsock es un modelo neuronal de predicción meteorológica a corto plazo (nowcasting) desarrollado por bthdonohue, orientado específicamente al aeropuerto de Aeroflex–Andover (12N) en Nueva Jersey y a los 43 aeropuertos situados en un radio aproximado de 150 km. El modelo predice viento, rachas, temperatura y punto de rocío cada 10 minutos hasta un horizonte de 6 horas, combinando datos de satélite GOES-East, radar MRMS, estaciones de superficie ASOS/AWOS y el modelo numérico HRRR de NOAA.

Técnicamente se trata de una implementación reducida de la arquitectura MetNet-3 (Andrychowicz et al., 2023), escalada a 34,8 millones de parámetros y construida sobre la librería de código abierto metnet3-pytorch de lucidrains. El modelo genera distribuciones de probabilidad discretizadas por bins para cada variable y cada horizonte temporal, lo que permite derivar valores esperados, intervalos de confianza (por ejemplo, una racha del percentil 90 para planificación) y probabilidades de superación de umbrales de aviso.

La relevancia del modelo reside en su enfoque completamente abierto y reproducible: todos los datos de entrada son fuentes públicas gratuitas, el código de construcción del dataset y de inferencia en vivo se publica junto con los pesos, y la licencia Apache 2.0 permite uso comercial. Es un ejemplo de modelo meteorológico de nicho, entrenado con recursos modestos (unas 5 horas en una única GPU L40S), que sirve como referencia para quienes quieran replicar o adaptar nowcasting neuronal a dominios geográficos concretos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MetNet-3 (Andrychowicz et al., 2023), escalada a 34,8M de parámetros, implementada con metnet3-pytorch |
| Parámetros totales | 34.770.752 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana temporal de entrada de 1 hora (satélite cada 10 min) y horizontes de salida de 10 min a 6 h |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | No aplica (modelo numérico meteorológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `stats.json` y `risk_cutoffs.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MetNet-3, un transformer diseñado para fusión de datos meteorológicos heterogéneos sobre una cuadrícula espacial. La entrada combina una región de 1.728 km sobre una rejilla de 9 km (192×192 celdas) centrada en 12N, más un contexto más grueso de 3.456 km. Las fuentes de entrada incluyen 8 bandas del satélite GOES-East ABI de la última hora (cada 10 minutos), reflectividad compuesta, tasa de precipitación e índice de calidad de radar de MRMS de los últimos 30 minutos, observaciones de superficie de aproximadamente 700 aeropuertos (ASOS/AWOS vía Iowa Environmental Mesonet), 34 campos de análisis y 24 campos de pronóstico de HRRR, y variables estáticas como terreno, máscara tierra/agua y coordenadas.

El entrenamiento se realizó durante 24.000 pasos con batch de 8 en precisión bf16 sobre una única NVIDIA L40S, con una duración aproximada de 5 horas. Los datos de entrenamiento cubren de octubre de 2022 a junio de 2024, con conjuntos de parada temprana (julio–septiembre de 2024), validación (octubre 2024–septiembre 2025) y test (octubre 2025–septiembre 2026, evaluado una sola vez). Se aplicaron técnicas de regularización específicas: dropout de estaciones de hasta el 50 % de las entradas, dropout de caja completa para generalizar a aeropuertos no vistos y weight decay de 0,05. La salida son distribuciones de probabilidad en bins para cada aeropuerto objetivo y cada horizonte temporal.

## Capacidades

- Predicción de componentes u y v del viento, rachas, temperatura y punto de rocío cada 10 minutos hasta 6 horas.
- Generación de distribuciones de probabilidad por bins, de las que se derivan valores esperados e intervalos (por ejemplo, racha del percentil 90).
- Probabilidades binarias de superación de umbrales de viento sostenido o racha de 15, 20 y 25 nudos, con umbrales de decisión calibrados en `risk_cutoffs.json`.
- Predicción auxiliar de tasa de precipitación de radar sobre una caja de 288 km.
- Inferencia en vivo con descarga automática de las últimas observaciones GOES, MRMS, HRRR y estaciones, usando exactamente el mismo código que en entrenamiento (verificado bit a bit).
- Salida en CSV por aeropuerto y horizonte, más un JSON resumido para el aeropuerto 12N.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es un modelo puramente numérico de series temporales.

## Casos de uso

- **Nowcasting aeronáutico local en aeródromos pequeños**: el modelo proporciona predicciones de viento y racha cada 10 minutos hasta 6 horas para 43 aeropuertos, útil como capa de apoyo informativo en operaciones de aviación general donde no hay modelos de alta resolución dedicados.
- **Sistemas de aviso temprano de rachas**: las probabilidades de superación de 15, 20 y 25 nudos permiten disparar alertas operativas en tierra (operaciones de rampa, handling, drones) con umbrales ajustables mediante `risk_cutoffs.json`.
- **Planificación de mantenimiento y operaciones en aeródromos**: la predicción de temperatura, punto de rocío y viento a horizontes de 1 a 6 horas facilita la programación de tareas sensibles a condiciones meteorológicas (tratamiento de pistas, inspecciones).
- **Investigación en nowcasting neuronal**: al publicarse código de construcción de dataset, pesos y scripts de inferencia, sirve como base reproducible para estudiar el rendimiento de MetNet-3 a escala reducida en dominios geográficos concretos.
- **Integración en pipelines de datos meteorológicos**: la salida CSV estructurada por aeropuerto y horizonte se puede ingerir en dashboards, bases de datos o sistemas de alertas existentes sin necesidad de postprocesado complejo.
- **Comparación y benchmarking de modelos meteorológicos**: el autor publica evaluaciones contra persistencia, HRRR, NBM y LAMP sobre casos idénticos, lo que permite usar el modelo como referencia en estudios comparativos de nowcasting.
- **Despliegue en infraestructura modesta**: con 34,8M de parámetros y una inferencia de 1 a 4 minutos en CPU, es viable en servidores sin GPU para generar pronósticos horarios.

## Benchmarks y rendimiento

La model card describe la metodología de evaluación (errores MAE, menor es mejor; índice de éxito crítico para avisos de racha, mayor es mejor) y las comparaciones contra persistencia, HRRR, NBM y LAMP, pero el texto proporcionado se interrumpe antes de incluir las tablas numéricas de resultados.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible con precisión; con 34,8M de parámetros, los pesos en fp32 ocupan aproximadamente 139 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso 4 GB de VRAM).
- **GPU recomendadas**: el entrenamiento se realizó en una NVIDIA L40S; para inferencia basta cualquier GPU moderna (RTX 3060 o superior) o incluso CPU.
- **CPU**: la model card indica que un pronóstico completo tarda entre 1 y 4 minutos en CPU, incluyendo la descarga y el preprocesado de datos.
- **Opciones de despliegue**: scripts Python propios (`scripts/predict_nn.py`, `scripts/live_forecast.py`) sobre PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- **Latencia y throughput**: un pronóstico por ejecución; el coste dominante es la descarga de datos de GOES, MRMS, HRRR y estaciones, no el forward pass.
- **Almacenamiento**: el repositorio ocupa 0,1 GB; la primera ejecución descarga además el terreno y la máscara tierra/agua de HRRR (unos 2 MB).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Resolución/horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aeroflex Windsock (seed3) | MetNet-3 reducido, nowcasting local | 34,8M | 10 min, hasta 6 h, 43 aeropuertos | Apache 2.0 | Pesos y código públicos en Hugging Face |
| MetNet-3 (Andrychowicz et al., 2023) | Transformer meteorológico a gran escala | No disponible en la información | Precipitación, temperatura, viento a escala global/regional | No disponible | No disponible como pesos abiertos en la información proporcionada |
| HRRR (NOAA) | Modelo numérico determinista | No aplica (físico) | 3 km, hasta 18 h, actualización horaria | Datos públicos NOAA | Gratuito vía AWS |
| NBM (NOAA) | Blend estadístico multi-modelo | No aplica | Variable, corrección contra observaciones | Datos públicos NOAA | Gratuito vía servidores NOAA |
| LAMP (MOS) | Modelo estadístico basado en GFS | No aplica | Variable | Datos públicos NOAA | Gratuito |

## Limitaciones y advertencias

- **No es un pronóstico oficial**: el autor advierte explícitamente que es un modelo de investigación y que no debe usarse para planificación de vuelo ni para decisiones de seguridad; debe consultarse un briefing meteorológico oficial.
- **Cobertura geográfica limitada**: solo cubre 12N y 43 aeropuertos en un radio de unos 150 km; no generaliza a otras regiones sin reentrenamiento.
- **Horizonte corto**: máximo 6 horas; más allá no hay predicción.
- **Riesgo de alucinación en sentido estadístico**: al ser un modelo generativo de distribuciones, puede producir predicciones poco calibradas en regímenes meteorológicos raros o fuera de la distribución de entrenamiento (octubre 2022–junio 2024).
- **Dependencia de datos externos**: la inferencia en vivo requiere acceso a GOES, MRMS, HRRR y estaciones de Iowa Environmental Mesonet; fallos o retrasos en esas fuentes degradan o impiden el pronóstico.
- **Sesgos conocidos de los modelos de referencia**: la model card documenta que HRRR sobreestima rachas unos 5 nudos en la región (8 en 12N) y NBM unos 4–5 nudos; el modelo propio puede heredar sesgos similares no cuantificados en el texto disponible.
- **Versión preliminar**: esta release es la versión seed3; el autor prevé publicar modelos posteriores, por lo que la API y los artefactos pueden cambiar.
- **Licencia**: Apache 2.0 permite uso comercial, pero la ausencia de garantías y la advertencia de no uso operativo deben respetarse en producción.
- **Idiomas**: no aplica; no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bthdonohue/aeroflex-windsock
- Pronóstico en vivo: https://aeroflex-windsock.vercel.app
- Repositorio metnet3-pytorch: https://github.com/lucidrains/metnet-3-pytorch
- Referencia MetNet-3 (Andrychowicz et al., 2023): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código del proyecto: no disponible en la información proporcionada (los scripts se mencionan dentro del repo de Hugging Face)
