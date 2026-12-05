# dronefreak/OpenSTL-weather_r_simvp_gsta_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_gsta_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con la arquitectura SimVP combinada con el mecanismo de atencion gSTA, publicado como espejo no oficial de los pesos del benchmark OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es un modelo de vision para forecasting meteorologico que predice las proximas 12 horas de humedad relativa a partir de las 12 horas anteriores, sobre la malla de 5.625° de WeatherBench (32 x 64 celdas).

El modelo resuelve el problema de la prediccion a corto plazo de campos atmosfericos 2D: recibe una secuencia de 12 fotogramas con un canal (humedad relativa) y genera los 12 fotogramas siguientes con la misma forma (12 x 1 x 32 x 64 de entrada y salida). Con solo 12,76 millones de parametros y 7,01 GFLOPs por muestra, es un modelo muy ligero pensado como referencia reproducible del estado del arte en spatiotemporal forecasting, no como sustituto de un modelo numerico de prediccion (NWP).

Es relevante ahora por dos motivos: primero, OpenSTL es un benchmark de referencia en NeurIPS 2023 (Datasets and Benchmarks Track) y estos pesos permiten reproducir sus resultados sin depender de descargas de GitHub; segundo, el empaquetado en safetensors con un loader propio (`openstl_hub.py`) facilita la integracion en pipelines de PyTorch modernos. El checkpoint corresponde al entrenamiento de 50 epocas con schedule coseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + gSTA (red convolucional espacio-temporal con atencion gated spatiotemporal attention) |
| Parametros totales | 12.767.009 (12,76 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (checkpoint en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); los datos ERA5/WeatherBench tienen su propia licencia |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch original (`.pth`) |
| Resolucion de entrada/salida | 12 x 1 x 32 x 64 (T x C x H x W) en ambos casos |
| FLOPs | 7,01 GFLOPs por muestra |
| FPS | 504 |
| Entrenamiento | 50 epocas, schedule coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es una arquitectura puramente convolucional para prediccion de video que sustituye los modulos recurrentes por un encoder espacial, un traductor temporal y un decoder espacial. En esta variante se incorpora gSTA (gated spatiotemporal attention), un mecanismo de atencion que modela dependencias espacio-temporales de forma eficiente sin el coste cuadratico de un transformer completo sobre la dimension temporal. El resultado es un modelo de 12,76 M de parametros con 7,01 GFLOPs por inferencia, lo que lo situa en el rango de modelos ligeros aptos para CPU.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset de reanalisis ERA5 remuestreado a 5.625° de resolucion, con la tarea de predecir humedad relativa a 12 horas vista. Se entrenaron 50 epocas con schedule coseno; el log de entrenamiento se incluye en el repo. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente ERA5, ni si hubo tecnicas de regularizacion especificas adicionales. El checkpoint es un espejo bit-identico del `.pth` oficial de la release `weather-5-625-weights` de OpenSTL.

## Capacidades

- Prediccion espacio-temporal de campos 2D: dado un tensor de 12 x 1 x 32 x 64, genera los 12 pasos siguientes con la misma forma.
- Forecasting de humedad relativa a 12 horas sobre la malla de 5.625° de WeatherBench.
- Inferencia determinista (no probabilistica): una unica prediccion por muestra, sin ensemble ni muestreo.
- Carga estricta verificada: round-trip bit-exacto safetensors, carga estricta y forward pass en CPU con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de vision puro.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking ni de vision general: solo forecasting de un canal meteorologico concreto.

## Casos de uso

- Reproduccion de resultados del benchmark OpenSTL: cargar el checkpoint con `openstl_hub.load_openstl` y ejecutar el forward pass para verificar las metricas publicadas (MSE 31,426, MAE 3,765, RMSE 5,606) en un entorno controlado.
- Baseline en investigacion de spatiotemporal forecasting: usar este modelo como referencia ligera (12,76 M de parametros) frente a alternativas mas pesadas en experimentos de prediccion de campos atmosfericos.
- Prototipado de pipelines de prediccion meteorologica a corto plazo: integrar el modelo en un script de PyTorch que consuma secuencias de ERA5 regridded y produzca el forecast de 12 horas para humedad relativa.
- Educacion y docencia: ejemplo didactico de arquitectura convolucional espacio-temporal con atencion, con pesos reproducibles y loader incluido.
- Validacion de infraestructura de inferencia: al ser un modelo pequeno con 504 FPS, sirve para probar pipelines de serving (batch, CPU/GPU) antes de escalar a modelos mayores.
- Comparacion de metodos de forecasting: enfrentar SimVP+gSTA contra otros metodos del benchmark OpenSTL (PredRNN, ConvLSTM, etc.) sobre la misma tarea de humedad relativa a 5.625°.
- Generacion de visualizaciones de ground truth vs prediccion: el repo incluye un GIF de comparacion que puede reproducirse con el checkpoint para inspeccion cualitativa.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 12,76 M | 7,01 G | 504 | 31,426 | 3,765 | 5,606 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre esta misma tarea mas alla de estos valores absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,76 M de parametros en fp32 el modelo ocupa aproximadamente 51 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100. Una RTX 4090 o una GTX 1650 son igualmente validas para inferencia.
- Cabe en consumer GPU: si, en practicamente todas las GPU consumer modernas y en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido; OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: 504 FPS segun la model card (no re-medido); el forward pass en CPU esta verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + gSTA (este) | 12,76 M | 12 -> 12 pasos, 32 x 64 | Humedad relativa 5.625° | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | misma ventana | misma tarea | Apache-2.0 | repo OpenSTL |
| Modelos NWP numericos (ERA5, IFS) | no aplica | no aplica | prediccion atmosferica global | licencias propias | Copernicus |

No se dispone en la informacion proporcionada de datos de rendimiento de los metodos alternativos de OpenSTL para esta tarea concreta, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo de vision especializado: no es un modelo de lenguaje ni un asistente; no genera texto ni responde a prompts.
- Tarea unica: solo predice humedad relativa a 5.625° con ventana fija 12 -> 12; no es extrapolable a otras variables ni resoluciones sin reentrenamiento.
- Inferencia determinista: no proporciona incertidumbre ni ensembles, lo que limita su uso operativo en meteorologia.
- Sesgos: al entrenarse sobre ERA5, hereda los sesgos del reanalisis y de la regrilla a 5.625°; no se documentan analisis de sesgo especificos.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede producir predicciones fisicamente inconsistentes fuera del dominio de entrenamiento.
- Licencia: los pesos son Apache-2.0, pero los datos ERA5 derivados tienen la licencia de Copernicus, que puede restringir algunos usos comerciales; verificar antes de uso en produccion.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_gsta_cos_ep50
- Repo benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0 (texto): https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- ERA5 / Copernicus Climate Change Service: no disponible enlace directo en la informacion proporcionada
