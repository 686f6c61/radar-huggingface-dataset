# dronefreak/OpenSTL-weather_tcc_simvp_uniformer_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_uniformer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) y publicado como espejo no oficial en Hugging Face por el usuario dronefreak. No es un modelo de lenguaje: es una red convolucional híbrida SimVP + UniFormer de 12,03 millones de parametros que predice la cobertura nubosa total (total cloud cover, TCC) a partir de mapas de reanálisis ERA5 regrillados a 5.625° de resolucion.

El modelo resuelve una tarea concreta de nowcasting meteorologico: dado un tensor de 12 fotogramas horarios de entrada de forma 12 × 1 × 32 × 64 (12 horas pasadas, un canal, rejilla 32 × 64), genera los 12 fotogramas siguientes con la misma forma, es decir, un pronostico de 12 horas de evolucion de la nubosidad. Forma parte del benchmark WeatherBench y se distribuye con licencia Apache-2.0, pesos en safetensors y script de carga (`openstl_hub.py`) compatible con OpenSTL v0.3.0.

Su relevancia es acotada pero clara para quien trabaja en prediccion espacio-temporal: es un baseline reproducible, ligero (7,45 GFLOPs, 465 FPS segun la documentacion de OpenSTL) y facil de ejecutar en CPU, util para comparar arquitecturas de video-prediction aplicadas a datos climaticos. No debe confundirse con un modelo fundacional meteorologico (tipo GraphCast, Pangu-Weather o FourCastNet): es un experimento de benchmark de vision por computador sobre ERA5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + UniFormer (CNN espacio-temporal con atencion UniFormer) |
| Parametros totales | 12.031.265 (12,03 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 pasos temporales (12 h) |
| Tipos de cuantizacion | no disponible (pesos entrenados en precision original; sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch nativo (`.pth`) |
| Entrada / salida | 12 × 1 × 32 × 64 → 12 × 1 × 32 × 64 (12 h → 12 h) |
| FLOPs | 7,45 G |
| FPS | 465 (segun docs de OpenSTL) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puramente convolucional que aprende la dinamica temporal mediante un encoder, un traductor y un decoder, sin recurrencia explicita. En esta variante el bloque de traduccion incorpora UniFormer, un mecanismo que combina convoluciones locales con atencion global en un mismo bloque para modelar dependencias espacio-temporales a varias escalas. El resultado es una red de 12,03 M de parametros y 7,45 GFLOPs que opera sobre tensores de 12 × 1 × 32 × 64.

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno, sobre WeatherBench (Rasp et al., JAMES 2020), un dataset de reanálisis ERA5 del Copernicus Climate Change Service regrillado a 5.625°. La tarea es la prediccion de cobertura nubosa total (TCC). No se documenta en la informacion disponible el numero exacto de tokens/muestras, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). El checkpoint es un espejo bit-identico del `.pth` del release `weather-5-625-weights` de OpenSTL, con verificacion de carga estricta y forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion espacio-temporal de series de mapas 2D: dado un historico de 12 fotogramas horarios de una variable escalar sobre rejilla, genera los 12 siguientes.
- Pronostico deterministico de cobertura nubosa total (TCC) a 5.625° de resolucion sobre la rejilla WeatherBench.
- Inferencia en CPU: el forward pass esta verificado en CPU con OpenSTL v0.3.0, lo que facilita su uso en entornos sin GPU.
- Integracion con el ecosistema OpenSTL: el loader `openstl_hub.py` reconstruye el modelo desde el log de hiperparametros y hace carga estricta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No soporta vision general ni audio: su dominio es exclusivamente la prediccion de una variable meteorologica sobre una rejilla fija.

## Casos de uso

- Baseline de investigacion en prediccion espacio-temporal: sirve como referencia reproducible para comparar nuevas arquitecturas (ConvLSTM, PredRNN, SwinLSTM, etc.) sobre WeatherBench con la misma ventana 12→12 y la misma metrica (MSE/MAE/RMSE).
- Nowcasting de nubosidad a corto plazo: integrado en un pipeline que consuma mapas ERA5 regrillados a 5.625°, produce pronosticos de 12 h de TCC utiles para estudios de radiacion solar o validacion de modelos climaticos de baja resolucion.
- Prototipado rapido en CPU: al ejecutarse en CPU con 7,45 GFLOPs y 465 FPS, permite iterar sobre preprocesado, metricas y visualizacion sin depender de GPU.
- Docencia y formacion: ejemplo autocontenido de SimVP + UniFormer con pesos, config y loader, adecuado para explicar video-prediction y forecasting climatico en cursos de deep learning.
- Validacion de pipelines de datos ERA5/WeatherBench: el checkpoint permite comprobar que el regrillado, la normalizacion y la forma del tensor (12 × 1 × 32 × 64) son correctos antes de entrenar modelos propios.
- Generacion de visualizaciones comparativas ground truth vs prediccion: el GIF incluido y la salida del modelo facilitan material para informes tecnicos y publicaciones sobre nowcasting de nubosidad.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint (50 epocas), no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 12,02 M | 7,45 G | 465 | 0,04680 | 0,14777 | 0,21634 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos (ConvLSTM, PredRNN, etc.) para esta variable y resolucion concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,03 M de parametros y entradas de 12 × 1 × 32 × 64, el modelo ocupa del orden de decenas de MB en FP32 y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) ejecutara la inferencia sin cuello de botella.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales e incluso en iGPU y CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 465 FPS reportados en la documentacion de OpenSTL; la latencia real dependera del hardware y del tamano de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + UniFormer (este) | 12,03 M | 12 → 12 h, rejilla 32 × 64 | TCC WeatherBench 5.625° | Apache-2.0 | Hugging Face (espejo) + release OpenSTL |
| Otros checkpoints OpenSTL WeatherBench | variable (p. ej. SimVP, ConvLSTM, PredRNN) | 12 → 12 h | distintas variables WeatherBench | Apache-2.0 | release `weather-5-625-weights` |
| Modelos fundacionales meteorologicos (GraphCast, Pangu-Weather, FourCastNet) | cientos de M a miles de M | multiples variables, resolucion mayor | pronostico global multi-variable | variable (a menudo no comercial) | pesos publicados con condiciones propias |

No se dispone en la informacion proporcionada de una comparativa numerica directa con alternativas sobre la misma variable y resolucion.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: solo predice cobertura nubosa total sobre una rejilla fija 32 × 64 a 5.625°; no es extrapolable a otras variables, resoluciones ni regiones sin reentrenamiento.
- Ventana fija de 12 horas de entrada y 12 de salida; no admite contextos variables.
- Es un espejo no oficial: los autores de OpenSTL no lo respaldan; las metricas no han sido re-evaluadas por el publicador del espejo.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir determinados usos aunque los pesos sean Apache-2.0.
- Riesgo de error acumulado en pronosticos a 12 h: como todo modelo deterministico de prediccion, la incertidumbre crece con el horizonte; no se reportan intervalos de confianza ni ensembles.
- Sin soporte documentado de cuantizacion ni de despliegue en runtimes de inferencia de LLM; requiere el codigo de OpenSTL y `timm<=0.6.11`.
- No aplica a tareas de lenguaje, codigo, vision general ni agentes; cualquier uso en esos dominios seria inadecuado.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo con ERA5, hereda los sesgos del reanálisis y de la regrillacion a 5.625°.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_uniformer_cos_ep50
- Repo benchmark del mismo autor: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): https://doi.org/10.1029/2019MS002032
