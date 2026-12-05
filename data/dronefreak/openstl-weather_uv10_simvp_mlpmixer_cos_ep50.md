# dronefreak/OpenSTL-weather_uv10_simvp_mlpmixer_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_mlpmixer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado para el benchmark WeatherBench a resolucion de 5.625 grados, concretamente para la componente u/v del viento a 10 metros. El modelo combina la arquitectura SimVP (Simplified Video Prediction) con bloques MLP-Mixer, y predice 12 horas futuras a partir de 12 horas de observaciones. Lo publica el usuario dronefreak como espejo no oficial del peso original `weather_uv10_simvp_mlpmixer_cos_ep50.pth` de la release `weather-5-625-weights` del repositorio OpenSTL (CAIRI AI Lab, Westlake University).

No es un modelo de lenguaje: es un modelo de vision por video aplicado a campos meteorologicos en rejilla, con 11.100.578 parametros y una entrada de 12 x 2 x 32 x 64 (tiempo x canales u/v x latitud x longitud). Su relevancia es doble: por un lado sirve como baseline reproducible del benchmark OpenSTL para prediccion climatica a corto plazo, y por otro ofrece un formato safetensors con loader propio que simplifica la integracion en pipelines de PyTorch.

El checkpoint se distribuye bajo licencia Apache-2.0, con la salvedad de que los datos de entrenamiento (ERA5 regrillado a traves de WeatherBench) tienen sus propias condiciones de uso. El repo ocupa 0.1 GB e incluye pesos en safetensors y en formato .pth original, configuracion, log de entrenamiento y un GIF de comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloques MLP-Mixer (codificador-decodificador convolucional con mezcladores MLP espacio-temporales) |
| Parametros totales | 11.100.578 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 pasos temporales (12 horas) |
| Tipos de cuantizacion | no disponible (checkpoint en precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo numerico sobre rejilla, no linguistico) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); datos ERA5/WeatherBench con licencia propia |
| Formato de pesos | safetensors (copia bit-exacta) y .pth (PyTorch original) |
| Entrada | 12 x 2 x 32 x 64 (T, C, H, W) en rango [0, 1] |
| Salida | 12 x 2 x 32 x 64 (T, C, H, W) |
| FLOPs | 5.93G |
| FPS | 707 |
| Resolucion espacial | 5.625 grados (32 x 64 celdas) |
| Variables | viento a 10 m, componentes u y v |
| Epocas de entrenamiento | 50, con schedule coseno |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que sustituye los modulos recurrentes (ConvLSTM, PredRNN, etc.) por un codificador convolucional que comprime la dimension espacial, un modulo de traduccion en el espacio latente y un decodificador que reconstruye la rejilla. En esta variante el modulo de traduccion se implementa con bloques MLP-Mixer, que alternan mezclado de tokens (parches espaciales) y mezclado de canales mediante perceptrones multicapa. El resultado es un modelo puramente feed-forward, sin recurrencia, lo que explica su elevado throughput (707 FPS) y su bajo coste computacional (5.93G FLOPs).

El entrenamiento se realizo durante 50 epocas con schedule coseno sobre WeatherBench, el dataset de referencia de Rasp et al. (JAMES 2020) construido a partir del reanalisis ERA5 del Copernicus Climate Change Service, regrillado a 5.625 grados. La tarea es prediccion determinista a 12 horas vista (12 horas de historial, 12 horas de horizonte) para las dos componentes del viento a 10 metros. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del split, aunque se trata del protocolo estandar de OpenSTL para WeatherBench 5.625.

La innovacion tecnica principal es la eliminacion de la recurrencia en favor de mezcladores MLP, lo que reduce el coste de inferencia y facilita el entrenamiento paralelo. El checkpoint se publica como espejo verificado: el autor confirma round-trip bit-exacto entre .pth y safetensors, carga estricta y forward en CPU con OpenSTL v0.3.0, pero no re-evalua las metricas.

## Capacidades

- Prediccion espacio-temporal determinista de campos de viento a 10 m (componentes u y v) a 12 horas de horizonte.
- Entrada de 12 pasos temporales con 2 canales sobre rejilla de 32 x 64 celdas.
- Salida de 12 pasos temporales con la misma forma, directamente comparable con la verdad terreno.
- Inferencia puramente feed-forward, apta para lotes grandes y despliegue de bajo coste.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingues ni de vision general: opera exclusivamente sobre tensores numericos de campos meteorologicos.
- No dispone de modo thinking ni de decodificacion especulativa.
- Compatible con el loader `openstl_hub.py` incluido en el repo, que reconstruye la configuracion desde el log de entrenamiento.

## Casos de uso

