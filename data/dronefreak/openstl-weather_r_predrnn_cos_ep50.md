# dronefreak/OpenSTL-weather_r_predrnn_cos_ep50

## Resumen

OpenSTL-weather_r_predrnn_cos_ep50 es un checkpoint de PredRNN entrenado para prediccion espacio-temporal sobre el benchmark WeatherBench a resolucion de 5.625 grados. Lo publica el usuario dronefreak como espejo no oficial del peso `weather_r_predrnn_cos_ep50.pth` del release `weather-5-625-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University), convertido a safetensors de forma bit-exacta. No es un modelo de lenguaje: es una red recurrente convolucional que predice 12 fotogramas futuros de humedad relativa a partir de 12 fotogramas observados.

El modelo resuelve un problema concreto de nowcasting meteorologico a baja resolucion: dado un tensor de entrada de forma 12 x 1 x 32 x 64 (12 pasos temporales, un canal, cuadricula 32 x 64), genera el mismo tensor 12 horas despues. Con 23,57 millones de parametros y 278 GFLOPs por inferencia, es un modelo ligero pensado para experimentacion reproducible en prediccion espacio-temporal, no para operaciones de produccion meteorologica.

Su relevancia actual es metodologica: forma parte del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), que estandariza la evaluacion de modelos de video-prediction aplicados a series climaticas. Permite reproducir la linea base PredRNN sobre WeatherBench sin reentrenar, comparar arquitecturas recurrentes frente a variantes transformer o SSM, y servir de punto de partida para fine-tuning en dominios con estructura espacio-temporal similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (recurrente convolucional espacio-temporal, reimplementacion de OpenSTL) |
| Parametros totales | 23.568.384 (23,57 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32; no se documentan variantes) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y `.pth` original; incluye `config.json` y `openstl_hub.py` |
| Forma de entrada/salida | 12 x 1 x 32 x 64 (entrada) y 12 x 1 x 32 x 64 (salida) |
| FLOPs por inferencia | 278 GFLOPs |
| FPS reportado | 22 |
| Tamano del repositorio | 0,2 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

PredRNN es una red recurrente con celdas espacio-temporales que propagan un estado de memoria vertical entre capas ademas del estado horizontal clasico, lo que permite modelar dependencias de corto y largo plazo en secuencias de imagenes. En esta implementacion de OpenSTL, el modelo opera sobre cuadriculas de 32 x 64 con un unico canal (humedad relativa) y produce predicciones autoregresivas para 12 pasos futuros. La forma concreta del tensor y los hiperparametros quedan registrados en `config.json`, reconstruido a partir del log de entrenamiento original.

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno, sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalizado y remuestreado a 5.625 grados por el Copernicus Climate Change Service. No se documentan en la informacion disponible el numero exacto de tokens o muestras, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica destacable es la estandarizacion del benchmark: OpenSTL fija splits, metricas y protocolos de evaluacion para que los resultados sean comparables entre metodos.

## Capacidades

- Prediccion espacio-temporal de series bidimensionales: dado un tensor 12 x 1 x 32 x 64, genera los 12 pasos siguientes.
- Modelado de dependencias temporales de hasta 24 pasos (12 observados mas 12 predichos) mediante memoria recurrente.
- Prediccion de humedad relativa a resolucion de 5.625 grados sobre la cuadricula WeatherBench.
- Evaluacion reproducible con las metricas estandar de OpenSTL (MSE, MAE, RMSE).
- Carga estricta y forward pass en CPU verificados con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Reproduccion de la linea base PredRNN en WeatherBench: cargar el checkpoint con `openstl_hub.py` y ejecutar `_predict` sobre el split de test para verificar las metricas publicadas (MSE 37.611, MAE 4.096, RMSE 6.133).
- Comparacion de arquitecturas espacio-temporales: usar este checkpoint como referencia recurrente frente a variantes transformer, SSM o hibridas del mismo benchmark para aislar el efecto de la arquitectura.
- Fine-tuning en dominios climaticos similares: reentrenar sobre variables como temperatura o presion a la misma resolucion para estudiar transferencia entre canales fisicos.
- Docencia e investigacion en prediccion de video: el modelo es lo bastante pequeno (23,57 M de parametros) para entrenar y evaluar en una unica GPU consumer, lo que facilita experimentos controlados.
- Prototipado de pipelines de nowcasting a baja resolucion: sirve para validar la infraestructura de inferencia (carga, preprocesado, postprocesado) antes de escalar a modelos de mayor resolucion.
- Analisis de sensibilidad a la ventana temporal: modificando `pre_seq_length` y `aft_seq_length` en la configuracion se puede estudiar como varia el error al ampliar el horizonte de prediccion.
- Benchmarking de hardware: con 278 GFLOPs y 22 FPS documentados, es util para medir throughput de GPUs en cargas de video-prediction.

## Benchmarks y rendimiento

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 23,57 M | 278 G | 22 | 37.611 | 4.096 | 6.133 |

Los valores proceden de la documentacion de OpenSTL y no han sido re-medidos por el autor del espejo. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de tamano 1, dado el reducido numero de parametros (23,57 M) y la forma fija 12 x 1 x 32 x 64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia puntual (verificado forward pass en CPU).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), `huggingface_hub` para descarga y `safetensors` para carga. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 22 FPS reportados en la configuracion de referencia; la latencia por inferencia depende del hardware y del batch, pero con 278 GFLOPs es del orden de decenas de milisegundos en GPU moderna.
- Dependencias: `timm<=0.6.11` es obligatorio para la compatibilidad con OpenSTL v0.3.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | MSE (WeatherBench 5.625) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN (este) | 23,57 M | 12 a 12 pasos | 37.611 | Apache-2.0 | Hugging Face (espejo) |
| Otras variantes OpenSTL (ConvLSTM, SimVP, SwinLSTM) | no disponible en la informacion | 12 a 12 pasos | no disponible | Apache-2.0 | Hugging Face (repo OpenSTL-WeatherBench) |
| PredRNN original (Wang et al.) | no disponible | variable | no disponible | no disponible | codigo original |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada; la comparativa cuantitativa queda pendiente de consultar el repositorio `OpenSTL-WeatherBench` y la documentacion oficial de OpenSTL.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-medidas y podrian diferir de las oficiales.
- PredRNN es una reimplementacion de OpenSTL de un metodo de otro grupo; conviene citar tambien el paper original de PredRNN.
- El modelo solo predice humedad relativa a 5.625 grados; no es generalizable a otras variables, resoluciones o regiones sin reentrenamiento.
- Ventana fija de 12 pasos de entrada y 12 de salida; no admite contextos variables sin modificar la configuracion.
- Riesgo de deriva acumulada en predicciones autoregresivas de horizonte largo, comun en modelos recurrentes de video-prediction.
- Los datos de entrenamiento (ERA5 via WeatherBench) tienen su propia licencia de Copernicus, que puede restringir ciertos usos derivados.
- No apto para produccion meteorologica operativa: la resolucion de 5.625 grados es demasiado gruesa para aplicaciones reales de prediccion.
- No dispone de capacidades de texto, codigo, vision general ni agentes; cualquier uso fuera de prediccion espacio-temporal carece de sentido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_predrnn_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Paper original de PredRNN: no disponible enlace directo en la informacion proporcionada
