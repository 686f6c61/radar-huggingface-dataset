# dronefreak/OpenSTL-weather_t2m_simvp_convmixer_cos_ep50

## Resumen

OpenSTL-weather_t2m_simvp_convmixer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench a resolucion de 5.625 grados. El modelo resuelve una tarea concreta: dado un tensor de 12 fotogramas de temperatura a 2 metros (t2m) con forma 12 x 1 x 32 x 64, predice los 12 fotogramas siguientes, es decir, un horizonte de 12 horas a partir de 12 horas de observaciones. No es un modelo de lenguaje: es un modelo de vision por video aplicado a campos meteorologicos en rejilla.

La arquitectura combina SimVP (SimVP: Simplified Video Prediction, un encoder-decoder convolucional puro sin atencion ni recurrencia) con bloques ConvMixer, que sustituyen las convoluciones estandar por mezclas de profundidad (depthwise) y mezclas de punto (pointwise) con kernels grandes. El resultado es un modelo muy pequeno: 1.144.609 parametros (1,14 M) y 0,95 GFLOPs, con un rendimiento medido de 1705 FPS. Se entrena durante 50 epocas con un schedule de learning rate coseno.

El checkpoint es un espejo no oficial del peso `weather_t2m_simvp_convmixer_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio OpenSTL, convertido a safetensors con verificacion bit a bit y empaquetado con un loader (`openstl_hub.py`) que reconstruye la configuracion a partir del log de entrenamiento. Es relevante como pieza de referencia reproducible para quien quiera evaluar o reutilizar prediccion meteorologica de corto plazo sin depender de pesos en formato `.pth` ni de infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ConvMixer (encoder-decoder convolucional para prediccion de video) |
| Parametros totales | 1.144.609 (1,14 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 12 fotogramas (12 x 1 x 32 x 64) y salida de 12 fotogramas |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y `.pth` en float32) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 (los datos ERA5 tienen su propia licencia, Copernicus) |
| Formato de pesos | safetensors, `.pth` (PyTorch) |

## Arquitectura y entrenamiento

SimVP es un predictor de video puramente convolucional: un encoder que reduce la resolucion espacial y aumenta los canales, un modulo de traduccion (translator) que modela la dinamica temporal, y un decoder que reconstruye los fotogramas futuros. En esta variante el translator usa bloques ConvMixer, que aplican una convolucion depthwise con kernel grande seguida de una convolucion pointwise y una activacion, sin atencion ni mecanismos recurrentes. La entrada y la salida son tensores de 12 x 1 x 32 x 64 (12 pasos temporales, 1 canal, rejilla 32 x 64 que corresponde a 5.625 grados de resolucion en WeatherBench).

El entrenamiento se realizo durante 50 epocas con schedule coseno sobre WeatherBench, el dataset de referencia de Rasp et al. (JAMES 2020) construido a partir de reanalisis ERA5 del Copernicus Climate Change Service. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de regularizacion adicionales. El checkpoint incluye el log de entrenamiento (`weather_t2m_simvp_convmixer_cos_ep50.log`) del que se reconstruyen los hiperparametros, y el autor verifica carga estricta y forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion espacio-temporal de temperatura a 2 metros (t2m) sobre rejilla WeatherBench 5.625 grados.
- Prediccion determinista de 12 horas a partir de 12 horas de observaciones (12 -> 12).
- Inferencia muy rapida: 1705 FPS y 0,95 GFLOPs por muestra, adecuada para barridos y ensembles.
- Entrada y salida en formato de tensor PyTorch (no texto, no instrucciones).
- No soporta tool calling, function calling ni agentes.
- No soporta capacidades multilingues ni vision general: solo campos meteorologicos en rejilla.
- No dispone de modo de razonamiento (thinking) ni de generacion autoregresiva.
- Compatible con el ecosistema OpenSTL (carga estricta, `_predict` sobre tensores).

## Casos de uso

- Prediccion meteorologica de corto plazo: dado un campo de t2m de las ultimas 12 horas en rejilla 32 x 64, generar las proximas 12 horas; util como baseline rapido en estudios de nowcasting.
- Benchmarking de metodos espacio-temporales: sirve como referencia SimVP+ConvMixer dentro de OpenSTL para comparar MSE, MAE y RMSE frente a otros metodos (PredRNN, SwinLSTM, etc.) sobre el mismo split.
- Generacion de ensembles de bajo coste: a 1705 FPS y 1,14 M de parametros, se pueden lanzar cientos de inferencias con perturbaciones de entrada para estimar incertidumbre.
- Prototipado en CPU: el modelo cabe holgadamente en cualquier maquina y permite validar pipelines de datos ERA5/WeatherBench sin GPU.
- Educacion e investigacion: ejemplo minimo y reproducible de prediccion de video convolucional aplicado a datos climaticos, con loader y configuracion incluidos.
- Downscaling o interpolacion como componente: la salida 32 x 64 puede alimentar modelos de superresolucion o asimilacion de datos en cascada.
- Integracion en pipelines de validacion: al ser un checkpoint pequeno y con licencia Apache-2.0, se puede embeber en tests de regresion de sistemas de prediccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 1,13 M | 0,95 G | 1705 | 1,267 | 0,7073 | 1,126 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos sobre este mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 1,14 M de parametros y entradas de 12 x 1 x 32 x 64.
- GPU recomendadas: cualquier GPU moderna sirve; para maximizar throughput, A100, H100 o RTX 4090. En GPUs de gama baja (GTX 1650, T4) funciona sin problema.
- Cabe en cualquier GPU consumer, incluida una iGPU o incluso CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El loader `openstl_hub.py` facilita la carga desde Hugging Face.
- Latencia y throughput: 1705 FPS medidos segun la documentacion de OpenSTL; en CPU el forward es viable aunque mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+ConvMixer (este) | 1,14 M | 12 x 1 x 32 x 64 | t2m 12 -> 12 h, WeatherBench 5.625 | Apache-2.0 | Hugging Face (espejo) |
| Otros checkpoints OpenSTL WeatherBench | no disponible | misma rejilla | misma tarea, distintos metodos | Apache-2.0 | release `weather-5-625-weights` |
| SimVP original (paper) | no disponible | variable | prediccion de video general | no disponible | GitHub OpenSTL |
| Modelos NWP operativos (p. ej. IFS) | no aplica | rejilla global | prediccion meteorologica | propietaria/institucional | no disponible en HF |

La comparacion con modelos de lenguaje o de vision general no procede: la categoria es prediccion espacio-temporal sobre rejilla. No se dispone de datos publicados que permitan una comparacion cuantitativa con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo determinista: no genera distribuciones ni intervalos de incertidumbre; un unico forward da una prediccion puntual.
- Resolucion gruesa (5.625 grados) y un solo canal (t2m): no sirve para prediccion operativa de alta resolucion ni para otras variables sin reentrenar.
- Horizonte fijo de 12 horas; no es autoregresivo mas alla de la ventana entrenada.
- Entrenado sobre ERA5/WeatherBench: puede heredar sesgos del reanalisis y del periodo de entrenamiento; no se documenta evaluacion fuera de distribucion.
- Riesgo de degradacion en regimenes extremos (olas de calor, eventos severos) no representados en el split de entrenamiento.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos ERA5 derivados tienen terminos propios de Copernicus que pueden restringir ciertos usos comerciales.
- Es un espejo no oficial: no hay garantia de mantenimiento ni de soporte por parte de los autores originales de OpenSTL.
- Las metricas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion de OpenSTL.
- No es un modelo de lenguaje: no admite prompts, tool calling ni agentes; cualquier uso en esos contextos es inadecuado.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_convmixer_cos_ep50
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Paper ConvMixer: no disponible enlace directo en la informacion proporcionada
