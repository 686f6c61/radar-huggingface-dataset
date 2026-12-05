# dronefreak/OpenSTL-weather_uv10_mim_cos_ep50

## Resumen

OpenSTL-weather_uv10_mim_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo MIM (Memory In Memory) dentro del framework OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision por video que pronostica 12 horas futuras de las componentes u y v del viento a 10 metros sobre la superficie, a partir de 12 horas de observaciones previas en la malla de WeatherBench a 5.625 grados de resolucion.

El modelo opera sobre tensores de forma 12 x 2 x 32 x 64 (12 pasos temporales, 2 canales, 32 x 64 celdas de rejilla) y predice la misma forma para las 12 horas siguientes. Con 38,11 millones de parametros y 109 GFLOPs por inferencia, esta pensado como referencia de benchmark reproducible de prediccion meteorologica a corto plazo, no como sistema operativo de pronostico.

El repositorio es un espejo no oficial de los pesos publicados por OpenSTL en su release weather-5-625-weights, con una copia bit a bit en safetensors, un config.json con los hiperparametros registrados y un cargador (openstl_hub.py) que reconstruye el modelo con carga estricta. Es relevante para investigadores que quieran reproducir o comparar metodos de prediccion espacio-temporal sin depender de los ficheros .pth originales ni del codigo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), red espacio-temporal recurrente por bloques, implementada en OpenSTL |
| Parametros totales | 38.109.184 (38,11 M); la model card reporta 37,75 M en la tabla de resultados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 12 pasos temporales (12 horas) y horizonte de salida de 12 pasos |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones para este checkpoint) |
| Idiomas soportados | no aplica (modelo numerico de prediccion meteorologica, sin entrada de texto) |
| Licencia | Apache-2.0 (los datos ERA5 derivados tienen su propia licencia, Copernicus) |
| Formato de pesos | safetensors y .pth original, mas config.json, log de entrenamiento y openstl_hub.py |
| Entrada / salida | 12 x 2 x 32 x 64 → 12 x 2 x 32 x 64 (T, C, H, W) |
| Resolucion espacial | 5.625 grados (malla WeatherBench, 32 x 64 celdas) |
| Variables | componente u y componente v del viento a 10 m sobre la superficie |
| Coste computacional | 109 GFLOPs por inferencia, 122 FPS segun la documentacion de OpenSTL |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

MIM es un metodo de prediccion espacio-temporal que descompone la dinamica en memorias internas y externas para modelar dependencias de corto y largo plazo dentro de la ventana de observacion. OpenSTL lo reimplementa como uno de sus metodos de referencia; el checkpoint aqui publicado corresponde a esa reimplementacion, no al codigo original de los autores de MIM (la model card pide citar tambien el paper original de MIM). El modelo recibe una secuencia de 12 fotogramas con dos canales y devuelve los 12 fotogramas siguientes, sin mecanismo de atencion sobre texto ni tokenizador.

El entrenamiento se realizo durante 50 epocas con schedule coseno sobre WeatherBench, el dataset de referencia construido a partir del reanalisis ERA5 del Copernicus Climate Change Service (Rasp et al., JAMES 2020), remuestreado a 5.625 grados. No se documentan en la informacion disponible el numero exacto de tokens ni la composicion detallada del split, ni si hubo ajuste fino posterior. El espejo anade un config.json generado a partir del log de entrenamiento original y verifica la carga estricta y un forward en CPU con OpenSTL v0.3.0, pero no reevalua las metricas.

## Capacidades

- Prediccion de las componentes u y v del viento a 10 m para las 12 horas siguientes a partir de 12 horas de observaciones.
- Prediccion espacio-temporal sobre rejilla regular de 32 x 64 celdas a 5.625 grados de resolucion.
- Inferencia determinista de un solo paso de 12 horas (no autoregresiva mas alla del horizonte entrenado).
- Carga estricta de pesos en safetensors con el cargador incluido, reproducible en CPU y GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No soporta vision general: solo series temporales de rejilla meteorologica con el formato y las variables indicadas.

