# dronefreak/OpenSTL-weather_r_e3dlstm_cos_ep50

## Resumen

OpenSTL-weather_r_e3dlstm_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo E3D-LSTM dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision por video que recibe 12 fotogramas de un campo fisico bidimensional (humedad relativa a resolucion de 5.625 grados sobre la rejilla WeatherBench) y predice los 12 fotogramas siguientes, es decir, un horizonte de 12 horas hacia delante.

El modelo tiene 51,09 millones de parametros, consume 169 GFLOPs por inferencia y opera a unas 35 FPS segun la documentacion de OpenSTL. La entrada y la salida tienen forma 12 x 1 x 32 x 64 (tiempo, canal, latitud, longitud). Se entreno durante 50 epocas con un schedule de learning rate coseno sobre datos de reanalisis ERA5 regrillados al benchmark WeatherBench.

Este repositorio concreto es un espejo no oficial publicado por el usuario dronefreak: reproduce de forma bit a bit el checkpoint original `weather_r_e3dlstm_cos_ep50.pth` del release `weather-5-625-weights` de OpenSTL, anade una copia en safetensors, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`). Es relevante para quien quiera reproducir resultados de prediccion meteorologica a baja resolucion sin depender del formato `.pth` original ni del prefijo `module.` de DDP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E3D-LSTM (reimplementacion en OpenSTL de un metodo LSTM 3D con convoluciones eigendescompuestas) |
| Parametros totales | 51.085.312 (51,09 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 fotogramas (12 h) y salida de 12 fotogramas (12 h) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico de prediccion meteorologica, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` (`weather_r_e3dlstm_cos_ep50.pth`) |
| Entrada / salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 (T x C x H x W) |
| FLOPs por inferencia | 169 GFLOPs |
| Throughput reportado | 35 FPS |
| Epocas de entrenamiento | 50, schedule coseno |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

E3D-LSTM es una variante de LSTM tridimensional pensada para video: combina convoluciones 3D con una descomposicion tipo eigendescomposicion de la memoria recurrente para modelar dependencias espacio-temporales de largo alcance sin el coste cuadratico de la atencion. En OpenSTL se reimplementa como modulo de prediccion de secuencias con entrada y salida de 12 pasos temporales, un unico canal (humedad relativa) y una rejilla de 32 x 64 celdas.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), que a su vez es una regrillacion de ERA5, el reanalisis del Copernicus Climate Change Service. El checkpoint se entreno durante 50 epocas con schedule coseno; los hiperparametros registrados se conservan en el `config.json` del repositorio. El espejo verifica la equivalencia bit a bit con el release original y confirma una carga estricta y un forward en CPU con OpenSTL v0.3.0, aunque las metricas no se han reevaluado.

## Capacidades

- Prediccion determinista de humedad relativa a 5.625 grados de resolucion para un horizonte de 12 horas.
- Pronostico espacio-temporal de campos fisicos bidimensionales con estructura de rejilla regular.
- Inferencia por lotes en GPU o CPU mediante PyTorch.
- Carga estricta desde safetensors o desde el `.pth` original con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni ninguna capacidad multimodal fuera del campo meteorologico concreto.

## Casos de uso

- Evaluacion comparativa de metodos de prediccion espacio-temporal: sirve como baseline E3D-LSTM dentro del benchmark OpenSTL para contrastar con SimVP, PredRNN, ConvLSTM y similares sobre WeatherBench.
- Reproduccion de resultados academicos: el checkpoint permite replicar las cifras MSE 36,534, MAE 4,100 y RMSE 6,044 publicadas en la documentacion de OpenSTL sin depender del formato `.pth` original.
- Prototipado de pipelines de nowcasting a baja resolucion: util para montar un servicio de pronostico de humedad relativa cada 12 horas sobre una rejilla de 32 x 64, con la salvedad de que la resolucion de 5.625 grados es muy gruesa para uso operativo.
- Docencia y formacion: ejemplo autocontenido de 51 M de parametros que cabe en cualquier GPU consumer y permite explicar de extremo a extremo el flujo de datos ERA5, ventanas temporales y metricas de evaluacion.
- Investigacion en modelos climaticos hibridos: el checkpoint puede servir como componente de un ensemble o como inicializacion para fine-tuning sobre otras variables de ERA5, como temperatura o presion.
- Benchmarking de infraestructura de inferencia: con 169 GFLOPs y 35 FPS reportados es un caso de prueba ligero para medir throughput real en distintas GPUs y frameworks.
- Verificacion de tooling de safetensors y Hugging Face Hub: el repositorio incluye un loader (`openstl_hub.py`) y un round trip bit a bit, util para validar pipelines de publicacion de pesos.

## Benchmarks y rendimiento

Resultados reportados por la documentacion de OpenSTL para el checkpoint de 50 epocas (no reevaluados en este espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 51,09 M | 169 G | 35 | 36,534 | 4,100 | 6,044 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos dentro de esta misma ficha.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision completa para una sola inferencia; el modelo pesa unos 0,2 GB en fp32 (51 M de parametros x 4 bytes) y el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos diez anos, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, `huggingface_hub` para descarga y `safetensors` para carga. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 35 FPS reportados en la documentacion de OpenSTL; la latencia por inferencia individual no se especifica y depende del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL E3D-LSTM (este) | 51,09 M | 12 → 12 fotogramas | Humedad relativa 5.625 grados | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros metodos OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) | no disponible en esta ficha | 12 → 12 fotogramas | Mismas variables WeatherBench | Apache-2.0 | Release `weather-5-625-weights` de OpenSTL |
| E3D-LSTM original (paper de los autores del metodo) | no disponible en esta ficha | no disponible | Video y prediccion espacio-temporal | no disponible | No disponible |

No se dispone de datos numericos de los metodos alternativos dentro de la informacion proporcionada, por lo que la comparacion cuantitativa queda pendiente.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han reevaluado y proceden de la documentacion original.
- Resolucion muy baja (5.625 grados, rejilla 32 x 64): no es apta para pronostico operativo real, solo para investigacion y benchmarking.
- Una sola variable (humedad relativa) y un solo horizonte (12 horas): no generaliza a otras variables ni a otros plazos sin reentrenamiento.
- Entrenado sobre ERA5, cuyos terminos de licencia de Copernicus pueden restringir algunos usos derivados aunque el codigo y los pesos sean Apache-2.0.
- Riesgo de deriva y acumulacion de error en predicciones autoregresivas si se encadenan ventanas mas alla de las 12 horas entrenadas.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de uso.
- Requiere la version OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta del checkpoint.
- Sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria independiente de este espejo concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_e3dlstm_cos_ep50
- Repositorio agregado WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
