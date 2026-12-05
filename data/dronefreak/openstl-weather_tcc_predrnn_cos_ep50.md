# dronefreak/OpenSTL-weather_tcc_predrnn_cos_ep50

## Resumen

OpenSTL-weather_tcc_predrnn_cos_ep50 es un checkpoint de PredRNN entrenado para predicción espacio-temporal de cobertura nubosa total (total cloud cover, tcc) sobre el benchmark WeatherBench a resolución de 5.625°. Lo publica el usuario dronefreak como espejo no oficial del peso original `weather_tcc_predrnn_cos_ep50.pth` incluido en la release `weather-5-625-weights` del repositorio OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023.

El modelo resuelve una tarea de video-prediction aplicada a meteorología: recibe 12 fotogramas horarios de una variable escalar en una rejilla de 32×64 celdas y predice los 12 fotogramas siguientes, es decir, un horizonte de pronóstico de 12 horas. Con 23,57 millones de parámetros y 278 GFLOPs por muestra, es un modelo compacto pensado como baseline reproducible, no como sistema operativo de pronóstico.

Su relevancia es doble: por un lado sirve como referencia metodológica dentro de OpenSTL para comparar arquitecturas recurrentes espacio-temporales (PredRNN, ConvLSTM, SimVP, etc.) sobre WeatherBench; por otro, su tamaño reducido y su licencia Apache-2.0 lo hacen utilizable en entornos con recursos limitados para experimentación académica y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (red recurrente espacio-temporal con memoria dual, reimplementada en OpenSTL) |
| Parametros totales | 23.568.384 (23,57 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no disponible (modelo no lingüístico; entrada numérica de rejilla) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| Dimensiones de entrada | 12 × 1 × 32 × 64 (T × C × H × W), valores en [0, 1] |
| Dimensiones de salida | 12 × 1 × 32 × 64 |
| Resolución espacial | 5.625° (rejilla WeatherBench de 32×64) |
| FLOPs por muestra | 278 G |
| FPS reportado | 22 |

## Arquitectura y entrenamiento

PredRNN es una arquitectura recurrente espacio-temporal que sustituye las celdas LSTM convencionales por celdas convolucionales con un estado de memoria adicional denominado memoria espacio-temporal (spatio-temporal memory, ST-LSTM). Este estado se propaga tanto en el tiempo como entre capas, lo que permite capturar dependencias de largo alcance en secuencias de mapas. La reimplementación de OpenSTL mantiene esta estructura y la adapta a la interfaz uniforme del benchmark, con entrada y salida de 12 pasos cada una sobre un único canal.

El entrenamiento se realizó durante 50 épocas con un scheduler de tasa de aprendizaje coseno sobre WeatherBench, un conjunto de reanálisis ERA5 del Copernicus Climate Change Service remuestreado a 5.625°, en la variable de cobertura nubosa total. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset más allá de la fuente ERA5/WeatherBench, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint es un espejo bit a bit del peso original, verificado con carga estricta y forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Predicción determinista de mapas de cobertura nubosa total a 12 horas vista, en rejilla de 32×64 y resolución de 5.625°.
- Modelado de dinámica espacio-temporal mediante memoria recurrente dual (PredRNN).
- Pronóstico multi-paso (12 fotogramas de salida) a partir de 12 fotogramas de entrada.
- Entrada y salida normalizadas en el rango [0, 1], aptas para integrarse en pipelines de evaluación de OpenSTL.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües, de visión general, audio ni modo thinking.
- Compatible con la API `_predict` de OpenSTL para integración en scripts de evaluación y comparación de baselines.

## Casos de uso

- Evaluación de baselines en investigación: usar el checkpoint como referencia PredRNN en experimentos que comparen arquitecturas espacio-temporales sobre WeatherBench, aprovechando que las métricas publicadas (MSE 0.05504, MAE 0.15877, RMSE 0.23461) permiten reproducir la comparación sin reentrenar.
- Prototipado de pronóstico de nubosidad a corto plazo: integrar el modelo en un script que consuma mapas ERA5 remuestreados a 5.625° y genere pronósticos de 12 horas para estudios de sensibilidad, dado su bajo coste computacional (23,57 M de parámetros).
- Docencia y formación: ilustrar el funcionamiento de modelos recurrentes espacio-temporales con un checkpoint pequeño que cabe en cualquier GPU consumer y que se carga con pocas líneas de código mediante `openstl_hub.py`.
- Validación de pipelines de datos meteorológicos: comprobar la cadena de preprocesado (remuestreo a 32×64, normalización a [0, 1], construcción de ventanas de 12 pasos) antes de pasar a modelos mayores, usando este modelo como smoke test.
- Investigación sobre incertidumbre y calibración: al ser determinista, sirve como punto de partida para comparar con variantes probabilísticas o de ensamble en la misma tarea y resolución.
- Benchmarking de hardware y despliegue: medir latencia y throughput (22 FPS reportados) en distintas GPUs para estimar costes de inferencia de modelos espacio-temporales pequeños en entornos de producción experimental.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 23,57 M | 278 G | 22 | 0,05504 | 0,15877 | 0,23461 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre la misma tarea y resolución.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (23,57 M de parámetros, ~94 MB de pesos) más el espacio de activaciones para un lote de 12×1×32×64, por lo que en la práctica cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no requiere GPU de datacenter; una RTX 3060, RTX 4060 o incluso una GTX 1650 son suficientes. Para lotes grandes o barridos de evaluación, una RTX 4090 o A100 aportan margen.
- Cabe holgadamente en GPU consumer, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), carga mediante `openstl_hub.py` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 22 FPS reportados en la documentación de OpenSTL; no se especifica el hardware empleado para esa medición.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros modelos sobre la misma tarea (cobertura nubosa total, 5.625°, 12→12 h) que permitan una comparación numérica fiable. Como referencia cualitativa dentro de OpenSTL, PredRNN se sitúa en la familia de métodos recurrentes espacio-temporales junto a ConvLSTM y MIM, frente a los métodos convolucionales como SimVP, pero no se aportan métricas comparativas en esta ficha.

