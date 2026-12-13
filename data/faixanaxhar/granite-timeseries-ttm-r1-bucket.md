# FAIXANAXHAR/granite-timeseries-ttm-r1-bucket

## Resumen

El modelo `granite-timeseries-ttm-r1-bucket` es un ajuste fino (fine-tuning) del modelo fundacional de series temporales IBM Granite TinyTimeMixer (TTM-R1), desarrollado por Muhammad Faizan Azhar bajo el identificador `FAIXANAXHAR`. Su propósito es generar previsiones multivariantes a 96 días de horizonte sobre 11 canales de calidad del aire en Lahore (Pakistán), partiendo de una ventana de contexto de 512 días de observaciones diarias. El modelo base es `ibm-granite/granite-timeseries-ttm-r1`, publicado por IBM bajo licencia Apache-2.0.

TinyTimeMixer es una arquitectura ligera de tipo MLP-mixer diseñada específicamente para forecasting de series temporales, con un número muy reducido de parámetros (en este ajuste, 808.586 según los pesos en safetensors). Esto lo sitúa en la categoría de modelos de bolsillo: puede ejecutarse en CPU o en GPU de gama baja con latencia mínima, lo que resulta atractivo para despliegues edge o pipelines de monitorización ambiental.

La relevancia de este ajuste es acotada: se trata de un modelo de nicho, con 32 descargas y 1 like en el momento de redactar esta ficha, orientado a un caso de uso muy concreto (calidad del aire en Lahore). No es un modelo de propósito general ni compite con LLMs; es una herramienta especializada de forecasting univariante/multivariante con canales fijos y horizonte fijo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TinyTimeMixer (TTM), MLP-mixer para series temporales, con decodificador `mix_channel` |
| Parámetros totales | 808.586 (según safetensors) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 días (ventana de entrada) |
| Horizonte de predicción | 96 días |
| Tipos de cuantización | no disponible (el autor no documenta cuantizaciones; al ser un modelo de <1M parámetros, la cuantización es poco relevante) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Librería | granite-tsfm (tsfm_public) |
| Canales de entrada/salida | 11 series multivariantes (pm10, pm2_5, carbon_monoxide, nitrogen_dioxide, sulphur_dioxide, ozone, aerosol_optical_depth, dust, uv_index, us_aqi, european_aqi) |
| Modelo base | ibm-granite/granite-timeseries-ttm-r1 |

## Arquitectura y entrenamiento

El modelo se basa en TinyTimeMixer, una arquitectura de tipo MLP-mixer que procesa parches temporales (patching) y aplica mezclas de canales y de tiempo para capturar dependencias intra e inter-serie. En este ajuste concreto, el autor emplea un decodificador `mix_channel`, que mezcla información entre los 11 canales ambientales para producir predicciones multivariantes coherentes. La configuración es fija: contexto de 512 pasos y horizonte de 96 pasos, con frecuencia diaria.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición exacta del dataset (más allá de que son observaciones diarias de Lahore), ni sobre si se aplicaron técnicas de regularización, validación cruzada o ajuste de hiperparámetros. Tampoco se documenta si hubo entrenamiento con RLHF/DPO (no aplicable en este dominio) ni innovaciones técnicas adicionales más allá del uso del decodificador `mix_channel` del modelo base. La model card no incluye curvas de pérdida, métricas de validación ni detalles del proceso de fine-tuning.

## Capacidades

- Forecasting multivariante de series temporales diarias: genera 96 días de predicción para 11 canales ambientales simultáneamente.
- Modelado de dependencias entre canales mediante `mix_channel` (por ejemplo, correlación entre PM2.5, AQI y variables meteorológicas como índice UV o polvo).
- Predicción de contaminantes criterio: PM10, PM2.5, CO, NO2, SO2, O3.
- Predicción de índices agregados: US AQI y European AQI.
- Predicción de variables auxiliares: profundidad óptica de aerosoles, polvo y índice UV.
- Inferencia ligera: al tener menos de un millón de parámetros, puede ejecutarse en CPU y en dispositivos de recursos limitados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No soporta visión, audio ni modo thinking.

## Casos de uso

