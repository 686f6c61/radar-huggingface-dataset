# dronefreak/OpenSTL-weather_tcc_simvp_moganet_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_moganet_cos_ep50 es un checkpoint de prediccion espacio-temporal para la variable de cobertura nubosa total (total cloud cover, tcc) del benchmark WeatherBench a resolucion de 5.625 grados. No es un modelo de lenguaje: es un modelo de vision por video que recibe 12 fotogramas de entrada (12 horas de observaciones) y genera 12 fotogramas de prediccion (12 horas), con una unica variable atmosferica en una rejilla de 32 x 64 celdas. El modelo combina la arquitectura SimVP (Simplified Video Prediction) con un backbone convolutional MogaNet, dentro del framework OpenSTL.

Lo publica el usuario dronefreak como espejo no oficial del checkpoint original `weather_tcc_simvp_moganet_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio OpenSTL del CAIRI AI Lab (Westlake University). El checkpoint original esta bajo licencia Apache-2.0 y este espejo anade una copia bit-identica en safetensors, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`).

Es relevante porque OpenSTL es el benchmark de referencia en aprendizaje predictivo espacio-temporal (NeurIPS 2023 Datasets and Benchmarks Track) y este checkpoint concreto es uno de los pesos oficiales del benchmark WeatherBench a 5.625 grados. Con 12,77 millones de parametros y 7,01 GFLOPs por inferencia, es un modelo muy ligero pensado para experimentacion en prediccion meteorologica a corto plazo, no para produccion operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone MogaNet (CNN espacio-temporal) |
| Parametros totales | 12.770.825 (12,77 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12 fotogramas de entrada (12 horas); salida de 12 fotogramas (12 horas) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo de vision/prediccion numerica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| Entrada | tensor 12 x 1 x 32 x 64 (T x C x H x W), valores en [0, 1] |
| Salida | tensor 12 x 1 x 32 x 64 |
| FLOPs | 7,01 G |
| FPS | 416 |
| Entrenamiento | 50 epocas, schedule coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que sustituye los mecanismos de atencion por bloques convolucionales puros. La variante de este checkpoint usa MogaNet como extractor de caracteristicas: MogaNet es una familia de CNN modernas que incorpora modulos de agregacion multiorden y una mezcla de caracteristicas con puertas, disenada como alternativa eficiente a los transformers de vision. El conjunto opera sobre la dimension temporal de 12 fotogramas y la dimension espacial de la rejilla 32 x 64 con un unico canal (cobertura nubosa total).

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el dataset WeatherBench, que es una version regrillada del reanalisis ERA5 del Copernicus Climate Change Service (Rasp et al., JAMES 2020). No se dispone de informacion sobre el numero exacto de tokens o muestras, la composicion detallada del dataset mas alla de WeatherBench, ni sobre si se aplico RLHF, DPO o tecnicas de refinamiento posteriores; estos datos no estan disponibles en la informacion proporcionada. El checkpoint es un espejo bit-identico del original, verificado con carga estricta y forward pass en CPU con OpenSTL v0.3.0; las metricas no fueron re-evaluadas por el autor del espejo.

## Capacidades

- Prediccion espacio-temporal de cobertura nubosa total a resolucion de 5.625 grados (rejilla 32 x 64).
- Horizonte de prediccion de 12 horas a partir de 12 horas de observaciones (12 a 12).
- Generacion de secuencias de video de 12 fotogramas de salida.
- Inferencia rapida: 416 FPS segun los datos del benchmark.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la prediccion numerica de la variable tcc.
- Integracion con el framework OpenSTL para entrenamiento, evaluacion y despliegue.

## Casos de uso

- Prediccion a corto plazo de cobertura nubosa: el modelo genera las proximas 12 horas de tcc a partir de las 12 horas previas, util para nowcasting meteorologico a baja resolucion y para estudios de sensibilidad en modelos de energia solar.
- Investigacion en prediccion espacio-temporal: sirve como baseline ligero (12,77 M de parametros) para comparar metodos de video prediction en el benchmark OpenSTL sin necesidad de grandes recursos de computo.
- Evaluacion de tecnicas de regrillado y preprocesado: al operar sobre una rejilla 32 x 64 derivada de ERA5, es util para probar pipelines de interpolacion y normalizacion antes de escalar a resoluciones mayores.
- Prototipado rapido en CPU: con 7,01 GFLOPs y un forward pass verificado en CPU, permite iterar en entornos sin GPU para validar integraciones con OpenSTL.
- Educacion y divulgacion: el checkpoint y el GIF de comparacion (ground truth vs prediccion) permiten ilustrar como funciona la prediccion de video en meteorologia con un modelo pequeno y reproducible.
- Integracion en pipelines de investigacion climatica: como componente de un ensemble o como modulo de comparacion frente a modelos mas grandes (por ejemplo, variantes de SimVP con otros backbones) dentro del mismo benchmark WeatherBench 5.625 grados.
- Reproducibilidad de resultados: al ser un espejo bit-identico con SHA-256 verificado de cada fichero, sirve para reproducir exactamente los resultados del release oficial de OpenSTL en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,76 M | 7,01 G | 416 | 0,04699 | 0,14802 | 0,21676 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,77 M de parametros en fp32 el modelo ocupa aproximadamente 51 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o entrenamiento, una RTX 4090, A100 o H100 acelerarian la inferencia, pero el modelo es lo bastante pequeno para no necesitarlas.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (e incluso en GPUs integradas) y en CPU.
- Opciones de despliegue: OpenSTL v0.3.0 (recomendado, con `timm<=0.6.11`), PyTorch nativo, script `openstl_hub.py` incluido en el repo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 416 FPS segun los datos del benchmark; la latencia por inferencia no esta disponible de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (entrada/salida) | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenSTL SimVP + MogaNet (este) | 12,77 M | 12 h / 12 h | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otras variantes SimVP de OpenSTL (p. ej. con backbone CNN o ViT) | no disponible en la informacion | 12 h / 12 h (WeatherBench 5.625) | Apache-2.0 | Release OpenSTL |
| Modelos de prediccion meteorologica de mayor escala (p. ej. FourCastNet, Pangu-Weather) | no disponible en la informacion | no disponible | varian | publicaciones y repos propios |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo devision especializado: no procesa texto ni responde a instrucciones; no debe usarse como modelo conversacional.
- Predice una unica variable (cobertura nubosa total) en una rejilla de baja resolucion (5.625 grados, 32 x 64); no es un modelo meteorologico operativo completo.
- Horizonte limitado a 12 horas de prediccion; no apto para pronosticos a medio o largo plazo.
- Riesgo de error acumulado: como todo modelo autorregresivo o de prediccion de secuencia, los errores pueden amplificarse en horizontes mayores si se encadenan predicciones.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con ERA5, hereda las limitaciones y sesgos del reanalisis.
- Licencia: el checkpoint es Apache-2.0, pero los datos de entrenamiento (ERA5) tienen sus propios terminos (licencia de Copernicus Climate Change Service) que pueden restringir algunos usos; conviene revisarlos antes de un uso comercial.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Sin garantias de produccion: pensado para investigacion y experimentacion, no para sistemas criticos de prediccion meteorologica.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_moganet_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repo de benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
