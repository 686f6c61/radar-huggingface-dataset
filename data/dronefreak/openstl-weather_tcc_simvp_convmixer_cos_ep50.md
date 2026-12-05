# dronefreak/OpenSTL-weather_tcc_simvp_convmixer_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_convmixer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado para el benchmark WeatherBench a resolucion de 5.625 grados, concretamente para la variable de cobertura total de nubes (total cloud cover, tcc). El modelo aprende a predecir las 12 horas siguientes a partir de las 12 horas previas de observaciones, con una rejilla de 32 x 64 celdas y un unico canal de entrada y salida. Lo publica el usuario dronefreak como espejo no oficial del checkpoint original `weather_tcc_simvp_convmixer_cos_ep50.pth` del release `weather-5-625-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University).

La arquitectura es SimVP (Simplified Video Prediction) combinada con bloques ConvMixer, un diseno puramente convolucional sin atencion ni recurrencia, con 1,14 millones de parametros y 0,95 GFLOPs por muestra. El entrenamiento se realizo durante 50 epocas con un scheduler de tipo coseno. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un modelo de vision por video aplicado a prevision meteorologica, con una ventana fija de entrada y salida de 12 pasos temporales.

Su relevancia radica en que sirve como referencia ligera y reproducible para tareas de nowcasting meteorologico y como baseline de bajo coste computacional dentro del ecosistema OpenSTL. El repo incluye pesos safetensors bit-identicos al `.pth` original, un `config.json` con los hiperparametros registrados y un script `openstl_hub.py` que reconstruye el modelo y permite carga estricta en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ConvMixer (CNN espacio-temporal, sin atencion) |
| Parametros totales | 1.144.609 (1,14 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 frames de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (solo pesos completos safetensors y .pth) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch) |
| Entrada / salida | 12 x 1 x 32 x 64 (T x C x H x W) en ambos casos |
| Resolucion espacial | 5.625 grados (rejilla WeatherBench) |
| Variable objetivo | cobertura total de nubes (tcc) |
| FLOPs | 0,95 G |
| FPS | 1705 |
| Epocas de entrenamiento | 50, schedule coseno |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal completamente convolucional que codifica la secuencia de entrada con un encoder compartido, modela la evolucion temporal con un modulo de traduccion (translator) y decodifica la secuencia futura con un decoder simetrico. En esta variante, los bloques del translator se sustituyen por bloques ConvMixer, que combinan convoluciones depthwise de kernel grande con mezclas pointwise 1x1 para capturar dependencias espaciales y temporales sin mecanismos de atencion. El resultado es un modelo muy compacto (1,14 M de parametros) y rapido (1705 FPS), adecuado para inferencia en CPU o GPU de gama baja.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset derivado de la reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. La tarea concreta es predecir 12 horas futuras de cobertura nubosa a partir de 12 horas pasadas. El checkpoint corresponde a 50 epocas con schedule coseno. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de refinamiento posteriores (RLHF, DPO u otras), algo esperable en un modelo de vision de este tipo. La model card indica que las metricas publicadas provienen de la documentacion de OpenSTL y no fueron re-medidas por el autor del espejo.

## Capacidades

- Prediccion espacio-temporal de video: genera 12 frames futuros a partir de 12 frames de entrada, manteniendo la forma (T=12, C=1, H=32, W=64).
- Prevision meteorologica de corto plazo (nowcasting): especializado en cobertura total de nubes a resolucion de 5.625 grados sobre la rejilla WeatherBench.
- Inferencia determinista y rapida: 1705 FPS y 0,95 GFLOPs por muestra, lo que permite ejecucion en CPU y en GPUs de consumo.
- Carga reproducible: pesos safetensors bit-identicos al `.pth` original, verificados con round-trip estricto y forward pass en CPU con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la prediccion de video meteorologico.

## Casos de uso

