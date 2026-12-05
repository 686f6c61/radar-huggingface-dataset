# dronefreak/OpenSTL-weather_t2m_simvp_poolformer_cos_ep50

## Resumen

OpenSTL-weather_t2m_simvp_poolformer_cos_ep50 es un checkpoint de prediccion espaciotemporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench a resolucion de 5.625 grados. No es un modelo de lenguaje: es una red convolucional de prediccion de video aplicada a pronostico meteorologico. Concretamente, predice las proximas 12 horas del campo de temperatura a 2 metros (t2m) a partir de las 12 horas anteriores, sobre una rejilla de 32 x 64 celdas.

El modelo combina la arquitectura SimVP (SimVP: Simpler yet Better Video Prediction) con bloques PoolFormer como extractor espacial. Tiene 9.985.313 parametros (9,99 M) y un coste de 5,61 GFLOPs por inferencia, lo que lo situa en la categoria de modelos ligeros aptos para CPU. El checkpoint corresponde al entrenamiento de 50 epocas con planificador de learning rate coseno.

Este repositorio es un espejo no oficial del peso original `weather_t2m_simvp_poolformer_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio GitHub de OpenSTL. El autor del espejo (dronefreak) anade una copia bit-identica en safetensors, un `config.json` con los hiperparametros registrados en el log de entrenamiento y un script de carga (`openstl_hub.py`). Es relevante para investigadores que quieran reproducir resultados de OpenSTL sin depender del formato `.pth` y con carga estricta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone PoolFormer (red convolucional de prediccion espaciotemporal) |
| Parametros totales | 9.985.313 (9,99 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 12 pasos temporales (12 h) y salida de 12 pasos (12 h) |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` (ambos incluidos en el repo) |

Otros datos tecnicos: forma de entrada `12 x 1 x 32 x 64` (tiempo, canal, lat, lon), forma de salida `12 x 1 x 32 x 64`; FLOPs 5,61 G; FPS reportado 722; tamano del repo 0,1 GB.

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que sustituye los componentes recurrentes o de atencion complejos por un encoder-decoder convolucional con modulos de translacion temporal. En esta variante, el extractor espacial se sustituye por bloques PoolFormer, que emplean pooling como operacion de mezcla de tokens en lugar de atencion. El resultado es un modelo puramente convolucional y de pooling, sin mecanismos de atencion, lo que explica su bajo coste computacional (5,61 GFLOPs) y su elevado throughput (722 FPS reportado).

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalisis remuestreado a 5.625 grados. La tarea es pronostico a 12 horas vista (12 horas de entrada, 12 de salida) del canal de temperatura a 2 metros. Se entrenaron 50 epocas con planificador de learning rate coseno. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente ERA5/WeatherBench. No se menciona RLHF, DPO ni tecnicas de alineacion (no aplican a este tipo de modelo). La innovacion principal es la sustitucion de atencion por pooling en el backbone, que reduce drasticamente el coste manteniendo calidad competitiva en el benchmark.

## Capacidades

- Prediccion espaciotemporal: genera 12 pasos horarios futuros del campo de temperatura a 2 m a partir de 12 pasos observados.
- Pronostico meteorologico a corto plazo (nowcasting a 12 h) sobre rejilla regular de 32 x 64 celdas.
- Prediccion de video generica: la arquitectura SimVP + PoolFormer es aplicable a otros dominios de video prediccion, aunque este checkpoint esta entrenado solo para t2m.
- Inferencia en CPU: el tamano (9,99 M parametros) y el coste (5,61 GFLOPs) permiten ejecucion sin GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del canal t2m.

## Casos de uso

- Pronostico de temperatura a corto plazo en investigacion climatica: dado un campo ERA5 de 12 horas, el modelo produce las 12 horas siguientes de t2m a 5.625 grados, util para estudios de predictibilidad y comparacion de metodos en WeatherBench.
- Baseline en benchmarking de modelos espaciotemporales: sirve como referencia ligera (9,99 M parametros) frente a modelos mas pesados en experimentos de OpenSTL; su MSE de 1.156 y RMSE de 1.075 permiten comparaciones reproducibles.
- Prototipado rapido en CPU: al ejecutarse sin GPU, permite iterar sobre pipelines de evaluacion o visualizacion en portatiles y entornos sin acelerador.
- Educacion y docencia: ejemplo didactico de prediccion de video con arquitecturas convolucionales sin atencion, con pesos publicos y script de carga incluido.
- Validacion de pipelines de datos meteorologicos: comprobar que el preprocesado (remuestreo a 5.625 grados, normalizacion a [0, 1], forma 12x1x32x64) es correcto antes de entrenar modelos mayores.
- Integracion en sistemas de investigacion que requieran inferencia determinista y reproducible: el checkpoint tiene verificacion bit-exacta de la conversion a safetensors y carga estricta con OpenSTL v0.3.0.
- Generacion de visualizaciones comparativas ground truth vs prediccion: el repo incluye un GIF de comparacion que puede regenerarse con el modelo.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 9,98 M | 5,61 G | 722 | 1,156 | 0,6715 | 1,075 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en este repositorio. Los valores corresponden al benchmark WeatherBench 5.625 grados, t2m, 12 a 12 horas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (9,99 M parametros, 5,61 GFLOPs); en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las actuales; tambien en CPU y en entornos embebidos con suficiente memoria.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` incluido; OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision/prediccion).
- Latencia y throughput: 722 FPS reportado en la documentacion de OpenSTL (hardware no especificado). El coste por inferencia es de 5,61 GFLOPs.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros checkpoints de OpenSTL o de modelos comparables en la misma tarea (WeatherBench 5.625 grados, t2m, 12 a 12 h). La model card remite al repositorio `OpenSTL-WeatherBench` del mismo autor para el conjunto completo de checkpoints, pero no incluye tabla comparativa. Por tanto:

| Modelo | Parametros | Contexto/ventana | MSE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SimVP + PoolFormer) | 9,99 M | 12 h entrada / 12 h salida | 1,156 | Apache-2.0 | Hugging Face (espejo) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones; cualquier uso conversacional es inaplicable.
- Dominio muy restringido: entrenado exclusivamente para t2m a 5.625 grados y horizonte 12 h; no debe esperarse generalizacion a otras variables, resoluciones o horizontes sin reentrenamiento.
- Resolucion gruesa (5.625 grados, rejilla 32 x 64): inadecuado para pronostico operativo de alta resolucion.
- Horizonte corto (12 h): no apto para prediccion a medio o largo plazo.
- Sesgos y errores sistematicos: al entrenarse sobre ERA5, hereda los sesgos del reanalisis y del remuestreo; no se documenta analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion en sentido estricto no aplica, pero si de predicciones fisicamente inconsistentes fuera de la distribucion de entrenamiento.
- Licencia del checkpoint Apache-2.0, pero los datos de entrenamiento (ERA5, Copernicus Climate Change Service) tienen sus propios terminos que pueden restringir ciertos usos; la model card advierte explicitamente de revisar la licencia de Copernicus.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse por discussion en el repo.
- Metricas no re-evaluadas por el autor del espejo: los valores de MSE, MAE y RMSE proceden de la documentacion de OpenSTL y no han sido reproducidos en este repositorio.
- Sin garantias de produccion: no hay tests de robustez, calibracion ni monitorizacion documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_poolformer_cos_ep50
- Repositorio benchmark del mismo autor: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