- Baseline reproducible en investigacion de prediccion climatica: util para comparar nuevas arquitecturas espacio-temporales contra un SimVP+MLP-Mixer estandarizado en WeatherBench 5.625, con metricas MSE/MAE/RMSE publicadas (1.6066 / 0.8395 / 1.2675).
- Prediccion de viento a corto plazo para estudios de viabilidad energetica: el modelo genera 12 horas de componentes u/v a 10 m, utiles para estimar produccion eolica preliminar en rejillas de 5.625 grados.
- Prototipado rapido de pipelines meteorologicos: al ser feed-forward y caber en CPU, permite iterar sobre preprocesado, normalizacion y evaluacion sin necesidad de GPU dedicada.
- Docencia y divulgacion: el GIF incluido y la simplicidad del modelo lo hacen adecuado para ilustrar prediccion espacio-temporal en cursos de deep learning aplicado a ciencias de la Tierra.
- Componente de ensembles de prediccion: puede combinarse con otros checkpoints de OpenSTL (ConvLSTM, PredRNN, Tau, etc.) para construir ensembles deterministas sobre la misma rejilla.
- Validacion de infraestructura de serving: con 707 FPS y 11.1M parametros sirve como carga de prueba realista para medir latencia y throughput en plataformas de inferencia PyTorch.
- Integracion en notebooks de analisis climatico: el loader `openstl_hub.py` y el formato safetensors permiten cargar el modelo en pocas lineas dentro de flujos de analisis con xarray o numpy.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 11.10M | 5.93G | 707 | 1.6066 | 0.8395 | 1.2675 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos sobre este mismo checkpoint (ConvLSTM, PredRNN, Tau, etc.) mas alla de las que pueda contener la documentacion original de OpenSTL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para lotes pequenos (11.1M parametros ~ 44 MB de pesos, mas activaciones de 12 x 2 x 32 x 64 por muestra).
- GPU recomendadas: cualquier GPU moderna es sobrada; una NVIDIA T4, RTX 3060 o superior permite lotes grandes. Para entrenamiento o fine-tuning, A100 o H100 si se busca throughput maximo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). Para serving se puede envolver en TorchServe o en un endpoint FastAPI con `torch.no_grad()`.
- Latencia y throughput estimados: 707 FPS segun la documentacion de OpenSTL, lo que equivale a aproximadamente 1.4 ms por muestra en el hardware de referencia no especificado.
- Almacenamiento: repo de 0.1 GB, con pesos en safetensors y .pth duplicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MLP-Mixer (este) | 11.10M | 12 -> 12 h, 5.625 grados | Viento u/v 10 m | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL SimVP (variante convolucional) | no disponible en esta ficha | 12 -> 12 h, 5.625 grados | Multiples variables WeatherBench | Apache-2.0 | GitHub OpenSTL |
| ConvLSTM (baseline WeatherBench) | no disponible | 12 -> 12 h, 5.625 grados | Multiples variables | Apache-2.0 | GitHub OpenSTL |
| PredRNN / PredRNN-v2 (baseline) | no disponible | 12 -> 12 h, 5.625 grados | Multiples variables | Apache-2.0 | GitHub OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de parametros, contexto o rendimiento para las alternativas; la comparativa se limita a categoria, tarea y licencia.

## Limitaciones y advertencias

- Modelo determinista: no produce incertidumbre ni ensembles; una unica prediccion por entrada.
- Horizonte fijo de 12 horas: no admite ventanas de contexto variables ni horizontes mas largos sin reentrenamiento o rollout iterativo (con acumulacion de error).
- Resolucion espacial gruesa (5.625 grados, 32 x 64 celdas): inadecuado para prediccion local o regional.
- Solo dos variables (u/v del viento a 10 m): no predice temperatura, presion, precipitacion ni otras variables de WeatherBench.
- Riesgo de deriva en rollouts largos: al ser un modelo de prediccion a corto plazo, encadenar predicciones degrada rapidamente la calidad.
- Sesgos inheritos a ERA5: el reanalisis tiene sus propios sesgos regionales y de epoca, que el modelo reproduce.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos ERA5/WeatherBench tienen terminos propios (Copernicus Climate Change Service) que pueden limitar el uso comercial de modelos derivados; conviene revisar la licencia de Copernicus antes de un despliegue productivo.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el autor del repo puede solicitar cambios o retirada.
- Metricas no re-evaluadas: los valores de MSE/MAE/RMSE proceden de la documentacion de OpenSTL y no han sido verificados por el publicador del espejo.
- Sin soporte de cuantizacion documentado: no hay variantes GGUF/INT8/INT4 publicadas, aunque al ser un modelo pequeno la cuantizacion no es critica.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_mlpmixer_cos_ep50
- Repo agregado OpenSTL-WeatherBench en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Paper MLP-Mixer: no disponible enlace directo en la informacion proporcionada
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