## Casos de uso

- Reproduccion de benchmarks de prediccion espacio-temporal: sirve como linea base MIM para comparar metodos de OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) sobre la misma malla y horizonte, con MSE, MAE y RMSE ya reportados.
- Docencia e investigacion en meteorologia numerica: permite ilustrar como un modelo neuronal aprende adveccion y patrones de viento a baja resolucion sin necesidad de ejecutar un modelo fisico.
- Desarrollo de pipelines de evaluacion: el checkpoint se integra en scripts de validacion con carga estricta y forward en CPU, util para tests de regresion de codigo de investigacion.
- Prototipado de downscaling o interpolacion: como componente de un pipeline mayor que parte de ERA5 a 5.625 grados y aplica tecnicas de superresolucion posteriores.
- Experimentos de destilacion o compresion: sus 38 M de parametros y 109 GFLOPs lo hacen manejable como profesor o alumno en estudios de eficiencia computacional.
- Generacion de visualizaciones comparativas de ground truth frente a prediccion para comunicacion cientifica, a partir del GIF incluido en el repositorio.
- Analisis de sensibilidad a la ventana temporal: permite estudiar como cambia el error al variar el numero de pasos de entrada, reentrenando o adaptando el modelo.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint de 50 epocas (no reevaluados en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 37,75 M | 109 G | 122 | 3,1399 | 1,1837 | 1,7720 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre esta misma configuracion, ni desagregados por variable (u frente a v) o por horizonte de prediccion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (38 M de parametros, unos 152 MB de pesos) mas el tensor de entrada y las activaciones; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o barridos de evaluacion, una RTX 3060 o superior es mas que suficiente; A100 o H100 solo tienen sentido para procesar muchos casos en paralelo.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: PyTorch con el cargador openstl_hub.py incluido y OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 122 FPS segun la documentacion de OpenSTL; el valor corresponde a la medicion original y no se ha verificado en este espejo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MIM (este) | 38,11 M | 12 pasos de entrada | 12 pasos | Apache-2.0 | Hugging Face (espejo) y release de OpenSTL |
| Otros metodos OpenSTL (SimVP, ConvLSTM, PredRNN) | no disponible en la informacion | misma ventana de 12 pasos | 12 pasos | Apache-2.0 | release weather-5-625-weights de OpenSTL |
| GrafCast, FourCastNet y otros modelos meteorologicos | no disponible en la informacion | no disponible | no disponible | varian | no disponible |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; para una comparacion rigurosa habria que consultar la tabla completa del paper de OpenSTL (NeurIPS 2023 D&B).

## Limitaciones y advertencias

- Modelo de investigacion: no es un sistema operativo de pronostico y no sustituye a modelos fisicos como IFS o GFS.
- Resolucion muy baja (5.625 grados, celdas de 32 x 64): no apta para prediccion local o regional.
- Solo predice viento a 10 m (componentes u y v); no cubre temperatura, presion, precipitacion ni otras variables.
- Horizonte fijo de 12 horas; no se documenta estabilidad en predicciones autoregresivas mas alla de ese horizonte.
- Error no despreciable: RMSE de 1,7720 y MAE de 1,1837 en las unidades del dataset, sin desagregado por region ni por regimen de viento.
- Riesgo de sesgos fisicos: puede suavizar extremos y subestimar eventos de viento intenso, como es habitual en modelos deterministas entrenados con MSE.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos ERA5 derivados tienen terminos propios de Copernicus que pueden restringir ciertos usos; conviene revisarlos antes de un uso comercial.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL; los pesos son identicos al release original, pero las metricas no se han reevaluado.
- La carga requiere OpenSTL v0.3.0 y timm <= 0.6.11; versiones distintas pueden romper la carga estricta.
- No hay soporte de cuantizacion documentado ni tooling de despliegue estandar fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_mim_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper de OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repositorio espejo de WeatherBench en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper de WeatherBench (Rasp et al., JAMES 2020): no disponible en la informacion proporcionada
- Paper original de MIM: no disponible en la informacion proporcionada
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
