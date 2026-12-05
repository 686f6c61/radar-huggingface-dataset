# dronefreak/OpenSTL-weather_tcc_convlstm_cos_ep50

## Resumen

OpenSTL-weather_tcc_convlstm_cos_ep50 es un checkpoint de predicción espacio-temporal basado en ConvLSTM, publicado como espejo no oficial dentro del ecosistema OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es un modelo de visión por vídeo especializado en pronóstico meteorológico, concretamente en predecir la cobertura nubosa total (total cloud cover, tcc) a 12 horas vista a partir de 12 horas de observaciones, sobre la rejilla de baja resolución de WeatherBench a 5.625 grados.

El modelo resuelve una tarea de forecasting determinista con entrada y salida de forma 12 x 1 x 32 x 64 (12 pasos temporales, 1 canal, 32 x 64 celdas de rejilla). Con 14,93 millones de parámetros y 136 GFLOPs por inferencia, está pensado como referencia ligera y reproducible para comparar métodos de predicción espacio-temporal, no como sistema operativo de predicción meteorológica.

Su relevancia actual es doble: por un lado sirve como línea base canónica de ConvLSTM en el benchmark OpenSTL; por otro, el autor del espejo ha añadido pesos en safetensors con verificación bit a bit, un `config.json` con los hiperparámetros registrados y un cargador (`openstl_hub.py`) que permite reproducir la carga estricta sin depender del `.pth` original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (LSTM convolucional espacio-temporal) |
| Parametros totales | 14.928.384 (14,93 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numérico, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Entrada / salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 |
| FLOPs por inferencia | 136 GFLOPs |
| Resolucion de rejilla | 5.625 grados (WeatherBench) |
| Variable predicha | Cobertura nubosa total (tcc) |
| Entrenamiento | 50 epocas, schedule coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

ConvLSTM sustituye las operaciones densas de una LSTM por convoluciones, de modo que el estado oculto mantiene estructura espacial. El modelo procesa la secuencia de 12 mapas de 32 x 64 con un único canal, propaga el estado celda a celda en el tiempo y genera 12 mapas futuros. OpenSTL reimplementa este método y lo integra en su framework común, lo que permite compararlo con variantes como PredRNN, SimVP, PhyDNet o SwinLSTM bajo el mismo protocolo.

El entrenamiento se realizó sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanálisis regrillado a 5.625 grados, con 50 épocas y un schedule de learning rate coseno. La model card no detalla el número de tokens ni la composición exacta del split más allá del benchmark; tampoco documenta RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de regresión espacio-temporal. La innovación destacable es de empaquetado: el espejo incluye verificación de ida y vuelta bit a bit entre `.pth` y safetensors, carga estricta con OpenSTL v0.3.0 y forward en CPU comprobado.

## Capacidades

- Predicción determinista de mapas de cobertura nubosa total a 12 horas vista.
- Forecasting espacio-temporal multi-paso con ventana fija de 12 entradas y 12 salidas.
- Procesamiento de secuencias de rejilla de baja resolución (32 x 64) con un canal.
- Inferencia en CPU y GPU (forward verificado en CPU por el autor del espejo).
- Carga estricta reproducible mediante `openstl_hub.py` y `config.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión general, audio ni modo thinking.
- No es un modelo generativo de texto: no produce lenguaje natural.

## Casos de uso

- Línea base en investigación de predicción espacio-temporal: usar este checkpoint como referencia ConvLSTM contra la que medir métodos nuevos (SimVP, PredRNN, SwinLSTM) sobre la misma rejilla y ventana 12→12.
- Reproducibilidad de experimentos: el par safetensors + `config.json` + log permite reconstruir la configuración exacta y verificar que una implementación propia obtiene la misma salida que OpenSTL v0.3.0.
- Docencia y prototipado en meteorología computacional: el tamaño de 14,93 M y 136 GFLOPs permite ejecutar ejemplos completos en portátil sin GPU dedicada.
- Pruebas de pipelines de asimilación o downscaling: emplear la predicción de tcc como entrada sintética para validar etapas posteriores de un pipeline antes de sustituirla por un modelo operativo.
- Evaluación de métricas de forecasting: calcular MSE, MAE y RMSE sobre un split propio y contrastar con los valores publicados (MSE 0,04944, MAE 0,15419, RMSE 0,22234) para detectar errores de preprocesado.
- Integración en entornos de benchmark automatizados: el cargador y el formato safetensors facilitan incluirlo en suites de evaluación continua sin manejar pickles de PyTorch.
- Generación de visualizaciones comparativas: producir GIFs de ground truth frente a predicción para comunicar resultados en artículos o demos.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 14,98 M | 136 G | 46 | 0,04944 | 0,15419 | 0,22234 |

No se han publicado en la información disponible comparaciones numéricas frente a otros métodos sobre esta misma variable y resolución.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32, dado el tamaño de 14,93 M de parámetros y tensores de entrada de 12 x 1 x 32 x 64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; A100, H100, RTX 4090 o RTX 3060 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo, incluida una GTX 1650 o una iGPU con soporte CUDA; también funciona en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput estimado: 46 FPS según la documentación de OpenSTL; la latencia por inferencia no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL ConvLSTM (este) | 14,93 M | 12 → 12 pasos | tcc 5.625° | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros métodos OpenSTL (SimVP, PredRNN, PhyDNet, SwinLSTM) | no disponible en la información | 12 → 12 pasos | mismo benchmark | Apache-2.0 | release `weather-5-625-weights` de OpenSTL |
| Modelos operativos de predicción meteorológica (p. ej. GraphCast, Pangu-Weather) | no disponible en la información | no disponible | predicción global multi-variable | no disponible | no disponible |

La comparación numérica con alternativas no está disponible en la información proporcionada; los demás métodos de OpenSTL se entrenaron bajo el mismo protocolo y son los comparadores naturales.

## Limitaciones y advertencias

- Modelo de regresión determinista: no genera incertidumbre ni ensembles; una única predicción por entrada.
- Resolución muy baja (5.625 grados) y una sola variable (tcc): no sirve para predicción operativa real.
- Ventana fija 12 → 12: no admite contextos más largos ni pasos de tiempo arbitrarios sin reentrenar.
- Sesgos y errores sistemáticos heredados de ERA5 y del propio método ConvLSTM; no se documenta un análisis de sesgo.
- Riesgo de degradación rápida en predicciones más allá de las 12 horas; no hay evaluación multi-horizonte en la información disponible.
- Licencia Apache-2.0 para el código y los pesos, pero los datos de entrenamiento (ERA5, Copernicus) tienen sus propios términos que pueden restringir ciertos usos; conviene revisar la licencia de Copernicus.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; la autoría intelectual corresponde a CAIRI AI Lab y a los autores originales de ConvLSTM.
- Las métricas no han sido re-evaluadas por el autor del espejo: se copian de la documentación de OpenSTL.
- No apto para producción meteorológica, toma de decisiones críticas ni sustitución de modelos numéricos de predicción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_convlstm_cos_ep50
- Repositorio benchmark del mismo autor: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la información proporcionada
- ERA5 / Copernicus Climate Change Service: no disponible enlace directo en la información proporcionada
