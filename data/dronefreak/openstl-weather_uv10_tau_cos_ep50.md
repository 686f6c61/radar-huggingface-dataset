# dronefreak/OpenSTL-weather_uv10_tau_cos_ep50

## Resumen

OpenSTL-weather_uv10_tau_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo TAU (Temporal Attention Unit) sobre el benchmark WeatherBench a resolucion de 5.625 grados. Lo publica el usuario dronefreak en Hugging Face como espejo no oficial del peso original `weather_uv10_tau_cos_ep50.pth` del repositorio OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision por computador especializado en pronostico meteorologico a corto plazo.

La tarea concreta es la prediccion de las componentes u y v del viento a 10 metros durante las 12 horas siguientes, partiendo de 12 horas de observaciones. La entrada y la salida tienen forma 12 x 2 x 32 x 64 (tiempo x canales x latitud x longitud), es decir, 24 fotogramas de un campo bidimensional en una rejilla global. El modelo tiene 12,22 millones de parametros y un coste de 6,70 GFLOPs por inferencia, lo que lo situa en el rango de modelos ligeros que pueden ejecutarse en CPU o en GPUs de consumo.

Su relevancia es doble: por un lado, sirve como referencia reproducible para investigacion en prediccion espacio-temporal con datos ERA5; por otro, demuestra que arquitecturas de atencion temporal como TAU pueden competir en tareas de nowcasting meteorologico con un coste computacional muy bajo. El checkpoint se publica bajo licencia Apache-2.0 y con pesos en safetensors verificados bit a bit contra el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red neuronal espacio-temporal con atencion temporal |
| Parametros totales | 12.228.578 (12,22 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12 pasos temporales de entrada (12 horas); 12 pasos de salida |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Resolucion espacial | 5.625 grados (rejilla 32 x 64) |
| Canales | 2 (componentes u y v del viento a 10 m) |
| FLOPs por inferencia | 6,70 GFLOPs |
| FPS medido | 505 |
| Epocas de entrenamiento | 50, con schedule coseno |

## Arquitectura y entrenamiento

TAU es una arquitectura de prediccion espacio-temporal presentada por Tan et al. en CVPR 2023, del mismo grupo que mantiene OpenSTL. Se basa en un mecanismo de atencion temporal que modela la evolucion de cada pixel o region a lo largo del tiempo, combinado con capas convolucionales para la estructura espacial. El modelo recibe una secuencia de 12 fotogramas de entrada y genera de forma autorregresiva o directa los 12 fotogramas siguientes. La variante aqui publicada usa un schedule de learning rate coseno durante 50 epocas.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un conjunto de datos derivado de la reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. La tarea es la prediccion de viento a 10 metros con horizonte de 12 horas. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo fisico y no linguistico. Tampoco se detalla la composicion exacta del split de entrenamiento/validacion/test mas alla del benchmark WeatherBench.

La innovacion principal de TAU frente a alternativas como ConvLSTM o SimVP es el uso de atencion temporal para capturar dependencias de largo alcance en la dimension temporal sin un coste cuadratico excesivo, manteniendo un numero de parametros muy contenido (12,22 M). El checkpoint publicado es un espejo no oficial: el autor declara que los pesos son bit-identicos al `.pth` original y que la carga estricta con OpenSTL v0.3.0 se ha verificado en CPU.

## Capacidades

- Prediccion de las componentes u y v del viento a 10 metros sobre una rejilla global de 32 x 64 celdas (5.625 grados).
- Pronostico a 12 horas vista, partiendo de 12 horas de observaciones.
- Generacion de secuencias espacio-temporales completas (12 x 2 x 32 x 64) en una sola pasada.
- Inferencia rapida: 505 FPS segun la documentacion de OpenSTL, adecuada para experimentacion iterativa.
- Ejecucion en CPU y GPU sin requisitos de memoria elevados.
- Integracion con el framework OpenSTL para entrenamiento, evaluacion y comparacion con otros metodos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente predictivo.
- No tiene capacidades multilingues ni de generacion de texto.

## Casos de uso

- Investigacion en prediccion espacio-temporal: sirve como baseline reproducible para comparar metodos como SimVP, ConvLSTM o PredRNN sobre WeatherBench, gracias a sus pesos publicos y a la integracion con OpenSTL.
- Nowcasting de viento a corto plazo: el modelo puede generar pronosticos de las componentes u/v a 12 horas en una rejilla global de baja resolucion, util para estudios de sensibilidad o para alimentar modelos de mayor resolucion como condicionamiento inicial.
- Docencia y formacion: al ser un modelo de 12,22 M de parametros y 6,70 GFLOPs, se puede entrenar y ejecutar en un portatil con GPU de consumo, lo que lo hace idoneo para cursos de aprendizaje profundo aplicado a ciencias del clima.
- Validacion de pipelines de datos ERA5: permite comprobar de extremo a extremo el preprocesado, la normalizacion y el remuestreo de ERA5 a 5.625 grados antes de escalar a modelos mayores.
- Prototipado de sistemas de alerta temprana: aunque la resolucion es baja, el modelo puede integrarse en un pipeline que combine varios checkpoints (viento, temperatura, presion) para generar mapas preliminares de riesgo.
- Benchmarking de hardware: con 505 FPS y 6,70 GFLOPs, es util para medir latencia y throughput de GPUs o CPUs en cargas de inferencia de vision cientifica.
- Generacion de datos sinteticos para aumento de dataset: las predicciones del modelo pueden usarse como pares entrada-salida adicionales en el entrenamiento de modelos mas grandes, siempre que se valide su calidad fisica.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,22 M | 6,70 G | 505 | 1,5925 | 0,8426 | 1,2619 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos (SimVP, ConvLSTM, PredRNN, etc.) para este checkpoint concreto. Las metricas corresponden a la tarea WeatherBench 5.625 grados, viento 10 m u/v, 12 a 12 horas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para un batch de tamano 1 (12,22 M de parametros, ~49 MB de pesos, mas activaciones de la secuencia 12 x 2 x 32 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 o H100. Para lotes grandes o entrenamiento, se recomienda A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), carga via `openstl_hub.py` o directamente con `safetensors`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 505 FPS segun la documentacion de OpenSTL, lo que equivale a unos 2 ms por inferencia en el hardware de referencia (no especificado). En CPU puede ser varias veces mas lento pero sigue siendo viable para experimentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL TAU (este) | 12,22 M | 12 h entrada / 12 h salida | 5.625 grados (32x64) | Apache-2.0 | Hugging Face y GitHub OpenSTL |
| SimVP (OpenSTL) | ~13 M (variante base) | 12 h / 12 h | 5.625 grados | Apache-2.0 | GitHub OpenSTL |
| ConvLSTM (OpenSTL) | ~14 M (variante base) | 12 h / 12 h | 5.625 grados | Apache-2.0 | GitHub OpenSTL |
| PredRNN (OpenSTL) | ~24 M (variante base) | 12 h / 12 h | 5.625 grados | Apache-2.0 | GitHub OpenSTL |

Los datos de parametros de los modelos comparativos son aproximados y proceden de la documentacion publica de OpenSTL; no se dispone de una comparacion de metricas MSE/MAE/RMSE en la informacion proporcionada para este checkpoint concreto frente a los demas. Se recomienda consultar la tabla de resultados del repositorio OpenSTL para una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: la resolucion de 5.625 grados es muy baja para uso meteorologico real; no sustituye a modelos numericos de prediccion como IFS o GFS.
- Entrenado solo para viento a 10 m (componentes u y v); no predice temperatura, presion, precipitacion ni otras variables.
- Horizonte limitado a 12 horas; no esta disenado para pronosticos a medio o largo plazo.
- Riesgo de deriva acumulada si se usa de forma autorregresiva mas alla de las 12 horas para las que fue entrenado.
- No se documentan sesgos especificos, pero al entrenarse sobre ERA5 puede heredar los sesgos de la reanalisis en regiones con cobertura observacional escasa (oceanos, latitudes altas, Africa subsahariana).
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir algunos usos derivados. Verificar antes de uso comercial.
- Es un espejo no oficial: aunque el autor declara verificacion bit a bit y carga estricta, no hay garantia de soporte por parte de los autores originales de OpenSTL.
- No apto para produccion critica sin validacion adicional contra observaciones reales y sin un pipeline de control de calidad.
- No dispone de documentacion sobre cuantizacion, por lo que no se puede asumir un comportamiento equivalente en FP16 o INT8 sin validacion empirica.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_tau_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper WeatherBench (Rasp et al., JAMES 2020): no disponible en la informacion proporcionada
- Paper TAU (Tan et al., CVPR 2023): no disponible en la informacion proporcionada