| Modelo | Params | Contexto temporal | MSE (tcc 5.625°) | Licencia |
|---|---|---|---|---|
| PredRNN (este checkpoint) | 23,57 M | 12 → 12 pasos | 0,05504 | Apache-2.0 |
| Otros modelos OpenSTL | no disponible | no disponible | no disponible | Apache-2.0 |

## Limitaciones y advertencias

- Modelo determinista: no proporciona incertidumbre ni ensambles, lo que limita su uso en pronóstico operativo.
- Resolución gruesa de 5.625° (32×64 celdas): no apta para predicción local o regional de alta resolución.
- Entrenado únicamente para cobertura nubosa total; no generaliza a otras variables meteorológicas sin reentrenamiento.
- Horizonte fijo de 12 horas; no soporta ventanas de contexto o predicción distintas sin cambios en la arquitectura.
- Riesgo de deriva y acumulación de error en pronósticos multi-paso, habitual en modelos recurrentes espacio-temporales.
- Es un espejo no oficial: el autor no está afiliado a OpenSTL ni a los autores de PredRNN; las métricas no han sido re-evaluadas.
- Los datos de entrenamiento derivan de ERA5 (Copernicus Climate Change Service), cuya licencia puede imponer restricciones adicionales al uso de derivados, más allá de la Apache-2.0 del código y los pesos.
- No dispone de documentación sobre sesgos; al no ser un modelo lingüístico, los sesgos relevantes serían los del reanálisis ERA5 subyacente.
- Descargas y likes nulos en el momento de la ficha: no hay evidencia de uso comunitario ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_predrnn_cos_ep50
- Repositorio benchmark del autor: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
