# dronefreak/OpenSTL-weather_uv10_simvp_moganet_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_moganet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench a resolucion de 5.625 grados. El modelo predice la componente u/v del viento a 10 metros de altura: recibe 12 fotogramas horarios de entrada (12 horas de observaciones) y genera los 12 fotogramas siguientes (12 horas de prediccion). Combina la arquitectura SimVP (un predictor video a video de tipo U-Net con bloques convolucionales) con el extractor de caracteristicas MogaNet como backbone, sumando 12,76 millones de parametros.

El checkpoint es un espejo no oficial del fichero original `weather_uv10_simvp_moganet_cos_ep50.pth` publicado en la release `weather-5-625-weights` de OpenSTL, convertido a safetensors de forma bit-exacta. No es un modelo de lenguaje: no genera texto, no soporta chat ni tool calling. Es una pieza de infraestructura para investigacion en prediccion meteorologica a corto plazo y en aprendizaje predictivo espacio-temporal.

Su relevancia es doble: por un lado sirve como referencia reproducible de un baseline SimVP+MogaNet en WeatherBench, y por otro demuestra el patron de empaquetado de pesos cientificos en formato safetensors con un loader propio (`openstl_hub.py`) que reconstruye la configuracion a partir del log de entrenamiento. El modelo ocupa 0,1 GB en el repositorio y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (U-Net convolucional) con backbone MogaNet |
| Parametros totales | 12.771.146 (12,76 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal fija de 12 fotogramas de entrada |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Forma de entrada | 12 x 2 x 32 x 64 (T x C x H x W) |
| Forma de salida | 12 x 2 x 32 x 64 (T x C x H x W) |
| Resolucion espacial | 5.625 grados (rejilla 32 x 64) |
| Variables | componente u y v del viento a 10 m |
| Horizonte de prediccion | 12 horas (paso horario) |
| FLOPs | 7,01 G |
| FPS | 411 |
| Epocas de entrenamiento | 50, con scheduler coseno |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un predictor video a video que sustituye los mecanismos de atencion por un encoder-decoder convolucional con conexiones skip de tipo U-Net. La variante utilizada aqui incorpora MogaNet como bloque extractor de caracteristicas, un backbone convolucional moderno disenado para vision que combina agregacion de contexto multi-escala con modulos de compuerta. El resultado es un modelo compacto de 12,76 M de parametros que procesa tensores de 12 x 2 x 32 x 64 y produce la misma forma, con 7,01 GFLOPs por inferencia y 411 FPS en el hardware de referencia del benchmark original.

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno sobre WeatherBench, un dataset de reanalisis ERA5 del Copernicus Climate Change Service remuestreado a 5.625 grados (Rasp et al., JAMES 2020). No se documenta en la informacion disponible el numero exacto de tokens ni la composicion completa del dataset, ni si hubo fases de RLHF o DPO (no aplicables a un modelo de prediccion). El checkpoint es un espejo no oficial: el autor declara que los pesos son bit-identicos al `.pth` original, que la carga estricta y el forward en CPU se verificaron con OpenSTL v0.3.0, y que las metricas no se re-evaluaron. Incluye `config.json` con los hiperparametros extraidos del log y un loader `openstl_hub.py`.

## Capacidades

- Prediccion espacio-temporal de la componente u/v del viento a 10 metros sobre una rejilla global de 32 x 64 (5.625 grados).
- Generacion de secuencias de 12 fotogramas horarios a partir de 12 fotogramas observados (prediccion determinista, no probabilistica).
- Procesamiento por lotes de tensores 5D con `torch.no_grad()` para inferencia.
- Carga estricta de pesos mediante `load_openstl`, que reconstruye la configuracion desde el log de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera de la prediccion de VideoBench/WeatherBench.
- No soporta generacion de texto, codigo, matematicas ni dialogos.

## Casos de uso

- Baseline reproducible en investigacion: util para comparar nuevas arquitecturas de prediccion espacio-temporal contra un SimVP+MogaNet conocido con metricas publicadas (MSE 1.6072, MAE 0.8451, RMSE 1.2678). Adecuado porque el checkpoint es bit-exacto al original y la configuracion esta registrada.
- Prediccion de viento a corto plazo en prototipos meteorologicos: dado un cubo de 12 horas de reanalisis ERA5 remuestreado a 5.625 grados, el modelo genera las 12 horas siguientes de viento a 10 m, suficiente para alimentar visualizaciones o pipelines de evaluacion preliminar.
- Docencia y divulgacion: el GIF incluido y la simplicidad del forward permiten mostrar la diferencia entre verdad terreno y prediccion en un caso de prediccion climatica sin infraestructura pesada.
- Validacion de pipelines de datos: sirve para comprobar que un preprocesado de ERA5 (remuestreo a 32 x 64, normalizacion a [0, 1], construccion de ventanas de 12 pasos) produce tensores compatibles con un modelo OpenSTL.
- Benchmarking de hardware: con 7,01 GFLOPs y 411 FPS de referencia, es util para medir throughput de GPUs o CPUs en cargas de inferencia cientifica de baja latencia.
- Integracion en ensembles de investigacion: al ser pequeno y rapido, puede combinarse con otros predictores de OpenSTL para estudiar tecnicas de ensemble en prediccion de viento a 10 m.
- Reentrenamiento y fine-tuning: el formato safetensors y la licencia Apache-2.0 facilitan adaptar el checkpoint a otras variables o resoluciones dentro de un grupo de investigacion.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,76 M | 7,01 G | 411 | 1,6072 | 0,8451 | 1,2678 |

Los datos proceden de la documentacion de OpenSTL y no han sido re-medidos por el autor del espejo. No se han publicado en la informacion disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un lote de tamano 1 (12,76 M de parametros, ~51 MB de pesos, mas activaciones de 12 x 2 x 32 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 2080 o superiores son mas que suficientes. El modelo cabe en GPUs de portatil y en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: inferencia directa con PyTorch y OpenSTL v0.3.0 (`pip install -e OpenSTL "timm<=0.6.11" huggingface_hub safetensors`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 411 FPS de referencia en el hardware del benchmark original de OpenSTL; no se especifica la GPU concreta utilizada para esa medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | MSE (WeatherBench uv10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + MogaNet (este) | 12,76 M | 12 -> 12 fotogramas | 1,6072 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| SimVP (variante base OpenSTL) | no disponible en la informacion | 12 -> 12 fotogramas | no disponible | Apache-2.0 | Release OpenSTL |
| Otras variantes OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | 12 -> 12 fotogramas | no disponible | Apache-2.0 | Release OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de otros metodos sobre la misma variable y resolucion, por lo que la comparativa cuantitativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor declara no estar afiliado ni respaldado por los autores de OpenSTL. Los autores originales pueden solicitar cambios o retirada.
- Modelo determinista: no genera incertidumbre ni ensembles probabilisticos; una unica prediccion por entrada.
- Resolucion muy baja (5.625 grados, rejilla 32 x 64): no es adecuada para prediccion operativa a escala regional o local.
- Horizonte limitado a 12 horas: no sirve para prediccion a medio o largo plazo.
- Una sola variable (viento u/v a 10 m): no predice temperatura, presion, precipitacion ni otras variables.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes fuera de la distribucion de entrenamiento; no se documentan analisis de sesgo.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (ERA5, Copernicus Climate Change Service) tienen sus propios terminos que pueden restringir algunos usos comerciales.
- No se han re-evaluado las metricas: los valores de MSE, MAE y RMSE provienen de la documentacion de OpenSTL y no han sido reproducidos por el autor del espejo.
- Requiere la rama `OpenSTLv0.3.0` y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.
- No apto para produccion meteorologica real sin validacion adicional y sin comparacion con modelos operativos (IFS, GraphCast, Pangu-Weather, etc.).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_moganet_cos_ep50
- Repositorio benchmark del autor: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizacion: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Documentacion OpenSTL: https://openstl.readthedocs.io/en/latest/
- Visualizacion de prediccion meteorologica: https://openstl.readthedocs.io/en/latest/visualization/weather_visualization.html
- Perfil OpenSTL en Hugging Face: https://huggingface.co/OpenSTL
- Ejemplo de configuracion SimVP_MogaNet para uv10_5_625: https://github.com/Marine-rubbish/OpenSTL_for_HYCOM/blob/OpenSTL-Lightning/configs/weather/uv10_5_625/SimVP_MogaNet.py
- Otro ejemplo de configuracion: https://github.com/yyyujintang/PredGS/blob/main/configs/weather/uv10_5_625/SimVP_MogaNet.py
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
