# dronefreak/OpenSTL-weather_r_simvp_moganet_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_moganet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre WeatherBench para la tarea de pronostico de humedad relativa a resolucion de 5.625 grados, con horizonte de 12 a 12 horas (12 fotogramas de entrada, 12 de salida). Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, publicado en el track Datasets and Benchmarks de NeurIPS 2023. El repositorio de Hugging Face es un espejo no oficial del peso original `weather_r_simvp_moganet_cos_ep50.pth`, con una copia bit a bit en safetensors.

El modelo combina la arquitectura SimVP (un predictor espacio-temporal basado en convoluciones, sin mecanismos de atencion) con un codificador MogaNet moderno como backbone. Con 12,77 millones de parametros y 7,01 GFLOPs por inferencia, es un modelo muy ligero pensado para series temporales de rejillas climaticas, no para texto ni para vision general.

Su relevancia es acotada pero clara: sirve como referencia reproducible para investigacion en nowcasting climatico de bajo coste computacional, y permite validar pipelines de evaluacion de OpenSTL sobre WeatherBench sin reentrenar. No es un modelo de lenguaje ni un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (predictor espacio-temporal convolucional) con encoder MogaNet |
| Parametros totales | 12.770.825 (12,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 fotogramas de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no aplica (modelo numerico sobre rejillas ERA5) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| Resolucion de entrada | 12 x 1 x 32 x 64 (T x C x H x W) |
| Resolucion de salida | 12 x 1 x 32 x 64 |
| FLOPs por inferencia | 7,01 G |
| FPS reportado | 416 |
| Entrenamiento | 50 epocas, schedule coseno |

## Arquitectura y entrenamiento

SimVP es un modelo puramente convolucional para prediccion de video y series espacio-temporales: codifica los fotogramas de entrada con un encoder, transforma la representacion latente con un modulo de traduccion y decodifica los fotogramas futuros. En esta variante el encoder es MogaNet, una familia de redes convolucionales modernas con agregacion multiorden de caracteristicas, en lugar del encoder CNN por defecto de SimVP. No hay atencion ni mecanismos tipo transformer, lo que explica el bajo coste (7,01 GFLOPs) y la alta velocidad (416 FPS en la configuracion reportada).

El entrenamiento se realizo durante 50 epocas con schedule coseno sobre WeatherBench, el benchmark de Rasp et al. (JAMES 2020) construido a partir de reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. La tarea concreta es pronosticar humedad relativa: dado un cubo de 12 pasos temporales con un canal, predecir los 12 siguientes. No se documentan en la informacion disponible fases de RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de regresion fisica.

## Capacidades

- Prediccion espacio-temporal de humedad relativa sobre rejillas climaticas de 32 x 64 celdas.
- Pronostico determinista con horizonte fijo de 12 pasos temporales (12 horas segun la configuracion del benchmark).
- Inferencia muy rapida: 416 FPS reportados, apta para barridos de evaluacion a gran escala.
- Entrada y salida normalizadas en el rango [0, 1] por canal.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni generacion de lenguaje.

## Casos de uso

- Reproduccion de resultados de OpenSTL: cargar el checkpoint con `openstl_hub.py` y verificar las metricas MSE, MAE y RMSE reportadas sobre WeatherBench 5.625 grados para humedad relativa, como linea base en publicaciones.
- Investigacion en nowcasting climatico de bajo coste: usar el modelo como referencia ligera (12,76 M de parametros) frente a variantes mas pesadas de SimVP o modelos con atencion, midiendo la relacion entre coste computacional y error.
- Prototipado de pipelines de evaluacion: integrar el checkpoint en un script que recorra el split de test de WeatherBench y calcule agregados por region y por horizonte temporal, gracias a los 416 FPS de inferencia.
- Docencia y divulgacion: ilustrar como funciona un predictor espacio-temporal convolucional con un ejemplo real y reproducible, incluido el GIF comparativo de ground truth frente a prediccion incluido en el repositorio.
- Comparacion de encoders: sustituir MogaNet por otros backbones en el codigo de OpenSTL manteniendo este checkpoint como control, para aislar el efecto del encoder en el error de pronostico.
- Despliegue en entornos con recursos muy limitados: el tamano de 0,1 GB del repositorio y los 12,76 M de parametros permiten ejecutarlo en CPU o en GPUs de gama baja para experimentos exploratorios.
- Analisis de sensibilidad de la humedad relativa: estudiar como evoluciona la prediccion a lo largo de los 12 pasos de salida y detectar donde se degrada el error, como insumo para mejorar el schedule de entrenamiento.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,76 M | 7,01 G | 416 | 31,795 | 3,816 | 5,639 |

No se han publicado en la informacion disponible resultados comparativos adicionales (por ejemplo, frente a otras variantes de SimVP o a modelos de la misma categoria) mas alla de esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con precision FP32 dado el tamano del modelo (12,76 M de parametros) y el tensor de entrada de 12 x 1 x 32 x 64; no se dispone de mediciones oficiales de pico de memoria.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para ejecutarse incluso en CPU. Para barridos masivos, una RTX 4090 o una A100 aportan margen de sobra.
- Cabe en cualquier GPU de consumo, incluidas las de gama baja y las integradas, y en CPU.
- Opciones de despliegue: el loader oficial es `openstl_hub.py` sobre OpenSTL v0.3.0 con PyTorch y `timm<=0.6.11`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 416 FPS reportados en la configuracion de referencia; la latencia por inferencia no se detalla en la informacion disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros checkpoints de OpenSTL ni de modelos equivalentes de prediccion espacio-temporal sobre WeatherBench con los que establecer una comparacion cuantitativa fiable. La model card solo aporta la fila de resultados de este checkpoint.

| Modelo | Parametros | Contexto | MSE WeatherBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MogaNet (este) | 12,76 M | ventana fija 12 -> 12 | 31,795 | Apache-2.0 | Hugging Face (espejo) y release de GitHub |
| Otras variantes de OpenSTL | no disponible | no disponible | no disponible | Apache-2.0 | release de GitHub |
| Modelos de nowcasting climatico alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de regresion fisica: no genera texto, no razona y no responde a instrucciones; cualquier uso fuera de la prediccion de humedad relativa sobre rejillas ERA5 a 5.625 grados carece de sentido.
- Horizonte y resolucion fijos: la ventana es de 12 pasos de entrada y 12 de salida a 32 x 64 celdas; no admite otras formas sin reentrenar.
- Espejo no oficial: el repositorio no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado y proceden de la documentacion original.
- Licencia del dato de entrenamiento: WeatherBench deriva de ERA5 y el uso de datos ERA5 esta sujeto a la licencia de Copernicus, que puede restringir ciertos usos comerciales aunque el codigo y los pesos sean Apache-2.0.
- Riesgo de alucinacion en sentido estricto no aplica, pero el modelo puede producir predicciones fisicamente inconsistentes fuera de la distribucion de entrenamiento; no se documentan analisis de sesgo.
- Sin garantias de produccion: no hay informes de calibracion, intervalos de incertidumbre ni evaluacion en dominios distintos de WeatherBench.
- Dependencia de versiones: el loader requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_moganet_cos_ep50
- Repositorio agregado del benchmark: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo de OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos de WeatherBench 5.625 grados: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper de OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
