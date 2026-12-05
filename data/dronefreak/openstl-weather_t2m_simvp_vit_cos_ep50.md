# dronefreak/OpenSTL-weather_t2m_simvp_vit_cos_ep50

## Resumen

OpenSTL SimVP + ViT es un checkpoint de prediccion espacio-temporal entrenado sobre WeatherBench para la variable temperatura a 2 metros (t2m) con resolucion de 5.625 grados. No es un modelo de lenguaje, sino un modelo de vision por video aplicado a series temporales climaticas: recibe 12 fotogramas de entrada (12 horas de observaciones en una rejilla de 32x64) y predice los 12 fotogramas siguientes (12 horas). Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, presentado en NeurIPS 2023 Datasets and Benchmarks Track.

El checkpoint publicado por el usuario dronefreak es un espejo no oficial del peso original `weather_t2m_simvp_vit_cos_ep50.pth` de la release de OpenSTL, convertido a safetensors de forma bit-exacta y acompanado de un `config.json` con los hiperparametros registrados y un cargador (`openstl_hub.py`). El modelo tiene 12,41 millones de parametros y un coste de 7,99 GFLOPs por muestra, lo que lo situa en la categoria de modelos ligeros para inferencia rapida (432 FPS reportados en la documentacion de OpenSTL).

Su relevancia es acotada pero concreta: sirve como referencia reproducible para investigacion en prediccion meteorologica a corto plazo con tecnicas de video prediction, y como baseline para comparar arquitecturas SimVP con y sin ViT en tareas de forecasting espacio-temporal. No sustituye a modelos operativos como GraphCast o Pangu-Weather ni produce predicciones fisicamente consistentes mas alla de la interpolacion estadistica aprendida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (SimVP backbone) con encoder/decoder ViT; modelo de prediccion de video espacio-temporal |
| Parametros totales | 12.414.497 (12,41 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12 fotogramas de entrada (12 horas); salida de 12 fotogramas (12 horas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y PyTorch `.pth` en precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`weather_t2m_simvp_vit_cos_ep50.pth`) |
| Entrada | tensor `12 x 1 x 32 x 64` (T, C, H, W), valores en [0, 1] |
| Salida | tensor `12 x 1 x 32 x 64` |
| FLOPs | 7,99 GFLOPs por muestra |
| FPS reportados | 432 |
| Resolucion espacial | 5.625 grados (rejilla 32x64) |
| Variable | temperatura a 2 metros (t2m) |

## Arquitectura y entrenamiento

La arquitectura combina SimVP (un modelo de prediccion de video basado en un backbone convolucional con modulos de traduccion espacio-temporal) con un encoder/decoder de tipo Vision Transformer. SimVP actua como extractor y traductor de representaciones entre fotogramas, mientras que el componente ViT aporta atencion global sobre los tokens espaciales. El modelo opera sobre una secuencia de 12 pasos temporales y predice los 12 siguientes en un unico pase, sin decodificacion autorregresiva.

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno, sobre WeatherBench (Rasp et al., JAMES 2020), un dataset derivado de reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si hubo tecnicas de regularizacion adicionales. El checkpoint forma parte del benchmark OpenSTL, que compara metodos de prediccion espacio-temporal bajo un protocolo comun.

## Capacidades

- Prediccion espacio-temporal de series climaticas: forecasting de temperatura a 2 metros a 12 horas vista.
- Entrada y salida de video tensorial (secuencias de 12 fotogramas de 32x64).
- Inferencia rapida en CPU y GPU gracias a su tamano reducido (12,41 M de parametros).
- Reproducibilidad bit-exacta respecto al peso original de OpenSTL.
- Integracion con el framework OpenSTL v0.3.0 mediante el cargador `openstl_hub.py`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente predictivo y numerico.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la prediccion de video climatico.

## Casos de uso

- Baseline de investigacion en prediccion meteorologica: sirve como referencia ligera para comparar nuevas arquitecturas de forecasting espacio-temporal contra SimVP+ViT bajo el protocolo de WeatherBench.
- Prototipado rapido de pipelines de prediccion climatica: con 12,41 M de parametros y 432 FPS, permite iterar sobre preprocesado y postprocesado sin coste computacional significativo.
- Evaluacion de tecnicas de video prediction aplicadas a datos cientificos: util para estudiar como se comportan metodos de vision por video (SimVP, PredRNN, etc.) fuera del dominio natural.
- Docencia y divulgacion: modelo pequeno y bien documentado para explicar prediccion espacio-temporal, atencion en ViT y evaluacion con MSE/MAE/RMSE.
- Generacion de visualizaciones de evolucion termica: el GIF incluido y las predicciones permiten crear animaciones comparativas ground truth vs prediccion para comunicacion cientifica.
- Pruebas de integracion con OpenSTL: validacion de cargadores, conversion de formatos y verificacion de reproducibilidad en pipelines de MLOps cientifico.
- Analisis de sensibilidad a la resolucion: al operar a 5.625 grados, sirve para estudiar el efecto del downsampling en la calidad de la prediccion antes de escalar a resoluciones mayores.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,41 M | 7,99 G | 432 | 1,146 | 0,6712 | 1,070 |

No se han publicado en la informacion disponible comparaciones directas con otros modelos en esta ficha. Los valores corresponden a la variable t2m en WeatherBench a 5.625 grados con horizonte 12 a 12 horas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 dado el tamano del modelo (12,41 M de parametros, ~50 MB de pesos) y la pequena dimension de los tensores de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama media como RTX 3060.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo, cargador `openstl_hub.py` del repositorio, framework OpenSTL v0.3.0. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 432 FPS reportados en la documentacion de OpenSTL; la latencia real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+ViT (este) | 12,41 M | 12 h entrada / 12 h salida | 5.625 grados | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, etc.) | variable | 12 h / 12 h | 5.625 grados | Apache-2.0 | Release OpenSTL |
| GraphCast (DeepMind) | ~36 M | hasta 10 dias | 0.25 grados | no disponible en esta ficha | no disponible en esta ficha |
| Pangu-Weather | no disponible en esta ficha | hasta 7 dias | 0.25 grados | no disponible en esta ficha | no disponible en esta ficha |

