# dronefreak/OpenSTL-weather_tcc_simvp_poolformer_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_poolformer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench a resolucion de 5.625 grados. El modelo predice cobertura nubosa total (total cloud cover, TCC) a partir de 12 fotogramas horarios observados, generando los 12 fotogramas siguientes. No es un modelo de lenguaje: es un modelo de vision por video orientado a forecasting meteorologico.

La arquitectura combina SimVP (SimVP: Simplified Video Prediction, un encoder-decoder convolucional para prediccion de video) con un backbone PoolFormer, que sustituye la atencion por pooling de tokens. El modelo tiene 9,99 millones de parametros, opera sobre tensores de forma 12 x 1 x 32 x 64 (12 pasos temporales, 1 canal, 32 x 64 de rejilla latitud-longitud) y se entreno durante 50 epocas con un scheduler coseno.

Este repositorio es un espejo no oficial del checkpoint `weather_tcc_simvp_poolformer_cos_ep50.pth` publicado en el release `weather-5-625-weights` de OpenSTL, convertido a safetensors de forma bit-exacta. Es relevante para investigadores que quieran reproducir resultados de OpenSTL o integrar el modelo en pipelines de evaluacion sin depender del formato .pth original, y como referencia de baseline ligero para forecasting climatico a baja resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone PoolFormer (encoder-decoder convolucional espacio-temporal) |
| Parametros totales | 9.985.313 (9,99 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 pasos temporales (12 h) y salida de 12 pasos (12 h) |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de datos meteorologicos, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), PyTorch `.pth` original, `config.json`, script de carga `openstl_hub.py` |
| FLOPs | 5,61 G |
| FPS (referencia) | 722 |
| Forma de entrada | 12 x 1 x 32 x 64 (T, C, H, W) |
| Forma de salida | 12 x 1 x 32 x 64 (T, C, H, W) |
| Resolucion espacial | 5.625 grados (rejilla 32 x 64) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que aprende la dinamica temporal en el espacio latente: un encoder convolucional comprime cada fotograma, un modulo de translacion temporal modela la evolucion entre pasos y un decoder reconstruye los fotogramas futuros. En esta variante el bloque de extraccion espacial se sustituye por PoolFormer, que reemplaza el mecanismo de atencion por una operacion de average pooling sobre tokens (metaformer), reduciendo coste computacional manteniendo capacidad de modelado global.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset de reanalisis ERA5 del Copernicus Climate Change Service regrillado a 5.625 grados. El objetivo es la variable total cloud cover normalizada en [0, 1]. Se entrenaron 50 epocas con scheduler coseno. No se documentan en la informacion disponible detalles sobre aumento de datos, funcion de perdida exacta (aunque las metricas reportadas MSE, MAE y RMSE sugieren perdida MSE) ni tecnicas de regularizacion adicionales. No hay RLHF ni DPO: es un modelo de regresion supervisada.

## Capacidades

- Prediccion espacio-temporal determinista de cobertura nubosa total a partir de 12 horas de observaciones, generando las 12 horas siguientes.
- Forecasting de campos 2D sobre rejilla regular latitud-longitud de 32 x 64 celdas.
- Inferencia por lotes sobre tensores PyTorch; soporta ejecucion en CPU y GPU.
- Integracion con el framework OpenSTL v0.3.0 mediante el loader incluido `openstl_hub.py`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera del video meteorologico.

## Casos de uso

