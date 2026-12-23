# euler314/trackformer-1.4

## Resumen

TrackFormer 1.4 es un modelo de predicción meteorológica global desarrollado por el usuario euler314, publicado en Hugging Face el 23 de diciembre de 2026 bajo licencia MIT. El modelo genera pronósticos meteorológicos de todo el globo a una resolución de 0,5° y trayectorias de ciclones tropicales en todos los océanos, en pasos de seis horas hasta +120 h, partiendo exclusivamente del estado meteorológico observado en el momento de emisión.

Se distribuye como un único fichero de pesos (`trackformer-1.4.pt`, 385 MB, 80 millones de pesos) acompañado de un único fichero de código (`trackformer_1_4.py`). No es un modelo de lenguaje: no procesa texto ni genera lenguaje natural, sino campos meteorológicos en rejilla. Su relevancia radica en que combina predicción global de presión, viento y temperatura con seguimiento explícito de ciclones tropicales en un modelo compacto ejecutable en CPU, GPU CUDA o Apple MPS.

El modelo se presenta como una publicación de investigación, no como un servicio operativo de alerta meteorológica. Lee sus entradas del archivo público de NOAA (sin cuenta ni credenciales) y escribe los resultados en ficheros `.npz` y `.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en rejilla multiescala (2,5° y 0,5°) con subredes de seguimiento de ciclones y corrección; detalles internos (transformer, CNN, etc.) no disponibles |
| Parametros totales | 80 millones de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; horizonte de predicción de +120 h en pasos de 6 h) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, fichero único `trackformer-1.4.pt`) |
| Tamano del repositorio | 0,4 GB |
| Resolucion de salida | 0,5° para presión, viento y temperatura; 0,5° (60°N–60°S) para lluvia; 2,5° para los 20 campos de entrada |
| Horizonte de prediccion | +120 h en pasos de 6 h (20 pasos) |
| Libreria | PyTorch |
| Pipeline | other |

## Arquitectura y entrenamiento

El modelo opera en dos escalas acopladas. Una red a 2,5° avanza los 20 campos de entrada en pasos de seis horas; en cada paso, una red a 0,5° añade detalle de presión, viento y temperatura y realimenta esa información al paso siguiente. El núcleo nítido de cada ciclón se extrae del mapa inicial para evitar que permanezca en la posición original de la tormenta.

El seguimiento de ciclones se realiza en paralelo: una red meteorológica más pequeña y cinco redes auxiliares producen una primera estimación de la trayectoria, que después se refina día a día en una ventana móvil sobre el mapa a 0,5°. El núcleo del ciclón se reinyecta en el mapa diario y tres redes pequeñas corrigen su profundidad anillo a anillo. Una red adicional corrige viento a 10 m y temperatura a 2 m usando los análisis del último día y la climatología de la fecha (ERA5, 2008–2022). Finalmente, otra red genera lluvia esperada y probabilidades de lluvia a partir de los mapas pronosticados.

En cuanto a los datos de entrenamiento: la parte a 2,5° se entrenó con ERA5 de 1980 a 2019; las partes a 0,5° se entrenaron con análisis de hora cero de GFS desde 2023 hasta junio de 2025; la lluvia se entrenó con datos satelitales CMORPH corregidos con pluviómetros de NOAA CPC de 2023. El modelo lee únicamente campos de hora cero (sin pronósticos de GFS ni de otras agencias) y verifica que cada campo descargado sea efectivamente de hora cero.

## Capacidades

- Predicción meteorológica global de presión a nivel del mar, viento a 10 m y temperatura a 2 m en pasos de 6 h hasta +120 h.
- Predicción de lluvia esperada y probabilidades de lluvia (umbrales de 1, 10, 25 y 50 mm en 6 h) en la banda 60°N–60°S.
- Seguimiento de ciclones tropicales en todos los océanos: posición actual y a +24, +48, +72, +96 y +120 h, con presión mínima cerca de la posición pronosticada.
- Estimación de la presión central mínima de ciclones y de la presión en el entorno del ciclón.
- Salida en rejillas de 0,5° y 2,5° (20 campos) con ejes de latitud, longitud y horas de horizonte.
- Ejecución en CPU, GPU CUDA o Apple MPS; descarga automática de pesos con verificación SHA-256.
- Lectura de entradas desde el archivo público de NOAA (GFS hora cero y `tcvitals`) o desde ficheros locales guardados con `--save-inputs`.
- No soporta tool calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Seguimiento operativo de ciclones tropicales: el modelo produce trayectorias a +120 h y presión mínima para cada ciclón, lo que permite alimentar paneles de monitorización y comparar rutas con los avisos de los centros de alerta.
- Predicción meteorológica global a medio plazo: genera mapas de presión, viento y temperatura a 0,5° cada 6 h, útiles para investigación en dinámica atmosférica y validación de modelos numéricos.
- Investigación en predicción de lluvia: las salidas `rain_expected`, `rain_chance` y `rain_realistic` permiten estudiar incertidumbre y distribución de intensidades de precipitación en la banda 60°N–60°S.
- Evaluación comparativa de modelos: al leer solo campos de hora cero y compararse con GFS y TrackFormer 1.3, sirve como referencia reproducible en estudios de error por horizonte.
- Prototipado de sistemas de alerta temprana: aunque no es un servicio operativo, su ejecución ligera (80 M de pesos, CPU opcional) permite integrarlo en pipelines de investigación que generen avisos internos.
- Análisis retrospectivo de eventos: con `--issue` se pueden reproducir pronósticos de fechas pasadas desde finales de marzo de 2021, útil para estudios de caso de ciclones históricos.
- Formación y docencia: el código único y los ficheros de salida bien documentados facilitan su uso en cursos de meteorología computacional.

## Benchmarks y rendimiento

| Error en +24 / +72 / +120 h (menor es mejor) | TrackFormer 1.4 | TrackFormer 1.3 | NOAA GFS |
|---|---:|---:|---:|
| Ruta de ciclón, todos los océanos (km) | 89 / 235 / 465 | no pronostica | 92 / 203 / 417 |
| Ruta de ciclón, Pacífico Occidental (km) | 93 / 277 / 583 | 106 / 289 / 578 | 106 / 271 / 550 |
| Presión mínima de ciclones (hPa) | 5,2 / 11,1 / 13,1 | 14,0 / 18,6 / 20,5 | 3,9 / 7,0 / 9,2 |
| Presión alrededor de ciclones (hPa) | 1,61 / 3,14 / 4,55 | 2,05 / 3,35 / 4,64 | 1,16 / 2,97 / 4,64 |
| Presión a nivel del mar, global (hPa) | 1,29 / 2,67 / 4,44 | 2,20 / 3,59 / 5,00 | 0,77 / 2,06 / 3,84 |
| Temperatura a 2 m, global | no disponible (dato truncado en la model card) | no disponible | no disponible |

Los datos disponibles muestran que TrackFormer 1.4 mejora a TrackFormer 1.3 en todas las métricas publicadas, pero queda por detrás de NOAA GFS en error de presión global y en presión mínima de ciclones, mientras que en ruta de ciclones en el Pacífico Occidental es competitivo con GFS a +24 h y ligeramente peor a +72 y +120 h.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 80 millones de pesos (385 MB en precisión de almacenamiento), la huella en memoria es del orden de 1–2 GB incluyendo rejillas de salida a 0,5°.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que se usa GPU CUDA o Apple MPS cuando está presente y que no es obligatoria.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos; no se detallan modelos concretos.
- Opciones de despliegue: script propio `trackformer_1_4.py` con opciones `--device cpu|cuda|mps`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.
- Requisitos de red: descarga de unos 25 MB de datos de NOAA por ciclo y descarga inicial del fichero de pesos con verificación SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrackFormer 1.4 | 80 M | 0,5° (global), 2,5° (20 campos) | +120 h, pasos de 6 h | MIT | Hugging Face |
| TrackFormer 1.3 | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card de 1.4 |
| NOAA GFS | no disponible (modelo numérico operativo) | no disponible en la información | no disponible en la información | Servicio público de NOAA | Operativo en NOAA |

La comparación se limita a los dos modelos citados en la model card. No se dispone de datos de otros modelos de predicción meteorológica con IA (como GraphCast, Pangu-Weather o FourCastNet) en la información proporcionada.

## Limitaciones y advertencias

- Es una publicación de investigación, no un servicio operativo de alerta meteorológica; no debe usarse como única fuente para decisiones de seguridad.
- Los errores de presión global y de presión mínima de ciclones son mayores que los de NOAA GFS en los horizontes publicados.
- La lluvia solo se predice en la banda 60°N–60°S; fuera de esa franja no hay salida de precipitación.
- El mapa `pressure` (cada 6 h) contiene ciclones demasiado superficiales; para representar ciclones debe usarse `pressure_daily`.
- Las entradas solo están disponibles desde finales de marzo de 2021 en el archivo de NOAA.
- El modelo depende de la disponibilidad y el formato del archivo público de NOAA; cambios en ese archivo pueden romper la descarga.
- No procesa lenguaje natural, no tiene capacidades multilingües ni soporte de tool calling; no es adecuado para tareas de NLP.
- No se han publicado datos sobre sesgos, calibración probabilística fuera de los umbrales de lluvia indicados, ni evaluación en regiones polares.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/euler314/trackformer-1.4
- Fichero de pesos: `trackformer-1.4.pt` (referenciado en la model card, descarga automática desde el script)
- Codigo: `trackformer_1_4.py` (incluido en el repositorio)
- Requisitos: `requirements.txt` (incluido en el repositorio)
- Imagenes de la model card: `trackformer_1_4_forecast.png`, `trackformer_1_4_benchmark.png`
- Fuente de datos de entrada: archivo público de NOAA (GFS hora cero `pgrb2.1p00.f000` y `pgrb2.0p25.f000`, y `tcvitals`), sin URL explícita en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
