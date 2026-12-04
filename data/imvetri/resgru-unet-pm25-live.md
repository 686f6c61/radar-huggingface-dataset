# imvetri/resgru-unet-pm25-live

## Resumen

ResGRU-UNet PM2.5 Live es un modelo experimental de predicción espacio-temporal de partículas PM2.5 en superficie para la India, desarrollado por el autor independiente imvetri. Se trata de una red híbrida ConvGRU-UNet que parte de los pesos del modelo original del estudio "Pipeline Over Backbone: A Controlled Study of Deep Networks for PM2.5 Forecasting Over India" (entrenado sobre simulación WRF-Chem de 2016) y se reajusta sobre datos reales de predicción meteorológica y de composición atmosférica. El modelo predice las próximas 16 horas de PM2.5 a partir de las últimas 10 horas de entrada, sobre una rejilla de 140 x 124 celdas de aproximadamente 25 km.

El modelo resuelve un problema concreto: el modelo original del estudio, entrenado con simulación, sobreestimaba gravemente la contaminación sobre Delhi (283 ug/m3 a 12 horas frente a los 126 ug/m3 de CAMS). El reajuste con datos reales corrige esa desviación y sitúa el error en el mismo orden que el sistema de referencia CAMS. Con 7,1 millones de parámetros, es un modelo muy ligero que cabe en cualquier GPU de consumo y se puede desplegar en CPU.

Es relevante porque demuestra que un backbone pequeño y bien diseñado puede igualar a un sistema operativo de gran escala como CAMS en la tarea de predicción a corto plazo, y porque publica de forma transparente tanto la validación contra CAMS como una validación independiente contra 361 estaciones de monitorización indias (OpenAQ/CPCB), incluyendo sus sesgos. El propio autor lo marca como experimental y desaconseja su uso para decisiones sanitarias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvGRU-UNet con bloques residuales (ResGRU-UNet), red convolucional recurrente espacio-temporal |
| Parámetros totales | 7.122.113 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 horas de entrada; horizonte de predicción de 16 horas |
| Tipos de cuantización | float32 (PyTorch); float16 en los pesos ONNX con cómputo float32 |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`resgru_real.safetensors`), ONNX (`onnx/resgru_real.onnx`, `onnx/features.onnx`), estadísticas en NPZ/NPY |
| Rejilla espacial | 140 x 124 celdas, ~25 km de resolución |
| Variables de entrada | cpm25 (ug/m3), q2 (kg/kg), t2 (K), u10 y v10 (m/s), pblh (m), psfc (Pa), swdown (W/m2), rain (mm/h) |
| Salida | PM2.5 en superficie (ug/m3), tensor (16, 140, 124) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La red es una ResGRU-UNet: un encoder-decoder tipo U-Net con conexiones residuales en el que el núcleo recurrente es una ConvGRU que propaga el estado oculto a lo largo de la dimensión temporal. Procesa 10 pasos temporales de 9 variables meteorológicas y de contaminación sobre una rejilla de 140 x 124, más 4 canales estáticos, y emite 16 mapas de PM2.5. El modelo parte de los pesos del modelo del estudio entrenado sobre WRF-Chem 2016 y se reajusta sobre datos reales, manteniendo la misma topología.

Los datos de entrenamiento combinan entradas meteorológicas de NOAA GFS a 0,25 grados (humedad, temperatura, viento, altura de la capa límite, presión, radiación y lluvia), interpoladas a la rejilla del modelo, con PM2.5 de entrada y objetivo procedente de las predicciones de composición atmosférica global de CAMS (Copernicus ADS), usando las primeras 12 horas de las pasadas de 00 y 12 UTC. El reparto temporal es diciembre de 2025 a agosto de 2026 para entrenamiento, septiembre y octubre para validación y noviembre de 2026 para test, con huecos de 12 horas entre particiones. Las estadísticas de normalización, la climatología de PM2.5, los perfiles horarios y los canales estáticos se calculan solo con los meses de entrenamiento. Se guardan los pesos EMA de la mejor época de validación. No se aplica calibración por horizonte (`horizon_scales.npy` contiene unos).

