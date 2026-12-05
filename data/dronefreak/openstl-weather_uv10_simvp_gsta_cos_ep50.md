# dronefreak/OpenSTL-weather_uv10_simvp_gsta_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_gsta_cos_ep50 es un checkpoint de prediccion espacio-temporal para la componente u/v del viento a 10 metros sobre la superficie, entrenado sobre el benchmark WeatherBench con resolucion de 5.625 grados. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del proyecto OpenSTL, un benchmark integral de aprendizaje predictivo espacio-temporal presentado en NeurIPS 2023 (Datasets and Benchmarks Track). El repositorio de Hugging Face es un espejo no oficial del peso original publicado en el release `weather-5-625-weights` del repositorio de GitHub de OpenSTL.

El modelo combina la arquitectura SimVP (SimVP: Simpler yet Better Video Prediction) con el modulo de atencion espacial y temporal gSTA (gated Spatio-Temporal Attention). SimVP es un modelo convolucional puro de prediccion de video que evita recurrencias y mecanismos de atencion complejos, mientras que gSTA anade un bloque de atencion con compuertas para capturar dependencias espacio-temporales de largo alcance. El checkpoint tiene 12,76 millones de parametros y opera sobre tensores de entrada de forma 12 x 2 x 32 x 64 (12 pasos temporales, 2 canales, 32 de latitud y 64 de longitud) y produce la misma forma como salida, es decir, predice 12 horas futuras a partir de 12 horas de observaciones.

