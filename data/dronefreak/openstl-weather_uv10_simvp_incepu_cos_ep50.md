# dronefreak/OpenSTL-weather_uv10_simvp_incepu_cos_ep50

## Resumen

Este repositorio contiene un checkpoint de SimVP con codificador IncepU, entrenado para predicción espacio-temporal de las componentes u y v del viento a 10 metros sobre la superficie, dentro del benchmark WeatherBench a resolución de 5.625 grados. El modelo toma 12 fotogramas horarios de entrada con forma 12 x 2 x 32 x 64 y predice los 12 fotogramas siguientes, es decir, un pronóstico determinista a 12 horas en rejilla de baja resolución. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del proyecto OpenSTL, publicado en el track de datasets y benchmarks de NeurIPS 2023.

El checkpoint original (`weather_uv10_simvp_incepu_cos_ep50.pth`) forma parte de la release oficial de pesos de OpenSTL y este repositorio es un mirror no oficial que añade una copia en safetensors verificada como idéntica a nivel de bits, un `config.json` con los hiperparámetros registrados y un cargador (`openstl_hub.py`). No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y sus 14,67 millones de parámetros corresponden a un predictor convolucional puro de vídeo meteorológico.

Su relevancia es la de un baseline reproducible y ligero (8,04 GFLOPs, 154 FPS según la documentación de OpenSTL) para experimentos de nowcasting y como punto de partida para comparar arquitecturas espacio-temporales sobre ERA5 regrillado. La licencia es Apache-2.0, aunque los datos de entrenamiento derivados de ERA5 tienen sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con codificador IncepU (red convolucional espacio-temporal, no transformer) |
| Parametros totales | 14.666.338 (14,67 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, presumiblemente fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |

Datos adicionales: forma de entrada 12 x 2 x 32 x 64, forma de salida 12 x 2 x 32 x 64, 8,04 GFLOPs, 154 FPS, entrenamiento de 50 épocas con schedule coseno, tamaño de repositorio 0,1 GB.

## Arquitectura y entrenamiento

SimVP es un traductor espacio-temporal completamente convolucional que aprende la evolución de un campo físico a partir de una secuencia de observaciones. El codificador IncepU procesa cada fotograma con bloques de convolución de tipo Inception; el predictor intermedio modela la dinámica temporal sobre las representaciones latentes, y el decodificador reconstruye los fotogramas futuros. La variante aquí publicada sustituye el codificador estándar por IncepU, lo que reduce el coste computacional manteniendo capacidad expresiva en la extracción de patrones espaciales.

El entrenamiento se realizó durante 50 épocas con schedule coseno sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 regrillado a 5.625 grados por el Copernicus Climate Change Service. La tarea es predicción determinista de las componentes u y v del viento a 10 m, con horizonte de 12 horas y paso horario. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable al no tratarse de un modelo generativo de lenguaje. El mirror verifica carga estricta y forward en CPU con OpenSTL v0.3.0, pero no reevalúa las métricas.

## Capacidades

- Predicción espacio-temporal determinista de campos de viento (componentes u y v a 10 m) a 12 horas vista.
- Pronóstico sobre rejilla regular de 32 x 64 celdas a resolución 5.625 grados.
- Procesamiento por lotes de secuencias de 12 fotogramas de entrada con canal doble.
- Inferencia rápida en CPU y GPU por su reducido tamaño (14,67 M de parámetros, 154 FPS declarados).
- Integración con el ecosistema OpenSTL mediante el cargador `openstl_hub.py` y carga estricta de pesos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Baseline de investigación en nowcasting: sirve como referencia reproducible para comparar nuevas arquitecturas espacio-temporales sobre WeatherBench 5.625 grados, ya que sus métricas (MSE 1.9993, MAE 0.9510, RMSE 1.4140) están publicadas y el checkpoint es cargable de forma estricta.
- Prototipado rápido de pipelines meteorológicos: al ocupar 0,1 GB y ejecutar a 154 FPS, permite montar demos de predicción de viento en portátiles o CPUs sin infraestructura dedicada.
- Docencia y experimentación con ERA5: útil para ilustrar cómo una CNN espacio-temporal aprende dinámica atmosférica a baja resolución, con datos de entrada normalizados en [0, 1].
- Validación de herramientas de carga y conversión: el repositorio incluye safetensors verificado bit a bit frente al .pth, lo que lo convierte en un caso de prueba para pipelines de conversión de pesos.
- Generación de campos sintéticos de viento para pruebas de sistemas downstream: se pueden producir secuencias de 12 horas coherentes para alimentar simuladores o tests de integración que no requieran precisión operativa.
- Comparación de schedules de entrenamiento: al estar entrenado con schedule coseno en 50 épocas, sirve para contrastar frente a variantes con otras políticas de learning rate en el mismo benchmark.
- Experimentos de superresolución o downscaling: las salidas a 5.625 grados pueden usarse como condición de entrada para modelos de mayor resolución en estudios de cascada.

## Benchmarks y rendimiento

Resultados publicados en la documentación de OpenSTL para este checkpoint (no reevaluados en el mirror):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 14,67 M | 8,04 G | 154 | 1,9993 | 0,9510 | 1,4140 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para lotes pequeños, dado el tamaño de 14,67 M de parámetros y entradas de 12 x 2 x 32 x 64.
- GPU recomendadas: cualquier GPU moderna es sobrada; una RTX 3060, RTX 4090, A100 o H100 ejecutarían el modelo con holgura. Para producción a gran escala, una T4 o L4 es suficiente.
- Cabe en cualquier GPU de consumo e incluso en CPU: el forward en CPU está verificado por el autor del mirror.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 154 FPS declarados en la documentación de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + IncepU (este) | 14,67 M | 12 -> 12 pasos | Viento u/v 10 m, WeatherBench 5.625° | Apache-2.0 | Hugging Face (mirror) y release OpenSTL |
| Otras variantes OpenSTL (p. ej. PredRNN, ConvLSTM, PhyDNet) | no disponible en la información | 12 -> 12 pasos | Misma tarea WeatherBench | Apache-2.0 | Release OpenSTL |
| SimVP con codificador estándar | no disponible en la información | 12 -> 12 pasos | Misma tarea WeatherBench | Apache-2.0 | Release OpenSTL |

No se dispone en la información proporcionada de métricas de las alternativas para establecer una comparación cuantitativa; la comparativa se limita a la disponibilidad y la licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta instrucciones en lenguaje natural.
- Resolución muy baja (5.625 grados, rejilla 32 x 64): inadecuado para predicción operativa; su uso es de investigación y benchmarking.
- Horizonte fijo de 12 horas y ventana de entrada fija de 12 pasos; no admite contextos variables sin reentrenamiento o adaptación.
- Predicción determinista: no proporciona incertidumbre ni ensembles.
- Riesgo de deriva y suavizado excesivo en horizontes largos, habitual en modelos convolucionales de este tipo; no se documenta análisis de error por variable o región.
- Solo cubre las componentes u y v del viento a 10 m; no predice temperatura, presión, precipitación ni otras variables.
- Los datos de entrenamiento derivan de ERA5, cuyas condiciones de uso (Copernicus Climate Change Service) pueden restringir usos comerciales aunque el código y los pesos sean Apache-2.0.
- Mirror no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido reevaluadas.
- Dependencia de versiones concretas: OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.
- Sin información sobre sesgos geográficos o estacionales del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_incepu_cos_ep50
- Repositorio agregado WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la información proporcionada