## Capacidades

- Predicción espacio-temporal de PM2.5 en superficie a 16 horas vista sobre una rejilla de ~25 km para la India.
- Asimilación implícita de variables meteorológicas: humedad, temperatura, viento a 10 m, altura de la capa límite, presión superficial, radiación de onda corta y precipitación.
- Modelado de dependencias temporales mediante el estado recurrente de la ConvGRU a lo largo de 10 horas de histórico.
- Inferencia por lotes sobre la rejilla completa en una sola pasada (salida tensorial 16 x 140 x 124).
- Exportación a ONNX para despliegue sin PyTorch, con pesos en float16 y cómputo en float32.
- Interfaz de uso sencilla mediante la clase `Forecaster`, que gestiona normalización, climatología y canales estáticos.
- No soporta tool calling, agentes, razonamiento multilingüe ni modalidades de texto, imagen o audio: es un modelo puramente numérico.

## Casos de uso

- Predicción operativa de calidad del aire a corto plazo: generar mapas de PM2.5 a 16 horas para la India con un coste computacional mínimo, útil como capa de downscaling o de corrección sobre las salidas de CAMS.
- Relleno y suavizado de la predicción de CAMS: el modelo parte de la misma señal de entrada y produce una salida coherente espacialmente, lo que permite generar campos continuos sobre la rejilla de 25 km a partir de datos globales de menor resolución efectiva.
- Investigación en arquitecturas ligeras para series temporales espacio-temporales: con 7,1 millones de parámetros y código abierto, sirve como baseline reproducible para comparar ConvGRU, U-Net y modelos híbridos en predicción de contaminantes.
- Prototipado de servicios de alerta temprana: al caber en CPU y en GPUs de consumo, permite desplegar un servicio de demostración o un panel interactivo (como el Space del autor) sin infraestructura dedicada.
- Docencia y reproducción de experimentos: el repositorio incluye `model.py`, `example_input.npz`, estadísticas de normalización y exportación ONNX, lo que facilita reproducir la inferencia y estudiar el pipeline completo.
- Evaluación de sesgos de modelos de contaminación: la validación contra 361 estaciones permite analizar dónde el modelo subestima la contaminación (zonas muy contaminadas) y dónde la sobreestima (zonas limpias), como insumo para estudios de calibración.
- Integración en pipelines de datos meteorológicos: al consumir directamente variables de GFS en unidades estándar, se puede encadenar a un ingest horario de NOAA y CAMS para producir pronósticos actualizados cada 12 horas.

## Benchmarks y rendimiento

Resultados sobre el test retenido de noviembre de 2026, evaluados una sola vez contra CAMS:

| Modelo | Puntuación benchmark | MAE | RMSE | R2 |
|---|---:|---:|---:|---:|
| Persistence | 0,8479 | 7,55 | 15,60 | 0,750 |
| Modelo del estudio, sin reentrenar | 0,8725 | 6,26 | 12,37 | 0,843 |
| **Este modelo (reajustado)** | **0,9014** | **4,90** | **9,44** | **0,909** |
| Reentrenado desde cero | 0,8988 | 4,82 | 9,30 | 0,911 |

En Delhi a 12 horas vista: CAMS 126 ug/m3, este modelo 136 ug/m3, modelo del estudio 283 ug/m3. El autor advierte que las diferencias entre el modelo reajustado y el reentrenado desde cero deben tratarse como ruido (una sola semilla, nueve meses de entrenamiento, mejor época en la validación en la época 1).

Validación independiente contra 361 estaciones indias (noviembre de 2026, OpenAQ; 307 de CPCB; 3,6 millones de pares horarios):

| Modelo | MAE | RMSE | Correlación |
|---|---:|---:|---:|
| Este modelo | 38,5 | 65,1 | 0,435 |
| CAMS en la hora objetivo | 38,6 | 65,8 | 0,425 |
| Persistence | 41,9 | 69,8 | 0,338 |

