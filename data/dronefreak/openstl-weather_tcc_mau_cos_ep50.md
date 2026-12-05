# dronefreak/OpenSTL-weather_tcc_mau_cos_ep50

## Resumen

OpenSTL-weather_tcc_mau_cos_ep50 es un checkpoint de prediccion espaciotemporal entrenado para pronosticar la cobertura nubosa total (total cloud cover, tcc) a partir de datos de reanalisis ERA5 regrillados en la resolucion de 5.625 grados de WeatherBench. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, y este repositorio es un espejo no oficial publicado por el usuario dronefreak que convierte los pesos originales en `.pth` a un formato safetensors bit-identico, anade un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`).

El modelo implementa el metodo MAU (Memory in the Autoencoder, reimplementado por OpenSTL a partir del trabajo de otro grupo) y resuelve una tarea concreta de nowcasting meteorologico: dado un cubo de 12 fotogramas horarios de una variable atmosferica en una rejilla de 32x64 celdas, predice los 12 fotogramas siguientes. Con apenas 5,46 millones de parametros y 39,6 GFLOPs por muestra, es un modelo de investigacion comparativa, no un sistema operativo de prediccion del tiempo.

Su relevancia es la de un artefacto de referencia reproducible: permite a investigadores reproducir la linea base MAU sobre WeatherBench 5.625 grados sin depender del release original en GitHub, verificar la equivalencia numerica de los pesos y comparar metodos de prediccion espaciotemporal bajo una licencia permisiva Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Memory in the Autoencoder), reimplementacion de OpenSTL; autoencoder recurrente con memoria para prediccion espaciotemporal |
| Parametros totales | 5.458.308 (5,46 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 fotogramas de entrada (12 h) y 12 de salida (12 h) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (los datos ERA5 tienen sus propios terminos) |
| Formato de pesos | safetensors, PyTorch `.pth` |
| Forma de entrada/salida | 12 x 1 x 32 x 64 (T x C x H x W) entrada, 12 x 1 x 32 x 64 salida |
| FLOPs | 39,6 GFLOPs por muestra |
| FPS | 237 |
| Resolucion espacial | 5.625 grados (rejilla 32x64) |
| Variable objetivo | cobertura nubosa total (tcc) |

## Arquitectura y entrenamiento

MAU es un autoencoder con memoria disenado para prediccion de secuencias espaciotemporales. Codifica los 12 fotogramas de entrada en un espacio latente, aplica mecanismos de memoria que capturan dependencias temporales de largo alcance y decodifica la prediccion de los 12 fotogramas siguientes. El modelo opera sobre una unica variable fisica (canal C=1) en una rejilla latino-longitudinal de 32x64 celdas, lo que explica su reducido tamano de 5,46 M de parametros.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre WeatherBench, el dataset de referencia de Rasp et al. (JAMES 2020) construido a partir de reanalisis ERA5 del Copernicus Climate Change Service. La model card no detalla el numero de tokens ni la composicion exacta del split, aunque por la definicion de WeatherBench 5.625 grados se trata de la particion estandar de entrenamiento, validacion y test del benchmark. No se documenta uso de RLHF ni DPO, algo esperable en un modelo de regresion espacio-temporal y no de generacion de texto. La innovacion tecnica principal es el mecanismo de memoria del autoencoder, y el valor anadido de este repositorio es la conversion bit-exacta a safetensors con carga estricta verificada sobre OpenSTL v0.3.0 y un forward pass en CPU.

## Capacidades

- Prediccion espaciotemporal determinista de cobertura nubosa total a partir de 12 horas de observaciones.
- Pronostico a 12 horas vista sobre rejilla de 32x64 celdas a 5.625 grados de resolucion.
- Inferencia rapida (237 FPS segun la documentacion de OpenSTL, no re-medidos).
- Carga directa en PyTorch mediante el script `openstl_hub.py` incluido en el repositorio.
- Compatibilidad con el framework OpenSTL v0.3.0 para integrarse en pipelines de evaluacion del benchmark.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la prediccion de la variable objetivo.

## Casos de uso

- Reproduccion de lineas base en investigacion: sirve para replicar los resultados de MAU sobre WeatherBench 5.625 grados y verificar la equivalencia numerica de los pesos frente al release original en `.pth`, gracias a la conversion safetensors bit-identica.
- Comparacion de metodos de prediccion espaciotemporal: al ser un checkpoint de 5,46 M de parametros con metricas publicadas (MSE 0,04955, MAE 0,15158, RMSE 0,22260), permite situar nuevos metodos frente a una referencia ligera y bien documentada.
- Docencia y experimentacion: su tamano reducido y su forward pass en CPU lo hacen util para demostrar como funciona un autoencoder con memoria en una tarea meteorologica real sin necesidad de GPU.
- Prototipado de pipelines de nowcasting: puede integrarse en un flujo que lea cubos ERA5 de 12 horas, normalice a [0, 1] y genere predicciones de cobertura nubosa para validar la infraestructura antes de escalar a modelos mayores.
- Pruebas de infraestructura de despliegue: sirve como modelo de humo para validar entornos OpenSTL, versiones de timm (<=0.6.11) y la carga de safetensors en un cluster antes de desplegar checkpoints de mayor coste.
- Analisis de sensibilidad de la resolucion: al operar en la rejilla mas gruesa de WeatherBench (5.625 grados), permite estudiar el efecto de la resolucion comparando con checkpoints de 2.8125 o 1.40625 grados del mismo benchmark.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epocas | 5,46 M | 39,6 G | 237 | 0,04955 | 0,15158 | 0,22260 |

Los valores proceden de la documentacion de OpenSTL y no han sido re-medidos por el autor del espejo. No se dispone de comparaciones con otros metodos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5,46 M de parametros en fp32 los pesos ocupan unos 22 MB, y el coste dominante es el tensor de activaciones de la ventana 12x1x32x64.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada pueden ejecutar la inferencia con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU, como demuestra la verificacion de forward pass en CPU documentada en la model card.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, el loader `openstl_hub.py` y `huggingface_hub`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 237 FPS segun la documentacion de OpenSTL (no re-medidos); con 39,6 GFLOPs por muestra, el rendimiento en hardware consumer sera holgadamente interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MAU (este) | 5,46 M | 12 -> 12 h, 32x64 | tcc WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo) |
| Otros checkpoints OpenSTL WeatherBench | no disponible | 12 -> 12 h | mismas variables | Apache-2.0 | Hugging Face (coleccion OpenSTL-WeatherBench) |
| Metodos de prediccion espaciotemporal comparados en el paper OpenSTL | no disponible | no disponible | benchmark comun | Apache-2.0 (codigo) | GitHub OpenSTL |

No se dispone de datos numericos de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion: no es un sistema operativo de prediccion del tiempo; su salida no debe usarse para decisiones meteorologicas reales.
- Alcance restringido: predice una unica variable (cobertura nubosa total) en una rejilla muy gruesa (5.625 grados) y con un horizonte fijo de 12 horas.
- Sin datos de sesgo ni de calibracion publicados; el riesgo de predicciones fisicamente inconsistentes en regimenes extremos no esta caracterizado en la model card.
- El entrenamiento usa ERA5, cuyos terminos de licencia de Copernicus pueden restringir determinados usos derivados, aunque el codigo y los pesos sean Apache-2.0.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, y las metricas no han sido re-evaluadas por el autor del repositorio.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.
- No soporta cuantizacion documentada ni formatos GGUF/ONNX, lo que limita su despliegue en entornos que no sean PyTorch.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria independiente del espejo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_mau_cos_ep50
- Coleccion OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL (rama OpenSTLv0.3.0): https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
