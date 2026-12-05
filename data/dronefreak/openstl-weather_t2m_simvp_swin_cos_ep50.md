# dronefreak/OpenSTL-weather_t2m_simvp_swin_cos_ep50

## Resumen

OpenSTL-weather_t2m_simvp_swin_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre WeatherBench para la variable temperatura a 2 metros (t2m). No es un modelo de lenguaje: es un modelo de vision por video que recibe 12 fotogramas de un campo meteorologico en rejilla de 32x64 (resolucion de 5.625 grados) y predice los 12 fotogramas siguientes, es decir, un horizonte de 12 horas a partir de 12 horas de observaciones.

El modelo combina la arquitectura SimVP (un codificador-decodificador convolucional con un traductor intermedio) con un bloque Swin Transformer como extractor de caracteristicas espacio-temporales. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), y este repositorio es un espejo no oficial publicado por el usuario dronefreak que convierte los pesos originales en `.pth` a safetensors con verificacion bit a bit.

Con 12,45 millones de parametros y solo 0,1 GB de repositorio, es un modelo muy ligero pensado para investigacion en nowcasting meteorologico y para reproducir resultados del benchmark, no para produccion operativa. Su relevancia actual es como pieza de referencia reproducible: permite cargar un baseline de OpenSTL en formato safetensors con un loader incluido y comparar metodologias de prediccion espacio-temporal sin depender de pesos en formato PyTorch clasico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloque Swin Transformer (codificador-decodificador convolucional + traductor Swin) |
| Parametros totales | 12.452.449 (12,42 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 12 pasos temporales |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); los datos ERA5 derivados tienen su propia licencia de Copernicus |
| Formato de pesos | safetensors, `.pth` (PyTorch) y log de entrenamiento |
| Entrada / salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 (T, C, H, W) |
| FLOPs | 6,88 G |
| FPS | 581 |
| Epocas de entrenamiento | 50, con schedule coseno |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de atencion global en el codificador y decodificador: usa capas convolucionales para extraer y reconstruir representaciones, y concentra la modelizacion temporal en un traductor intermedio. En esta variante el traductor incorpora un Swin Transformer, que aplica atencion por ventanas desplazadas para capturar dependencias espacio-temporales con coste cuadratico reducido respecto a atencion densa. La entrada es un tensor de 12 pasos, 1 canal y rejilla 32x64, y la salida replica la misma forma para los 12 pasos siguientes.

El entrenamiento se realizo durante 50 epocas con schedule coseno sobre WeatherBench, un benchmark de prediccion meteorologica construido a partir de reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni menciona fases de RLHF o DPO (no aplican a este tipo de modelo). La innovacion practica de este repositorio concreto es el empaquetado: un `config.json` con los hiperparametros registrados en el log, un script `openstl_hub.py` que reconstruye el modelo y hace carga estricta, y una verificacion de ida y vuelta bit a bit entre safetensors y el `.pth` original con OpenSTL v0.3.0.

## Capacidades

- Prediccion espacio-temporal de la temperatura a 2 metros sobre una rejilla global de 32x64 a 5.625 grados de resolucion.
- Pronostico determinista a 12 horas a partir de 12 horas de observaciones (12 → 12 pasos).
- Generacion de secuencias de video meteorologico con un solo canal fisico (t2m).
- Inferencia en CPU y GPU con un unico forward pass sin muestreo autoregresivo.
- Carga estricta de pesos verificada y reproduccion de metricas del benchmark (no re-evaluadas en este espejo).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No incluye modo thinking, vision general, audio ni ninguna capacidad multimodal fuera de la prediccion de campos en rejilla.

## Casos de uso