La comparacion con modelos operativos como GraphCast o Pangu-Weather no es directa: aquellos cubren horizontes de dias y resoluciones mucho mas finas, mientras que este checkpoint esta pensado como baseline de investigacion a 12 horas y 5.625 grados. No se dispone en la informacion proporcionada de resultados numericos comparables entre estos modelos.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: no sustituye a sistemas de prediccion meteorologica validados ni produce predicciones fisicamente consistentes.
- Horizonte muy corto: solo predice 12 horas hacia adelante; no es adecuado para forecasting a medio o largo plazo.
- Resolucion espacial gruesa: 5.625 grados (rejilla 32x64) limita la utilidad para aplicaciones regionales o locales.
- Variable unica: entrenado solo para temperatura a 2 metros; no predice precipitacion, viento, presion ni otras variables.
- Riesgo de deriva y suavizado: como todo modelo de video prediction, tiende a producir predicciones medias y a perder estructura fina en horizontes largos.
- Sesgos inherites al dataset: WeatherBench deriva de ERA5; los sesgos del reanalisis se propagan al modelo. Ademas, la cobertura temporal del entrenamiento condiciona su comportamiento ante regimenes climaticos no vistos.
- Licencia del dato: aunque el codigo y los pesos son Apache-2.0, los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus que puede restringir ciertos usos; conviene revisarla antes de uso comercial.
- Espejo no oficial: el repositorio de Hugging Face no esta afiliado ni respaldado por los autores de OpenSTL; los metriques no han sido re-evaluados por el autor del espejo.
- Sin soporte linguistico ni de agentes: no debe evaluarse como modelo de lenguaje ni usarse en tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_vit_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no disponible en la informacion proporcionada
- Paper ViT original: no disponible en la informacion proporcionada
