# dronefreak/OpenSTL-weather_r_mau_cos_ep50

## Resumen

OpenSTL-weather_r_mau_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo MAU (Motion-Aware Unit) dentro del framework de benchmarking OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea muy concreta: pronosticar las proximas 12 horas de humedad relativa a resolucion de 5.625 grados sobre la rejilla de WeatherBench, a partir de las 12 horas previas de observaciones. No es un modelo de lenguaje ni un modelo fundacional: es una red convolucional recurrente de 5,46 millones de parametros que opera sobre tensores de forma 12 x 1 x 32 x 64.

El repositorio es un espejo no oficial del peso original `weather_r_mau_cos_ep50.pth` publicado en el release `weather-5-625-weights` de OpenSTL, convertido a safetensors de forma bit-exacta y acompanado de un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`). Su relevancia es practica para quien quiera reproducir los resultados del benchmark OpenSTL sobre WeatherBench sin depender del formato `.pth` ni de reconstruir a mano la configuracion del experimento.

Al ser un modelo de 5,46M de parametros y 39,6 GFLOPs por muestra, es extremadamente ligero y esta pensado para inferencia rapida (237 FPS reportados) en CPU o en GPUs de gama baja, no para despliegues de gran escala. La licencia es Apache-2.0, aunque los datos de entrenamiento (ERA5 regrillado) tienen sus propias condiciones de uso que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Motion-Aware Unit), red espacio-temporal recurrente sobre rejilla 2D; reimplementacion en OpenSTL |
| Parametros totales | 5.458.308 (5,46M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos de entrada y 12 de salida (12 h a 12 h) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo numerico de prediccion meteorologica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`.pth`) |
| Forma de entrada | 12 x 1 x 32 x 64 (T x C x H x W) |
| Forma de salida | 12 x 1 x 32 x 64 (T x C x H x W) |
| FLOPs | 39,6G |
| FPS | 237 |
| Entrenamiento | 50 epocas, schedule coseno |
| Libreria | PyTorch (OpenSTL v0.3.0, `timm<=0.6.11`) |

## Arquitectura y entrenamiento

MAU es una unidad de atencion al movimiento disenada para prediccion espacio-temporal: combina convoluciones para extraer caracteristicas locales con un mecanismo de agregacion de movimiento que modela el desplazamiento de patrones entre fotogramas consecutivos. En OpenSTL se reimplementa como una red recurrente que procesa los 12 pasos de entrada y genera los 12 pasos de salida, operando sobre una unica variable fisica (humedad relativa) en una rejilla lat-lon de 32 x 64 celdas (resolucion 5.625 grados).

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalizado y regrillado, con 50 epocas y un schedule de learning rate coseno. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). La innovacion tecnica principal es el propio modulo MAU y su integracion en el benchmark OpenSTL, que permite comparar de forma homogenea metodos espacio-temporales bajo las mismas condiciones.

## Capacidades

- Prediccion espacio-temporal de humedad relativa a 12 horas vista, resolucion 5.625 grados, sobre rejilla 32 x 64.
- Generacion de secuencias de 12 pasos temporales a partir de 12 pasos de observacion.
- Inferencia rapida (237 FPS reportados) en hardware modesto.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision, audio ni otras capacidades fundacionales.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve para replicar la fila de MAU en la tabla de resultados de OpenSTL sobre WeatherBench 5.625 grados, gracias a la carga estricta desde `config.json` y `openstl_hub.py`.
- Baseline en investigacion de prediccion meteorologica: util como referencia ligera (5,46M de parametros) contra la que comparar metodos nuevos de prediccion espacio-temporal.
- Prototipado rapido en CPU: al ser un modelo de 5,46M de parametros y 39,6 GFLOPs, permite iterar en un portatil sin GPU para validar pipelines de datos y metricas.
- Ensenanza y divulgacion: ejemplo didactico de prediccion espacio-temporal con rejillas 2D, facil de inspeccionar y de ejecutar en un notebook.
- Pruebas de integracion en pipelines de datos climaticos: validar el preprocesado de ERA5 regrillado a 5.625 grados y la forma 12 x 1 x 32 x 64 antes de escalar a modelos mayores.
- Generacion de visualizaciones comparativas: producir GIFs de ground truth frente a prediccion (como el incluido en el repo) para informes o articulos.
- Benchmarking de infraestructura de inferencia: medir throughput y latencia en distintas CPUs/GPUs con una carga realista pero minima.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 5,46M | 39,6G | 237 | 34,529 | 4,004 | 5,876 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos en esta ficha; para ello conviene consultar las tablas del paper de OpenSTL (NeurIPS 2023 D&B).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,46M de parametros en FP32 el peso ocupa aproximadamente 22 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; RTX 4090, A100 o H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 237 FPS reportados en la configuracion de referencia; el forward pass en CPU esta verificado, aunque no se publica latencia concreta en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MAU (este) | 5,46M | 12 -> 12 pasos, 32 x 64 | Humedad relativa 5.625 grados | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (p. ej. SimVP, PredRNN) | no disponible en esta ficha | misma ventana en WeatherBench | misma tarea | Apache-2.0 | release oficial de OpenSTL |
| Modelos fundacionales meteorologicos (p. ej. GraphCast, Pangu-Weather) | orden de cientos de millones a miles de millones | resolucion y variables mucho mayores | prediccion global multi-variable | varía | publicaciones y repos propios |

La comparacion cuantitativa con SimVP, PredRNN u otros metodos de OpenSTL no esta disponible en la informacion proporcionada; se remite a las tablas del paper de OpenSTL.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice humedad relativa a 5.625 grados y a horizonte de 12 horas; no es generalizable a otras variables ni resoluciones sin reentrenamiento.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Los datos de entrenamiento (ERA5 regrillado de Copernicus) tienen su propia licencia, que puede restringir ciertos usos aunque el codigo y los pesos sean Apache-2.0.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes: como cualquier modelo estadistico, puede producir salidas suavizadas o no realistas en regimenes extremos.
- No hay informacion sobre sesgos especificos ni sobre cobertura geografica o estacional del dataset de entrenamiento.
- No dispone de cuantizaciones documentadas ni de soporte en runtimes de inferencia estandar de LLM.
- Para uso en produccion meteorologica real se requiere validacion contra observaciones y comparacion con modelos operativos; este checkpoint es una referencia de benchmark, no un sistema operativo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_mau_cos_ep50
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
