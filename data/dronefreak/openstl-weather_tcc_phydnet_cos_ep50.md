# dronefreak/OpenSTL-weather_tcc_phydnet_cos_ep50

## Resumen

OpenSTL-weather_tcc_phydnet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo PhyDNet dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado aqui como espejo no oficial por el usuario dronefreak. No es un modelo de lenguaje: es un modelo de vision por computador especializado en pronostico meteorologico a corto plazo, concretamente en la prediccion de cobertura nubosa total (total cloud cover, tcc) sobre la rejilla de 5.625 grados de WeatherBench, con horizontes de 12 horas de entrada y 12 horas de salida.

El modelo resuelve la tarea de forecasting de video meteorologico: recibe una secuencia de 12 mapas de nubosidad de 32x64 pixeles y predice los 12 mapas siguientes. Con solo 3,09 millones de parametros (5.830.763 segun el recuento real de safetensors, que incluye buffers y parametros auxiliares), es un modelo extremadamente ligero pensado como referencia academica dentro del benchmark OpenSTL, no como sistema operativo de produccion.

Su relevancia actual es doble: por un lado sirve como linea base reproducible para investigacion en prediccion espacio-temporal y modelos fisicamente informados; por otro, su publicacion como safetensors con un loader verificado facilita la integracion en pipelines de PyTorch sin depender del formato .pth original. La arquitectura es una red neuronal convolucional recurrente (PhyDNet) con descomposicion en dinamica fisica y residual, no un transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (CNN recurrente con celda de dinamica fisica y rama residual) |
| Parametros totales | 5.830.763 (safetensors); 3,09 M reportados en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 12 frames de 1x32x64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

PhyDNet es una red recurrente convolucional que separa la dinamica de la secuencia en dos componentes: una celda de dinamica fisica (PhyCell) que modela la evolucion latente mediante un operador de convolucion fisicamente inspirado, y una rama residual convolucional (ConvLSTM) que captura las desviaciones no modeladas por la fisica. La salida combina ambas ramas para reconstruir el siguiente frame, y el proceso se aplica de forma autorregresiva durante los 12 pasos de prediccion. La entrada tiene forma 12 x 1 x 32 x 64 (12 frames, 1 canal, 32x64 pixeles) y la salida 12 x 1 x 32 x 64.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el dataset WeatherBench 5.625 grados (Rasp et al., JAMES 2020), que es ERA5 reanalisis regrillado del Copernicus Climate Change Service. La variable objetivo es la cobertura nubosa total. No se reporta en la informacion disponible el numero exacto de tokens ni la composicion detallada del split de entrenamiento; el checkpoint procede del release oficial weather-5-625-weights de OpenSTL y se ha verificado un round-trip bit-exacto a safetensors, carga estricta y forward en CPU con OpenSTL v0.3.0. No hay RLHF ni DPO: es un modelo de regresion entrenado con perdida MSE.

## Capacidades

- Prediccion espacio-temporal de cobertura nubosa total a 5.625 grados de resolucion, con horizonte de 12 horas a partir de 12 horas de observaciones.
- Forecasting autorregresivo de secuencias de video meteorologico (12 frames de entrada, 12 de salida).
- Modelado de dinamicas fisicas latentes mediante la celda PhyCell, que aporta sesgo inductivo fisico frente a ConvLSTM puros.
- Inferencia en CPU y GPU sin dependencias de kernels personalizados; el loader openstl_hub.py reconstruye el modelo desde el log y hace carga estricta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente numerico de vision.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Linea base academica en investigacion de prediccion espacio-temporal: util para comparar nuevos metodos (SimVP, PredRNN, ConvLSTM) contra un resultado reproducible con MSE 0.09913 en WeatherBench tcc 5.625 grados, usando el mismo split y metrica.
- Prototipado rapido de pipelines meteorologicos: al ser un modelo de 3,09 M de parametros con forward en CPU verificado, permite montar un servicio de demostracion de forecasting de nubosidad sin GPU dedicada.
- Validacion de infraestructura de despliegue: sirve como caso de prueba ligero para verificar carga de safetensors, versionado de checkpoints y reproducibilidad en entornos CI antes de escalar a modelos mayores.
- Educacion y divulgacion: el GIF comparativo ground truth vs prediccion y la simplicidad del modelo lo hacen adecuado para explicar forecasting autorregresivo y modelos fisicamente informados en cursos de deep learning.
- Benchmarking de hardware: con 36,8 GFLOPs y 172 FPS reportados, permite medir throughput y latencia de frameworks de inferencia (PyTorch nativo, ONNX) en distintas GPUs con una carga realista y reproducible.
- Investigacion en modelado climatico regional: como componente de un ensemble o como punto de partida para fine-tuning sobre variables ERA5 adicionales (temperatura, viento) en rejillas de baja resolucion.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 3,09 M | 36,8 G | 172 | 0,09913 | 0,22614 | 0,31485 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos (SimVP, PredRNN, ConvLSTM) para esta misma variable y resolucion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 3,09 M de parametros y entradas de 12 x 1 x 32 x 64, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. Funciona tambien en CPU.
- Cabe en GPU consumer: si, en practicamente todas las NVIDIA/AMD modernas e incluso en iGPU.
- Opciones de despliegue: PyTorch nativo con el loader openstl_hub.py, exportacion a ONNX o TorchScript; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision).
- Latencia y throughput: 172 FPS reportados en la documentacion de OpenSTL (hardware no especificado); en CPU el forward es del orden de decenas de milisegundos por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | MSE (WeatherBench tcc 5.625) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyDNet (este checkpoint) | 3,09 M | 12 frames 1x32x64 | 0,09913 | Apache-2.0 | Hugging Face (espejo) |
| SimVP | no disponible en la informacion | 12 frames 1x32x64 | no disponible | Apache-2.0 (OpenSTL) | OpenSTL |
| PredRNN | no disponible en la informacion | 12 frames 1x32x64 | no disponible | Apache-2.0 (OpenSTL) | OpenSTL |
| ConvLSTM | no disponible en la informacion | 12 frames 1x32x64 | no disponible | Apache-2.0 (OpenSTL) | OpenSTL |

Los tres alternativos forman parte del mismo benchmark OpenSTL y comparten tarea, split y metrica, pero no se dispone en la informacion proporcionada de sus cifras concretas para esta variable, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: la resolucion de 5.625 grados es muy gruesa y el horizonte de 12 horas es corto; no sustituye a sistemas de pronostico numerico como IFS o GFS.
- Solo predice cobertura nubosa total; no es un modelo multimodal ni generalista y no puede adaptarse a otras variables sin reentrenamiento.
- Riesgo de acumulacion de error en la prediccion autorregresiva: los 12 pasos se generan en cascada, por lo que los errores crecen con el horizonte.
- Sesgos inherites al reanalisis ERA5 y al periodo de entrenamiento de WeatherBench; el modelo puede no generalizar a regimenes climaticos no representados.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos ERA5 derivados tienen su propia licencia de Copernicus que puede restringir ciertos usos comerciales; verificar antes de desplegar en produccion.
- No es un espejo oficial: el autor declara no estar afiliado a OpenSTL; para citas academicas deben citarse Tan et al. (2023) y el paper original de PhyDNet.
- Sin cuantizaciones publicadas (GGUF, AWQ) ni soporte en frameworks de serving de LLM; la integracion requiere PyTorch y la version concreta de OpenSTL (v0.3.0) y timm <= 0.6.11.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_phydnet_cos_ep50
- Repositorio benchmark OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Paper original de PhyDNet: no disponible enlace directo en la informacion proporcionada
