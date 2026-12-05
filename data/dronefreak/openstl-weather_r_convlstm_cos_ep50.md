# dronefreak/OpenSTL-weather_r_convlstm_cos_ep50

## Resumen

OpenSTL-weather_r_convlstm_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con la metodologia ConvLSTM dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea concreta de nowcasting meteorologico: predecir 12 horas futuras de humedad relativa a partir de 12 horas de observaciones, sobre una rejilla global de baja resolucion de 5.625 grados (32 x 64 celdas). No es un modelo de lenguaje ni un transformer generativo, sino una red convolucional recurrente aplicada a series temporales de campos fisicos.

El checkpoint contiene 14,93 millones de parametros y se distribuye como espejo no oficial del peso original `weather_r_convlstm_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio OpenSTL, convertido a safetensors de forma bit-exacta. Su relevancia es la de un artefacto de referencia reproducible para comparar metodos de prediccion espacio-temporal en WeatherBench, con licencia Apache-2.0 y un coste computacional muy bajo (136 GFLOPs por muestra).

La ventana de entrada y salida es fija: 12 fotogramas de entrada de 1 canal a 32 x 64 y 12 fotogramas de salida con la misma forma. El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno. El modelo esta pensado para investigacion y evaluacion de baselines, no para operativa meteorologica de alta resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (red convolucional recurrente espacio-temporal) |
| Parametros totales | 14.928.384 (14,93 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12 pasos temporales de entrada (12 horas), salida fija de 12 pasos |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de campos fisicos, no linguistico) |
| Licencia | Apache-2.0 (pesos); datos ERA5/WeatherBench con licencia propia de Copernicus |
| Formato de pesos | safetensors (principal) y .pth original de PyTorch |
| Resolucion espacial | rejilla global 5.625 grados, 32 x 64 celdas |
| Canales | 1 (humedad relativa) |
| Forma de entrada | 12 x 1 x 32 x 64 |
| Forma de salida | 12 x 1 x 32 x 64 |
| FLOPs por muestra | 136 G |
| FPS medido | 46 |
| Epocas de entrenamiento | 50, schedule coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

ConvLSTM combina convoluciones 2D con celdas LSTM para modelar dependencias tanto espaciales como temporales. Cada celda recurrente sustituye las multiplicaciones matriciales densas de un LSTM clasico por convoluciones, de modo que el estado oculto mantiene la estructura espacial de la rejilla. El modelo procesa secuencialmente los 12 fotogramas de entrada y genera los 12 fotogramas de salida, manteniendo un estado oculto de dimension espacial reducida respecto a la entrada.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset de reanalisis ERA5 remuestreado a resoluciones de 1.40625, 2.8125 y 5.625 grados. Esta variante usa la resolucion mas gruesa (5.625 grados) y la variable humedad relativa. Se entrenaron 50 epocas con un schedule de learning rate coseno. No se documenta en la informacion disponible el numero exacto de tokens o muestras de entrenamiento, ni el uso de tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica principal es la propia formulacion ConvLSTM, reimplementada por OpenSTL a partir del trabajo original de otro grupo.

El checkpoint es un espejo no oficial: el peso original y el log de entrenamiento provienen del release `weather-5-625-weights` de OpenSTL. El autor del espejo verifico la conversion a safetensors como bit-exacta, la carga estricta y un forward pass en CPU con OpenSTL v0.3.0, pero no re-evaluo las metricas.

## Capacidades

- Prediccion espacio-temporal de humedad relativa: dado un tensor de 12 x 1 x 32 x 64 con observaciones normalizadas en [0, 1], genera los 12 fotogramas siguientes.
- Nowcasting a corto plazo (12 horas) sobre rejilla global de baja resolucion.
- Modelado de dependencias temporales mediante estado recurrente y de dependencias espaciales mediante convoluciones.
- Inferencia en CPU y GPU con un coste de 136 GFLOPs por muestra y 46 FPS medidos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del campo fisico para el que fue entrenado.
- Capacidad de servir como baseline reproducible en experimentos de prediccion espacio-temporal.

## Casos de uso

- Evaluacion de baselines en investigacion: sirve como referencia ConvLSTM contra la que comparar metodos mas recientes (SimVP, PredRNN, SwinLSTM) sobre WeatherBench a 5.625 grados, usando las mismas formas de entrada y salida.
- Prototipado de pipelines de nowcasting: permite montar rapidamente un flujo de prediccion de humedad relativa a 12 horas con un modelo de 15 M de parametros y bajo coste de inferencia, antes de escalar a modelos mayores.
- Docencia y formacion: su tamano reducido (0,1 GB) y su naturaleza convolucional recurrente lo hacen adecuado para explicar prediccion espacio-temporal y entrenar sobre datos ERA5 sin grandes recursos.
- Pruebas de integracion de infraestructura: util para validar entornos de inferencia PyTorch, carga de safetensors y despliegue en CPU en pipelines de CI sin depender de GPUs.
- Generacion de visualizaciones comparativas: el GIF incluido y las predicciones permiten producir comparaciones ground truth vs prediccion para comunicacion cientifica.
- Experimentos de transferencia y fine-tuning: al ser un checkpoint pequeno con licencia Apache-2.0, sirve como inicializacion para tareas de prediccion espacio-temporal con otras variables o resoluciones similares.
- Analisis de sensibilidad a la resolucion: comparar su comportamiento a 5.625 grados frente a variantes a 2.8125 o 1.40625 grados del mismo benchmark.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 14,98 M | 136 G | 46 | 35,146 | 4,012 | 5,928 |

No se han publicado en la informacion disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo. Las metricas corresponden a la tarea de prediccion de humedad relativa a 5.625 grados con horizonte 12 a 12 horas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una muestra de 12 x 1 x 32 x 64; el modelo completo ocupa unos 60 MB en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, RTX 4090 o RTX 3060 no suponen cuello de botella para este modelo.
- Cabe holgadamente en GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` incluido; OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 46 FPS medidos segun la documentacion de OpenSTL; 136 GFLOPs por muestra.
- Requiere `timm<=0.6.11` y la rama `OpenSTLv0.3.0` del repositorio para la carga estricta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Resolucion | MSE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenSTL ConvLSTM (este) | 14,93 M | 12 -> 12 h | 5.625 grados | 35,146 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otras variantes OpenSTL WeatherBench | no disponible | 12 -> 12 h | 5.625 grados | no disponible en la informacion | Apache-2.0 | release OpenSTL |
| ConvLSTM original (Shi et al.) | no disponible | variable | variable | no disponible | no disponible | implementaciones publicas |

