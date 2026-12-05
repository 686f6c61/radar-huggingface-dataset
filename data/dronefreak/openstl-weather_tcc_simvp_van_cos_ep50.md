# dronefreak/OpenSTL-weather_tcc_simvp_van_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_van_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado para pronosticar la cobertura nubosa total (total cloud cover, tcc) a partir de datos de reanalisis ERA5 regrillados al benchmark WeatherBench a 5.625 grados de resolucion. No es un modelo de lenguaje: es una red convolucional recurrente de tipo SimVP (Simplified Video Prediction) con un bloque de atencion VAN (Visual Attention Network) como modulo de agregacion temporal, desarrollada dentro del framework OpenSTL del CAIRI AI Lab (Westlake University) y publicada en el track de datasets y benchmarks de NeurIPS 2023.

El modelo resuelve una tarea concreta de nowcasting meteorologico: dada una secuencia de 12 fotogramas horarios de una variable climatica en una rejilla de 32 x 64 celdas, predice los 12 fotogramas siguientes, es decir, un horizonte de 12 horas. Con 12,15 millones de parametros y 6,70 GFLOPs por inferencia, esta pensado como linea base ligera y reproducible para comparar metodos de prediccion espacio-temporal, no como sistema operativo de prediccion meteorologica.

Su relevancia actual es la de un artefacto de referencia: el repositorio es un espejo no oficial del peso original `weather_tcc_simvp_van_cos_ep50.pth` publicado en la release `weather-5-625-weights` de OpenSTL, convertido a safetensors con verificacion bit a bit y acompanado de un cargador (`openstl_hub.py`) que reconstruye la configuracion desde el log de entrenamiento. Sirve para reproducir resultados del benchmark, no para desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con modulo de atencion VAN (Visual Attention Network) |
| Parametros totales | 12.158.625 (12,15 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 pasos temporales (12 horas) y salida de 12 pasos |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y .pth (PyTorch original) |

Otros datos tecnicos: forma de entrada y salida 12 x 1 x 32 x 64 (T x C x H x W); FLOPs 6,70 G; throughput reportado de 523 FPS; entrenamiento de 50 epocas con schedule coseno; tamano del repo 0,1 GB.

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de modulos recurrentes explicitos: un encoder convolucional comprime cada fotograma de entrada en un espacio latente, un modulo de traduccion modela la evolucion temporal en ese espacio y un decoder reconstruye los fotogramas futuros. En esta variante, el bloque de agregacion temporal interno se sustituye por VAN, una atencion espacial de tipo kernel grande con descomposicion en componentes de atencion local y global, lo que permite capturar dependencias espaciales de mayor alcance que una convolucion estandar sin el coste cuadratico de la autoatencion clasica.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un benchmark construido a partir de reanalisis ERA5 del Copernicus Climate Change Service regrillado a varias resoluciones; en este caso 5.625 grados. La tarea es la prediccion de cobertura nubosa total con horizonte de 12 horas y 50 epocas con schedule coseno. No se documentan en la informacion disponible fases de RLHF, DPO ni ajuste por preferencias, lo cual es coherente con un modelo de regresion fisica. Tampoco se detalla el numero exacto de tokens o muestras ni la composicion completa del dataset mas alla de la fuente ERA5/WeatherBench.

## Capacidades

- Prediccion espacio-temporal determinista de cobertura nubosa total sobre una rejilla regular de 32 x 64 celdas.
- Pronostico de horizonte fijo: 12 pasos de entrada generan 12 pasos de salida (12 horas a resolucion horaria).
- Modelado de dependencias espaciales de largo alcance mediante el bloque de atencion VAN.
- Inferencia rapida: 523 FPS reportados, adecuada para barridos de evaluacion a gran escala.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la prediccion de la variable para la que fue entrenado.

## Casos de uso

- Reproduccion de resultados del benchmark OpenSTL: cargar el checkpoint con `openstl_hub.py` y verificar las metricas MSE, MAE y RMSE publicadas (0,04694 / 0,14725 / 0,21665) sobre el split de test de WeatherBench 5.625 grados.
- Linea base en investigacion de prediccion espacio-temporal: comparar nuevas arquitecturas (ConvLSTM, PredRNN, Earthformer, SwinLSTM) contra este SimVP+VAN bajo la misma ventana 12 a 12 y la misma rejilla, usando los 6,70 GFLOPs y 12,15 M de parametros como referencia de coste.
- Prototipado de pipelines de evaluacion meteorologica: integrar el modelo en scripts de validacion que calculen metricas ponderadas por latitud sobre predicciones de cobertura nubosa, aprovechando el throughput de 523 FPS para iterar rapido sobre configuraciones.
- Docencia y divulgacion: ilustrar como funciona un modelo convolucional de prediccion de video con atencion espacial usando el GIF comparativo de ground truth frente a prediccion incluido en el repositorio.
- Experimentos de ablation controlados: al ser un checkpoint con configuracion registrada en `config.json` y log de entrenamiento, permite estudiar el efecto del schedule coseno y de las 50 epocas frente a otras variantes del mismo metodo en la release de OpenSTL.
- Pruebas de infraestructura de despliegue de modelos cientificos: validar flujos de carga estricta, conversiones safetensors y ejecucion en CPU sin GPU, dado que el modelo es pequeno (0,1 GB) y corre en hardware modesto.
- Generacion de datos sinteticos de nubosidad para aumentar datasets de downscaling o para pruebas de sistemas de asimilacion, siempre con la advertencia de que la resolucion de 5.625 grados es muy grosera.

## Benchmarks y rendimiento

Resultados reportados en la model card, provenientes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas, schedule coseno | 12,15 M | 6,70 G | 523 | 0,04694 | 0,14725 | 0,21665 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos sobre esta misma variable y resolucion, mas alla de la tabla agregada del paper de OpenSTL, que no se reproduce aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un lote de una muestra (12 x 1 x 32 x 64 de entrada); el checkpoint ocupa unos 0,1 GB en disco.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es lo bastante pequeno para ejecutarse en una GTX 1650, RTX 3060, RTX 4090, A100 o H100 sin cuello de botella de memoria. Las GPU de datacenter solo tienen sentido para procesar lotes grandes en paralelo.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU con mas de 2 GB de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` del repositorio y OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 523 FPS reportados en la documentacion de OpenSTL, sin especificar el hardware de medida; en CPU la latencia sera mayor pero sigue siendo viable por el reducido tamano del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+VAN (este) | 12,15 M | 12 a 12 pasos, rejilla 32 x 64 | Cobertura nubosa total, WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo no oficial) y release de GitHub |
| Otras variantes OpenSTL (SimVP, ConvLSTM, PredRNN, SwinLSTM) | no disponible | misma ventana 12 a 12 en el benchmark | misma variable y rejilla | Apache-2.0 | release `weather-5-625-weights` de OpenSTL |
| Earthformer y modelos de prediccion meteorologica de mayor escala | no disponible | no disponible | prediccion espacio-temporal meteorologica | variable segun modelo | no disponible |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; la referencia natural son las demas variantes del propio benchmark OpenSTL, cuyos pesos se publican en la misma release.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: la resolucion de 5.625 grados y el horizonte de 12 horas lo alejan de cualquier uso en prediccion meteorologica real.
- Prediccion determinista: no genera ensamblados ni intervalos de incertidumbre, por lo que no sirve para estimar riesgo probabilistico.
- Entrenado exclusivamente para cobertura nubosa total sobre ERA5/WeatherBench; no generaliza a otras variables, regiones ni rejillas sin reentrenamiento.
- Riesgo de degradacion con el horizonte: los metodos de prediccion espacio-temporal convolucionales tienden a suavizar la prediccion en pasos lejanos; el RMSE de 0,21665 debe interpretarse en ese contexto.
- Sesgos derivados del dataset ERA5 y del regrillado a 5.625 grados: la representacion de nubosidad es aproximada y puede no reflejar bien fenomenos de escala subreticular.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento derivan de ERA5 y estan sujetos a la licencia de Copernicus, que puede limitar ciertos usos. Verificar los terminos antes de cualquier uso comercial.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y las metricas no se han re-evaluado; se asume que la copia safetensors es bit a bit identica al .pth original, verificacion que el autor afirma haber realizado.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta del checkpoint.
- No es un modelo de lenguaje: no admite prompts, tool calling, agentes ni conversacion; cualquier uso en esos terminos es un error de categoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_van_cos_ep50
- Repositorio del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
