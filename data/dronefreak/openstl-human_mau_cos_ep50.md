# dronefreak/OpenSTL-human_mau_cos_ep50

## Resumen

OpenSTL-human_mau_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el conjunto de datos Human3.6M, publicado como espejo no oficial por el usuario dronefreak a partir de los pesos oficiales del proyecto OpenSTL (CAIRI AI Lab, Westlake University). Implementa el metodo MAU (Motion-Aware Unit), un modulo de atencion espacio-temporal disenado para predecir fotogramas futuros a partir de fotogramas observados en secuencias de video de movimiento humano. El modelo no es un modelo de lenguaje: es un modelo de vision por computador para video-prediction y spatiotemporal-forecasting.

El checkpoint consume 4 fotogramas RGB de 256x256 y produce 4 fotogramas futuros de la misma resolucion, con 20,21 millones de parametros y 105 GFLOPs por inferencia. Se entreno durante 50 epocas con un schedule coseno y se distribuye con licencia Apache-2.0, aunque los datos de entrenamiento (Human3.6M) tienen su propia licencia academica que puede restringir ciertos usos.

Su relevancia actual es la de servir como referencia reproducible y facil de cargar (safetensors con carga estricta verificada) para el benchmark OpenSTL, publicado en NeurIPS 2023 Datasets and Benchmarks Track, y como linea base para tareas de forecasting de movimiento humano en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Motion-Aware Unit), modulo de atencion espacio-temporal sobre backbone convolucional/recurrente de OpenSTL |
| Parametros totales | 20.212.504 (20,21 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 4 fotogramas (4 x 3 x 256 x 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento Human3.6M con licencia academica propia |
| Formato de pesos | safetensors (principal) y .pth (original, sin cambios) |

## Arquitectura y entrenamiento

El modelo implementa MAU, un modulo de atencion que combina informacion espacial y temporal para modelar la dinamica de secuencias de video. OpenSTL lo presenta como reimplementacion de un metodo de otro grupo dentro de su framework de benchmarking espacio-temporal; la entrada es un tensor de 4 fotogramas RGB de 256x256 y la salida son 4 fotogramas predichos de la misma forma. El checkpoint reporta 105 GFLOPs y 6 FPS en la configuracion evaluada.

El entrenamiento se realizo sobre Human3.6M (Ionescu et al., TPAMI 2014) durante 50 epocas con schedule coseno. No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni el uso de RLHF/DPO (no aplica a un modelo de vision). El espejo incluye `config.json` con los hiperparametros registrados en el log original, `openstl_hub.py` como cargador y verificacion de round-trip bit-exacto con OpenSTL v0.3.0; las metricas no fueron re-evaluadas.

## Capacidades

- Prediccion de video: genera 4 fotogramas futuros a partir de 4 fotogramas observados (4 a 4 frames) a 256x256.
- Forecasting espacio-temporal de movimiento humano sobre secuencias de Human3.6M.
- Reconstruccion de dinamica a corto plazo (horizonte de 4 fotogramas).
- Carga estricta verificada en CPU con OpenSTL v0.3.0.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no es un modelo de lenguaje).
- Sin modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Linea base en investigacion de video-prediction: usar el checkpoint como referencia MAU para comparar nuevos metodos espacio-temporales sobre Human3.6M con las mismas metricas (MSE, MAE, SSIM, PSNR, LPIPS).
- Reproduccion de resultados del benchmark OpenSTL: cargar el modelo con `openstl_hub.py` y ejecutar inferencia sobre el split estandar para validar pipelines.
- Prediccion de pose/movimiento humano a corto plazo: alimentar 4 fotogramas de una secuencia de movimiento y obtener los 4 siguientes para tareas de anticipacion en laboratorio.
- Desarrollo de sistemas de animacion o sintesis de movimiento: usar las predicciones como inicializacion para interpolacion o generacion de trayectorias de video.
- Evaluacion de tecnicas de compresion o cuantizacion en modelos de vision pequenos: con 20,21 M de parametros y 0,2 GB de repo es un banco de pruebas ligero.
- Docencia y prototipado: ejemplo minimo y reproducible de pipeline de forecasting espacio-temporal con PyTorch y safetensors.
- Integracion en pipelines de investigacion de robotica o captura de movimiento que necesiten anticipar fotogramas a muy corto plazo (con validacion previa).

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epoch | 20,2 M | 105,0 | 6 | 127,3 | 1577,0 | 0,9812 | 33,33 | 0,03561 |

No se han publicado resultados de benchmarks adicionales (comparativas con otros metodos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 20,21 M de parametros y entradas de 4 x 3 x 256 x 256, cabe holgadamente en cualquier GPU consumer (menos de 1 GB en precision FP32 para los pesos, mas activaciones).
- GPU recomendadas: cualquier GPU moderna; para throughput maximo, A100/H100 no son necesarias, una RTX 4090 o incluso una GPU integrada puede ejecutar inferencia.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, `openstl_hub.py`, `timm<=0.6.11`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 6 FPS reportados en la configuracion evaluada; la latencia exacta depende del hardware y no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-human_mau_cos_ep50 (este) | 20,21 M | 4 x 3 x 256 x 256 | MSE 127,3; SSIM 0,9812; PSNR 33,33 | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros metodos de OpenSTL sobre Human3.6M (p. ej. SimVP, PredRNN, ConvLSTM) | no disponible en la informacion | 4 a 4 frames, 256x256 | no disponible en la informacion | Apache-2.0 (framework) | Repositorio OpenSTL y release `human-weights` |

No se dispone de datos numericos de modelos alternativos en la informacion proporcionada; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no razona y no responde a prompts; cualquier uso fuera de video-prediction es inadecuado.
- Horizonte muy corto: solo predice 4 fotogramas; no sirve para forecasting de largo plazo.
- Dominio restringido: entrenado sobre Human3.6M (movimiento humano en laboratorio); el rendimiento fuera de ese dominio no esta caracterizado.
- Datos de entrenamiento con licencia academica: Human3.6M se distribuye bajo sus propios terminos tras registro y puede restringir usos comerciales; verificar antes de desplegar.
- Espejo no oficial: no afiliado ni respaldado por los autores de OpenSTL; las metricas no fueron re-evaluadas.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las predicciones pueden divergir de la realidad en secuencias complejas o fuera de distribucion.
- Sin sesgos documentados en la informacion disponible; al tratarse de un dataset de captura de movimiento, pueden existir sesgos de demografia y escenario propios de Human3.6M.
- Sin soporte de cuantizacion documentado ni herramientas de despliegue estandar (vLLM, TGI, etc.).
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_mau_cos_ep50
- Repositorio benchmark Human3.6M: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `human-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
