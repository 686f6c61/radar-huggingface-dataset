# dronefreak/OpenSTL-weather_tcc_predrnnv2_cos_ep50

## Resumen

OpenSTL-weather_tcc_predrnnv2_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre WeatherBench para la variable de cobertura nubosa total (total cloud cover, tcc) a resolucion de 5.625 grados. No es un modelo de lenguaje: es un modelo de video-prediccion cientifica que, dada una secuencia de 12 fotogramas horarios de un campo escalar en rejilla de 32x64 celdas, predice los 12 fotogramas siguientes. Emplea la arquitectura recurrente PredRNN.V2, reimplementada en el framework OpenSTL del CAIRI AI Lab (Westlake University) y publicada en el track Datasets and Benchmarks de NeurIPS 2023.

El checkpoint tiene 23,58 millones de parametros, consume 279 GFLOPs por muestra y alcanza 22 FPS en inferencia segun la documentacion del proyecto. Se entreno durante 50 epocas con un schedule de learning rate cosenoidal. El repositorio de Hugging Face es un espejo no oficial del peso original `weather_tcc_predrnnv2_cos_ep50.pth` publicado en el release `weather-5-625-weights` de OpenSTL, convertido a safetensors con verificacion bit a bit y un script de carga (`openstl_hub.py`) que reconstruye la configuracion a partir del log de entrenamiento.

Su relevancia es acotada pero clara: sirve como referencia reproducible para evaluar metodos de prediccion espacio-temporal en meteorologia, como baseline de comparacion frente a modelos como SimVP o SwinLSTM, y como pieza didactica para quien quiera experimentar con forecasting de campos ERA5 sin tener que reentrenar. No es un modelo generativo de proposito general ni un sistema de pronostico operativo: es un artefacto de investigacion con una tarea y un dataset perfectamente delimitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (red recurrente espacio-temporal con memoria dual, reimplementada en OpenSTL) |
| Parametros totales | 23.584.768 (23,58 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12 fotogramas de entrada (12 horas); salida de 12 fotogramas (12 horas) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); los datos ERA5/WeatherBench tienen su propia licencia de Copernicus |
| Formato de pesos | safetensors (espejo bit-exacto) y PyTorch `.pth` original |
| Resolucion espacial | rejilla de 32 x 64 celdas (5.625 grados) |
| Variable objetivo | total cloud cover (tcc), 1 canal |
| Forma de entrada / salida | 12 x 1 x 32 x 64 / 12 x 1 x 32 x 64 |
| Coste computacional | 279 GFLOPs por muestra |
| Throughput | 22 FPS (segun docs de OpenSTL) |
| Epocas de entrenamiento | 50, schedule cosenoidal |
| Version de framework | OpenSTL v0.3.0, timm <= 0.6.11 |

## Arquitectura y entrenamiento

PredRNN.V2 es una red neuronal recurrente espacio-temporal que procesa la secuencia fotograma a fotograma mediante celdas LSTM acopladas a un modulo de memoria espacio-temporal (STM) que se actualiza de forma transversal entre capas. La innovacion central frente a PredRNN original es el modulo de memoria con memoria de corto plazo y largo plazo desacoplada, que mitiga el desvanecimiento del gradiente en secuencias largas y mejora la propagacion de informacion entre capas recurrentes. En OpenSTL la implementacion opera sobre tensores 5D (batch, tiempo, canal, alto, ancho) y se entrena con perdida MSE sobre la secuencia de salida completa.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset de reanalisis ERA5 remuestreado a resoluciones de 5.625, 2.8125 y 1.40625 grados, distribuido por el Copernicus Climate Change Service. El checkpoint se entreno 50 epocas con schedule cosenoidal; no se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del split, aunque WeatherBench sigue la particion estandar de train (1979-2015), validacion (2016) y test (2017-2018). No hay RLHF ni DPO: es un modelo de regresion supervisada puro. La configuracion de hiperparametros se reconstruye desde el log de entrenamiento incluido en el repo (`weather_tcc_predrnnv2_cos_ep50.log`).

## Capacidades

- Prediccion espacio-temporal determinista de campos escalares en rejilla: dada una secuencia de 12 fotogramas horarios, genera los 12 siguientes.
- Forecasting de cobertura nubosa total a resolucion de 5.625 grados sobre la rejilla WeatherBench.
- Modelado de dependencias temporales de hasta 12 pasos hacia atras y 12 hacia delante, adecuado para dinamicas atmosfericas de escala sinoptica.
- Inferencia en CPU y GPU con un unico forward pass (`method._predict`), sin necesidad de decodificacion autoregresiva paso a paso.
- Carga estricta de pesos verificada (strict load) contra la configuracion reconstruida del log.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No tiene modo thinking, vision general, audio ni ninguna capacidad generativa fuera del dominio de prediccion de rejillas.

## Casos de uso

