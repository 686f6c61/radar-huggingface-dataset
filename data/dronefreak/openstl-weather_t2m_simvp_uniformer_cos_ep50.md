# dronefreak/OpenSTL-weather_t2m_simvp_uniformer_cos_ep50

## Resumen

OpenSTL-weather_t2m_simvp_uniformer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre WeatherBench para la variable temperatura a 2 metros (t2m), con resolucion de 5.625 grados. No es un modelo de lenguaje: es un modelo de vision por video adaptado a forecasting meteorologico, que recibe 12 fotogramas de entrada (12 horas de observaciones) y predice los 12 fotogramas siguientes (12 horas futuras). Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, publicado en NeurIPS 2023 Datasets and Benchmarks Track.

El modelo combina la arquitectura SimVP (un encoder-decoder convolucional puro de prediccion de video) con un bloque UniFormer como componente de atencion espacial. Tiene 12.031.265 parametros y un coste de 7.45 GFLOPs por inferencia, lo que lo situa en la categoria de modelos ligeros desplegables en CPU. La entrada y salida tienen forma 12 x 1 x 32 x 64 (tiempo, canal, latitud, longitud), es decir, una unica variable atmosferica sobre una rejilla global de baja resolucion.

Este repositorio es un mirror no oficial del checkpoint original `weather_t2m_simvp_uniformer_cos_ep50.pth` de la release `weather-5-625-weights` de OpenSTL, convertido a safetensors con verificacion bit-exacta. Su relevancia practica es servir como referencia reproducible del benchmark WeatherBench para comparar metodos de prediccion espacio-temporal, no como sistema operativo de prediccion meteorologica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) + UniFormer (atencion) |
| Parametros totales | 12.031.265 (12.03M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors FP32; sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch (.pth original) |
| Entrada / salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 |
| Coste computacional | 7.45 GFLOPs por inferencia |
| Throughput publicado | 465 FPS |
| Resolucion espacial | 5.625 grados (rejilla 32 x 64) |
| Variable objetivo | temperatura a 2 m (t2m) |
| Epocas de entrenamiento | 50, schedule coseno |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que prescinde de recurrencia y de atencion global: usa un encoder convolucional que comprime la dimension espacio-temporal, un translator que modela la evolucion temporal en el espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante, el translator incorpora bloques UniFormer, que combinan atencion local (convoluciones) y atencion global (self-attention) para capturar dependencias espaciales a distintas escalas en la rejilla atmosferica. El resultado es un modelo puramente feed-forward, sin estado recurrente, lo que explica su elevado throughput (465 FPS).

El entrenamiento se realizo durante 50 epocas con schedule coseno sobre WeatherBench, un benchmark construido a partir de reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. La tarea es forecasting determinista de 12 a 12 horas de t2m. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de regularizacion adicionales mas alla del schedule coseno. Las metricas publicadas (MSE 1.204, MAE 0.6885, RMSE 1.097) proceden de la documentacion de OpenSTL y no han sido re-medidas en este mirror.

## Capacidades

- Prediccion espacio-temporal determinista de temperatura a 2 m sobre rejilla global de 5.625 grados.
- Forecasting multi-paso: genera 12 pasos temporales futuros a partir de 12 pasos observados en una sola pasada.
- Modelado de dependencias espaciales de largo alcance mediante los bloques UniFormer.
- Inferencia en CPU a velocidad interactiva (465 FPS publicados, 7.45 GFLOPs).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues ni de vision general: opera solo sobre tensores numericos de la variable t2m.
- No dispone de thinking mode, audio ni otras modalidades.

## Casos de uso

- Benchmark de metodos de prediccion espacio-temporal: sirve como linea base reproducible de SimVP+UniFormer sobre WeatherBench t2m para comparar nuevos metodos con las mismas metricas (MSE, MAE, RMSE) y el mismo protocolo 12→12.
- Prototipado de pipelines de forecasting meteorologico: al ser un modelo de 12M de parametros y 7.45 GFLOPs, permite iterar rapidamente en local sobre datos ERA5 remuestreados antes de escalar a modelos mayores.
- Educacion e investigacion: util para estudiar el efecto de bloques de atencion (UniFormer) frente a convoluciones puras en tareas de video-prediction aplicadas a ciencias del clima.
- Validacion de infraestructura de inferencia: su bajo coste permite probar frameworks de serving, conversion a ONNX/TensorRT o despliegue en CPU sin GPU dedicada.
- Generacion de escenarios sinteticos de temperatura a baja resolucion: util como generador rapido de trayectorias t2m para aumentar datasets de entrenamiento de modelos posteriores.
- Reproducibilidad de resultados publicados: el mirror incluye el checkpoint original, el log de entrenamiento y un loader estricto, lo que facilita replicar las cifras del paper de OpenSTL sin depender de la release de GitHub.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 12.02M | 7.45G | 465 | 1.204 | 0.6885 | 1.097 |

Datos tomados de la documentacion de OpenSTL; no re-medidos en este mirror. No se dispone de comparaciones con otros metodos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (12M de parametros mas activaciones de 12 x 1 x 32 x 64); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; el modelo esta disenado para ejecutarse incluso en CPU. Una RTX 4090 o A100 queda sobredimensionada para este checkpoint.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3050, etc.).
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido; OpenSTL v0.3.0; conversion a ONNX/TorchScript posible aunque no documentada en la informacion disponible.
- Latencia y throughput: 465 FPS publicados, equivalente a unos 2.15 ms por inferencia en el hardware de referencia (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+UniFormer (este) | 12.03M | 12 → 12 pasos, 5.625 grados | t2m WeatherBench | Apache-2.0 | Hugging Face (mirror) |
| OpenSTL SimVP (variante base) | no disponible en la informacion | 12 → 12 pasos | forecasting espacio-temporal | Apache-2.0 | GitHub OpenSTL |
| OpenSTL SimVP+HorNet | no disponible en la informacion | 12 → 12 pasos | forecasting espacio-temporal | Apache-2.0 | GitHub OpenSTL |
| Otros metodos WeatherBench (p. ej. ConvLSTM) | no disponible en la informacion | variable | forecasting meteorologico | variable | literatura |

No se dispone de datos numericos comparativos de otras variantes en la informacion proporcionada; la comparativa se limita a la familia OpenSTL.

## Limitaciones y advertencias

- Modelo determinista: no produce incertidumbre ni ensembles; una sola prediccion por entrada.
- Resolucion muy baja (5.625 grados): no apto para prediccion operativa a escala regional o local.
- Una unica variable (t2m): no modela interacciones entre variables atmosfericas.
- Ventana fija de 12 horas de entrada y 12 de salida: no admite contextos mas largos sin reentrenamiento.
- Riesgo de deriva en predicciones multi-paso: al ser feed-forward sin recurrencia, los errores pueden acumularse en los pasos finales.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos aunque el codigo y los pesos sean Apache-2.0.
- Mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- Advertencia del autor del mirror: el checkpoint `weather_t2m_simvp_hornet_cos_ep50.pth` de la release original no contiene realmente una red HorNet, sino un SimVP+UniFormer; la fila HorNet de la tabla t2m debe interpretarse con cautela.
- Sin datos publicados sobre sesgos, robustez fuera de distribucion ni comportamiento en regimenes climaticos extremos.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_uniformer_cos_ep50
- Repo benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Licencia OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
