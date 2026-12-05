# dronefreak/OpenSTL-weather_uv10_e3dlstm_cos_ep50

## Resumen

OpenSTL-weather_uv10_e3dlstm_cos_ep50 es un checkpoint de prediccion espaciotemporal entrenado con el metodo E3D-LSTM dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado como espejo no oficial por el usuario dronefreak. El modelo resuelve una tarea concreta: dado un historico de 12 fotogramas horarios del viento a 10 metros (componentes u y v) sobre una rejilla global de 32x64 celdas (resolucion 5.625 grados), predice los 12 fotogramas siguientes. No es un modelo de lenguaje ni un modelo generativo de proposito general, sino un predictor de series espacio-temporales de tipo video-prediction aplicado a meteorologia.

La arquitectura es una red neuronal recurrente convolucional 3D (E3D-LSTM, Eidetic 3D LSTM) con 51,81 millones de parametros y un coste de 171 GFLOPs por inferencia. Se entrena sobre reanalisis ERA5 regrillado del dataset WeatherBench de Rasp et al. (JAMES 2020). El checkpoint corresponde a 50 epocas con schedule coseno y constituye una de las lineas base del benchmark OpenSTL para la tarea WeatherBench 5.625 grados.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para comparar tecnicas de prediccion espaciotemporal (ConvLSTM, PredRNN, SwinLSTM, SimVP, etc.) en un problema climatico estandarizado. El repo incluye pesos en safetensors y PyTorch, configuracion y un loader (`openstl_hub.py`) que reconstruye el modelo desde el log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E3D-LSTM (Eidetic 3D LSTM), red recurrente convolucional 3D |
| Parametros totales | 51.806.208 (51,81 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12 fotogramas de entrada (12 horas); salida de 12 fotogramas |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (pesos y codigo); datos ERA5 sujetos a licencia de Copernicus |
| Formato de pesos | safetensors y PyTorch (.pth) |
| Entrada / salida | 12 x 2 x 32 x 64 (T, C, H, W) en ambos casos |
| FLOPs por inferencia | 171 GFLOPs |
| FPS medido | 35 |
| Resolucion espacial | 5.625 grados (rejilla 32x64) |
| Variable | viento a 10 m (componentes u y v) |
| Epocas de entrenamiento | 50, schedule coseno |

## Arquitectura y entrenamiento

E3D-LSTM es una variante de LSTM que incorpora convoluciones 3D en las puertas y en el estado, disenada originalmente para prediccion de video. OpenSTL la reimplementa como linea base para forecasting espaciotemporal. El modelo procesa secuencias de 12 pasos temporales con 2 canales (u, v), rejilla de 32x64, y genera de forma autorregresiva o directa los 12 pasos siguientes. La memoria eidetica del bloque 3D permite capturar dependencias espacio-temporales de corto y medio plazo.

El entrenamiento se realizo sobre WeatherBench, un dataset de reanalisis ERA5 regrillado a varias resoluciones, con 50 epocas y schedule coseno. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del split, mas alla de la referencia al dataset WeatherBench. No se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de regresion cientifica. La innovacion tecnica principal es el uso del bloque eidetito 3D-LSTM frente a alternativas convolucionales o basadas en transformers, y su integracion en un benchmark reproducible.

## Capacidades

- Prediccion espaciotemporal determinista de campos de viento a 10 m sobre rejilla global 32x64.
- Forecasting a 12 horas vista (12 pasos horarios) a partir de 12 horas de observacion.
- Modelado de dos canales fisicos simultaneos (componente zonal u y meridional v).
- Inferencia en CPU y GPU con forward pass estandar de PyTorch.
- Integracion con el framework OpenSTL v0.3.0 para evaluacion y comparacion.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Linea base en investigacion de prediccion climatica: util para comparar nuevos metodos de forecasting espaciotemporal contra un resultado reproducible con metricas MSE, MAE y RMSE conocidas (2.4111, 1.0342, 1.5528).
- Reproduccion de experimentos OpenSTL: el checkpoint permite validar pipelines de evaluacion en WeatherBench 5.625 sin reentrenar, gracias al loader `openstl_hub.py` y al log incluido.
- Prototipado de modelos meteorologicos de bajo coste: con 51,81 M de parametros y 171 GFLOPs, cabe en GPUs de consumo y sirve para iterar rapidamente sobre arquitecturas antes de escalar.
- Educacion y docencia en aprendizaje espaciotemporal: ejemplo completo de E3D-LSTM aplicado a datos reales de ERA5, con pesos, configuracion y script de carga.
- Benchmarking de hardware: los 35 FPS documentados permiten usar el modelo como carga de referencia para medir throughput en distintas GPUs.
- Downstream de asimilacion o ensembles: puede emplearse como miembro de un ensemble o como inicializacion para modelos de mayor resolucion, siempre con validacion adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 51,81 M | 171 G | 35 | 2,4111 | 1,0342 | 1,5528 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos del benchmark (ConvLSTM, PredRNN, SimVP, etc.) para esta misma tarea.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para inferencia por lotes pequenos (51,81 M de parametros, aproximadamente 207 MB de pesos mas activaciones).
- GPU recomendadas: cualquier GPU moderna; funciona en RTX 3060, RTX 4090, A100, H100. No requiere VRAM alta.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650 o superiores.
- Despliegue: PyTorch nativo, OpenSTL v0.3.0, `openstl_hub.py`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Throughput documentado: 35 FPS en la configuracion de referencia (hardware no especificado).
- Latencia: no disponible de forma desagregada; se puede estimar a partir de los 35 FPS como referencia orientativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL E3D-LSTM (este) | 51,81 M | 12 -> 12 h | WeatherBench 5.625 uv10 | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL ConvLSTM | no disponible en la informacion | 12 -> 12 h | WeatherBench 5.625 | Apache-2.0 | Release OpenSTL |
| OpenSTL SimVP | no disponible en la informacion | 12 -> 12 h | WeatherBench 5.625 | Apache-2.0 | Release OpenSTL |
| PredRNN (OpenSTL) | no disponible en la informacion | 12 -> 12 h | WeatherBench 5.625 | Apache-2.0 | Release OpenSTL |

No se dispone de datos numericos comparativos en la informacion proporcionada para establecer diferencias de MSE, MAE o RMSE frente a estas alternativas.

## Limitaciones y advertencias

- Modelo de regresion determinista: no genera incertidumbre ni ensembles de forma nativa.
- Resolucion espacial gruesa (5.625 grados, rejilla 32x64): inadecuado para prediccion local o regional.
- Horizonte limitado a 12 horas; el error crece con el paso temporal y no se documenta su degradacion.
- Entrenado unicamente sobre ERA5/WeatherBench; puede presentar sesgos propios del reanalisis y de la region de entrenamiento.
- No es un modelo de lenguaje: no admite prompts, tool calling ni instrucciones en lenguaje natural.
- Licencia Apache-2.0 para pesos y codigo, pero los datos ERA5 derivados estan sujetos a la licencia de Copernicus, que puede restringir ciertos usos comerciales.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse por discussion.
- Las metricas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion de OpenSTL.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si de predicciones fisicamente inconsistentes fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_e3dlstm_cos_ep50
- Repo benchmark espejo: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada.
