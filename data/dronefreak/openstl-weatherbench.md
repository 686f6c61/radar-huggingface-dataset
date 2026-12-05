# dronefreak/OpenSTL-WeatherBench

## Resumen

OpenSTL-WeatherBench es un repositorio de checkpoints preentrenados para predicción espacio-temporal de campos meteorológicos globales, publicado por el autor `dronefreak` como espejo no oficial de los pesos que el grupo OpenSTL (CAIRI AI Lab, Westlake University) distribuyó en su release de GitHub. El modelo resuelve la tarea de pronóstico a corto plazo: a partir de 12 horas observadas de campos globales a resolución 5.625° (rejilla de 32×64), predice las siguientes 12 horas para temperatura a 2 m (`t2m`), humedad relativa (`r`), viento a 10 m (`uv10`) y cobertura nubosa total (`tcc`).

No se trata de un único modelo, sino de una colección de 84 checkpoints que cubren distintas arquitecturas del ecosistema OpenSTL: desde ConvLSTM y la familia PredRNN hasta SimVP con metaformers (UniFormer, HorNet, MogaNet, MLPMixer, ConvNeXt, Swin) y variantes como PhyDNet, MAU, CrevNet, MIM, E3D-LSTM o DMVFN. Cada checkpoint se distribuye junto a su log de entrenamiento y una copia en `safetensors` con tensores idénticos al `state_dict` original.

