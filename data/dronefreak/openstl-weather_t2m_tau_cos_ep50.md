# dronefreak/OpenSTL-weather_t2m_tau_cos_ep50

## Resumen

OpenSTL-weather_t2m_tau_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo TAU (Temporal Attention Unit) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision por video orientado a forecasting meteorologico, concretamente a predecir la temperatura a 2 metros sobre la superficie terrestre en rejillas de 32x64 celdas (resolucion de 5.625 grados) con un horizonte de 12 a 12 horas.

El modelo resuelve la tarea de prediccion de fotogramas futuros (video prediction) aplicada a campos meteorologicos derivados de ERA5 y estandarizados por el benchmark WeatherBench. Con 12,22 millones de parametros y un coste de 6,70 GFLOPs por inferencia, es un modelo muy ligero que sirve como referencia de linea base para experimentos de prediccion climatica a corto plazo y para comparar arquitecturas espacio-temporales.

Este repositorio es un espejo no oficial del checkpoint original `weather_t2m_tau_cos_ep50.pth` publicado en el release `weather-5-625-weights` de OpenSTL, convertido a safetensors con verificacion bit-exacta y acompanado de un loader (`openstl_hub.py`) y un `config.json` reconstruido a partir del log de entrenamiento. Su relevancia actual es la de ofrecer un punto de partida reproducible y facil de cargar para investigadores que trabajan en nowcasting meteorologico con modelos ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red convolucional espacio-temporal con atencion temporal |
| Parametros totales | 12.228.257 (12,22 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia de entrada de 12 fotogramas y salida de 12 fotogramas |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` original |
| Entrada / salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 (T, C, H, W) |
| Coste computacional | 6,70 GFLOPs por inferencia |
| Throughput reportado | 511 FPS |
| Resolucion espacial | 5.625 grados (rejilla 32x64) |
| Variable objetivo | temperatura a 2 m (t2m) |
| Entrenamiento | 50 epocas, scheduler coseno |

## Arquitectura y entrenamiento

TAU es una arquitectura convolucional para prediccion de video que introduce una unidad de atencion temporal (Temporal Attention Unit) para modelar dependencias entre fotogramas sin recurrir a mecanismos de atencion global costosos. El modelo procesa una secuencia de 12 fotogramas de entrada con un unico canal (la variable t2m) en una rejilla de 32x64 y genera 12 fotogramas futuros de la misma forma. La innovacion principal de TAU es la descomposicion de la atencion temporal en componentes intra-fotograma e inter-fotograma, lo que reduce el coste frente a transformers de video completos manteniendo capacidad de modelado de dependencias temporales.

El entrenamiento se realizo durante 50 epocas con un scheduler coseno sobre el benchmark WeatherBench, que contiene reanalisis ERA5 regrillado a varias resoluciones. En este caso se usa la version de 5.625 grados. Los datos ERA5 proceden del Copernicus Climate Change Service y tienen sus propias condiciones de uso, independientes de la licencia Apache-2.0 del codigo y los pesos. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de forecasting numerico. El checkpoint se distribuye como espejo no oficial con verificacion de carga estricta y forward pass en CPU con OpenSTL v0.3.0, pero las metricas no se han reevaluado.

## Capacidades

- Prediccion espacio-temporal de campos de temperatura a 2 m sobre una rejilla global de 32x64 celdas.
- Forecasting determinista a 12 horas vista (12 fotogramas de entrada, 12 de salida) con paso temporal horario segun la configuracion de WeatherBench.
- Modelado de dependencias temporales mediante atencion temporal (TAU) sin necesidad de mecanismos de atencion global.
- Inferencia ligera: 6,70 GFLOPs y 511 FPS reportados, apta para experimentacion en CPU y GPU de gama baja.
- Carga reproducible mediante `openstl_hub.py` con reconstruccion de hiperparametros desde el log y carga estricta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo numerico de vision.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Linea base en investigacion de prediccion climatica: sirve como referencia TAU para comparar nuevas arquitecturas espacio-temporales en WeatherBench a 5.625 grados, gracias a su bajo coste y a la disponibilidad del checkpoint original y del espejo safetensors.
- Nowcasting de temperatura a corto plazo: predice la evolucion de t2m a 12 horas sobre una rejilla global, util para experimentos de alerta temprana de olas de calor o frio a baja resolucion.
- Prototipado rapido en entornos sin GPU: con 12,22 M de parametros y soporte de forward pass en CPU, permite validar pipelines de datos y metricas antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo compacto de prediccion de video aplicada a ciencias de la Tierra, con codigo de carga y configuracion incluidos en el repositorio.
- Evaluacion de tecnicas de compresion y cuantizacion: al ser un modelo pequeno, es adecuado para medir el impacto de cuantizaciones en metricas MSE/MAE/RMSE sin grandes costes de computo.
- Integracion en pipelines de benchmark automatizados: el loader y el `config.json` permiten incorporar el modelo a suites de evaluacion reproducibles con carga estricta y verificacion de pesos.
- Generacion de visualizaciones comparativas ground truth vs prediccion: el GIF incluido y la forma de salida facilitan la inspeccion cualitativa de errores en regiones concretas.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint (no reevaluados en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas, scheduler coseno | 12,22 M | 6,70 G | 511 | 1,162 | 0,6707 | 1,078 |

No se han publicado en la informacion disponible comparaciones con otros metodos de OpenSTL ni resultados desagregados por region o estacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para lotes pequenos, dado el tamano de 12,22 M de parametros y la forma de entrada 12x1x32x64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100 o H100 sin limitaciones practicas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, carga via `openstl_hub.py` y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 511 FPS reportados por OpenSTL, lo que equivale a unos 2 ms por inferencia en el hardware de referencia no especificado.
- Dependencias: `timm<=0.6.11`, rama `OpenSTLv0.3.0` del repositorio oficial, `safetensors` y `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Entrada-salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL TAU (este) | 12,22 M | 12 → 12 h | 12x1x32x64 | Apache-2.0 | HF (espejo) y release OpenSTL |
| Otros metodos OpenSTL (SimVP, PredRNN, ConvLSTM) | no disponible en la informacion | 12 → 12 h | 12x1x32x64 | Apache-2.0 | release OpenSTL |
| Modelos WeatherBench de mayor escala | no disponible en la informacion | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos detallados de otros metodos en la informacion proporcionada; la comparativa cuantitativa entre arquitecturas OpenSTL queda fuera del alcance de esta ficha.

## Limitaciones y advertencias

- Modelo de forecasting numerico, no linguistico: no genera texto, no razona y no soporta agentes ni tool calling.
- Resolucion espacial muy baja (5.625 grados, rejilla 32x64): no apto para prediccion local o regional sin downscaling adicional.
- Variable unica (t2m) y horizonte corto (12 horas): no modela otras variables atmosfericas ni horizontes extendidos.
- Metricas no reevaluadas en este espejo: los valores MSE/MAE/RMSE proceden de la documentacion de OpenSTL y no se han verificado de forma independiente.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse mediante discussion en el repositorio.
- Licencia de los datos: aunque los pesos y el codigo son Apache-2.0, los datos ERA5 derivados estan sujetos a las condiciones de Copernicus, que pueden restringir ciertos usos.
- Riesgo de alucinacion en sentido estricto no aplica, pero si existe riesgo de predicciones fisicamente inconsistentes fuera de la distribucion de entrenamiento.
- Sin garantias de produccion: no se documentan pruebas de robustez, sesgos regionales ni validacion en dominios distintos de WeatherBench.
- Dependencia de versiones concretas de OpenSTL y timm para la carga estricta; cambios de version pueden romper la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_tau_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Paper TAU (Tan et al., CVPR 2023): no disponible en la informacion proporcionada
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