A +16 h el RMSE es un 8 % inferior al de persistence (65,1 frente a 70,8). El modelo subestima en zonas muy contaminadas (cuartil superior de estaciones: observado 135, pronosticado 99 ug/m3; área de Delhi: 154 frente a 128) y sobreestima en zonas limpias (34 frente a 49). La reducción del 39 % en RMSE mencionada en la model card se mide contra CAMS, no contra estaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para un lote de una muestra; el modelo tiene 7,1 millones de parámetros y opera sobre tensores de 10 x 140 x 124 por variable.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y en GPUs integradas de portátiles.
- Cabe holgadamente en GPU de consumo; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo con la clase `Forecaster`, ONNX Runtime (exportación incluida) y contenedores ligeros; no requiere vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo y de los tensores, se espera una latencia de milisegundos a decenas de milisegundos por muestra en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto temporal | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResGRU-UNet PM2.5 Live (este) | 7,1 M | 10 h entrada / 16 h salida | ~25 km (140 x 124) | MIT | Hugging Face, pesos safetensors y ONNX |
| ResGRU-UNet PM2.5 (estudio, 2016) | 7,1 M (misma topología) | 10 h / 16 h | ~25 km | MIT | Hugging Face |
| CAMS (Copernicus ADS) | no disponible | Predicción operativa global | ~0,4 grados (global) | Servicio Copernicus, condiciones de uso | API ADS |
| Persistence (baseline) | 0 | Última observación | misma rejilla | no aplica | referencia de comparación |

La comparación con CAMS es la más relevante: CAMS es un sistema de asimilación y predicción de composición atmosférica de escala global, mucho más pesado y con cobertura mundial, mientras que este modelo es un corrector ligero regional que consume CAMS como entrada. Frente a persistence, el modelo mejora el RMSE a 16 horas en un 8 % medido contra estaciones y un 39 % medido contra CAMS. No se dispone de comparación con otros modelos de la literatura en la información proporcionada.

## Limitaciones y advertencias

- El modelo sigue a CAMS, que subestima la contaminación en muchas estaciones indias; ese sesgo se traslada al pronóstico.
- Entrenado con solo nueve meses de datos y ha visto un único invierno (diciembre de 2025 a febrero de 2026), por lo que su robustez estacional es limitada.
- Solo funciona en su rejilla y unidades específicas; no es portable a otras regiones sin reentrenamiento.
- El error crece con el horizonte de predicción; a +16 h el RMSE contra estaciones es de 65,1 ug/m3.
- Subestima en zonas de alta contaminación (Delhi: 154 observado frente a 128 pronosticado) y sobreestima en zonas limpias (34 frente a 49).
- No se aplica calibración por horizonte; el autor indica que calibrar mejoraba la puntuación del benchmark en 0,003 pero empeoraba MAE y RMSE.
- Los resultados se basan en una sola semilla y la validación alcanzó su máximo en la época 1, lo que sugiere alta varianza en el entrenamiento.
- El propio autor lo marca como experimental y desaconseja explícitamente su uso para decisiones sanitarias o de seguridad.
- Las lecturas de estaciones no están filtradas y una estación es un punto frente a una celda de 25 km, lo que introduce error de representatividad en la validación.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; conviene citar el estudio original y verificar las condiciones de uso de los datos de CAMS y NOAA GFS si se redistribuyen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imvetri/resgru-unet-pm25-live
- Demo en vivo (Space): https://huggingface.co/spaces/imvetri/pm25-live-india
- Modelo del estudio (2016): https://huggingface.co/imvetri/resgru-unet-pm25
- Paper y código: https://github.com/Vetri-78640/pm2.5-backbone-study-pipeline-over-backbone
- CAMS (Copernicus ADS): https://ads.atmosphere.copernicus.eu/
- NOAA GFS: https://www.ncei.noaa.gov/products/weather-climate-models/global-forecast
- OpenAQ: https://openaq.org/