Es relevante porque ofrece un punto de referencia reproducible y ligero para tareas de nowcasting meteorologico y prediccion espacio-temporal, con licencia Apache-2.0 y pesos en safetensors listos para cargar. Su tamano reducido permite ejecutarlo en CPU o en GPU de consumo, lo que lo hace util para prototipado, docencia e investigacion comparativa frente a modelos mas pesados como FourCastNet o Pangu-Weather.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + gSTA (red convolucional espacio-temporal con atencion con compuertas) |
| Parametros totales | 12.767.330 (12,76 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de 12 pasos temporales de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo numerico de prediccion meteorologica, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |
| FLOPs | 7,02 G |
| Resolucion espacial | 5.625 grados (rejilla 32 x 64) |
| Canales | 2 (componente u y v del viento a 10 m) |
| Pasos de entrada / salida | 12 -> 12 (horas) |
| FPS | 498 |
| Epocas de entrenamiento | 50, con scheduler coseno |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SimVP, un encoder-decoder convolucional que procesa la secuencia de entrada mediante capas de convolucion espacio-temporal y genera la secuencia futura de forma directa, sin bucles autoregresivos. Sobre esta base se incorpora el modulo gSTA, un bloque de atencion espacio-temporal con compuertas que modela interacciones de largo alcance entre posiciones espaciales y pasos temporales, mejorando la capacidad de capturar patrones de circulacion atmosferica. El resultado es un modelo de 12,76 M de parametros con 7,02 GFLOPs por inferencia.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset de reanalisis ERA5 del Copernicus Climate Change Service remuestreado a 5.625 grados. Se entrenaron 50 epocas con un scheduler de tasa de aprendizaje coseno. No se especifica en la informacion disponible el numero exacto de tokens o muestras, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; la innovacion principal es la propia combinacion SimVP + gSTA frente a alternativas recurrentes o basadas en transformers puros.

## Capacidades

- Prediccion espacio-temporal de la componente u/v del viento a 10 metros sobre la superficie, con horizonte de 12 horas a partir de 12 horas de observaciones.
- Generacion de secuencias futuras en una sola pasada (prediccion directa, no autoregresiva).
- Manejo de rejillas latitud-longitud de 32 x 64 a resolucion de 5.625 grados.
- Inferencia rapida (498 FPS reportados) gracias a su tamano reducido y arquitectura convolucional.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.
- Salida numerica en forma de tensor (1, 12, 2, 32, 64) con valores normalizados en el rango [0, 1] segun la convencion del dataset.

## Casos de uso

- Nowcasting de viento a corto plazo: el modelo predice las componentes u y v del viento a 10 m para las 12 horas siguientes a partir de las 12 horas previas, util para sistemas de alerta temprana en parques eolicos y operaciones maritimas.
- Evaluacion comparativa de arquitecturas espacio-temporales: sirve como linea base ligera frente a modelos como ConvLSTM, PredRNN o FourCastNet en experimentos academicos sobre WeatherBench.
- Prototipado en entornos con recursos limitados: sus 12,76 M de parametros permiten ejecutarlo en CPU o en una GPU de consumo, lo que facilita pruebas rapidas sin infraestructura dedicada.
- Docencia e investigacion en prediccion espacio-temporal: el checkpoint y el loader `openstl_hub.py` permiten reproducir el flujo de inferencia en pocas lineas, ideal para cursos de deep learning aplicado a ciencias del clima.
- Generacion de datos sinteticos de viento para aumento de datasets: las predicciones pueden usarse como secuencias adicionales en pipelines de entrenamiento de modelos meteorologicos mas grandes.
- Integracion en pipelines de investigacion sobre energia renovable: estimacion de la produccion eolica a partir de la prediccion de viento a 10 m en horizontes de 12 horas.
- Benchmarking de hardware y frameworks: por su bajo coste computacional, es util para medir throughput y latencia de frameworks de inferencia (PyTorch, ONNX Runtime) en tareas de prediccion espacio-temporal.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-evaluados por el autor del espejo):

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,76 M | 7,02 G | 498 | 1,5069 | 0,8142 | 1,2276 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos (ConvLSTM, PredRNN, PhyDNet, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (12,76 M de parametros, aproximadamente 51 MB de pesos, mas activaciones de la rejilla 32 x 64). Cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona igualmente en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido en el repo; exportacion a ONNX o TorchScript posible aunque no documentada. No hay soporte directo en vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: 498 FPS reportados en la documentacion de OpenSTL, lo que equivale a unos 2 ms por inferencia en el hardware de referencia (no especificado). En CPU la latencia sera mayor pero probablemente por debajo de decenas de milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / contexto | MSE (WeatherBench 5.625) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + gSTA (este) | 12,76 M | 5.625 grados, 12 -> 12 h | 1,5069 | Apache-2.0 | Hugging Face (espejo) y GitHub OpenSTL |
| OpenSTL SimVP (sin gSTA) | no disponible en esta ficha | 5.625 grados, 12 -> 12 h | no disponible | Apache-2.0 | GitHub OpenSTL |
| ConvLSTM (linea base WeatherBench) | no disponible en esta ficha | 5.625 grados, 12 -> 12 h | no disponible | variable | Multiples implementaciones |
| FourCastNet | cientos de millones | 0.25 grados, multiples variables | no comparable directamente | no disponible | NVIDIA |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los datos de otros metodos requeririan consultar el paper de OpenSTL o el benchmark WeatherBench original.

## Limitaciones y advertencias

- Modelo especializado en una unica variable (viento u/v a 10 m) y una unica resolucion (5.625 grados); no predice temperatura, presion ni precipitacion.
- Horizonte limitado a 12 horas; no esta disenado para prediccion a medio o largo plazo.
- Entrenado solo con 50 epocas, lo que puede limitar la calidad frente a checkpoints con entrenamiento mas prolongado.
- Riesgo de deriva y acumulacion de error en predicciones encadenadas si se usa de forma autoregresiva (no es su modo nativo).
- Sesgos inhererentes a los datos ERA5 y a la region cubierta por WeatherBench; el rendimiento puede degradarse en zonas con escasa cobertura de observaciones o en eventos extremos poco representados.
- El repositorio es un espejo no oficial: el autor declara no estar afiliado a OpenSTL y no haber re-evaluado las metricas. La integridad se verifico con SHA-256 y carga estricta, pero la responsabilidad del peso original recae en los autores de OpenSTL.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos derivados. Verificar antes de uso comercial.
- No apto para produccion critica sin validacion adicional: no hay garantias de calibracion ni de robustez en dominios fuera de la distribucion de entrenamiento.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones ni herramientas, y no debe evaluarse con benchmarks de NLP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_gsta_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL (GitHub): https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Paper SimVP (referencia de arquitectura): no disponible en la informacion proporcionada
- Paper gSTA (referencia de arquitectura): no disponible en la informacion proporcionada
- Dataset WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
