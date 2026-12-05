# dronefreak/OpenSTL-weather_r_simvp_mlpmixer_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_mlpmixer_cos_ep50 es un checkpoint de prediccion espaciotemporal entrenado con la metodologia SimVP (Simplified Video Prediction) combinada con bloques MLP-Mixer, dentro del benchmark OpenSTL. Lo desarrolla el CAIRI AI Lab de la Westlake University y esta publicado como espejo no oficial en Hugging Face por el usuario dronefreak. No es un modelo de lenguaje: es un modelo de vision por computador especializado en pronostico meteorologico a partir de rejillas de datos.

El modelo resuelve una tarea concreta: dado un tensor de 12 fotogramas de humedad relativa (12 horas de observacion) en una rejilla de 32x64 celdas que cubre el globo a 5.625 grados de resolucion, predice los 12 fotogramas siguientes (12 horas). Trabaja sobre datos de reanalisis ERA5 regrillados del benchmark WeatherBench, por lo que es util en investigacion de nowcasting y como linea base reproducible en experimentos de prediccion climatica a corto plazo.

Con solo 11,10 millones de parametros y un coste de 5,92 GFLOPs por muestra, es un modelo muy ligero que alcanza 713 FPS en la configuracion reportada. Su relevancia actual es doble: por un lado sirve como referencia de bajo coste para comparar arquitecturas espaciotemporales, y por otro su empaquetado en safetensors con un loader listo para usar facilita la reproducibilidad, algo poco habitual en checkpoints de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloques MLP-Mixer (encoder-decoder convolucional con mezcladores espaciales y temporales) |
| Parametros totales | 11.100.257 (11,10 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 12 fotogramas x 1 canal x 32 x 64 |
| Tipos de cuantizacion | no disponible (checkpoint en precision original; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit a bit) y .pth original de PyTorch |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde por completo de mecanismos de atencion y de capas recurrentes. El modelo consta de un encoder convolucional que reduce la resolucion espacial de cada fotograma, un modulo de traduccion que modela la evolucion temporal entre fotogramas y un decoder convolucional que reconstruye la rejilla de salida. En esta variante, el nucleo temporal se implementa con bloques MLP-Mixer, que alternan mezclas a lo largo de la dimension espacial y de la dimension temporal mediante perceptrones multicapa, sin convoluciones ni atencion en esa etapa.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el conjunto WeatherBench, que contiene reanalisis ERA5 del Copernicus Climate Change Service regrillado a 5.625 grados. La tarea es la prediccion de humedad relativa a 12 horas vista. La model card no documenta el numero exacto de tokens ni la composicion detallada del dataset, ni indica si hubo ajuste fino con RLHF o DPO, algo que en este dominio no aplica. El checkpoint original procede del release `weather-5-625-weights` de OpenSTL y esta verificado como carga estricta y forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion espaciotemporal de campos meteorologicos bidimensionales: dado un tensor de 12 x 1 x 32 x 64, devuelve otro tensor de 12 x 1 x 32 x 64 con la evolucion prevista.
- Pronostico de humedad relativa a 12 horas vista sobre rejilla global de baja resolucion (5.625 grados).
- Modelado de dependencias temporales mediante mezcladores MLP, sin atencion ni recurrencia.
- Inferencia determinista y rapida: 713 FPS medidos en la configuracion de referencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision general: solo procesa el campo escalar para el que fue entrenado.
- No dispone de modo thinking, audio ni ninguna capacidad multimodal.

## Casos de uso

- Linea base en investigacion de prediccion climatica: sirve como referencia de bajo coste para comparar nuevas arquitecturas espaciotemporales en WeatherBench, ya que sus metricas (MSE 34,467, MAE 3,950, RMSE 5,871) estan publicadas y son reproducibles.
- Prototipado rapido de pipelines de nowcasting: al ocupar apenas 0,1 GB y ejecutarse a 713 FPS, permite iterar sobre preprocesado, regrillado y postprocesado sin invertir en GPU dedicada.
- Docencia y divulgacion: su tamano reducido y su arquitectura sin atencion lo hacen idoneo para explicar prediccion de video y modelos espaciotemporales en cursos practicos.
- Validacion de infraestructura de despliegue: util para probar integraciones de safetensors, carga estricta de checkpoints y forward en CPU antes de migrar a modelos mayores.
- Experimentos de downscaling o asimilacion: el checkpoint puede servir de inicializacion o de comparador en estudios que combinen modelos fisicos con aprendizaje automatico sobre ERA5.
- Benchmarking de hardware: con 5,92 GFLOPs por muestra y 713 FPS, es un candidato comodo para medir throughput de GPUs y CPUs en cargas de inferencia de vision.
- Generacion de animaciones de comparacion ground truth vs prediccion: el repositorio incluye un GIF de referencia que ilustra el comportamiento del modelo sobre la rejilla de humedad.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-evaluados por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 11,10 M | 5,92 G | 713 | 34,467 | 3,950 | 5,871 |

No se han publicado en la informacion disponible comparaciones numericas con otros checkpoints de OpenSTL sobre esta misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32; el checkpoint pesa aproximadamente 0,1 GB y el forward con batch 1 cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 o incluso iGPU son suficientes.
- Cabe en GPU de consumo: si, en practicamente todas las tarjetas de los ultimos diez anos, y tambien en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido; OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 713 FPS en la configuracion de referencia (aproximadamente 1,4 ms por muestra); el dato depende del hardware y no se especifica la GPU empleada en la medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MLP-Mixer (este) | 11,10 M | 12 x 1 x 32 x 64 | MSE 34,467; MAE 3,950; RMSE 5,871 | Apache-2.0 | Hugging Face, espejo no oficial |
| Otros checkpoints OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) | variable, no disponible | misma tarea WeatherBench | no disponible en esta ficha | Apache-2.0 | Release oficial de OpenSTL en GitHub |
| Modelos de prediccion meteorologica de gran escala (GraphCast, Pangu-Weather, FourCastNet) | cientos de millones a miles de millones | rejillas de alta resolucion | no comparable directamente | varian | publicaciones y repositorios propios |

