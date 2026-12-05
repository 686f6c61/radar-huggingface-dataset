# dronefreak/OpenSTL-weather_t2m_convlstm_cos_ep50

## Resumen

OpenSTL-weather_t2m_convlstm_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con la metodologia ConvLSTM dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado como espejo no oficial por el usuario dronefreak. No es un modelo de lenguaje: es un modelo de vision por computador especializado en forecasting meteorologico, concretamente en predecir las proximas 12 horas de temperatura a 2 metros (t2m) a partir de las 12 horas anteriores, sobre rejillas de 32x64 celdas a resolucion de 5.625 grados.

El modelo resuelve una tarea acotada: dado un tensor de entrada de forma 12 x 1 x 32 x 64 (12 pasos temporales, un canal, rejilla lat-lon), devuelve otro tensor de la misma forma con la prediccion. Con 14,93 millones de parametros y 136 GFLOPs por inferencia, es un modelo muy ligero pensado como baseline reproducible para investigacion en nowcasting y evaluacion de metodos espacio-temporales, no como sistema operativo de prediccion meteorologica.

Su relevancia actual es la de servir como referencia estandarizada: OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track) agrupa metodos como ConvLSTM, SimVP, PredRNN o SwinLSTM bajo un mismo protocolo de evaluacion sobre WeatherBench y otros diez benchmarks. Este checkpoint concreto permite reproducir la fila de ConvLSTM a 50 epocas con schedule coseno sin tener que reentrenar, y el espejo anade safetensors, config y loader para integracion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (LSTM convolucional apilado, reimplementacion de OpenSTL) |
| Parametros totales | 14.928.384 (14,93 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en fp32; el repo no publica variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, sin capacidad linguistica) |
| Licencia | Apache-2.0 (pesos y codigo); los datos ERA5/WeatherBench tienen licencia propia de Copernicus |
| Formato de pesos | safetensors y .pth (PyTorch); incluye config.json y openstl_hub.py |
| Entrada / salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 |
| Resolucion espacial | 5.625 grados (rejilla 32 x 64) |
| FLOPs por inferencia | 136 GFLOPs |
| Throughput | 46 FPS (segun documentacion de OpenSTL, no re-medido) |
| Epocas de entrenamiento | 50, schedule coseno |

## Arquitectura y entrenamiento

ConvLSTM sustituye las operaciones densas de un LSTM clasico por convoluciones, de modo que el estado oculto y las compuertas mantienen la estructura espacial de la entrada. El modelo procesa la secuencia de 12 mapas de temperatura paso a paso, actualizando un estado recurrente convolucional, y genera los 12 mapas futuros. OpenSTL reimplementa este metodo dentro de un framework comun que fija el preprocesado, las metricas y el protocolo de evaluacion, lo que permite comparaciones homogeneas con otros metodos espacio-temporales.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset de reanalisis ERA5 del Copernicus Climate Change Service regrillado a 5.625 grados. La tarea concreta es la prediccion de temperatura a 2 metros con horizonte de 12 a 12 horas. Se entrenaron 50 epocas con schedule de learning rate coseno. No se documentan en la informacion disponible tecnicas de aumento de datos, regularizacion especifica ni ajuste fino posterior; el checkpoint se distribuye tal cual desde el release oficial weather-5-625-weights.

## Capacidades

- Prediccion espacio-temporal determinista de temperatura a 2 metros sobre rejilla global de 32x64 celdas.
- Forecasting multi-paso: genera 12 pasos horarios futuros de una sola pasada autoregresiva sobre el estado recurrente.
- Modelado de dependencias espaciales locales mediante convoluciones en las compuertas del LSTM.
- Reproducibilidad bit a bit: el safetensors del espejo es identico al .pth original, verificado con round trip y carga estricta en OpenSTL v0.3.0.
- Integracion como baseline en pipelines de evaluacion de OpenSTL junto a otros metodos del benchmark.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso simbolico ni capacidades multilingues.
- No es un modelo generativo de texto ni tiene modo thinking, vision general, audio ni dialogos.

## Casos de uso

