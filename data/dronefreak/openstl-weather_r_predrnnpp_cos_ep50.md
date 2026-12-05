# dronefreak/OpenSTL-weather_r_predrnnpp_cos_ep50

## Resumen

OpenSTL-weather_r_predrnnpp_cos_ep50 es un checkpoint de PredRNN++ entrenado sobre el benchmark WeatherBench para prediccion espacio-temporal de humedad relativa a resolucion de 5.625 grados, con horizontes de 12 horas de entrada y 12 horas de salida. Lo publica el usuario dronefreak como espejo no oficial del peso original `weather_r_predrnnpp_cos_ep50.pth` de la release `weather-5-625-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de prediccion de video/forecasting meteorologico con 38,31 millones de parametros.

El modelo resuelve una tarea concreta de nowcasting: dada una secuencia de 12 fotogramas de un canal (humedad relativa) en una rejilla de 32 x 64 celdas, predice los 12 fotogramas siguientes. PredRNN++ es una arquitectura recurrente espacio-temporal con celdas LSTM acopladas en dos direcciones (espacial y temporal) y una unidad de transicion causal, disenada para capturar dependencias de corto y largo plazo en series de video. La relevancia actual es de benchmark y reproducibilidad: forma parte del conjunto de pesos que OpenSTL publica para comparar metodos de aprendizaje predictivo espacio-temporal bajo condiciones identicas.

El checkpoint se distribuye en safetensors con copia bit-identica respecto al `.pth` original, junto con un `config.json` reconstruido a partir del log de entrenamiento y un cargador (`openstl_hub.py`) verificado con carga estricta y forward en CPU sobre OpenSTL v0.3.0. Las metricas publicadas no se han re-evaluado en este espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (red neuronal recurrente espacio-temporal, celdas LSTM acopladas con transicion causal) |
| Parametros totales | 38.313.984 (38,31 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 12 pasos temporales x 1 canal x 32 x 64 |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` original |
| Entrada / salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 |
| FLOPs | 413 G |
| FPS | 15 |
| Entrenamiento | 50 epocas, scheduler coseno |
| Dataset | WeatherBench 5.625 grados (ERA5 reanalysis regrillado) |

## Arquitectura y entrenamiento

PredRNN++ es una red recurrente espacio-temporal. Su nucleo es una celda LSTM con dos estados de memoria que se propagan simultaneamente en vertical (entre capas) y en horizontal (entre pasos temporales), lo que permite modelar dependencias espacio-temporales de forma conjunta. Incorpora ademas una unidad de transicion causal (Causal LSTM) que mitiga el desvanecimiento del gradiente en horizontes largos, y una estructura de gradiente de alta velocidad (GHU) que acorta el camino del gradiente hacia las capas inferiores. El checkpoint de este repositorio es la reimplementacion de PredRNN++ incluida en OpenSTL, no el codigo original de los autores del metodo.

El entrenamiento se realizo durante 50 epocas con un scheduler de tasa de aprendizaje coseno sobre WeatherBench a resolucion 5.625 grados, usando ERA5 reanalysis regrillado de Copernicus como fuente de datos. La tarea es prediccion de humedad relativa con ventana de entrada de 12 horas y horizonte de prediccion de 12 horas. No se documentan en la informacion disponible detalles sobre aumento de datos, funcion de perdida exacta ni tecnicas de regularizacion mas alla de lo reflejado en el log de entrenamiento. El modelo no emplea RLHF ni DPO, al no ser un modelo generativo de lenguaje.

## Capacidades

