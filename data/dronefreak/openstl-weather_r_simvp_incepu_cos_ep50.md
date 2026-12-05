# dronefreak/OpenSTL-weather_r_simvp_incepu_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_incepu_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench. No es un modelo de lenguaje: es una red convolucional recurrente de tipo SimVP con un encoder IncepU que predice las 12 horas siguientes de humedad relativa a resolucion 5.625 grados a partir de las 12 horas previas. La entrada y la salida son tensores de forma 12 x 1 x 32 x 64 (12 pasos temporales, un canal, 32 x 64 celdas de rejilla), es decir, 24 horas de evolucion atmosferica en total.

El repositorio es un espejo no oficial del checkpoint original `weather_r_simvp_incepu_cos_ep50.pth` publicado en la release `weather-5-625-weights` del repositorio GitHub de OpenSTL. El autor del espejo (dronefreak) anade una copia bit-identica en safetensors, un `config.json` con los hiperparametros registrados, un script cargador (`openstl_hub.py`) y verifica la carga estricta con OpenSTL v0.3.0 y una pasada forward en CPU. Los pesos originales y el log de entrenamiento no se han modificado.

Con 14,67 millones de parametros y 8,03 GFLOPs por muestra, el modelo es muy ligero y esta pensado para experimentacion en prediccion meteorologica a corto plazo, no para produccion operativa. Su relevancia es doble: por un lado, sirve como referencia reproducible del metodo SimVP + IncepU en la tarea de humedad relativa de WeatherBench; por otro, el formato safetensors y el script de carga facilitan su integracion en pipelines de PyTorch sin depender del codigo original de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder IncepU (red convolucional espacio-temporal, no transformer) |
| Parametros totales | 14.666.017 (14,67 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; ventana fija de 12 pasos temporales de entrada y 12 de salida) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; los datos son campos meteorologicos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth (bit-identicos) |

## Arquitectura y entrenamiento

SimVP (Simplified Video Prediction) es una arquitectura convolucional pura que evita el uso de RNN o transformers: un encoder espacial comprime cada fotograma de entrada, un traductor espacio-temporal modela la evolucion entre pasos y un decoder reconstruye los fotogramas futuros. En esta variante el encoder es IncepU, un bloque de convoluciones con ramas paralelas de distinto tamano de kernel inspirado en Inception. La forma de trabajo es fija: 12 pasos de entrada de 1 canal y 32 x 64 celdas, y 12 pasos de salida de la misma forma.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno. Los datos provienen de WeatherBench (Rasp et al., JAMES 2020), que a su vez es ERA5 reanalisis del Copernicus Climate Change Service remuestreado a 5.625 grados. La tarea concreta es la prediccion de humedad relativa relativa (`weather_r`). No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplica en un modelo de prediccion fisica). Tampoco se detalla si se aplicaron tecnicas de decodificacion especulativa o attention linear, que no tienen sentido en esta familia de modelos.

## Capacidades

- Prediccion espacio-temporal determinista de humedad relativa a 5.625 grados de resolucion, con horizonte de 12 horas a partir de 12 horas de observaciones.
- Entrada y salida con forma fija 12 x 1 x 32 x 64; no admite variaciones de resolucion ni de numero de canales sin reentrenamiento.
- Inferencia en CPU y GPU con PyTorch; el script `openstl_hub.py` reconstruye el modelo a partir del log y hace carga estricta.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM; su "razonamiento" es la propagacion convolucional de estados atmosfericos.
- No tiene capacidades multilingues ni modo thinking.
- No procesa vision natural ni audio; el unico dominio es el campo meteorologico de humedad relativa.

## Casos de uso

