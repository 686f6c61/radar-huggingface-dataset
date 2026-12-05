# dronefreak/OpenSTL-weather_uv10_simvp_convmixer_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_convmixer_cos_ep50 es un checkpoint de prediccion espaciotemporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench a resolucion de 5.625 grados. Concretamente, predice la componente u/v del viento a 10 metros para las 12 horas siguientes a partir de 12 horas de observaciones, con una rejilla de salida de 32 x 64 celdas y 2 canales. El modelo combina la arquitectura SimVP (un encoder-decoder convolucional puro, sin atención) con bloques ConvMixer, y suma solo 1.14 millones de parametros.

Este repositorio es un espejo no oficial del peso original `weather_uv10_simvp_convmixer_cos_ep50.pth` publicado en el release `weather-5-625-weights` de OpenSTL, convertido a safetensors de forma bit-exacta y acompanado de `config.json` y un cargador (`openstl_hub.py`). No es un modelo de lenguaje ni un modelo generativo generalista: es un predictor cientifico especializado en una variable meteorologica concreta, pensado para experimentacion en nowcasting y como baseline reproducible del benchmark OpenSTL.

Su relevancia es metodologica: permite reproducir resultados del paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks) sin descargar el release completo, y sirve como referencia ligera (0.96 GFLOPs, ~1698 FPS) frente a modelos mas pesados de prediccion meteorologica. La licencia Apache-2.0 facilita su reutilizacion, aunque los datos de entrenamiento (ERA5) tienen sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloques ConvMixer (encoder-decoder convolucional espaciotemporal, sin atencion) |
| Parametros totales | 1.144.930 (~1.14 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 frames de entrada -> 12 frames de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-exacta) y .pth original de PyTorch |

Otros datos: forma de entrada 12 x 2 x 32 x 64, forma de salida 12 x 2 x 32 x 64, FLOPs 0.96G, FPS 1698, entrenamiento de 50 epocas con schedule coseno.

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion video/espaciotemporal que prescinde de RNN y de mecanismos de atencion: usa un encoder que comprime la dimension espacial, un translator que modela la evolucion temporal en el espacio latente y un decoder que reconstruye la rejilla. En esta variante, el translator se sustituye por bloques ConvMixer (convoluciones depthwise de kernel grande mas pointwise), lo que aporta un campo receptivo amplio con muy pocos parametros. El resultado es un modelo de 1.14 M de parametros con solo 0.96 GFLOPs por inferencia, extremadamente ligero frente a alternativas tipo transformer espaciotemporal.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalisis remuestreado a 5.625 grados, durante 50 epocas con schedule coseno. La tarea es prediccion determinista de 12 a 12 horas de la componente u/v del viento a 10 m. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente ERA5, ni si hubo tecnicas de regularizacion adicionales. El checkpoint es una copia bit-exacta del release oficial; no se han re-evaluado las metricas.

## Capacidades

- Prediccion espaciotemporal determinista de la componente u/v del viento a 10 m sobre una rejilla de 32 x 64 celdas a 5.625 grados.
- Pronostico a 12 horas a partir de 12 horas de observaciones (ventana fija, sin contexto variable).
- Modelado de dependencias espacio-temporales mediante convoluciones (campo receptivo amplio via ConvMixer), sin atencion.
- Inferencia muy rapida: ~1698 FPS segun la documentacion de OpenSTL, adecuada para barridos de hiperparametros y evaluacion a gran escala.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo numerico especializado.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Baseline reproducible en investigacion: usar el checkpoint como referencia SimVP+ConvMixer para comparar nuevos metodos de prediccion espaciotemporal sobre WeatherBench 5.625 grados sin reentrenar desde cero.
- Nowcasting de viento a corto plazo: generar pronosticos deterministas de 12 horas de viento a 10 m en rejillas de baja resolucion para estudios de sensibilidad o como entrada de modelos de downscaling.
- Barrido de hiperparametros y ablation studies: gracias a sus 0.96 GFLOPs y ~1698 FPS, permite evaluar muchas configuraciones en poco tiempo y con hardware modesto.
- Educacion y docencia: ejemplo compacto y ejecutable en CPU de un pipeline completo de prediccion espaciotemporal (carga, forward, evaluacion MSE/MAE/RMSE) con OpenSTL.
- Prototipado de pipelines meteorologicos: integrar el modelo como primer eslabon en cadenas de preprocesado de ERA5, validacion de rejillas y comparacion con modelos fisicos o de ML mas pesados.
- Pruebas de infraestructura de inferencia: al ser un modelo de 1.14 M de parametros, sirve para validar despliegues de PyTorch, contenedores y pipelines de CI sin consumir GPUs grandes.
- Reproducibilidad de benchmarks: verificar la paridad bit-exacta entre el .pth original y la copia safetensors en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 1.14M | 0.96G | 1698 | 1.7067 | 0.8714 | 1.3064 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos en esta ficha; los valores corresponden exclusivamente a este checkpoint sobre WeatherBench 5.625 grados, viento u/v a 10 m, 12->12 horas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para lotes pequenos; el modelo (1.14 M de parametros) ocupa unos pocos MB en memoria.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona bien en GTX 1060, RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo e incluso se ejecuta en CPU (verificado en la model card con forward pass en CPU).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; el cargador `openstl_hub.py` facilita la carga desde Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~1698 FPS segun la documentacion de OpenSTL; la latencia real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+ConvMixer (este) | 1.14M | 12 -> 12 h, 32x64, 2 canales | Viento u/v 10 m, WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo), release OpenSTL |
| Otros checkpoints OpenSTL WeatherBench (SimVP, PredRNN, etc.) | variable (mayor en la mayoria) | misma ventana 12 -> 12 h | misma tarea y benchmark | Apache-2.0 | Release `weather-5-625-weights` y repo `OpenSTL-WeatherBench` |
| Modelos de prediccion meteorologica de mayor escala (p. ej. GraphCast, Pangu-Weather) | cientos de millones a miles de millones | resolucion y horizontes distintos | prediccion global multi-variable | variable (a menudo no comercial) | publicaciones y repos propios |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los modelos de gran escala no son directamente comparables por resolucion, variables y horizonte temporal.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice viento u/v a 10 m en una rejilla de 5.625 grados; no es reutilizable para otras variables, resoluciones o tareas sin reentrenamiento.
- Ventana fija de 12 -> 12 horas; no admite contextos variables ni horizontes mas largos.
- Prediccion determinista: no genera ensembles ni incertidumbre calibrada.
- Resolucion muy gruesa (5.625 grados): inadecuada para aplicaciones operativas de alta resolucion sin downscaling.
- Riesgo de deriva y acumulacion de error en horizontes largos, comun en modelos autorregresivos espaciotemporales; aqui limitado por el horizonte fijo de 12 h.
- Sesgos inhererentes a ERA5 y a WeatherBench: el modelo hereda los sesgos de la reanalisis y de la remuestreo a baja resolucion.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (ERA5, Copernicus Climate Change Service) tienen sus propios terminos que pueden restringir ciertos usos; revisar la licencia de Copernicus antes de uso comercial derivado.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado en este repositorio.
- Requiere versiones concretas (`timm<=0.6.11`, OpenSTL v0.3.0) para carga estricta; incompatibilidades de version pueden romper la carga.
- Sin soporte de tool calling, agentes ni capacidades linguisticas; no debe presentarse como modelo de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_convmixer_cos_ep50
- Repo agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- WeatherBench (Rasp et al., JAMES 2020): referencia del benchmark; enlace no incluido en la informacion proporcionada.
