# dronefreak/OpenSTL-weather_uv10_simvp_vit_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_vit_cos_ep50 es un checkpoint de prediccion espacio-temporal para el pronostico meteorologico a corto plazo, concretamente de las componentes u y v del viento a 10 metros sobre la superficie. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), y esta version concreta es un espejo no oficial publicado por el usuario `dronefreak` en Hugging Face, con copia bit a bit del `.pth` original en safetensors.

El modelo combina SimVP (SimVP: Simpler yet Better Video Prediction) con un backbone ViT: recibe 12 fotogramas horarios de entrada de una rejilla global de 32 x 64 celdas (resolucion 5.625 grados) con 2 canales (u, v) y predice los 12 fotogramas horarios siguientes. Es decir, hace una prediccion determinista de 12 horas de viento a 10 m a resolucion gruesa, no un modelo generativo de texto ni un LLM.

Es relevante como pieza reproducible y ligera (12,41 M de parametros, 8 GFLOPs por muestra, 427 FPS) para experimentos de nowcasting meteorologico, comparacion de metodos espacio-temporales y como baseline en pipelines de evaluacion de WeatherBench. No es un modelo de produccion para prediccion operativa: es un artefacto de investigacion con licencia Apache-2.0 y dependencias estrictas de version (OpenSTL v0.3.0 y timm <= 0.6.11).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ViT (transformer espacio-temporal para prediccion de video) |
| Parametros totales | 12.414.818 (12,41 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en fp32/estandar; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); los datos ERA5/WeatherBench tienen su propia licencia |
| Formato de pesos | safetensors (copia bit a bit) y `.pth` original de PyTorch |
| Entrada | tensor (batch, 12, 2, 32, 64), valores en [0, 1] |
| Salida | tensor (batch, 12, 2, 32, 64) |
| FLOPs por muestra | 8,0 G |
| FPS reportados | 427 |
| Epocas de entrenamiento | 50, con scheduler coseno |
| Tamano del repo | 0,1 GB |
| Libreria | PyTorch (OpenSTL v0.3.0, timm <= 0.6.11) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno SimVP con un encoder y decoder basados en ViT para modelar dependencias espaciales y temporales sobre la secuencia de fotogramas. SimVP evita el coste de los modelos recurrentes o de difusion y apuesta por un predictor convolucional/transformer unico que mapea la secuencia de entrada a la de salida de forma directa. La variante `simvp_vit` sustituye los bloques puramente convolucionales por atencion tipo Vision Transformer, manteniendo un coste computacional bajo (8 GFLOPs por muestra).

El entrenamiento se hizo sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalizado y remuestreado a 5.625 grados, con 50 epocas y scheduler coseno. No hay informacion sobre el numero exacto de tokens/pasos de entrenamiento, composicion del dataset ni sobre si se aplico RLHF/DPO (no aplica a este tipo de modelo). La model card indica que las metricas provienen de la documentacion de OpenSTL y no se han re-evaluado en este espejo; el autor verifico carga estricta, forward en CPU y SHA-256 de cada fichero.

## Capacidades

- Prediccion determinista de 12 horas de las componentes u y v del viento a 10 m sobre una rejilla global de 32 x 64 celdas (5.625 grados).
- Modelado espacio-temporal conjunto: captura dependencias entre celdas vecinas y entre pasos temporales consecutivos.
- Entrada y salida en formato tensor de video (T, C, H, W), compatible con pipelines de OpenSTL.
- No soporta tool calling, function calling ni agentes: no es un modelo de lenguaje.
- No soporta capacidades multilingues, vision general, audio ni modo thinking.
- Inferencia rapida: 427 FPS reportados, adecuada para barridos de hiperparametros y evaluacion por lotes.
- Carga reproducible con `openstl_hub.load_openstl`, que reconstruye la configuracion desde el log de entrenamiento.

## Casos de uso