- Reproduccion de resultados de OpenSTL: cargar el checkpoint con `openstl_hub.py` y verificar las metricas publicadas (MSE 34,355, MAE 3,994, RMSE 5,861) sobre el split de test de WeatherBench 5.625 grados, como baseline en articulos o tesis.
- Comparacion de metodos de prediccion espacio-temporal: usar este SimVP + IncepU como referencia frente a ConvLSTM, PredRNN, SwinLSTM u otros metodos implementados en OpenSTL sobre la misma tarea de humedad relativa.
- Prototipado de pipelines de prediccion meteorologica a corto plazo: el modelo cabe en cualquier GPU consumer y permite iterar rapidamente sobre preprocesado de ERA5, normalizacion y metricas sin coste de entrenamiento.
- Educacion y docencia: ejemplo compacto (14,67 M de parametros) para explicar video prediction, convoluciones espacio-temporales y evaluacion con MSE/MAE/RMSE en un caso real de ciencia del clima.
- Generacion de visualizaciones animadas: producir GIFs comparando ground truth y prediccion, como el incluido en el repo, para comunicacion cientifica o divulgacion.
- Investigacion en downscaling o asimilacion de datos: el checkpoint puede servir como punto de partida para fine-tuning sobre rejillas de mayor resolucion o para estudiar la sensibilidad del modelo a distintas condiciones iniciales.
- Benchmarking de infraestructura: con 8,03 GFLOPs y 160 FPS reportados, es util para medir throughput de frameworks de inferencia (PyTorch eager, TorchScript, ONNX) en hardware modesto.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, tomados de la documentacion de OpenSTL y no re-medidos por el autor del espejo.

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas, schedule coseno | 14,67 M | 8,03 G | 160 | 34,355 | 3,994 | 5,861 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos (ConvLSTM, PredRNN, SwinLSTM, etc.) para esta tarea concreta. Las metricas corresponden a humedad relativa en la rejilla de 5.625 grados de WeatherBench y no son directamente comparables con las de otros dominios o resoluciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (14,67 M de parametros, ~59 MB de pesos, mas activaciones de la rejilla 32 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 o H100. No requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos diez anos, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch eager (recomendado, es el unico soportado oficialmente por `openstl_hub.py`), exportacion a TorchScript u ONNX no documentada pero viable por la naturaleza convolucional del modelo. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 160 FPS reportados en la documentacion de OpenSTL; la latencia concreta depende del hardware y no se especifica en la informacion disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros checkpoints de OpenSTL sobre la misma tarea (humedad relativa, 5.625 grados, 12 a 12 horas) para construir una comparativa numerica fiable. Como referencia cualitativa de la familia de metodos:

| Modelo | Familia | Parametros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + IncepU (este) | CNN espacio-temporal | 14,67 M | 12 -> 12 pasos | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| ConvLSTM | RNN convolucional | no disponible | variable | segun implementacion | OpenSTL |
| PredRNN | RNN espacio-temporal | no disponible | variable | segun implementacion | OpenSTL |
| SwinLSTM | Transformer + LSTM | no disponible | variable | segun implementacion | OpenSTL |

Los datos de parametros, contexto y rendimiento de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite prompts. Cualquier uso en ese sentido es un error de categoria.
- La forma de entrada y salida es fija (12 x 1 x 32 x 64); no admite otras resoluciones, canales ni horizontes sin reentrenamiento.
- Dominio unico: humedad relativa a 5.625 grados. No se ha validado para temperatura, viento, presion ni otras variables.
- Riesgo de deriva acumulada: como todo modelo autorregresivo de prediccion, los errores crecen con el horizonte; el checkpoint solo se ha evaluado a 12 horas.
- Sesgos conocidos: los derivados de ERA5 y de la rejilla de 5.625 grados, que suaviza fenomenos de mesoescala; no se documentan analisis de sesgo especificos en la informacion disponible.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (ERA5 via Copernicus) tienen sus propios terminos que pueden restringir algunos usos; consultar la licencia de Copernicus antes de uso comercial.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y las metricas no han sido re-evaluadas, solo verificada la carga estricta y la pasada forward.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- No se han publicado analisis de robustez frente a ruido, datos faltantes o condiciones extremas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_incepu_cos_ep50
- Repositorio benchmark del mismo autor: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): referencia de dataset citada en la model card, sin URL directa en la informacion disponible.