- Reproduccion de baselines en investigacion: cargar el checkpoint con `openstl_hub.py` y comparar SimVP+Swin contra otras variantes de OpenSTL sobre el mismo split de WeatherBench, gracias a la carga estricta y a los hiperparametros registrados en `config.json`.
- Nowcasting de temperatura a corto plazo: usar las 12 horas de observaciones para generar un pronostico de 12 horas en rejillas de baja resolucion, util como referencia rapida en estudios de downscaling o como entrada de modelos de correccion.
- Docencia y experimentacion: el tamano de 12,42 M de parametros y 0,1 GB permite ejecutar el modelo en portatiles y en CPU, lo que facilita practicas sobre prediccion espacio-temporal sin infraestructura dedicada.
- Benchmarking de infraestructura: con 581 FPS y 6,88 GFLOPs sirve para medir throughput de frameworks (PyTorch, TensorRT) y comparar el coste de distintas estrategias de batching en tareas de video prediction.
- Prototipado de pipelines meteorologicos: integrar la prediccion como etapa intermedia en un pipeline que combine reanalisis ERA5, remuestreo a rejilla y evaluacion de metricas MSE, MAE y RMSE.
- Validacion de tecnicas de compresion y despliegue: al ser un modelo pequeno y con pesos en safetensors, es un banco de pruebas para cuantizacion, pruning y exportacion a ONNX sin arriesgar recursos.
- Generacion de visualizaciones comparativas: producir GIFs de verdad frente a prediccion como el incluido en el repositorio para comunicar resultados de experimentos.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas, schedule coseno | 12,42 M | 6,88 G | 581 | 1,143 | 0,6735 | 1,069 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un batch de 1 (12,42 M de parametros y activaciones de 12 x 1 x 32 x 64); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para experimentos con batches grandes, cualquier GPU consumer reciente (RTX 3060 o superior) es suficiente; A100 o H100 solo aportan ventaja en throughput agregado.
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en iGPU y CPU.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0, `huggingface_hub` y `safetensors`; el repositorio no documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). Exportacion a ONNX o TensorRT es posible pero no esta documentada.
- Latencia y throughput: 581 FPS segun la documentacion de OpenSTL; la latencia por inferencia individual no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SimVP + Swin) | 12,42 M | 12 → 12 pasos, 32x64 | t2m WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otras variantes de OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) | no disponible en la informacion proporcionada | misma ventana y rejilla | misma tarea | Apache-2.0 | Repositorio OpenSTL en GitHub |
| Modelos operativos de prediccion meteorologica (p. ej. GraphCast, Pangu-Weather) | no disponible en la informacion proporcionada | no disponible | prediccion global multi-variable | no disponible | no disponible |

La comparacion con modelos operativos no se puede completar con los datos proporcionados; la referencia natural dentro de la misma familia es el resto de metodos del benchmark OpenSTL, cuyos pesos estan en el repositorio oficial.

## Limitaciones y advertencias

- Modelo especifico de una unica variable (t2m) y una unica resolucion (5.625 grados); no generaliza a otras variables, presiones o resoluciones sin reentrenamiento.
- Horizonte fijo de 12 horas y ventana fija de 12 horas; no admite contextos mas largos ni pronosticos extendidos de forma nativa.
- Error no despreciable: RMSE de 1,069 y MAE de 0,6735 en la configuracion reportada; no es apto para uso operativo sin correccion.
- Riesgo de deriva acumulada si se usa de forma autoregresiva encadenando predicciones, aunque el diseno no sea autoregresivo.
- El espejo es no oficial y no esta respaldado por los autores de OpenSTL; las metricas no se han re-evaluado, solo se ha verificado la carga estricta y la equivalencia bit a bit de los pesos.
- La licencia Apache-2.0 cubre los pesos y el codigo, pero los datos ERA5 derivados de Copernicus tienen sus propios terminos que pueden restringir ciertos usos; conviene revisarlos antes de un uso comercial.
- No hay informacion sobre sesgos, robustez fuera de la distribucion de ERA5 ni comportamiento en regimenes climaticos extremos.
- No dispone de garantias de soporte ni mantenimiento por parte del autor del espejo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_swin_cos_ep50
- Repositorio agregado del benchmark: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
