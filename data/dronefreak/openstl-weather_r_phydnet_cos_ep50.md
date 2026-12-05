# dronefreak/OpenSTL-weather_r_phydnet_cos_ep50

## Resumen

OpenSTL-weather_r_phydnet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench. Concretamente, el modelo aprende a predecir la humedad relativa a resolucion de 5.625 grados durante las 12 horas siguientes a partir de las 12 horas previas de observaciones. No es un modelo de lenguaje: es un modelo de video-prediccion aplicado a campos meteorologicos en rejilla.

La arquitectura subyacente es PhyDNet, una red neuronal recurrente que descompone la dinamica en una parte fisica (celdas de prediccion fisica) y una parte residual aprendida, reimplementada dentro de OpenSTL. El checkpoint tiene 3,09 millones de parametros segun la model card (5,83 millones segun los pesos en safetensors del repositorio) y opera sobre tensores de forma 12x1x32x64 de entrada y salida (12 pasos temporales, 1 canal, 32x64 de rejilla).

Su relevancia es acotada pero clara: sirve como linea base reproducible y ligera para investigacion en prediccion meteorologica a corto plazo, y como ejemplo de integracion de checkpoints de OpenSTL en el ecosistema Hugging Face. Es un espejo no oficial del `.pth` original publicado en el release `weather-5-625-weights` del repositorio de OpenSTL, con copia bit-identica en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (RNN con descomposicion fisica + residual), reimplementado en OpenSTL |
| Parametros totales | 3,09 M (model card) / 5.830.763 (pesos safetensors del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 12 pasos temporales de entrada |
| Tipos de cuantizacion | No disponible (checkpoint en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo numerico sobre rejilla, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`weather_r_phydnet_cos_ep50.pth`) |

## Arquitectura y entrenamiento

PhyDNet combina una celda recurrente recurrente con un modulo de prediccion fisica que fuerza la dinamica a descomponerse en una componente de evolucion fisica y un residuo aprendido. En OpenSTL se reimplementa esta idea y se aplica a secuencias de rejilla espacio-temporal. La entrada y la salida son tensores de 12 x 1 x 32 x 64 (12 pasos, 1 canal de humedad relativa, rejilla 32x64 a 5.625 grados), es decir, prediccion de 12 horas a partir de 12 horas previas.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno, sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 regrillado procedente de Copernicus Climate Change Service. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, uso de RLHF/DPO (no aplica a este tipo de modelo) ni innovaciones adicionales mas alla de la propia descomposicion fisica de PhyDNet.

## Capacidades

- Prediccion espacio-temporal de humedad relativa a 5.625 grados de resolucion, horizonte de 12 horas.
- Generacion de secuencias de rejilla de forma 12 x 1 x 32 x 64 a partir de 12 pasos de entrada.
- Inferencia determinista (no hay muestreo probabilistico documentado).
- Carga estricta compatible con OpenSTL v0.3.0 y forward pass en CPU verificado por el autor del espejo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo thinking, vision general ni audio; la unica modalidad es la rejilla numerica meteorologica.

## Casos de uso

- Linea base en investigacion de prediccion meteorologica a corto plazo: util para comparar metodos espacio-temporales nuevos contra un PhyDNet de referencia con metricas MSE/MAE/RMSE publicadas (239.00 / 8.975 / 15.46).
- Reproducibilidad de experimentos OpenSTL: al ser un espejo bit-identico del `.pth` oficial con `config.json` y loader, permite reproducir exactamente los resultados del release `weather-5-625-weights` sin depender de descargas manuales.
- Docencia y prototipado: su tamano (3,09 M de parametros, 36,8 GFLOPs) permite ejecutarlo en CPU o en GPU consumer para demostrar tecnicas de prediccion espacio-temporal sin infraestructura pesada.
- Validacion de pipelines de datos ERA5/WeatherBench: sirve para comprobar que el preprocesado de rejilla a 5.625 grados y la normalizacion a [0, 1] son correctos antes de entrenar modelos mayores.
- Benchmarking de infraestructura de inferencia: con 177 FPS reportados, es util para medir throughput de frameworks de despliegue en tareas de video-prediccion.
- Experimentos de downscaling o transferencia: puede actuar como punto de partida (inicializacion) para fine-tuning sobre otras variables o resoluciones dentro de WeatherBench.

## Benchmarks y rendimiento

Datos de la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 3.09M | 36.8G | 177 | 239.00 | 8.975 | 15.46 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos (ConvLSTM, SimVP, PredRNN, etc.) para esta misma variable y resolucion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 3,09 M de parametros y entradas de 12x1x32x64, el modelo cabe holgadamente en menos de 1 GB de VRAM en precision FP32.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1650 son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer con CUDA, y tambien en CPU (el autor verifica un forward pass en CPU).
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` proporcionado; OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 177 FPS reportados en la documentacion de OpenSTL (condiciones de medida no especificadas en la informacion disponible).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros metodos (ConvLSTM, SimVP, PredRNN, E3D-LSTM, etc.) sobre la misma variable y resolucion, por lo que la comparativa numerica no esta disponible. A nivel cualitativo:

| Modelo | Parametros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenSTL PhyDNet (este) | 3,09 M | 12 -> 12 pasos | Apache-2.0 | Hugging Face (espejo) + release OpenSTL |
| Otros metodos OpenSTL | No disponible | No disponible | Apache-2.0 | Release OpenSTL |
| PhyDNet original (Guillaume Le Guen, INRIA) | No disponible | No disponible | No disponible | Repo original |

## Limitaciones y advertencias

- Es un modelo especifico de una unica variable (humedad relativa) y una unica resolucion (5.625 grados); no generaliza a otras variables ni resoluciones sin reentrenamiento.
- El horizonte esta fijado en 12 horas; no admite ventanas de contexto variables.
- La model card declara 3,09 M de parametros, mientras que los pesos safetensors suman 5.830.763; conviene verificar cual corresponde al conteo real antes de citar cifras.
- Los datos de entrenamiento derivan de ERA5 (Copernicus); su licencia puede restringir ciertos usos, independientemente de la licencia Apache-2.0 del codigo y los pesos.
- Es un espejo no oficial: no esta avalado por los autores de OpenSTL ni por los autores originales de PhyDNet, y las metricas no han sido re-evaluadas.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes fuera del regimen de entrenamiento; no hay calibracion probabilistica documentada.
- No apto para produccion operativa meteorologica sin validacion adicional contra modelos numericos de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_phydnet_cos_ep50
- Repo benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