- Monitorización de calidad del aire en Lahore: el modelo genera una previsión a 96 días de los 11 canales ambientales, lo que permite a autoridades locales y organismos de salud anticipar episodios de contaminación y activar alertas con semanas de antelación.
- Planificación de salud pública: con previsiones de PM2.5 y AQI a 96 días, los servicios sanitarios pueden dimensionar recursos (urgencias, inhaladores, campañas de concienciación) en función de los picos previstos.
- Investigación atmosférica: el modelo sirve como baseline reproducible para estudiar la evolución estacional de contaminantes en el sur de Asia, gracias a su licencia Apache-2.0 y su reducido tamaño.
- Integración en dashboards de ciudades inteligentes: al ser un modelo de <1M parámetros, puede desplegarse en un contenedor ligero o en un servicio serverless que alimente paneles de visualización con previsiones diarias actualizadas.
- Evaluación de políticas ambientales: comparar las previsiones del modelo con observaciones reales permite detectar desviaciones atribuibles a cambios en emisiones (por ejemplo, restricciones de tráfico o cierres industriales).
- Educación y prototipado: por su tamaño y su integración con `tsfm_public`, es adecuado para talleres y cursos sobre forecasting con modelos fundacionales de series temporales.
- Despliegue edge en estaciones de medida: una estación con conectividad limitada podría ejecutar el modelo localmente para generar previsiones sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como MAE, RMSE, MAPE ni comparaciones con otros modelos de forecasting sobre el dataset de Lahore.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (808.586 parámetros equivalen a ~3,2 MB de pesos en FP32; el overhead de activaciones y del pipeline es el dominante).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada pueden ejecutar el modelo sin problemas.
- Cabe en cualquier GPU consumer e incluso en CPU: el cuello de botella es el preprocesamiento de datos, no el modelo.
- Opciones de despliegue: librería `granite-tsfm` / `tsfm_public` (TimeSeriesForecastingPipeline y TimeSeriesPreprocessor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a LLMs y no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por ventana en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FAIXANAXHAR/granite-timeseries-ttm-r1-bucket | 808.586 | 512 días | 96 días | Apache-2.0 | Hugging Face |
| ibm-granite/granite-timeseries-ttm-r1 (base) | no disponible en la información | no disponible en la información | no disponible en la información | Apache-2.0 | Hugging Face |
| Otros modelos TTM de IBM (familia Granite TTM) | no disponible en la información | no disponible en la información | no disponible en la información | Apache-2.0 | Hugging Face |

No se dispone de información suficiente para comparar con alternativas de forecasting como Chronos, TimesFM o Moirai; no se han proporcionado datos de rendimiento ni especificaciones de esos modelos en la información disponible.

## Limitaciones y advertencias

- Especialización geográfica extrema: el modelo está ajustado para Lahore y no debe desplegarse en otras ciudades sin recalibración local; el propio autor lo advierte en la model card.
- Horizonte y frecuencia fijos: solo predice a 96 días con frecuencia diaria; no admite forecasting horario ni horizontes distintos sin reentrenamiento.
- Canales fijos: las 11 series de entrada/salida están predefinidas; no es un modelo genérico de series temporales.
- Riesgo de alucinación en sentido estadístico: como todo modelo de forecasting, puede producir predicciones plausibles pero incorrectas en regímenes no vistos (episodios extremos de contaminación, cambios regulatorios bruscos, eventos meteorológicos atípicos).
- Sin métricas de validación publicadas: no hay evidencia documentada de la calidad de las predicciones (MAE, RMSE, etc.), lo que dificulta evaluar su fiabilidad en producción.
- Sesgos potenciales: los datos de entrenamiento de Lahore pueden reflejar sesgos de medición (localización de sensores, calibración) que se propagan a las predicciones.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Madurez limitada: 32 descargas y 1 like indican poca validación por parte de la comunidad; no se recomienda su uso en producción crítica sin una evaluación independiente.
- Sin soporte documentado de cuantización: aunque el modelo es minúsculo, no se han publicado versiones GGUF ni ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FAIXANAXHAR/granite-timeseries-ttm-r1-bucket
- Modelo base: https://huggingface.co/ibm-granite/granite-timeseries-ttm-r1
- Librería granite-tsfm: https://github.com/ibm-granite/granite-tsfm
- Documentación de tsfm_public: https://github.com/ibm-granite/granite-tsfm/tree/main/tsfm_public
