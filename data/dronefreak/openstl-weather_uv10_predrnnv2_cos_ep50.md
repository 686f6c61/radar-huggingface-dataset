# dronefreak/OpenSTL-weather_uv10_predrnnv2_cos_ep50

## Resumen

OpenSTL-weather_uv10_predrnnv2_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo PredRNN.V2 dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea concreta de nowcasting meteorologico: dada una secuencia de 12 fotogramas horarios de las componentes u y v del viento a 10 metros, predice los 12 fotogramas siguientes (12 horas de horizonte) sobre una rejilla global de 32x64 celdas a resolucion de 5.625 grados, a partir de datos de reanalisis ERA5 empaquetados en WeatherBench.

No es un modelo de lenguaje ni un transformer generativo: es una red recurrente convolucional espacio-temporal de 23,67 millones de parametros, con una ventana fija de entrada y salida de 12 x 2 x 32 x 64. Su relevancia es la de un artefacto reproducible y verificable: el autor publica un espejo no oficial del checkpoint original en formato safetensors, con carga estricta comprobada y forward en CPU validado contra OpenSTL v0.3.0, lo que facilita la evaluacion y la reutilizacion sin depender de un .pth opaco.

El checkpoint corresponde al entrenamiento de 50 epocas con schedule coseno del release oficial weather-5-625-weights. Los resultados reportados (MSE 2.0072, MAE 0.9413, RMSE 1.4168) proceden de la documentacion de OpenSTL y no han sido re-medidos por el autor del espejo. La licencia es Apache-2.0, aunque los datos de entrenamiento derivados de ERA5 tienen sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (red recurrente espacio-temporal convolucional, reimplementacion de OpenSTL) |
| Parametros totales | 23.674.880 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 fotogramas de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Rejilla y canales | 32 x 64 celdas, 2 canales (viento u y v a 10 m) |
| Resolucion espacial | 5.625 grados |
| Paso temporal | 1 hora; horizonte de prediccion de 12 horas |
| FLOPs | 280G |
| FPS | 21 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

PredRNN.V2 es una familia de redes recurrentes espacio-temporales que apilan celdas convolucionales con una memoria espacial compartida entre capas (la denominada memoria espacio-temporal en zigzag), de modo que la informacion de estado fluye tanto en el tiempo como verticalmente entre capas. OpenSTL reimplementa este metodo y lo integra en un marco comun de entrenamiento y evaluacion, de manera que el checkpoint aqui publicado es la version de referencia de esa reimplementacion, no el codigo original de los autores de PredRNN.V2. La entrada y la salida tienen forma 12 x 2 x 32 x 64 (tiempo, canales, latitud, longitud), con valores normalizados en el rango [0, 1].

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre WeatherBench, el conjunto de referencia construido a partir del reanalisis ERA5 del Copernicus Climate Change Service y regrillado a 5.625 grados. No se documentan en la informacion disponible detalles sobre el numero exacto de tokens o muestras, la composicion del dataset mas alla de ERA5, ni el uso de tecnicas de ajuste como RLHF o DPO, que no aplican a este tipo de modelo. El checkpoint incluye el log de entrenamiento original y un config.json con los hiperparametros registrados, a partir de los cuales el loader reconstruye la arquitectura para una carga estricta.

## Capacidades

- Prediccion espacio-temporal de campos de viento a 10 metros (componentes u y v) con horizonte de 12 horas y paso horario.
- Generacion de secuencias deterministas de 12 fotogramas a partir de 12 fotogramas observados, sobre rejilla global de 32 x 64.
- Modelado de dependencias temporales de corto plazo mediante recurrencia convolucional con memoria compartida entre capas.
- Inferencia en CPU y GPU con PyTorch; forward validado en CPU con OpenSTL v0.3.0.
- Carga estricta y verificable: safetensors bit-identico respecto al .pth original, con SHA-256 publicado por el autor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo linguistico.
- No incorpora vision general, audio ni modo thinking; su unica modalidad es numerica sobre rejillas regulares.

## Casos de uso