- Baseline de investigacion en prediccion espacio-temporal: usar el checkpoint como referencia fija para comparar nuevos metodos (SimVP, SwinLSTM, ConvLSTM) sobre la misma tarea y metrica (MSE, MAE, RMSE), gracias a que las metricas publicadas estan documentadas y el peso es reproducible bit a bit.
- Reproduccion de resultados de OpenSTL: cargar el modelo con `openstl_hub.py` y verificar los valores MSE=0,05051, MAE=0,15867 y RMSE=0,22475 reportados en la documentacion, sin reentrenar.
- Docencia y divulgacion sobre modelos recurrentes espacio-temporales: el reducido tamano (23,58 M de parametros) y el coste de 279 GFLOPs permiten ejecutarlo en un portatil y visualizar la evolucion de la prediccion frente a la verdad terreno con el GIF incluido.
- Prototipado de pipelines de evaluacion meteorologica: integrar el modelo en un script que descargue ERA5, remuestree a 5.625 grados y calcule metricas, sirviendo de plantilla para evaluar otros checkpoints del mismo benchmark.
- Generacion de datos sinteticos de cobertura nubosa para pruebas: usar las predicciones como entrada de pipelines downstream (visualizacion, deteccion de patrones) cuando no se dispone de datos reales etiquetados.
- Estudio de sensibilidad a la resolucion: comparar este checkpoint de 5.625 grados con las variantes de 2.8125 y 1.40625 grados del mismo release para analizar como escala el error con la resolucion espacial.
- Analisis de estabilidad a largo plazo: alimentar las predicciones de forma recursiva (rollout) para estudiar la deriva del error mas alla de las 12 horas nativas, un experimento habitual en la literatura de prediccion espacio-temporal.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epocas | 23,59 M | 279 G | 22 | 0,05051 | 0,15867 | 0,22475 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos (SimVP, SwinLSTM, ConvLSTM, PredRNN original) para esta misma variable y resolucion. Las cifras corresponden exclusivamente a la tarea tcc 5.625 grados, 12 a 12 horas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de tamano 1, dado el reducido numero de parametros (23,58 M, ~94 MB en FP32) y la rejilla de 32x64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para hardware de gama alta.
- Cabe holgadamente en GPU de consumo: si, en cualquier GPU consumer de los ultimos diez anos, e incluso en CPU.
- Opciones de despliegue: el loader oficial es `openstl_hub.py` sobre PyTorch con OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: 22 FPS segun la documentacion de OpenSTL, lo que equivale a unos 45 ms por muestra de 12 fotogramas de salida en el hardware de referencia no especificado.
- Almacenamiento: el repo completo ocupa 0,2 GB, incluyendo pesos, log, GIF y scripts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredRNN.V2 tcc 5.625 (este) | 23,58 M | 12 -> 12 h | Cobertura nubosa total | Apache-2.0 | Hugging Face (espejo) |
| SimVP tcc 5.625 (OpenSTL) | no disponible en la informacion | 12 -> 12 h | Cobertura nubosa total | Apache-2.0 | Release OpenSTL |
| SwinLSTM tcc 5.625 (OpenSTL) | no disponible en la informacion | 12 -> 12 h | Cobertura nubosa total | Apache-2.0 | Release OpenSTL |
| ConvLSTM tcc 5.625 (OpenSTL) | no disponible en la informacion | 12 -> 12 h | Cobertura nubosa total | Apache-2.0 | Release OpenSTL |

Los tres alternativas pertenecen al mismo benchmark OpenSTL y comparten tarea, resolucion y particion de datos, por lo que son directamente comparables en MSE, MAE y RMSE. No se dispone en la informacion proporcionada de las cifras concretas de esos modelos para esta variable, por lo que la comparacion cuantitativa queda pendiente de consultar la documentacion de OpenSTL.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: no sustituye a un sistema de pronostico numerico del tiempo (NWP) ni ha sido validado para uso meteorologico real.
- Dominio muy restringido: solo predice cobertura nubosa total a 5.625 grados; no generaliza a otras variables, resoluciones o regiones sin reentrenamiento.
- Horizonte limitado: 12 horas de prediccion; el error crece rapidamente en rollouts recursivos mas alla de ese horizonte.
- Resolucion espacial gruesa: la rejilla de 32x64 celdas implica celdas de aproximadamente 600 km en el ecuador, insuficiente para fenomenos de mesoescala.
- Riesgo de alucinacion en sentido amplio: como todo modelo de regresion, puede producir predicciones suavizadas o fisicamente inconsistentes (por ejemplo, valores fuera del rango fisico [0, 1] si no se recortan), aunque no genera texto ni contenido inventado.
- Sesgos conocidos: los derivados de ERA5 y del periodo de entrenamiento 1979-2015; el modelo puede comportarse peor en regimenes climaticos no representados en el split de entrenamiento.
- Restricciones de licencia: los pesos y el codigo son Apache-2.0, pero los datos ERA5 subyacentes estan sujetos a la licencia de Copernicus, que puede restringir ciertos usos comerciales de los derivados.
- Espejo no oficial: el repositorio no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Dependencia de version: requiere OpenSTL v0.3.0 y timm <= 0.6.11; versiones posteriores pueden romper la carga estricta de pesos.
- Sin soporte de cuantizacion documentado: no hay variantes GGUF, AWQ ni GPTQ, lo que limita su uso en pipelines que dependan de esos formatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_predrnnv2_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos original: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper WeatherBench (Rasp et al., JAMES 2020): no disponible en la informacion proporcionada
- Paper original PredRNN.V2: no disponible en la informacion proporcionada