La relevancia actual es doble: por un lado, sirve como referencia reproducible para investigar modelos de pronóstico meteorológico a corto plazo sobre WeatherBench (ERA5 regrillado); por otro, el autor añade un cargador (`openstl_hub.py`) que reconstruye cada arquitectura a partir de su log de entrenamiento, algo que la release original no ofrecía. El tamaño del repositorio (11,3 GB) refleja la cantidad de variantes incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de arquitecturas espacio-temporales (ConvLSTM, E3D-LSTM, PredRNN, PredRNN++, PredRNNv2, MIM, PredNet, PhyDNet, CrevNet, MAU, DMVFN, SimVP con metaformers: UniFormer, HorNet, MogaNet, MLPMixer, ConvNeXt, Swin, Inception, ViT, VAN, PoolFormer, etc.) |
| Parametros totales | Variable por checkpoint: desde ~3M (SimVP+ViT) hasta ~51M (E3D-LSTM) según la tabla del model zoo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 12 pasos temporales de entrada (12 horas) → 12 pasos de salida (12 horas); resolución espacial 32×64 a 5.625° |
| Tipos de cuantizacion | No disponible (pesos en precisión de entrenamiento, presumiblemente fp32) |
| Idiomas soportados | No aplica (modelo numérico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` y `.pth` (PyTorch), con logs de entrenamiento y GIFs de visualización |

## Arquitectura y entrenamiento

El repositorio agrupa implementaciones de OpenSTL (NeurIPS 2023 D&B, arXiv:2306.11249) sobre la tarea WeatherBench $12\rightarrow 12$ a 5.625°. Cada checkpoint corresponde a una arquitectura distinta: modelos recurrentes convolucionales (ConvLSTM, E3D-LSTM, PredRNN, PredRNN++, PredRNNv2, MIM), modelos con memoria o flujo físico (PhyDNet, CrevNet, MAU), modelos generativos de vídeo (DMVFN) y la familia SimVP (arXiv:2211.12509) combinada con metaformers. La entrada es un tensor de 12 fotogramas de campos meteorológicos en rejilla 32×64 y la salida son los 12 fotogramas siguientes.

El entrenamiento se realizó con optimizador Adam y scheduler de Cosine Annealing (sin warmup, learning rate mínimo 1e-6), 50 épocas y una sola GPU por configuración, según la documentación del model zoo. Los datos provienen de WeatherBench (Rasp et al., JAMES 2020), que es ERA5 del Servicio de Cambio Climático de Copernicus regrillado. No se especifica en la información disponible el número exacto de tokens o muestras de entrenamiento, ni si se aplicó RLHF/DPO (no aplica en este dominio). Como innovación destacable, el espejo añade `openstl_hub.py`, un cargador que reconstruye la arquitectura a partir del log de entrenamiento y corrige 28 enlaces del model zoo upstream con nombres de fichero erróneos.

## Capacidades

- Pronóstico espacio-temporal determinista de campos meteorológicos globales a 5.625° para las variables `t2m`, `r`, `uv10` y `tcc`.
- Predicción multi-paso: 12 horas de entrada generan 12 horas de salida horaria.
- Comparación controlada entre arquitecturas: el repositorio incluye 84 checkpoints con hiperparámetros homogéneos (50 épocas, Adam + Cosine Annealing), lo que permite ablaciones reproducibles.
- Carga programática mediante `openstl_hub.py`, que reconstruye cada red a partir de su log.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales: visualizaciones GIF incluidas para inspección cualitativa de predicciones; pesos en `safetensors` bit-idénticos a los `.pth` originales.

## Casos de uso

- Investigación en predicción espacio-temporal: usar los 84 checkpoints como línea base reproducible para comparar arquitecturas (ConvLSTM vs. SimVP+UniFormer vs. PredRNN) bajo el mismo protocolo de entrenamiento y las mismas métricas (MSE, MAE, SSIM, pSNR).
- Prototipado de pronóstico meteorológico a corto plazo: cargar un checkpoint de `t2m` con `openstl_hub.py` y generar pronósticos de 12 horas sobre ERA5 regrillado a 5.625° para experimentos de asimilación o evaluación.
- Docencia y formación: el conjunto de 84 modelos con logs permite ilustrar el impacto de la arquitectura (recurrente vs. feed-forward con metaformer) en tareas de video-prediction sin tener que reentrenar.
- Benchmarking de nuevos metaformers: sustituir el backbone de SimVP por una arquitectura propia y comparar contra los checkpoints publicados usando las mismas métricas y el mismo split de WeatherBench.
- Evaluación de robustez física: analizar el comportamiento de PhyDNet, CrevNet o MAU frente a modelos puramente data-driven en variables como `uv10` o `tcc`, donde las restricciones físicas pueden marcar diferencias.
- Reproducibilidad de publicaciones: el espejo resuelve enlaces roscos del release original (28 nombres de fichero erróneos) y ofrece `safetensors`, lo que facilita citar y reproducir resultados de OpenSTL en artículos.
- Integración en pipelines de investigación climática: cargar los pesos en PyTorch y encadenarlos con utilidades de evaluación de WeatherBench para estudiar errores por variable y horizonte temporal.

## Benchmarks y rendimiento

Resultados copiados de la documentación de OpenSTL (no remedidos en este espejo). Configuración $12\rightarrow 12$ sobre `t2m` (K), 50 épocas, una GPU. Métricas en tres ensayos.

| Método | Setting | Params | FLOPs | FPS (V100) | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|---|
| ConvLSTM | 50 epoch | 14.98M | 136G | 46 | 1.521 | 0.7949 | 1.233 |
| E3D-LSTM | 50 epoch | 51.09M | 169G | 35 | 1.592 | 0.8059 | 1.262 |

La información disponible solo incluye estas dos filas de la tabla completa; el resto de métodos (SimVP con metaformers, PredRNN, PhyDNet, etc.) no se han podido extraer de los datos proporcionados. No se han publicado en la información disponible resultados para `r`, `uv10` ni `tcc`.

## Requisitos de hardware

- VRAM estimada: los modelos más pequeños (SimVP+ViT, ~3M parámetros) caben en GPUs de consumo con 4-6 GB; los más grandes (E3D-LSTM, 51M parámetros) requieren del orden de 2-4 GB en fp32 para inferencia, más memoria para los tensores de activación de la ventana 12×32×64.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la documentación reporta FPS medidos en V100. Para entrenamiento se usó una sola GPU por configuración.
- ¿Cabe en GPU de consumo? Sí, todos los checkpoints listados (hasta ~51M parámetros) caben en RTX 3060/4060/4090 sin cuantización.
- Opciones de despliegue: PyTorch nativo con `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: FPS reportados en V100 de 46 (ConvLSTM) y 35 (E3D-LSTM); el resto de arquitecturas no tienen FPS disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Contexto temporal | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenSTL-WeatherBench (este repo) | Colección STL (ConvLSTM, SimVP, PredRNN, etc.) | 3M–51M según checkpoint | 12→12 h | 5.625° (32×64) | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL oficial (GitHub release) | Misma colección | Idénticos | 12→12 h | 5.625° y 1.40625° | Apache-2.0 | GitHub release + Baidu Cloud |
| WeatherBench baselines (Rasp et al.) | Modelos físicos y ML (IFS, persistencia, CNN) | No disponible | Variable | 5.625° y 1.40625° | Varía | Papers/WeatherBench |

La comparación con otros modelos de pronóstico ML de la literatura (FourCastNet, GraphCast, Pangu-Weather) no está disponible en la información proporcionada, y además operan a resoluciones y horizontes distintos, por lo que no serían directamente comparables.

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; cualquier problema de integridad debe contrastarse con el release original.
- Solo se distribuyen los pesos a 5.625°; los modelos a 1.40625° y los multivariable (MV) solo están en Baidu Cloud y no se han espejado.
- `weather_t2m_simvp_hornet_cos_ep50.pth` no contiene una red HorNet sino un SimVP+UniFormer; la fila HorNet de la tabla de `t2m` debe interpretarse con cautela.
- Los datos de entrenamiento derivan de ERA5 (Copernicus); su uso comercial queda sujeto a la licencia de Copernicus, independientemente de la Apache-2.0 de los pesos.
- Varias arquitecturas son reimplementaciones de OpenSTL de trabajos de terceros (ConvLSTM, PredNet, PredRNN, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN); la atribución debe incluir a los autores originales.
- Resolución gruesa (5.625°, ~600 km en el ecuador): no apta para pronóstico operativo de alta resolución.
- Horizonte limitado a 12 horas; el error acumulado crece con el paso temporal y no se documenta en la información disponible la curva de degradación.
- No es un modelo de lenguaje: no soporta instrucciones, tool calling ni agentes; las etiquetas de razonamiento tipo think no aplican.
- Riesgo de alucinación en sentido figurado: al ser un modelo determinista, puede generar campos suavizados o poco realistas en situaciones extremas no vistas en entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Release original de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Paper SimVP: https://arxiv.org/abs/2211.12509
- Paper WeatherBench: https://arxiv.org/abs/2002.00469
- Documentación del model zoo: https://github.com/chengtan9907/OpenSTL/tree/OpenSTL-Lightning/docs/en/model_zoos
- Configs WeatherBench t2m 5.625°: https://github.com/chengtan9907/OpenSTL/tree/OpenSTLv0.3.0/configs/weather/t2m_5_625/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