- Nowcasting de nubosidad a escala planetaria: dado un cubo de 12 horas de cobertura nubosa a 5.625 grados, el modelo produce las 12 horas siguientes en milisegundos, util para prototipos de prevision a muy corto plazo y para comparar con modelos fisicos o de mayor resolucion.
- Baseline en investigacion de prediccion espacio-temporal: sirve como referencia ligera (1,14 M de parametros) frente a arquitecturas mas pesadas (transformers, modelos difusos) en experimentos de OpenSTL y WeatherBench, permitiendo aislar el efecto de la arquitectura con un coste computacional minimo.
- Docencia y formacion: su tamano reducido y su naturaleza convolucional lo hacen idoneo para explicar tecnicas de prediccion de video, schedulers de entrenamiento y evaluacion con MSE, MAE y RMSE en cursos de aprendizaje profundo aplicado a ciencias del clima.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU a 1705 FPS, puede integrarse en pipelines de validacion o en notebooks sin GPU, por ejemplo en estaciones de trabajo de laboratorios o en entornos docentes.
- Generacion de secuencias sinteticas para data augmentation: las predicciones del modelo pueden usarse para aumentar datasets de entrenamiento de otros modelos meteorologicos o para pruebas de robustez de pipelines de asimilacion de datos.
- Comparacion de estrategias de entrenamiento: el checkpoint con schedule coseno y 50 epocas permite contrastar con otras variantes del mismo modelo (por ejemplo, distintas epocas o schedulers) para estudiar el impacto en MSE y RMSE dentro del benchmark WeatherBench.
- Integracion en el ecosistema OpenSTL: mediante `openstl_hub.py` se puede cargar el modelo de forma estricta y encadenarlo con las utilidades de evaluacion de OpenSTL para reproducir las metricas publicadas o ejecutar experimentos derivados.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 1,13 M | 0,95 G | 1705 | 0,04717 | 0,14874 | 0,21718 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla. Las metricas corresponden a la variable tcc de WeatherBench a 5.625 grados con ventana 12 a 12 horas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 1,14 M de parametros y entradas de 12 x 1 x 32 x 64. Cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una GTX 1650 rinden de sobra; el cuello de botella no sera la GPU.
- Cabe en GPU de consumo: si, en todas las gamas actuales, y tambien en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (`timm<=0.6.11`), carga via `openstl_hub.py` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1705 FPS segun la documentacion de OpenSTL, equivalente a unos 0,6 ms por muestra en el hardware de referencia no especificado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados numericos de otros checkpoints de OpenSTL o de modelos comparables (por ejemplo, variantes SimVP sin ConvMixer, PredRNN, SwinLSTM o Earthformer) sobre la misma variable y resolucion. La model card solo incluye la fila correspondiente a este checkpoint. Por tanto, la comparativa cuantitativa se considera no disponible.

A nivel cualitativo, este checkpoint se situa en la categoria de modelos ligeros de prediccion espacio-temporal para WeatherBench 5.625 grados, con 1,14 M de parametros y 0,95 GFLOPs, dentro del conjunto de variantes evaluadas en el paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track).

## Limitaciones y advertencias

- Es un espejo no oficial: el autor no esta afiliado ni respaldado por los autores de OpenSTL. Los pesos son bit-identicos al `.pth` original, pero las metricas no han sido re-evaluadas.
- Modelo altamente especializado: solo predice cobertura total de nubes a 5.625 grados con ventana fija 12 a 12 horas. No es extrapolable a otras variables, resoluciones o longitudes de secuencia sin reentrenamiento.
- Ventana fija: la forma de entrada y salida esta fijada en 12 x 1 x 32 x 64; no admite contextos variables ni secuencias mas largas.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes: como todo modelo de prevision, puede generar campos suavizados o poco realistas en regimenes extremos; no sustituye a modelos fisicos operativos.
- Sesgos derivados de los datos: entrenado sobre ERA5 remuestreado a 5.625 grados, hereda los sesgos y la cobertura espacio-temporal de la reanalisis, con posible infrarepresentacion de fenomenos de escala subgrid.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento (ERA5, Copernicus Climate Change Service) tienen sus propios terminos que pueden restringir ciertos usos derivados. Conviene revisar la licencia de Copernicus antes de un uso comercial.
- Sin soporte de cuantizacion documentado: solo se distribuyen pesos en safetensors y `.pth`; no hay versiones GGUF, AWQ ni GPTQ.
- Dependencia de version: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.
- No apto para produccion critica: es un checkpoint de investigacion y benchmark, no un sistema operativo de prevision meteorologica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_convmixer_cos_ep50
- Repo agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (arXiv 2306.11249): https://arxiv.org/abs/2306.11249
- Paper ConvMixer (referenciado en la model card, cita requerida): no disponible enlace directo en la informacion proporcionada
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