La comparacion con modelos de gran escala no es directa: este checkpoint opera a 5.625 grados y 12 horas vista, mientras que GraphCast o Pangu-Weather trabajan a resoluciones mucho mas finas y horizontes mas largos. Dentro del ecosistema OpenSTL, la comparacion natural es con el resto de metodos del benchmark, cuyos resultados no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: no debe usarse para pronostico meteorologico real sin validacion adicional y sin comparacion con modelos fisicos o servicios oficiales.
- Resolucion muy baja: la rejilla de 5.625 grados (32 x 64 celdas) implica celdas de cientos de kilometros; no captura fenomenos locales.
- Horizonte corto: solo predice 12 horas vista; no esta disenado para pronosticos extendidos ni para clima a largo plazo.
- Entrenado unicamente para humedad relativa: no generaliza a temperatura, viento, presion ni otras variables sin reentrenamiento.
- Riesgo de deriva y suavizado: los modelos de prediccion de video tienden a producir salidas excesivamente suavizadas y a perder estructura fina en horizontes largos; no hay evaluacion de este aspecto en la informacion disponible.
- Sesgos inhererentes a los datos: los sesgos de ERA5 y del regrillado de WeatherBench se trasladan al modelo.
- Licencia del checkpoint Apache-2.0, pero los datos de entrenamiento (ERA5) tienen sus propios terminos de Copernicus, que pueden restringir algunos usos comerciales; conviene revisarlos antes de un despliegue productivo.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y las metricas no han sido re-evaluadas; la integridad se limita a la verificacion bit a bit del safetensors.
- Sin soporte de cuantizacion documentada ni de despliegue en runtimes de inferencia de lenguaje; requiere el codigo de OpenSTL v0.3.0 y `timm<=0.6.11`.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_mlpmixer_cos_ep50
- Repositorio del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper de WeatherBench (Rasp et al., JAMES 2020): no disponible como enlace directo en la informacion proporcionada
- Paper de MLP-Mixer: no disponible como enlace directo en la informacion proporcionada
