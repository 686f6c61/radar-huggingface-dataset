# dronefreak/OpenSTL-weather_t2m_predrnnv2_cos_ep50

## Resumen

OpenSTL-weather_t2m_predrnnv2_cos_ep50 es un checkpoint de predicción espacio-temporal entrenado con el método PredRNN.V2 sobre el benchmark WeatherBench, en su resolución de 5.625 grados, para la variable temperatura a 2 metros (t2m). El modelo toma 12 fotogramas horarios de observación y genera los 12 fotogramas siguientes, es decir, un pronóstico determinista a 12 horas vista con paso de una hora. Lo publica el usuario dronefreak como espejo no oficial del peso original `weather_t2m_predrnnv2_cos_ep50.pth` del repositorio OpenSTL (CAIRI AI Lab, Westlake University), convertido a safetensors de forma bit a bit idéntica.

No se trata de un modelo de lenguaje ni de un transformer generativo: es una red neuronal recurrente espacio-temporal (PredRNN.V2) con 23,58 millones de parámetros, pensada para reanálisis y predicción meteorológica sobre rejillas regulares. Su relevancia es la de servir como referencia reproducible del benchmark OpenSTL para la tarea de forecasting a corto plazo, con métricas publicadas (MSE 1.545, MAE 0.7986, RMSE 1.243) y una licencia Apache-2.0 que facilita su reutilización.