- Prediccion espacio-temporal de campos de humedad relativa: genera 12 pasos futuros a partir de 12 pasos observados en rejilla 32 x 64.
- Forecasting meteorologico a corto plazo (nowcasting) sobre datos tipo ERA5/WeatherBench.
- Modelado de dependencias temporales de corto y largo plazo mediante memoria recurrente dual.
- Inferencia determinista por lotes; el forward devuelve un tensor de forma (batch, 12, 1, 32, 64).
- Integracion con el framework OpenSTL v0.3.0 para evaluacion comparativa frente a otros metodos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Benchmark de metodos espacio-temporales: sirve como linea base reproducible de PredRNN++ frente a otros metodos de OpenSTL (SimVP, ConvLSTM, TAUs, etc.) bajo el mismo protocolo y dataset.
- Investigacion en prediccion climatica a corto plazo: permite estudiar la evolucion de la humedad relativa a 12 horas en una rejilla de baja resolucion, util para prototipos de downscaling o comparacion de arquitecturas.
- Validacion de pipelines de datos ERA5/WeatherBench: el checkpoint permite comprobar de extremo a extremo la carga, el preprocesado y la evaluacion de un flujo de forecasting antes de entrenar modelos propios.
- Reproduccion de resultados academicos: al ser copia bit-identica del peso oficial, facilita replicar las metricas de la tabla de resultados de OpenSTL sin depender de la release de GitHub.
- Docencia y experimentacion: con 38,31 M de parametros y 413 G FLOPs, es ligero enough para ejecutarse en CPU o en una GPU de gama media, lo que lo hace adecuado para practicas sobre modelos recurrentes espacio-temporales.
- Generacion de visualizaciones comparativas: el repositorio incluye un GIF de comparacion ground truth vs prediccion que puede reutilizarse en articulos o demos de evaluacion cualitativa.
- Pruebas de integracion en servicios de analisis meteorologico: puede incrustarse como modulo de inferencia por lotes en un pipeline que consuma campos regrillados y produzca pronosticos a 12 horas para analisis posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 38,31 M | 413 G | 15 | 35,146 | 4,012 | 5,928 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos sobre esta misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un lote de tamano 1, dado el reducido numero de parametros (38,31 M) y la entrada de 12 x 1 x 32 x 64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en GTX 1650, RTX 3050, RTX 4090, A100 o H100. El cuello de botella es la recurrencia temporal, no la memoria.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (recomendado por el autor), carga via `openstl_hub.py` con `huggingface_hub` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 15 FPS segun la documentacion de OpenSTL; el forward en CPU esta verificado pero no se publica latencia medida.
- Dependencias: `timm<=0.6.11`, `huggingface_hub`, `safetensors` y el repositorio OpenSTL en la rama `OpenSTLv0.3.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredRNN++ (este checkpoint) | 38,31 M | 12 → 12 pasos, 32 x 64 | Humedad relativa WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros metodos de OpenSTL (SimVP, ConvLSTM, TAUs, etc.) | no disponible en la informacion proporcionada | mismo protocolo 12 → 12 | misma tarea | Apache-2.0 | release `weather-5-625-weights` de OpenSTL |
| PredRNN++ original (autores del metodo) | no disponible en la informacion proporcionada | no disponible | video prediction generico | no disponible | repositorio original de los autores |

No se dispone en la informacion proporcionada de cifras de parametros, contexto ni rendimiento de los metodos alternativos de OpenSTL para esta tarea concreta, por lo que la comparacion cuantitativa queda pendiente.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL. Las metricas no se han re-evaluado; proceden de la documentacion original.
- PredRNN++ es una reimplementacion de OpenSTL de un metodo de otro grupo; deben citarse tanto OpenSTL como el paper original de PredRNN++.
- Resolucion muy baja (5.625 grados, rejilla 32 x 64): no es adecuada para prediccion operativa de alta resolucion sin downscaling adicional.
- Un solo canal (humedad relativa) y una unica variable: no modela interacciones multi-variable ni acoplamientos fisicos entre variables atmosfericas.
- Horizonte fijo de 12 horas: no admite ventanas de contexto o prediccion distintas sin reentrenamiento o adaptacion.
- Riesgo de deriva y acumulacion de error en horizontes largos, inherente a los modelos recurrentes autoregresivos.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos aunque el codigo y los pesos sean Apache-2.0.
- No es un modelo de lenguaje: no admite prompts, tool calling, agentes ni razonamiento; cualquier uso fuera del forecasting espacio-temporal requiere adaptacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre este espejo concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_predrnnpp_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Paper original de PredRNN++: no disponible enlace directo en la informacion proporcionada
