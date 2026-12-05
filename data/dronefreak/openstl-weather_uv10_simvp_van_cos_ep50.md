# dronefreak/OpenSTL-weather_uv10_simvp_van_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_van_cos_ep50 es un checkpoint de prediccion espacio-temporal para la componente u/v del viento a 10 metros, entrenado sobre WeatherBench a resolucion de 5.625 grados. Lo publica el usuario dronefreak como espejo no oficial del peso original `weather_uv10_simvp_van_cos_ep50.pth` del release `weather-5-625-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track de Datasets and Benchmarks de NeurIPS 2023.

El modelo combina la arquitectura SimVP (SimVP: Simpler yet Better Video Prediction) con un backbone VAN (Visual Attention Network) como extractor de caracteristicas espaciales. No es un modelo de lenguaje ni un transformer generativo de texto: es un predictor de video que recibe 12 fotogramas de observacion y produce 12 fotogramas de prediccion, con una forma de tensor de 12 x 2 x 32 x 64 (tiempo x canales u/v x latitud x longitud). Cuenta con 12,15 millones de parametros y un coste de 6,71 GFLOPs por inferencia.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para tareas de nowcasting meteorologico a baja resolucion y como pieza de comparacion dentro del benchmark OpenSTL. Al estar empaquetado en safetensors con un loader propio y verificado con carga estricta sobre OpenSTL v0.3.0, es facil de integrar en pipelines de evaluacion sin depender del formato `.pth` original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone VAN (red convolucional/atencion visual para prediccion espacio-temporal) |
| Parametros totales | 12.158.946 (12,15 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 fotogramas de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, `.pth` (PyTorch), `config.json` y `openstl_hub.py` como loader |
| Forma de entrada/salida | 12 x 2 x 32 x 64 (T x C x H x W) |
| FLOPs por inferencia | 6,71 G |
| FPS reportado | 520 |
| Resolucion del benchmark | 5.625 grados (WeatherBench) |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal que prescinde de modulos recurrentes y de atencion compleja: un encoder convolucional comprime cada fotograma, un modulo intermedio de traduccion modela la evolucion temporal en el espacio latente y un decoder reconstruye los fotogramas futuros. En esta variante el extractor espacial se sustituye por VAN (Visual Attention Network), que emplea atencion por kernels grandes para capturar dependencias de largo alcance con menor coste que la atencion global. El resultado es un modelo compacto de 12,15 M de parametros y 6,71 GFLOPs, adecuado para inferencia de alta frecuencia (520 FPS reportados).

El entrenamiento se realizo durante 50 epocas con un scheduler de tipo coseno sobre WeatherBench, el dataset de referencia construido a partir del reanalisis ERA5 del Copernicus Climate Change Service y regrillado a 5.625 grados (Rasp et al., JAMES 2020). La tarea concreta es la prediccion de la componente u/v del viento a 10 metros con horizonte de 12 horas a partir de 12 horas de observacion. No se documentan en la informacion disponible fases de RLHF, DPO ni ajuste fino posterior; es un modelo puramente supervisado sobre error cuadratico. La model card indica que el checkpoint es una copia bit a bit del peso original y que las metricas no se han reevaluado.

## Capacidades

- Prediccion espacio-temporal determinista de campos de viento a 10 m (componentes u y v) sobre una rejilla de 32 x 64 celdas.
- Horizonte de prediccion de 12 pasos temporales a partir de 12 pasos de contexto.
- Generacion de secuencias de video meteorologico de baja resolucion (5.625 grados).
- Inferencia rapida: 520 FPS reportados, apta para barridos de evaluacion y comparativas de benchmark.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del dominio meteorologico.

## Casos de uso

- Evaluacion comparativa de metodos de prediccion espacio-temporal: sirve como baseline SimVP+VAN dentro del benchmark OpenSTL para contrastar MSE, MAE y RMSE frente a otros metodos (ConvLSTM, PredRNN, Earthformer, etc.) sobre la misma tarea de viento a 10 m.
- Nowcasting meteorologico a baja resolucion: util para prototipos de prediccion de viento a 12 horas en rejillas gruesas, por ejemplo para estudios de sensibilidad o docencia, dado su bajo coste computacional.
- Generacion de datos sinteticos de viento para aumento de datasets: las predicciones pueden emplearse como secuencias adicionales en experimentos de downscaling o como entrada de modelos de superresolucion.
- Validacion de pipelines de datos ERA5/WeatherBench: el modelo permite comprobar de extremo a extremo la cadena de preprocesado (regrillado, normalizacion a [0, 1], forma de tensor) antes de escalar a modelos mayores.
- Benchmarking de hardware y frameworks: con 6,71 GFLOPs y 520 FPS es un candidato comodo para medir throughput de GPUs, probar exportaciones o validar entornos de inferencia.
- Reproducibilidad de resultados publicados: al ser una copia bit a bit del peso oficial con SHA-256 verificado, permite reproducir las cifras del release original sin depender de la disponibilidad del `.pth`.
- Investigacion en prediccion de video generica: la arquitectura SimVP es reutilizable en otros dominios de video-prediction (trafico, robotica, fisica) mediante reentrenamiento, y este checkpoint sirve como punto de partida documentado.

## Benchmarks y rendimiento

Resultados reportados en la model card para el setting de 50 epocas (procedentes de la documentacion de OpenSTL, no reevaluados):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,15 M | 6,71 G | 520 | 1,5958 | 0,8371 | 1,2632 |

No se han publicado en la informacion disponible comparaciones numericas directas con otros metodos sobre esta misma tarea y resolucion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 dado el tamano del modelo (12,15 M de parametros, unos 49 MB de pesos) y la forma de entrada de 12 x 2 x 32 x 64.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 2080, T4 e incluso en GPUs de gama de entrada.
- Cabe holgadamente en GPU de consumo e incluso en CPU: la model card confirma un forward pass en CPU con carga estricta.
- Opciones de despliegue: el loader `openstl_hub.py` con OpenSTL v0.3.0 y `timm<=0.6.11`; tambien es posible cargar el `.pth` original con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 520 FPS reportados en la configuracion de referencia; el rendimiento real dependera del hardware y del tamano de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + VAN (este) | 12,15 M | 12 -> 12 pasos | Viento u/v 10 m, WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros metodos OpenSTL (ConvLSTM, PredRNN, Earthformer, etc.) | no disponible en la informacion | 12 -> 12 pasos | Misma tarea y benchmark | Apache-2.0 (repo OpenSTL) | Release `weather-5-625-weights` en GitHub |
| SimVP original (sin VAN) | no disponible en la informacion | 12 -> 12 pasos | Prediccion de video / espacio-temporal | Apache-2.0 (repo OpenSTL) | Release `weather-5-625-weights` en GitHub |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el autor original puede solicitar cambios o retirada.
- Las metricas no se han reevaluado; proceden de la documentacion de OpenSTL y deben tratarse como referencia, no como medicion independiente.
- Resolucion muy gruesa (5.625 grados): no es apta para prediccion operativa de alta resolucion ni para nowcasting local.
- Dominio restringido a la componente u/v del viento a 10 m; no predice temperatura, presion, precipitacion ni otras variables.
- Horizonte fijo de 12 horas; no admite ventanas de contexto o prediccion arbitrarias sin reentrenamiento.
- Riesgo de alucinacion en sentido meteorologico: el modelo puede generar campos fisicamente inconsistentes en situaciones fuera de distribucion (eventos extremos, regimenes poco representados en ERA5).
- Sesgos potenciales heredados de ERA5 y del regrillado a 5.625 grados, incluida la perdida de estructura fina y posibles sesgos regionales del reanalisis.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento (ERA5) tienen sus propios terminos de Copernicus que pueden limitar ciertos usos derivados.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso fuera de prediccion espacio-temporal requiere reentrenamiento.
- Dependencia de versiones concretas: OpenSTL v0.3.0 y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_van_cos_ep50
- Repo del benchmark empaquetado: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