- Baseline de investigacion en forecasting climatico: sirve como referencia ligera (9,99 M de parametros) para comparar nuevas arquitecturas espacio-temporales sobre WeatherBench a 5.625 grados, con metricas MSE/MAE/RMSE reproducibles.
- Prototipado rapido en CPU: al ser un modelo de menos de 10 M de parametros, permite iterar sobre pipelines de evaluacion sin GPU dedicada, util para docencia y pruebas de concepto.
- Prediccion de cobertura nubosa a corto plazo: genera las 12 horas siguientes de TCC a partir de las 12 previas, aplicable en estudios de nowcasting de baja resolucion o como entrada a modelos de downscaling.
- Validacion de pipelines de datos ERA5: el modelo puede usarse para verificar que el preprocesado (regrillado a 32 x 64, normalizacion a [0, 1]) es correcto comparando predicciones con el ground truth del GIF incluido.
- Benchmark comparativo de metodos OpenSTL: al formar parte del conjunto `OpenSTL-WeatherBench`, permite ejecutar barridos sistematicos entre SimVP, PredRNN, ConvLSTM y otras variantes bajo la misma configuracion.
- Investigacion sobre metaformers en datos cientificos: el uso de PoolFormer en lugar de atencion permite estudiar el equilibrio coste/precision en tareas de prediccion espacio-temporal con recursos limitados.
- Generacion de visualizaciones y material divulgativo: el GIF comparativo ground truth vs prediccion incluido en el repo sirve para ilustrar resultados de forecasting en publicaciones y presentaciones.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para la configuracion de 50 epocas (no re-medidos en este espejo):

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas, cosine | 9,98 M | 5,61 G | 722 | 0,04694 | 0,14884 | 0,21667 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos sobre esta misma variable y resolucion. Para contexto, el paper de OpenSTL (Tan et al., NeurIPS 2023 D&B) incluye comparativas entre metodos, pero los valores concretos para TCC a 5.625 grados no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un lote pequeno, dado el tamano de 9,99 M de parametros y tensores de entrada de 12 x 1 x 32 x 64.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GTX 1650 son mas que suficientes.
- Cabe holgadamente en GPU de consumo e incluso en CPU: la inferencia en CPU es viable para lotes pequenos (el propio repo verifica un forward pass en CPU).
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 722 FPS reportados en la documentacion de OpenSTL (hardware no especificado en la informacion disponible). En CPU la latencia sera notablemente mayor, pero sigue siendo apta para evaluacion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + PoolFormer (este) | 9,99 M | 12 -> 12 pasos, 32 x 64 | TCC WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL SimVP (backbone convolucional estandar) | del orden de millones (no disponible el valor exacto en la informacion) | 12 -> 12 pasos | Forecasting WeatherBench | Apache-2.0 | Release OpenSTL |
| ConvLSTM (baseline clasico de prediccion espacio-temporal) | no disponible | variable | Forecasting espacio-temporal | habitualmente MIT/Apache | Multiples repos |
| PredRNN / PredRNN++ | no disponible | variable | Prediccion de video | habitualmente MIT | Multiples repos |

La comparacion numerica entre estos metodos sobre TCC a 5.625 grados no esta disponible en la informacion proporcionada; habria que consultar el paper de OpenSTL o el repositorio `OpenSTL-WeatherBench` para obtener metricas homogeneas.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo predice cobertura nubosa total a 5.625 grados; no es extrapolable a otras variables, resoluciones o regiones sin reentrenamiento.
- Resolucion espacial muy baja (32 x 64 celdas, 5.625 grados): inadecuado para aplicaciones operativas de meteorologia que requieran detalle regional.
- Horizonte limitado a 12 horas; el error acumulado crece con el horizonte y no se documenta la degradacion mas alla de ese plazo.
- Es un modelo determinista: no proporciona incertidumbre ni ensembles, lo que limita su uso en toma de decisiones con aversion al riesgo.
- No se han re-evaluado las metricas en este espejo; los valores proceden de la documentacion de OpenSTL y deben tomarse como referencia, no como validacion independiente.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos derivados aunque el codigo y los pesos sean Apache-2.0.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse por discussion.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si existe riesgo de predicciones fisicamente inconsistentes fuera del dominio de entrenamiento.
- No hay soporte documentado para cuantizacion ni para despliegue en runtimes de inferencia LLM; el uso esta ligado a PyTorch y al framework OpenSTL v0.3.0.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_poolformer_cos_ep50
- Repositorio agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- GIF comparativo: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_poolformer_cos_ep50/resolve/main/assets/weather_cloud_cover_5_625_SimVP_Poolformer.gif