No se dispone en la informacion proporcionada de resultados numericos de modelos alternativos comparables sobre la misma tarea y resolucion, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo de dominio especifico: solo predice humedad relativa a 5.625 grados; no es un modelo de lenguaje ni un modelo generativo general.
- Resolucion espacial muy gruesa (32 x 64 celdas globales): inadecuado para prediccion operativa de alta resolucion.
- Horizonte fijo de 12 horas: no admite ventanas de contexto o salida distintas sin reentrenamiento.
- Metricas no re-evaluadas por el autor del espejo: los valores de MSE, MAE y RMSE proceden de la documentacion de OpenSTL.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse via discussion.
- Licencia de datos: los pesos son Apache-2.0, pero los datos de entrenamiento derivan de ERA5 (Copernicus Climate Change Service) y estan sujetos a la licencia de Copernicus, que puede restringir ciertos usos.
- Riesgo de alucinacion en sentido fisico: como todo modelo de prediccion, puede generar campos plausibles pero incorrectos, especialmente en regimenes extremos no representados en entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgos derivados de la distribucion de ERA5 y de la rejilla de baja resolucion.
- Sin soporte documentado de cuantizacion: no hay variantes GGUF/INT8 publicadas.
- Uso comercial: permitido por la licencia Apache-2.0 de los pesos, pero revisar los terminos de Copernicus para usos derivados de ERA5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_convlstm_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
