# dronefreak/OpenSTL-weather_r_simvp_uniformer_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_uniformer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre WeatherBench para la variable humedad relativa a resolucion de 5.625 grados, con un horizonte de prediccion de 12 horas a partir de 12 horas de observaciones. No es un modelo de lenguaje: es un modelo de vision por video que opera sobre secuencias de mapas meteorologicos en rejilla de 32 x 64 celdas con un unico canal. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, publicado en el track Datasets and Benchmarks de NeurIPS 2023.

La arquitectura combina SimVP (un encoder-decoder convolucional para prediccion espacio-temporal) con bloques UniFormer, que aportan atencion local-global dentro de la jerarquia convolucional. El modelo tiene 12,03 millones de parametros y consume 7,45 GFLOPs por muestra, lo que lo situa en la franja de modelos ligeros aptos para inferencia en CPU o GPU de consumo.

Este repositorio concreto es un espejo no oficial del checkpoint original `weather_r_simvp_uniformer_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio GitHub de OpenSTL. El autor del espejo anade una copia en safetensors verificada como bit-exacta, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`). Su relevancia es practica: facilita la carga del checkpoint desde Hugging Face sin depender del release de GitHub, manteniendo las metricas originales sin re-evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + UniFormer (encoder-decoder convolucional con atencion local-global) |
| Parametros totales | 12.031.265 (12,03 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 pasos temporales (12 h) |
| Tipos de cuantizacion | no disponible (checkpoint en precision original; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Entrada | tensor `12 x 1 x 32 x 64` (tiempo x canal x lat x lon) |
| Salida | tensor `12 x 1 x 32 x 64` (12 h de prediccion) |
| FLOPs | 7,45 GFLOPs |
| FPS | 465 |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que sigue el paradigma encoder-traductor-decoder completamente convolucional. El encoder comprime la secuencia de entrada a lo largo de las dimensiones espaciales y temporales; el traductor modela la dinamica temporal en el espacio latente; y el decoder reconstruye los fotogramas futuros. En esta variante, el traductor incorpora bloques UniFormer, que combinan atencion por tokens locales con atencion global para capturar dependencias espacio-temporales de mayor alcance sin el coste cuadratico de un transformer completo sobre todos los pixeles.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre WeatherBench, el benchmark de prediccion meteorologica basado en reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. La tarea es la prediccion de humedad relativa a 12 horas vista. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente ERA5/WeatherBench, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica destacable es la hibridacion SimVP + UniFormer, que mejora la modelizacion de dependencias espacio-temporales manteniendo un coste computacional bajo.

## Capacidades

- Prediccion espacio-temporal de campos meteorologicos en rejilla: genera 12 pasos futuros de humedad relativa a partir de 12 pasos observados.
- Modelado de dinamica atmosferica a resolucion de 5.625 grados sobre rejilla de 32 x 64.
- Inferencia rapida: 465 FPS segun la documentacion de OpenSTL, adecuada para barridos y evaluaciones a gran escala.
- Carga estricta verificada: el safetensors reproduce bit a bit el `.pth` original y carga en modo estricto con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente predictivo.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la prediccion de video meteorologico.

## Casos de uso

- Prediccion de humedad relativa a corto plazo: dado un cubo de 12 horas de observaciones ERA5 remuestreadas, el modelo produce las 12 horas siguientes de humedad relativa, util para prototipos de nowcasting meteorologico a baja resolucion.
- Baseline en investigacion de prediccion espacio-temporal: sirve como referencia ligera (12 M de parametros) contra la que comparar modelos mas grandes en tareas de WeatherBench, gracias a sus metricas publicadas y su bajo coste.
- Evaluacion de pipelines de datos meteorologicos: al ser un checkpoint pequeno y de carga estricta verificada, se puede usar para validar que un pipeline de preprocesado ERA5 produce tensores compatibles con la forma esperada.
- Experimentos de destilacion o compresion: su tamano reducido lo hace idoneo como alumno o profesor en estudios de eficiencia en prediccion espacio-temporal.
- Docencia y reproduccion de resultados: el repositorio incluye log de entrenamiento, config con hiperparametros y loader, lo que facilita reproducir el forward pass y estudiar el efecto de SimVP + UniFormer sin infraestructura pesada.
- Inferencia en hardware modesto: con 7,45 GFLOPs y 12 M de parametros, cabe en CPU y en GPUs de consumo para generar predicciones de humedad en lotes pequenos o en entornos sin acelerador dedicado.
- Integracion en demos de visualizacion: el GIF incluido y la salida en tensor permiten montar visualizaciones comparativas ground truth vs prediccion para comunicacion cientifica.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 12,02 M | 7,45 G | 465 | 32,199 | 3,864 | 5,674 |

No se han publicado en la informacion disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de prediccion numerica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12 M de parametros en FP32 el peso ocupa unos 48 MB, y el pico de memoria lo determina el tamano del lote y los mapas intermedios, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo no aprovecha la capacidad de GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` y OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 465 FPS segun la documentacion de OpenSTL; la latencia por muestra es del orden de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + UniFormer (este) | 12,03 M | 12 -> 12 h, 32 x 64 | Humedad relativa WeatherBench 5.625 | Apache-2.0 | Hugging Face (espejo) y GitHub release |
| SimVP (variante base OpenSTL) | no disponible en la informacion | misma ventana | misma tarea | Apache-2.0 | GitHub OpenSTL |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | misma ventana | misma tarea | Apache-2.0 | GitHub OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento frente a estos metodos; la comparativa se limita a la disponibilidad y la licencia.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado y proceden de la documentacion original.
- Dominio muy restringido: solo predice humedad relativa a 5.625 grados con horizonte de 12 horas; no generaliza a otras variables, resoluciones o plazos sin reentrenamiento.
- Resolucion gruesa: 32 x 64 celdas implica una granularidad espacial baja, inadecuada para prediccion operativa de alta resolucion.
- Error absoluto no trivial: MAE de 3,864 y RMSE de 5,674 en las unidades del benchmark; conviene interpretarlos en el contexto de la variable y la rejilla antes de uso practico.
- Riesgo de alucinacion en sentido meteorologico: como todo modelo predictivo, puede generar campos fisicamente inconsistentes en situaciones fuera de la distribucion de entrenamiento.
- Licencia del dato: aunque el codigo y los pesos son Apache-2.0, los datos ERA5 derivados de Copernicus tienen sus propios terminos que pueden restringir ciertos usos; revisar la licencia de Copernicus antes de uso comercial.
- Sin soporte de cuantizacion documentado: no se ofrecen variantes GGUF, AWQ o GPTQ, por lo que el despliegue se limita a PyTorch.
- Dependencia de version: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.
- Sin datos de sesgo: no se documentan analisis de sesgo, y al ser un modelo numerico no aplican las categorias habituales de sesgo linguistico.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_uniformer_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos original: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