El checkpoint se distribuye junto a un `config.json` con los hiperparámetros registrados, un script `openstl_hub.py` que reconstruye el modelo y carga los pesos en modo estricto, y el log de entrenamiento original. El entrenamiento se realizó durante 50 épocas con un schedule de learning rate coseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (red recurrente espacio-temporal con memoria dual y unidad ST-LSTM) |
| Parametros totales | 23.584.768 (23,58 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12 fotogramas de entrada x 1 canal x 32 x 64 (12 horas observadas) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo numerico de prediccion meteorologica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| Variable objetivo | temperatura a 2 m (t2m) |
| Resolucion de rejilla | 5.625 grados (32 x 64 celdas) |
| Horizonte de prediccion | 12 horas (12 pasos horarios) |
| FLOPs | 279 G |
| FPS | 22 |
| Epocas de entrenamiento | 50, schedule coseno |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

PredRNN.V2 es una red recurrente espacio-temporal que sustituye las celdas LSTM convencionales por unidades ST-LSTM con una memoria global compartida entre capas (la "spatiotemporal memory"), de modo que la información fluye vertical y horizontalmente en cada paso temporal. La entrada es un tensor de forma 12 x 1 x 32 x 64 (12 pasos, un canal de temperatura, rejilla de 32 x 64) y la salida tiene la misma forma para los 12 pasos siguientes. El modelo tiene 23,58 M de parámetros y consume 279 GFLOPs por inferencia, con un throughput reportado de 22 FPS.

El entrenamiento se realizó sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalizado y remuestreado a 5.625 grados por el Copernicus Climate Change Service. Se entrenaron 50 épocas con un schedule de learning rate coseno. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset más allá de la fuente ERA5, ni si hubo ajuste por RLHF o DPO (no aplica en un modelo de regresión espacio-temporal de este tipo). Las métricas publicadas provienen de la documentación de OpenSTL y no han sido re-evaluadas por el autor del espejo.

## Capacidades

- Predicción determinista de temperatura a 2 m a 12 horas vista con paso horario sobre rejilla de 5.625 grados.
- Forecasting espacio-temporal multi-paso: genera 12 fotogramas de salida a partir de 12 de entrada.
- Modelado de dependencias temporales largas dentro de la ventana de 12 horas mediante memoria recurrente compartida.
- Modelado de correlaciones espaciales globales en la rejilla 32 x 64 (atención implícita vía recurrencia, no attention explícita).
- Inferencia en CPU y GPU con un único forward pass; no requiere tokenizador ni pipeline de texto.
- Integración con el framework OpenSTL v0.3.0 para evaluación estandarizada sobre WeatherBench.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso simbólico, visión genérica ni audio.
- No es multilingüe: opera exclusivamente sobre tensores numéricos.

## Casos de uso

- Baseline reproducible para investigación en predicción meteorológica a corto plazo: sirve como referencia de PredRNN.V2 sobre WeatherBench 5.625 grados para comparar nuevos métodos espacio-temporales con las mismas métricas (MSE, MAE, RMSE) y el mismo protocolo de 12 a 12 horas.
- Prototipado de pipelines de nowcasting: permite montar un servicio que reciba 12 mapas horarios de t2m y devuelva los 12 siguientes, útil para validar arquitecturas de ingestión y serving antes de pasar a modelos de mayor resolución.
- Docencia y divulgación: el tamaño contenido (23,58 M de parámetros, 0,2 GB de repo) y la licencia Apache-2.0 lo hacen adecuado para cursos sobre modelos recurrentes espacio-temporales y benchmarks de forecasting.
- Evaluación comparativa de técnicas de compresión o cuantización: al ser un modelo pequeño con métricas publicadas, permite medir la degradación de MSE/RMSE al aplicar cuantización post-entrenamiento sin necesidad de reentrenar.
- Generación de visualizaciones y animaciones de pronóstico: el repositorio incluye un GIF de comparación ground truth vs predicción que puede regenerarse para informes técnicos o demos.
- Pruebas de integración con OpenSTL: el loader `openstl_hub.py` permite validar la compatibilidad de la versión del framework (v0.3.0), la carga estricta de pesos y el forward en CPU como test de regresión en CI.
- Estudio de sensibilidad al horizonte temporal: útil para analizar cómo decae la calidad de la predicción entre las primeras y las últimas horas de la ventana de 12 pasos.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 23,59 M | 279 G | 22 | 1.545 | 0.7986 | 1.243 |

No se han publicado en la información disponible resultados comparativos frente a otros métodos (SimVP, ConvLSTM, SwinLSTM, etc.) para esta misma configuración.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,58 M de parámetros en fp32 el peso ocupa aproximadamente 94 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 1 GB o más de VRAM, incluyendo GPUs integradas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o evaluación sobre todo el conjunto de test, una NVIDIA T4, RTX 3060 o superior es más que suficiente. A100/H100 no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 22 FPS reportados por OpenSTL (unos 45 ms por muestra en el hardware de referencia, no especificado). En CPU la latencia será mayor pero sigue siendo apta para inferencia interactiva por muestra.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos (SimVP, ConvLSTM, SwinLSTM, PredRNN original) sobre esta misma configuración de WeatherBench 5.625 grados. La comparación cuantitativa queda por tanto como no disponible. A nivel cualitativo:

| Modelo | Parametros | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| PredRNN.V2 (este checkpoint) | 23,58 M | 12 x 1 x 32 x 64 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| SimVP | no disponible | 12 x C x H x W | Apache-2.0 (OpenSTL) | OpenSTL |
| ConvLSTM | no disponible | 12 x C x H x W | Apache-2.0 (OpenSTL) | OpenSTL |
| SwinLSTM | no disponible | 12 x C x H x W | Apache-2.0 (OpenSTL) | OpenSTL |

## Limitaciones y advertencias

- Modelo determinista: no genera ensemble ni intervalos de incertidumbre; un único forward produce una única predicción.
- Resolución gruesa: 5.625 grados (32 x 64 celdas) es adecuada para experimentación, no para pronóstico operativo de alta resolución.
- Ventana fija: entrada de exactamente 12 pasos horarios y salida de 12; no admite contextos variables sin reentrenar.
- Sesgos heredados de ERA5 y de WeatherBench: los errores del reanálisis y del remuestreo se propagan al modelo.
- Métricas no re-medidas: los valores de MSE/MAE/RMSE provienen de la documentación de OpenSTL y no han sido verificados por el autor del espejo.
- Licencia del dato: aunque los pesos son Apache-2.0, ERA5 tiene su propia licencia de Copernicus que puede restringir ciertos usos derivados; conviene revisarla antes de un uso comercial.
- Espejo no oficial: el repositorio no está afiliado ni respaldado por los autores de OpenSTL; PredRNN.V2 es una reimplementación de un método de otro grupo, cuyos autores también deben citarse.
- Sin soporte de texto, código, visión genérica ni tool calling: no es un modelo de propósito general y no debe evaluarse como tal.
- No se documentan análisis de sesgo, robustez ante distribuciones fuera de dominio ni comportamiento ante datos faltantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_predrnnv2_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Repositorio del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
