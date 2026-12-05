# dronefreak/OpenSTL-weather_uv10_simvp_uniformer_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_uniformer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre WeatherBench a resolucion de 5.625 grados para la componente u/v del viento a 10 metros. No es un modelo de lenguaje: es un modelo de vision por video que recibe 12 fotogramas de entrada (12 horas de observaciones en formato de rejilla 32x64 con 2 canales) y predice los 12 fotogramas siguientes, es decir, un pronostico de 12 a 12 horas. Lo publica el usuario dronefreak como espejo no oficial del peso original `weather_uv10_simvp_uniformer_cos_ep50.pth` del release `weather-5-625-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University.

El modelo combina la arquitectura SimVP (SimVP: Simplified Video Prediction) con bloques UniFormer, un diseno hibrido que mezcla atencion local y global para capturar dependencias espaciales y temporales. Con 12,03 millones de parametros y 7,46 GFLOPs por inferencia, es un modelo muy ligero pensado para experimentacion y benchmarking, no para operacion meteorologica real. El checkpoint se entrena durante 50 epocas con un scheduler coseno.

Su relevancia es doble: por un lado, sirve como referencia reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track); por otro, el espejo anade `model.safetensors`, `config.json` y un loader (`openstl_hub.py`) que permiten cargar el modelo con `safetensors` y PyTorch sin depender del `.pth` original. La licencia es Apache-2.0, aunque los datos de entrenamiento (ERA5) tienen sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + UniFormer (video prediction, transformer hibrido) |
| Parametros totales | 12.031.586 (12,03 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 fotogramas de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo no linguistico) |
| Licencia | Apache-2.0 (pesos); datos ERA5 sujetos a licencia Copernicus |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada | tensor (1, 12, 2, 32, 64) en [0, 1] |
| Salida | tensor (1, 12, 2, 32, 64) |
| FLOPs | 7,46 G |
| FPS | 459 |
| Epocas de entrenamiento | 50, scheduler coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que sustituye los componentes recurrentes o de atencion completa por un encoder-decoder convolucional con un modulo de translacion temporal (temporal translator) que mezcla informacion entre fotogramas. En esta variante, el bloque central se sustituye por UniFormer, que combina atencion local (dentro de ventanas) con atencion global para reducir el coste cuadratico de la atencion completa. El resultado es un modelo de 12,03 M de parametros y 7,46 GFLOPs que procesa secuencias de 12 fotogramas de 2x32x64 y genera 12 fotogramas de salida.

El entrenamiento se realiza sobre WeatherBench, un conjunto de reanalisis ERA5 remuestreado a 5.625 grados (Rasp et al., JAMES 2020). La tarea concreta es la prediccion de las componentes u y v del viento a 10 metros. Se entrena durante 50 epocas con un scheduler coseno; no se documenta en la informacion disponible el numero exacto de tokens ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion principal es el uso de UniFormer dentro del pipeline SimVP para mejorar la modelizacion de dependencias espacio-temporales manteniendo un coste computacional bajo.

## Capacidades

- Prediccion espacio-temporal de campos de viento a 10 m (componentes u y v) sobre rejilla de 5.625 grados.
- Pronostico determinista de 12 a 12 horas a partir de 12 fotogramas de entrada.
- Modelado de dependencias temporales medias gracias al modulo de translacion temporal de SimVP.
- Modelado de dependencias espaciales locales y globales mediante los bloques UniFormer.
- Inferencia en CPU y GPU (verificado forward pass en CPU con OpenSTL v0.3.0).
- Carga estricta mediante `safetensors` y loader propio (`openstl_hub.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No soporta vision general, audio ni thinking mode.

## Casos de uso

- Benchmarking de metodos de prediccion espacio-temporal: sirve como baseline reproducible de SimVP + UniFormer sobre WeatherBench 5.625 grados para comparar con otros metodos de OpenSTL (PredRNN, ConvLSTM, SwinLSTM, etc.) bajo la misma metrica MSE/MAE/RMSE.
- Investigacion academica en nowcasting meteorologico: permite experimentar con arquitecturas hibridas convolucionales y de atencion en un dominio fisico concreto sin partir de cero.
- Reproducibilidad de resultados publicados: el espejo incluye `config.json` con los hiperparametros registrados y un loader que reconstruye el modelo desde el log, lo que facilita replicar la metrica reportada (MSE 1,4850, MAE 0,8085, RMSE 1,2186).
- Prototipado de pipelines de prediccion climatica de bajo coste: con 12,03 M de parametros y 7,46 GFLOPs, el modelo se puede ejecutar en hardware modesto para validar ideas antes de escalar a modelos mayores.
- Educacion y divulgacion: ejemplo didactico de como se estructura un modelo de video prediction aplicado a datos cientificos (ERA5/WeatherBench) y de como se empaqueta un checkpoint en `safetensors` con loader propio.
- Integracion en entornos de investigacion con PyTorch: al cargarse con `openstl_hub.load_openstl`, se puede insertar en notebooks o scripts de evaluacion existentes del ecosistema OpenSTL sin reescribir el codigo de carga.
- Validacion de tecnicas de cuantizacion o compresion: al ser un modelo pequeno, es un banco de pruebas util para medir el impacto de la cuantizacion en la calidad de la prediccion.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epocas | 12,03 M | 7,46 G | 459 | 1,4850 | 0,8085 | 1,2186 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre la misma tarea y resolucion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32, dado el tamano del modelo (12,03 M de parametros, ~48 MB en FP32) y la ventana de entrada (1x12x2x32x64).
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el modelo es viable en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin problema.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU consumer de los ultimos 10 anos.
- Tambien se ha verificado un forward pass en CPU con OpenSTL v0.3.0, por lo que es viable en portatiles sin GPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Throughput: 459 FPS reportados en la documentacion de OpenSTL (no re-medidos en este espejo).
- Latencia: no disponible de forma explicita; a 459 FPS el coste por inferencia es del orden de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + UniFormer (este) | 12,03 M | 12 -> 12 fotogramas, 2x32x64 | Viento u/v 10 m, WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, SwinLSTM) | no disponible en la informacion | misma ventana y rejilla | misma tarea | Apache-2.0 (OpenSTL) | Release `weather-5-625-weights` |
| Modelos de prediccion meteorologica de mayor escala (p. ej. GraphCast, Pangu-Weather) | no disponible | resolucion y horizonte distintos | prediccion global | varía | no disponible en la informacion |

No se dispone de datos comparativos cuantitativos con esos modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: la resolucion de 5.625 grados y el horizonte de 12 horas son propios de un benchmark, no de un sistema de pronostico real.
- Entrenado solo para viento a 10 m (u/v); no predice temperatura, presion, precipitacion ni otras variables.
- Prediccion determinista: no genera ensembles ni intervalos de incertidumbre.
- Riesgo de deriva y perdida de calidad mas alla de las 12 horas; no esta disenado para pronosticos extendidos.
- Los datos de entrenamiento (ERA5) estan sujetos a la licencia de Copernicus, que puede restringir ciertos usos comerciales aunque los pesos sean Apache-2.0.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado, solo se ha verificado la carga estricta y el forward pass.
- No es un modelo de lenguaje: no admite prompts, tool calling, razonamiento ni capacidades multilingues.
- Requiere la rama `OpenSTLv0.3.0` del repositorio y `timm<=0.6.11`; versiones mas recientes pueden romper la compatibilidad.
- Sin datos publicados sobre sesgos; al ser un modelo fisico, el sesgo relevante seria el del reanalisis ERA5 subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_uniformer_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repo espejo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
