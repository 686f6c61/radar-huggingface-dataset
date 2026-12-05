# dronefreak/OpenSTL-weather_uv10_predrnnpp_cos_ep50

## Resumen

OpenSTL-weather_uv10_predrnnpp_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con la metodologia PredRNN++ dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea muy concreta: pronosticar las siguientes 12 horas de las componentes u y v del viento a 10 metros sobre la superficie, a partir de las 12 horas previas de observaciones reanalizadas. Opera sobre rejillas de resolucion 5.625 grados con una forma de entrada y salida de 12 x 2 x 32 x 64 (tiempo, canales, latitud, longitud).

El checkpoint contiene 38,40 millones de parametros y fue entrenado durante 50 epocas con un scheduler de tasa de aprendizaje coseno. No es un modelo de lenguaje: es un modelo de video-prediccion aplicado a meteorologia, con pesos en safetensors y una copia identica en formato PyTorch (.pth). Su interes actual radica en que sirve como referencia reproducible y ligera para comparar metodos de forecasting espacio-temporal sobre WeatherBench, y como componente de bajo coste para pipelines experimentales de prediccion meteorologica.

Se trata de un mirror no oficial del fichero `weather_uv10_predrnnpp_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio OpenSTL. El autor del repo de Hugging Face no esta afiliado a los autores originales; el checkpoint y los pesos son los del release oficial, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (red recurrente espacio-temporal, reimplementacion de OpenSTL) |
| Parametros totales | 38.404.096 (38,40 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de 12 pasos de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| Forma de entrada/salida | 12 x 2 x 32 x 64 (T, C, H, W) |
| Resolucion espacial | 5.625 grados (rejilla 32 x 64) |
| FLOPs | 414 G |
| FPS | 14 |
| Epocas de entrenamiento | 50, schedule coseno |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

PredRNN++ es una red recurrente espacio-temporal disenada para prediccion de video. Su rasgo distintivo frente a RNN convolucionales convencionales es la combinacion de una memoria espacial y una memoria temporal con transiciones acopladas y un modulo de "causal LSTM" que busca modelar dependencias de corto y largo plazo sin que el gradiente se degrade. En OpenSTL se reimplementa esta familia de metodos bajo una interfaz comun de entrenamiento y evaluacion, de modo que el checkpoint aqui publicado corresponde a esa implementacion, no a un codigo original independiente.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset construido a partir del reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. La tarea es de forecasting autorregresivo de 12 a 12 horas sobre los canales u y v del viento a 10 m. El checkpoint se entreno durante 50 epocas con schedule coseno. No se documentan en la informacion disponible detalles sobre composicion exacta del split, aumento de datos ni tecnicas de regularizacion mas alla de lo indicado en el log de entrenamiento incluido en el repo.

## Capacidades

- Prediccion espacio-temporal de campos de viento a 10 m (componentes u y v) con horizonte de 12 horas.
- Forecasting autorregresivo sobre rejillas regulares de 32 x 64 celdas a resolucion de 5.625 grados.
- Generacion de secuencias de 12 pasos temporales a partir de 12 pasos de observacion.
- Manejo de dos canales fisicos simultaneos (u y v) en un unico tensor de entrada y salida.
- Inferencia determinista en CPU y GPU mediante el loader `openstl_hub.py` y OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo numerico de prediccion, no un modelo generativo de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la prediccion de video meteorologico.

## Casos de uso

- Benchmarking de metodos espacio-temporales: sirve como baseline reproducible de PredRNN++ sobre WeatherBench 5.625 grados para comparar con ConvLSTM, SwinLSTM, SimVP u otros metodos incluidos en OpenSTL, usando las mismas metricas MSE, MAE y RMSE.
- Prototipado de pipelines de prediccion meteorologica: el modelo permite generar pronosticos de viento a 12 horas en rejillas de baja resolucion con un coste computacional bajo (414 GFLOPs, 14 FPS), adecuado para pruebas de concepto antes de escalar a modelos de mayor resolucion.
- Investigacion en downscaling y superresolucion: las predicciones a 5.625 grados pueden usarse como entrada de baja resolucion para modelos de downscaling que generen campos a mayor detalle.
- Educacion y docencia: el checkpoint y el loader incluido permiten reproducir en un portatil el flujo completo de carga, inferencia y evaluacion de un modelo de forecasting espacio-temporal.
- Validacion de infraestructura de inferencia: por su tamano reducido (0,3 GB) y su naturaleza determinista, es util para probar entornos de despliegue, contenedores y scripts de carga antes de migrar a modelos mayores.
- Analisis de sensibilidad y estudios de ablation: al estar el log de entrenamiento incluido, se puede reproducir el entrenamiento con 50 epocas y schedule coseno y comparar variantes de hiperparametros sobre la misma tarea.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del mirror):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 38,40 M | 414 G | 14 | 1,8727 | 0,9019 | 1,3685 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos sobre esta misma tarea.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precision de entrenamiento, dado el tamano de 38,40 M de parametros y la forma de entrada 12 x 2 x 32 x 64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha verificado un forward pass en CPU con OpenSTL v0.3.0.
- Cabe en cualquier GPU de consumo actual (GTX 1650, RTX 3060, RTX 4090, etc.) y tambien en CPU para inferencia puntual.
- Opciones de despliegue: el loader oficial es `openstl_hub.py` con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 14 FPS segun la documentacion de OpenSTL; el tiempo por muestra dependera del hardware, pero con 414 GFLOPs por inferencia es viable en tiempo real en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN++ (este) | 38,40 M | 12 -> 12 pasos, 5.625 grados | Viento 10 m u/v | Apache-2.0 | Hugging Face (mirror) y release OpenSTL |
| Otros metodos OpenSTL (ConvLSTM, SimVP, SwinLSTM) | no disponible en la informacion | misma ventana y rejilla | misma tarea | Apache-2.0 | release OpenSTL |
| PredRNN++ original (Wang et al.) | no disponible en la informacion | no disponible | prediccion de video generica | no disponible | codigo original de los autores |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento entre este checkpoint y las alternativas de OpenSTL sobre la misma tarea.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo predice las componentes u y v del viento a 10 m; no es extrapolable a otras variables meteorologicas sin reentrenamiento.
- Resolucion espacial gruesa (5.625 grados, rejilla 32 x 64): no apta para prediccion operativa de alta resolucion.
- Horizonte limitado a 12 horas; el error acumulado crece con la prediccion autorregresiva mas alla de ese horizonte.
- Entrenado sobre reanalisis ERA5: puede heredar sesgos del dataset y de la regrid de WeatherBench; no se documentan evaluaciones de sesgo especificas.
- Riesgo de deriva y alucinacion fisica: como todo modelo de forecasting, puede producir campos fisicamente inconsistentes en regimenes extremos no representados en entrenamiento.
- Mirror no oficial: el autor del repo no esta afiliado a OpenSTL; los pesos son identicos al release oficial pero las metricas no han sido re-evaluadas.
- La licencia Apache-2.0 cubre el codigo y los pesos de OpenSTL, pero los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos derivados.
- No se documentan limitaciones especificas por idioma ni capacidades linguisticas porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_predrnnpp_cos_ep50
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