- Baseline en investigacion de prediccion espacio-temporal: usar el checkpoint como referencia SimVP+ViT para comparar nuevos metodos (ConvLSTM, PredRNN, Earthformer, etc.) sobre WeatherBench 5.625 grados, con metricas MSE/MAE/RMSE reproducibles.
- Nowcasting de viento a 10 m a escala global: generar predicciones de 12 horas para estudios de variabilidad de viento en superficie, con la salvedad de que la resolucion de 5.625 grados es muy gruesa para aplicaciones operativas.
- Evaluacion de pipelines de datos meteorologicos: integrar el modelo en un flujo que lea ERA5 remuestreado, normalice a [0, 1] y compare la salida con la reanalisis, para validar preprocesado y postprocesado.
- Estudio de sensibilidad a la ventana temporal: entrenar o evaluar variantes con 6, 12 o 24 pasos de entrada usando la misma arquitectura y comprobar el efecto en el error de prediccion.
- Prototipado de sistemas de alerta temprana a bajo coste: al requerir solo 12,41 M de parametros y 8 GFLOPs, puede ejecutarse en CPU o en una GPU consumer para generar rapidamente mapas de viento de las proximas 12 horas como prueba de concepto.
- Docencia y divulgacion: ejemplo autocontenido de prediccion de video con SimVP+ViT, con GIF comparativo de ground truth frente a prediccion incluido en el repo.
- Benchmarking de hardware: medir throughput (FPS) y latencia de inferencia en distintas GPU con un modelo de tamano fijo y bien caracterizado.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-evaluados en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,42 M | 8,0 G | 427 | 1,6262 | 0,8438 | 1,2752 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos (ConvLSTM, PredRNN, Earthformer, etc.) para este checkpoint concreto. No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,41 M de parametros en fp32 los pesos ocupan aproximadamente 50 MB, y un lote pequeno (batch 1-8) cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; para maximizar throughput, A100, H100, L40S o RTX 4090. Para experimentos modestos, RTX 3060/4060 o incluso T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM; tambien es viable en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El repo incluye `openstl_hub.py` como loader.
- Latencia y throughput: 427 FPS reportados en la documentacion de OpenSTL; la latencia por muestra depende del hardware y del batch, pero con 8 GFLOPs por muestra es del orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables (ConvLSTM, PredRNN, PhyDNet, Earthformer, FourCastNet, Pangu-Weather, GraphCast) medidos sobre exactamente la misma configuracion y checkpoint. La comparativa cuantitativa queda por tanto como "no disponible". Cualitativamente:

| Modelo | Parametros | Contexto / ventana | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+ViT (este) | 12,41 M | 12 -> 12 h | 5.625 grados | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| ConvLSTM (referencia OpenSTL) | no disponible | configurable | 5.625 grados | Apache-2.0 (codigo OpenSTL) | OpenSTL |
| PredRNN (referencia OpenSTL) | no disponible | configurable | 5.625 grados | Apache-2.0 (codigo OpenSTL) | OpenSTL |
| GraphCast / Pangu-Weather | cientos de millones a miles de millones | distinto | 0.25 grados | varía (no siempre abierta) | repos y pesos con condiciones propias |

Los modelos operativos tipo GraphCast o Pangu-Weather no son comparables directamente: usan resoluciones mucho mas finas, mas variables y regimenes de entrenamiento distintos.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: resolucion de 5.625 grados (32 x 64 celdas) es demasiado gruesa para prediccion meteorologica real; no sustituye a modelos numericos ni a sistemas de produccion.
- Solo predice viento a 10 m (componentes u y v); no cubre temperatura, presion, precipitacion ni otras variables.
- Horizonte fijo de 12 horas; no se documenta extension autoregresiva ni evaluacion mas alla de ese horizonte.
- Prediccion determinista: no genera ensembles ni incertidumbre calibrada.
- Metricas no re-evaluadas en este espejo: los valores MSE/MAE/RMSE provienen de la documentacion de OpenSTL; el autor no los ha reproducido.
- Dependencias estrictas: OpenSTL v0.3.0 y timm <= 0.6.11; versiones mas recientes pueden romper la carga estricta.
- Licencia de datos: los pesos y el codigo son Apache-2.0, pero los datos de entrenamiento (ERA5 via WeatherBench, Copernicus Climate Change Service) tienen su propia licencia que puede restringir usos derivados; conviene revisarla antes de uso comercial.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el autor original puede solicitar cambios o retirada.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si puede producir predicciones fisicamente inconsistentes fuera del regimen de entrenamiento (eventos extremos, regiones con pocos datos).
- Sesgos: heredados de ERA5 y del remuestreo a 5.625 grados; posible infrarepresentacion de fenomenos de escala fina (ciclones tropicales, frentes abruptos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_vit_cos_ep50
- Repo agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): https://arxiv.org/abs/2002.00469
