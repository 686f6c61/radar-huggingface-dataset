# dronefreak/OpenSTL-weather_t2m_simvp_convnext_cos_ep50

## Resumen

OpenSTL-weather_t2m_simvp_convnext_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) para el benchmark WeatherBench. Concretamente, el modelo aprende a predecir las proximas 12 horas de temperatura a 2 metros (t2m) a partir de las 12 horas observadas, sobre una rejilla de baja resolucion de 5.625 grados (32 x 64 celdas). No es un modelo de lenguaje: es un modelo de vision por video aplicado a datos climaticos en rejilla.

El checkpoint combina la arquitectura SimVP (un codificador-decodificador convolucional puro para prediccion de video) con un backbone ConvNeXt como extractor de caracteristicas espaciales. Tiene 10,09 millones de parametros y 5,66 GFLOPs por muestra, lo que lo sitúa en la categoria de modelos ligeros aptos para inferencia en CPU o GPU de consumo. Se entreno durante 50 epocas con un schedule de learning rate coseno.

Este repositorio es un espejo no oficial del peso original publicado en el release `weather-5-625-weights` del repositorio OpenSTL en GitHub. El autor anade una copia identica en safetensors, un `config.json` con los hiperparametros registrados, un script de carga (`openstl_hub.py`) y un GIF de demostracion. Es relevante como ejemplo reproducible de prediccion meteorologica a corto plazo con modelos ligeros, y como pieza del ecosistema de benchmarks OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone ConvNeXt (codificador-decodificador convolucional para prediccion de video) |
| Parametros totales | 10.087.585 (10,09 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 pasos temporales y salida de 12 pasos |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo numerico sobre rejilla climatica) |
| Licencia | Apache-2.0 (los datos de entrenamiento ERA5 tienen su propia licencia) |
| Formato de pesos | safetensors y .pth (PyTorch) |

Otros datos tecnicos: forma de entrada 12 x 1 x 32 x 64 (T x C x H x W), forma de salida 12 x 1 x 32 x 64; 5,66 GFLOPs; 689 FPS segun la documentacion del autor; tamano del repositorio 0,1 GB.

## Arquitectura y entrenamiento

SimVP es una arquitectura puramente convolucional que sustituye los componentes recurrentes o de atencion de otros modelos de prediccion de video por un unico modulo de traduccion espacio-temporal: un codificador que comprime la secuencia de entrada, un modulo intermedio que modela la evolucion temporal y un decodificador que reconstruye los fotogramas futuros. En esta variante, el extractor espacial se sustituye por un backbone ConvNeXt, lo que aporta bloques convolucionales modernos con normalizacion LayerNorm y activaciones GELU.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un conjunto de datos derivado de reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a una rejilla de 5.625 grados. La tarea es la prediccion de temperatura a 2 metros con horizonte de 12 horas a partir de 12 horas de observaciones. Se usaron 50 epocas con schedule coseno. No se documenta el numero exacto de tokens ni la composicion detallada del dataset en la informacion disponible. No se menciona RLHF, DPO ni tecnicas de alineacion, ya que no es un modelo generativo de lenguaje.

## Capacidades

- Prediccion espacio-temporal de temperatura a 2 metros sobre una rejilla fija de 32 x 64 celdas y resolucion de 5.625 grados.
- Pronostico a corto plazo: genera 12 pasos temporales futuros a partir de 12 pasos observados (12 a 12 horas).
- Modelado de dependencias espaciales mediante ConvNeXt y de dependencias temporales mediante el modulo de traduccion de SimVP.
- Inferencia determinista: produce una unica prediccion por muestra, sin muestreo estocastico ni ensemble integrado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.
- No tiene capacidades multilingues ni de vision general; opera exclusivamente sobre tensores numericos de datos climaticos en rejilla.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Pronostico meteorologico a corto plazo en investigacion: el modelo genera las proximas 12 horas de temperatura a 2 metros sobre una rejilla de 5.625 grados, util como linea base ligera en estudios de prediccion espacio-temporal.
- Benchmarking de metodos de prediccion espacio-temporal: sirve como referencia reproducible dentro de OpenSTL para comparar variantes de SimVP, ConvNeXt u otras arquitecturas con las mismas condiciones de entrenamiento.
- Prototipado rapido en CPU: con 10,09 M de parametros y 5,66 GFLOPs, permite iterar sobre pipelines de datos climaticos sin necesidad de GPU dedicada.
- Educacion y docencia: ejemplo didactico de prediccion de video aplicada a clima, con pesos, configuracion y script de carga incluidos.
- Validacion de pipelines de datos ERA5/WeatherBench: el modelo puede usarse para comprobar que el preprocesado, el remuestreo y la normalizacion de las rejillas son correctos antes de escalar a modelos mayores.
- Generacion de visualizaciones comparativas: el GIF incluido y la inferencia determinista facilitan la comparacion cualitativa entre verdad terreno y prediccion en articulos o informes tecnicos.
- Integracion en sistemas de alerta temprana a baja resolucion: como componente de bajo coste para una primera estimacion de la evolucion de la temperatura en las proximas horas, siempre con validacion adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 10,09 M | 5,66 G | 689 | 1,277 | 0,7220 | 1,130 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 10,09 M de parametros en fp32 el peso ocupa aproximadamente 40 MB, y la activacion para un lote pequeno es del orden de decenas de MB. Cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna es suficiente; para maxima velocidad, A100, H100 o RTX 4090, aunque el modelo no las aprovecha por su tamano. Tambien funciona en GPUs de gama baja y en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual (por ejemplo, GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` incluido; requiere OpenSTL v0.3.0 y `timm<=0.6.11`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 689 FPS segun la documentacion de OpenSTL (no re-medidos). En CPU la latencia sera mayor, pero sigue siendo viable para lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ConvNeXt (este) | 10,09 M | 12 -> 12 pasos, rejilla 32 x 64 | t2m WeatherBench 5.625 grados | Apache-2.0 | Hugging Face y release de GitHub |
| Otras variantes SimVP de OpenSTL | no disponible en la informacion | misma ventana y rejilla | misma tarea | Apache-2.0 | release `weather-5-625-weights` |
| Otros metodos de OpenSTL (por ejemplo, PredRNN, PhyDNet) | no disponible en la informacion | misma ventana y rejilla | misma tarea | Apache-2.0 | repositorio OpenSTL |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio especifico: solo predice temperatura a 2 metros sobre una rejilla fija de 5.625 grados; no es transferible a otras variables, resoluciones o regiones sin reentrenamiento.
- Resolucion muy baja: 32 x 64 celdas es adecuado para experimentacion, no para pronostico operativo de alta resolucion.
- Horizonte limitado: 12 horas de salida; no esta disenado para pronosticos a medio o largo plazo.
- Inferencia determinista: no genera incertidumbre ni ensembles; las predicciones pueden desviarse en regimenes extremos.
- Riesgo de alucinacion en sentido climatico: al ser un modelo de regresion, puede producir campos suavizados o fisicamente inconsistentes en situaciones no representadas en el entrenamiento.
- Licencia de los datos: aunque el codigo y los pesos son Apache-2.0, los datos ERA5 derivados estan sujetos a la licencia de Copernicus, que puede restringir ciertos usos.
- Espejo no oficial: el repositorio no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Dependencias fragiles: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta.
- Sin soporte de tool calling, agentes ni capacidades de lenguaje: no debe emplearse en tareas de NLP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_convnext_cos_ep50
- Repositorio agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no se proporciona URL directa en la informacion disponible
