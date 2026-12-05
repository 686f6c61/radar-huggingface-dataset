# dronefreak/OpenSTL-weather_uv10_convlstm_cos_ep50

## Resumen

OpenSTL-weather_uv10_convlstm_cos_ep50 es un checkpoint de prediccion espacio-temporal basado en la arquitectura ConvLSTM, publicado por el usuario dronefreak como espejo no oficial del release `weather-5-625-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University). El modelo resuelve una tarea concreta: pronosticar las componentes u y v del viento a 10 metros sobre el nivel del mar en una rejilla global de baja resolucion (5.625 grados) con un horizonte de 12 horas a partir de 12 horas de observaciones. No es un modelo de lenguaje, sino un modelo de vision por video aplicado a series temporales climaticas.

El checkpoint contiene 14.980.096 parametros (14,98 M) en formato safetensors, con una copia `.pth` identica bit a bit. Se entreno durante 50 epocas con un scheduler coseno sobre datos de WeatherBench, que es ERA5 regrillado. La entrada y la salida tienen forma 12 x 2 x 32 x 64 (12 pasos temporales, 2 canales, rejilla de 32 x 64 celdas).

Su relevancia es acotada pero clara: sirve como referencia reproducible de un baseline clasico de prediccion espacio-temporal dentro del benchmark OpenSTL, util para comparar metodos mas modernos (SimVP, PredRNN, SwinLSTM, etc.) y para experimentar con pronostico meteorologico a bajo coste computacional. No sustituye a un modelo operativo de prediccion del tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (recurrente convolucional espacio-temporal) |
| Parametros totales | 14.980.096 (14,98 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12 pasos temporales de entrada, 12 de salida (12 -> 12 horas) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes GGUF/int8) |
| Idiomas soportados | no disponible (no aplica; no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y `.pth` (PyTorch) |
| Forma de entrada/salida | 12 x 2 x 32 x 64 (T, C, H, W) |
| Resolucion de rejilla | 5.625 grados (32 x 64 celdas) |
| Variables | viento a 10 m, componentes u y v |
| FLOPs | 136 G |
| FPS | 43 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

ConvLSTM sustituye las operaciones fully-connected de una LSTM estandar por convoluciones, de modo que la celda recurrente conserva la estructura espacial de la entrada en cada paso temporal. El modelo procesa 12 fotogramas de entrada (dos canales: componente u y componente v del viento a 10 m) sobre una rejilla de 32 x 64 y genera 12 fotogramas de salida que representan el pronostico a 12 horas. Es una arquitectura puramente autorregresiva y determinista, sin componente de difusion ni de ensemble.

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno sobre WeatherBench, el dataset de referencia construido a partir de reanalisis ERA5 del Copernicus Climate Change Service (Rasp et al., JAMES 2020). No se documentan en la informacion disponible detalles sobre el numero exacto de tokens o muestras, la composicion del split ni el uso de tecnicas de ajuste fino adicionales (RLHF, DPO u otras), que en cualquier caso no aplican a este tipo de modelo. El checkpoint es una reimplementacion de ConvLSTM dentro del framework OpenSTL, no el codigo original de los autores del metodo.

## Capacidades

- Prediccion espacio-temporal determinista de campos de viento a 10 m (componentes u y v) sobre rejilla global de 5.625 grados.
- Pronostico a 12 horas a partir de 12 horas de observaciones (configuracion 12 -> 12).
- Generacion de secuencias de video meteorologico de 12 fotogramas con dos canales.
- Inferencia sobre CPU y GPU con PyTorch; carga estricta verificada con OpenSTL v0.3.0.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del dominio meteorologico.

## Casos de uso

- Baseline de comparacion en investigacion: sirve como referencia ConvLSTM dentro del benchmark OpenSTL para medir la mejora de metodos mas recientes (SimVP, PredRNN, SwinLSTM, MIMO-VP) sobre la misma tarea de viento a 10 m y misma rejilla.
- Reproduccion de resultados academicos: permite verificar las metricas publicadas (MSE 1.8976, MAE 0.9215, RMSE 1.3775) sin reentrenar, gracias al cargador `openstl_hub.py` incluido.
- Prototipado de pipelines de pronostico climatico: util para probar la infraestructura de datos, preprocesado y evaluacion antes de escalar a modelos de mayor resolucion o mayor coste.
- Docencia y formacion: ejemplo compacto (14,98 M de parametros, 0,1 GB) de modelo recurrente convolucional aplicado a series temporales espaciales, facil de ejecutar en un portatil.
- Pruebas de integracion en frameworks: validacion de que un pipeline de PyTorch, safetensors y OpenSTL funciona de extremo a extremo con un checkpoint real.
- Generacion de visualizaciones y animaciones: produce secuencias de 12 fotogramas utiles para material divulgativo o comparativas visuales entre prediccion y ground truth.
- Experimentos de sensibilidad a la resolucion: al operar en 5.625 grados, permite estudiar el comportamiento de ConvLSTM en regimen de baja resolucion antes de pasar a rejillas mas finas.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 14,98 M | 136 G | 43 | 1.8976 | 0.9215 | 1.3775 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre la misma tarea dentro de esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un batch de tamano 1, dado el tamano del modelo (14,98 M de parametros, unos 60 MB de pesos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta claramente infrautilizado en hardware de gama alta.
- Cabe en practicamente cualquier GPU de consumo, incluida una GTX 1650 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` proporcionado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 43 FPS segun la model card, es decir, unos 23 ms por muestra en el hardware de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL ConvLSTM (este) | 14,98 M | 12 -> 12 horas | Viento 10 m, 5.625 grados | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (SimVP, PredRNN, SwinLSTM) | no disponible en esta ficha | 12 -> 12 horas | Misma tarea y benchmark | Apache-2.0 | Repo OpenSTL |
| Modelos operativos tipo GraphCast, Pangu-Weather, FourCastNet | no disponible en esta ficha | Multiples horizontes y variables | Prediccion meteorologica global | Varía | Publicaciones y repos propios |

La comparacion cuantitativa con esos metodos no esta disponible en la informacion proporcionada; para una comparativa rigurosa conviene consultar la tabla oficial del benchmark OpenSTL.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cualquier problema de integridad debe contrastarse con el release original `weather-5-625-weights`.
- Las metricas no se han re-evaluado; proceden de la documentacion de OpenSTL y pueden no coincidir con una ejecucion propia.
- Resolucion muy baja (5.625 grados): inadecuado para pronostico operativo o aplicaciones que requieran detalle regional.
- Solo predice viento a 10 m (u y v); no cubre temperatura, presion, precipitacion ni otras variables.
- Horizonte fijo de 12 horas; no esta pensado para pronosticos extendidos ni para asimilacion de datos.
- Modelo determinista: no genera ensembles ni intervalos de incertidumbre, por lo que no cuantifica el error de prediccion.
- Riesgo de deriva acumulada en predicciones autorregresivas si se encadenan varios pasos fuera del horizonte entrenado.
- Posibles sesgos derivados de ERA5 y de la rejilla de baja resolucion, especialmente en regiones con orografia compleja o fenomenos de mesoescala.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos de entrenamiento (ERA5 derivado) tienen sus propias condiciones de Copernicus que pueden restringir ciertos usos.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_convlstm_cos_ep50
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Release original de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