- Baseline de investigacion en nowcasting: sirve como referencia de rendimiento (MSE 1.521, MAE 0.7949, RMSE 1.233) contra la que medir metodos nuevos como SimVP o SwinLSTM en el mismo protocolo de 12 a 12 horas.
- Validacion de pipelines de evaluacion: al ser un checkpoint fijo con metricas publicadas, permite comprobar que un entorno OpenSTL recien instalado reproduce los numeros esperados antes de lanzar experimentos costosos.
- Docencia y divulgacion: su tamano reducido (14,93 M de parametros, 136 GFLOPs) permite ejecutar ejemplos completos de prediccion espacio-temporal en CPU en segundos, util para clases de deep learning aplicado a ciencias del clima.
- Prototipado de interfaces de visualizacion meteorologica: el GIF comparativo ground truth vs prediccion y la salida tensorial directa facilitan construir demos de mapas animados sin infraestructura pesada.
- Pruebas de integracion en produccion ligera: con 46 FPS documentados y un repo de 0,1 GB, se puede desplegar en un contenedor pequeno para generar predicciones de baja resolucion en entornos con recursos limitados.
- Estudio de sensibilidad a la resolucion: al estar regrillado a 5.625 grados, es util para analizar como degrada la calidad al reducir resolucion frente a variantes de 1.40625 grados del mismo benchmark.
- Comparacion de schedules de entrenamiento: el sufijo cos_ep50 permite contrastar el efecto del schedule coseno frente a otras configuraciones del release weather-5-625-weights.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 14,98 M | 136 G | 46 | 1,521 | 0,7949 | 1,233 |

Datos tomados de la documentacion de OpenSTL, no re-medidos por el autor del espejo. No se dispone de comparaciones numericas con otros metodos en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en fp32 para un batch de 1; el modelo ocupa unos 60 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este checkpoint.
- Cabe holgadamente en GPU de consumo e incluso en CPU: el forward pass de ejemplo de la model card se ejecuta en CPU con torch.no_grad().
- Opciones de despliegue: PyTorch nativo con el loader openstl_hub.py; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 46 FPS segun la documentacion de OpenSTL; no se han publicado mediciones de latencia por batch en la informacion disponible.
- Almacenamiento: repo de 0,1 GB, incluyendo pesos, log, config y GIF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvLSTM (este) | 14,93 M | 12 → 12 pasos, 32x64 | t2m WeatherBench 5.625° | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros metodos OpenSTL (SimVP, PredRNN, SwinLSTM) | no disponible en la informacion proporcionada | mismo protocolo 12 → 12 | mismos benchmarks | Apache-2.0 en el framework | release weather-5-625-weights |
| Variantes a 1.40625° del mismo benchmark | no disponible | rejilla mayor | t2m WeatherBench | Apache-2.0 | release weather-5-625-weights |

No se dispone de datos numericos comparativos de estos metodos en la informacion proporcionada; para una comparacion rigurosa debe consultarse el paper de OpenSTL y la documentacion del benchmark.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe evaluarse con metricas tipo MMLU o HumanEval.
- Resolucion espacial gruesa (5.625 grados): inadecuado para prediccion operativa local o regional; solo valido como baseline cientifico.
- Horizonte fijo de 12 horas: no admite ventanas arbitrarias sin reentrenamiento o adaptacion del codigo.
- Un solo canal y una sola variable (t2m): no predice precipitacion, viento, presion ni otras variables sin un modelo distinto.
- Riesgo de deriva acumulada en predicciones multi-paso por la naturaleza autoregresiva del estado recurrente.
- Sesgos inhererentes a ERA5: el reanalisis tiene incertidumbre en zonas con cobertura observacional escasa (oceanos, latitudes altas), que el modelo hereda.
- Licencia de los datos: aunque los pesos son Apache-2.0, el uso de ERA5 derivado esta sujeto a la licencia de Copernicus, que puede restringir ciertos usos comerciales.
- Es un espejo no oficial: no hay garantia de soporte, actualizaciones ni correccion de errores por parte de los autores originales.
- Las metricas publicadas no han sido re-evaluadas por el autor del espejo; se asumen las del release oficial.
- Sin documentacion sobre cuantizacion, versiones ONNX o despliegue en edge; el usuario debe construir ese pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_convlstm_cos_ep50
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
