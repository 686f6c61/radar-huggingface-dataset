# dronefreak/OpenSTL-weather_r_predrnnv2_cos_ep50

## Resumen

OpenSTL-weather_r_predrnnv2_cos_ep50 es un checkpoint de prediccion espacio-temporal basado en PredRNN.V2, entrenado sobre el benchmark WeatherBench a resolucion de 5.625 grados para la variable de humedad relativa. Lo publica el usuario dronefreak como espejo no oficial del peso original `weather_r_predrnnv2_cos_ep50.pth` del repositorio OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo no es un LLM ni un transformer generativo de texto: es una red recurrente convolucional disenada para forecasting de video y series espacio-temporales, en este caso mapas meteorologicos.

La tarea concreta es la prediccion de 12 fotogramas futuros (12 horas a partir de 12 fotogramas observados) de un campo de humedad relativa de 32x64 celdas, con un unico canal. El checkpoint tiene 23,58 millones de parametros, se entreno durante 50 epocas con un schedule de learning rate coseno y se distribuye bajo licencia Apache-2.0. Su relevancia es acotada: no es un modelo de produccion para prediccion meteorologica real, sino una pieza de referencia reproducible dentro del ecosistema OpenSTL para comparar metodos de prediccion espacio-temporal.

El repo incluye el peso original en `.pth`, una copia bit-identica en safetensors, el log de entrenamiento, un `config.json` con los hiperparametros y un loader (`openstl_hub.py`) que reconstruye el modelo. No se han publicado resultados de benchmarks propios: las metricas que aparecen provienen de la documentacion de OpenSTL y no han sido re-medidas por el autor del espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (red recurrente convolucional espacio-temporal, reimplementacion de OpenSTL) |
| Parametros totales | 23.584.768 (23,59 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 fotogramas de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en fp32 en safetensors y pth) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Entrada | tensor de forma 12 x 1 x 32 x 64 (T x C x H x W), valores en [0, 1] |
| Salida | tensor de forma 12 x 1 x 32 x 64 |
| Variable objetivo | humedad relativa (r) a 5.625 grados |
| FLOPs | 279 G |
| FPS | 22 |
| Entrenamiento | 50 epocas, schedule coseno |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

PredRNN.V2 es una red recurrente espacio-temporal con celdas convolucionales que mantienen un estado espacial y otro temporal, disenada para forecasting de video. OpenSTL la reimplementa dentro de su framework unificado de prediccion espacio-temporal. El modelo opera sobre secuencias fijas: recibe 12 fotogramas de un canal de 32x64 y genera 12 fotogramas futuros, sin mecanismo de atencion ni contexto variable. Los detalles internos de la celda (dimensiones ocultas, numero de capas) no se detallan en la informacion proporcionada mas alla de los hiperparametros registrados en `config.json`.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset derivado de reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. Se ejecutaron 50 epocas con schedule coseno. No se documenta el numero total de tokens ni pasos, ni si hubo tecnicas de regularizacion adicionales. El autor del espejo no re-entreno ni re-evaluo el modelo: verifico que la carga estricta funciona con OpenSTL v0.3.0 y que el forward en CPU produce resultados, con SHA-256 de cada fichero.

## Capacidades

- Prediccion espacio-temporal de campos de humedad relativa a 12 horas vista.
- Forecasting autorregresivo de secuencias de video de un canal (12 frames de entrada, 12 de salida).
- Modelado de dependencias espaciales y temporales mediante celdas recurrentes convolucionales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general ni audio.
- Carga reproducible mediante `openstl_hub.load_openstl` con reconstruccion estricta desde el log.

## Casos de uso

- Reproduccion de resultados academicos: sirve para replicar la fila de PredRNN.V2 en WeatherBench 5.625 grados dentro de OpenSTL y comparar con otros metodos del benchmark sin reentrenar.
- Baseline en investigacion de prediccion espacio-temporal: util como referencia de 23,59 M de parametros y 279 G FLOPs frente a arquitecturas mas recientes (SimVP, SwinLSTM, etc.).
- Docencia y demos de forecasting meteorologico: el GIF incluido y el loader permiten mostrar la comparacion entre ground truth y prediccion en un notebook.
- Pruebas de integracion de pipelines OpenSTL: valida el flujo de carga, forward en CPU y exportacion a safetensors en un entorno controlado.
- Experimentos de downscaling o transferencia: punto de partida para fine-tuning sobre otras variables o resoluciones dentro del mismo framework.
- Validacion de infraestructura de serving de modelos no-LLM: al ser pequeno (0,2 GB) y rapido (22 FPS), sirve para probar endpoints de inferencia por lotes.

## Benchmarks y rendimiento

Datos de la documentacion de OpenSTL, no re-medidos por el autor del espejo.

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 23,59 M | 279 G | 22 | 36,508 | 4,087 | 6,042 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark para esta misma variable y resolucion.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para inferencia por lotes pequenos; el modelo ocupa unos 94 MB en pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe en GPU de consumo y en CPU: el forward en CPU esta verificado por el autor del espejo.
- Despliegue: carga directa con PyTorch y el loader `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Throughput: 22 FPS segun la documentacion de OpenSTL; latencia por muestra no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN.V2 (este) | 23,59 M | 12 -> 12 frames, 32x64 | Humedad relativa WeatherBench 5.625° | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL SimVP | no disponible en la informacion | misma ventana | mismo benchmark | Apache-2.0 | repo OpenSTL |
| OpenSTL SwinLSTM | no disponible en la informacion | misma ventana | mismo benchmark | Apache-2.0 | repo OpenSTL |
| PredRNN.V2 original (Wang et al.) | no disponible en la informacion | variable | video prediction generico | no disponible | repo original |

Los datos de SimVP y SwinLSTM no se detallan en la informacion proporcionada; se citan como alternativas del mismo benchmark sin cifras concretas.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para prediccion meteorologica operativa ni para toma de decisiones reales.
- Resolucion muy baja (5.625 grados) y una sola variable (humedad relativa); no generaliza a otras variables sin reentrenar.
- Ventana fija de 12 horas vista y 12 horas predichas; no admite contexto variable ni secuencias mas largas.
- No es un modelo linguistico: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de deriva acumulada en predicciones autorregresivas mas alla de las 12 horas.
- Espejo no oficial: el autor no esta afiliado a OpenSTL ni a los autores de PredRNN.V2; cambios o retirada pueden solicitarlo por discussion.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus que puede restringir ciertos usos derivados, independientemente de la Apache-2.0 del codigo y pesos.
- Las metricas no han sido re-evaluadas por el autor del espejo; provienen de la documentacion de OpenSTL.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_predrnnv2_cos_ep50
- Repo espejo del benchmark: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