- Nowcasting de viento a corto plazo: el modelo produce las 12 horas siguientes de viento a 10 m a partir de las 12 horas previas, util para alimentar sistemas de alerta temprana o de planificacion energetica con horizonte intradia.
- Baseline de investigacion en prediccion espacio-temporal: sirve como referencia reproducible para comparar nuevos metodos de prediccion climatica dentro del protocolo OpenSTL, con metricas MSE, MAE y RMSE ya definidas.
- Evaluacion de tecnicas de compresion o cuantizacion: al ser un modelo pequeno (23,67 M de parametros, 280G FLOPs) y con forward en CPU validado, es adecuado para estudiar el impacto de la cuantizacion en la calidad de la prediccion sin depender de GPU.
- Prototipado de pipelines meteorologicos: su ventana fija y su formato de entrada bien definido permiten integrarlo en scripts de preprocesado de ERA5 y validacion contra reanalisis con poco esfuerzo de ingenieria.
- Docencia y divulgacion: el par ground truth/prediccion en GIF y la estructura simple del repo lo hacen util para explicar prediccion espacio-temporal y el ciclo completo de entrenamiento y evaluacion.
- Verificacion de reproducibilidad: el espejo incluye el log original, el config y los hashes, lo que permite auditar que el checkpoint cargado coincide exactamente con el release oficial antes de usarlo en produccion o en publicaciones.
- Generacion de campos sinteticos de viento para pruebas de sistemas downstream: se puede usar para producir secuencias de viento plausibles en tests de modelos de dispersion, aerogeneracion o simulacion, siempre con validacion adicional.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint de 50 epocas (no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 23,68 M | 280G | 21 | 2,0072 | 0,9413 | 1,4168 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene 23,67 M de parametros (unos 95 MB en fp32) y la activacion dominante es la secuencia 12 x 2 x 32 x 64, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o barridos de hiperparametros, una RTX 3060, RTX 4090, A100 o H100 aceleran el proceso, pero no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el loader openstl_hub.py incluido; requiere clonar OpenSTL en la rama OpenSTLv0.3.0 e instalar timm<=0.6.11. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 21 FPS reportados en la documentacion de OpenSTL; la latencia por muestra no se detalla y depende del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Metricas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN.V2 weather uv10 (este) | 23,67 M | 12 -> 12 horas, 32 x 64 | MSE 2,0072; MAE 0,9413; RMSE 1,4168 | Apache-2.0 | Hugging Face (espejo) y release oficial OpenSTL |
| Otros checkpoints OpenSTL weather-5-625 | no disponible en la informacion | misma ventana | no disponible | Apache-2.0 | release weather-5-625-weights |
| PredRNN.V2 original (autores del metodo) | no disponible | no disponible | no disponible | no disponible | codigo original de los autores |

No se dispone en la informacion proporcionada de resultados de otros metodos comparables sobre el mismo split para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo determinista y de horizonte corto: no genera ensembles ni incertidumbre; el error crece con el horizonte y no debe usarse como sustituto de un sistema operativo de prediccion numerica.
- Resolucion muy gruesa (5.625 grados, rejilla 32 x 64): no apta para prediccion local o regional sin downscaling adicional.
- Unica variable y unica tarea: solo viento a 10 m (u/v); no predice temperatura, precipitacion ni otras variables.
- Ventana fija de 12 horas de entrada y 12 de salida: no admite contextos mas largos ni pasos temporales distintos sin reentrenamiento.
- Riesgo de deriva y acumulacion de error en predicciones autoregresivas si se encadenan ventanas; no documentado por el autor.
- Sesgos derivados de ERA5 y de WeatherBench: el modelo hereda los sesgos del reanalisis y de la regrillacion, y su comportamiento fuera del periodo o region de entrenamiento no esta caracterizado.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos ERA5 tienen sus propias condiciones de Copernicus; el uso comercial de derivados puede estar restringido y debe revisarse.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y los resultados no han sido re-evaluados; conviene verificar los hashes y el release oficial antes de usarlo en produccion.
- Dependencia de versiones concretas (OpenSTL v0.3.0, timm<=0.6.11): cambios de version pueden romper la carga estricta.
- Sin soporte documentado de cuantizacion ni de despliegue en runtimes de inferencia especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_predrnnv2_cos_ep50
- Repositorio benchmark del autor: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos oficial: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- GIF de comparacion ground truth vs prediccion: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_predrnnv2_cos_ep50/resolve/main/assets/weather_wind_latitude_PredRNNv2.gif
