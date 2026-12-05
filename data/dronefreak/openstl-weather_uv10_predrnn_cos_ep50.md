# dronefreak/OpenSTL-weather_uv10_predrnn_cos_ep50

## Resumen

OpenSTL-weather_uv10_predrnn_cos_ep50 es un checkpoint de PredRNN entrenado para predicción espacio-temporal de las componentes u y v del viento a 10 metros sobre la superficie, dentro del benchmark WeatherBench a resolución de 5.625 grados. No es un modelo de lenguaje: es un modelo de predicción de vídeo aplicado a campos meteorológicos, que recibe 12 fotogramas (horas) de observación y genera 12 fotogramas de predicción. Lo publica el usuario dronefreak como espejo no oficial bit a bit del checkpoint original `weather_uv10_predrnn_cos_ep50.pth` del release `weather-5-625-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University).

El modelo forma parte de OpenSTL, un benchmark integral de aprendizaje predictivo espacio-temporal presentado en NeurIPS 2023 (Datasets and Benchmarks Track). PredRNN es una arquitectura recurrente convolucional con memoria espacio-temporal que OpenSTL reimplementa para comparar métodos clásicos y modernos bajo un protocolo común. Este checkpoint concreto se entrenó 50 épocas con programación de tasa de aprendizaje coseno.

Su relevancia es acotada pero clara: sirve como referencia reproducible para evaluar modelos de predicción meteorológica a corto plazo en un régimen de bajo coste computacional (23,66 M de parámetros, 279 GFLOPs por muestra), y como punto de partida para comparaciones con modelos de mayor tamaño o de arquitecturas alternativas sobre el mismo conjunto de datos ERA5 regrillado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (recurrente convolucional espacio-temporal, reimplementación de OpenSTL) |
| Parametros totales | 23.658.496 (23,66 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de 12 pasos temporales; salida de 12 pasos (12 → 12 horas) |
| Tipos de cuantizacion | No disponible (checkpoint en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo numérico de campos meteorológicos, no lingüístico) |
| Licencia | Apache-2.0 (los datos ERA5/WeatherBench tienen términos propios) |
| Formato de pesos | safetensors y PyTorch `.pth` (copia bit a bit) |
| Entrada | Tensor 12 × 2 × 32 × 64 (T × C × H × W) |
| Salida | Tensor 12 × 2 × 32 × 64 (T × C × H × W) |
| Resolución espacial | 5.625 grados (32 × 64 celdas) |
| Variables | Componentes u y v del viento a 10 m |
| Entrenamiento | 50 épocas, programación coseno |
| FLOPs | 279 GFLOPs por muestra |
| Throughput | 21 FPS (según documentación de OpenSTL, no re-medido) |

## Arquitectura y entrenamiento

PredRNN es una red recurrente convolucional diseñada para predicción de vídeo. Su rasgo distintivo es una unidad de memoria espacio-temporal (ST-LSTM) que se propaga tanto en el tiempo como en la profundidad de la red, lo que permite capturar dependencias espacio-temporales de largo alcance sin apilar LSTM independientes por capa. En OpenSTL se reimplementa esta familia de métodos bajo una interfaz común y se entrena sobre tareas de predicción espacio-temporal estandarizadas.

El checkpoint se entrenó durante 50 épocas con programación de tasa de aprendizaje coseno sobre WeatherBench, un conjunto de referencia construido a partir de reanálisis ERA5 del Copernicus Climate Change Service, regrillado a 5.625 grados. La tarea es la predicción autorregresiva de 12 horas a partir de 12 horas de observación, con las componentes u y v del viento a 10 m como canales. No se documentan en la información disponible detalles sobre RLHF, DPO ni aumentos de datos; el entrenamiento es puramente supervisado sobre pares entrada-salida del conjunto ERA5.

## Capacidades

- Predicción espacio-temporal de campos de viento a 10 m (componentes u y v) a 12 horas vista, con paso horario.
- Modelado de dependencias temporales mediante memoria recurrente espacio-temporal (ST-LSTM).
- Generación de secuencias de 12 fotogramas de salida a partir de 12 de entrada, en una sola pasada.
- Operación sobre rejilla regular de 32 × 64 celdas a 5.625 grados.
- Inferencia en CPU y GPU (se verifica forward en CPU con OpenSTL v0.3.0).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del dominio numérico meteorológico.

## Casos de uso

- Predicción de viento a corto plazo en investigación meteorológica: dado un campo de viento observado de 12 horas, el modelo genera las 12 horas siguientes, útil para estudiar la habilidad de métodos recurrentes en escalas sinópticas a baja resolución.
- Línea base en benchmarks de predicción espacio-temporal: sirve como referencia de PredRNN frente a otros métodos de OpenSTL (SimVP, ConvLSTM, SwinLSTM, etc.) sobre el mismo protocolo y conjunto de datos.
- Evaluación comparativa de modelos de mayor tamaño: al ser ligero (23,66 M de parámetros, 279 GFLOPs), permite contrastar la relación coste-habilidad frente a alternativas más pesadas en la misma tarea.
- Reproducibilidad de resultados publicados: al ser una copia bit a bit del checkpoint oficial con cargador propio, facilita replicar las métricas del release original sin depender de la descarga manual del `.pth`.
- Docencia y prototipado en predicción espacio-temporal: su tamaño reducido permite ejecutarlo en equipos modestos y experimentar con variantes de entrada/salida o con reentrenamiento sobre subconjuntos.
- Integración en pipelines de investigación con PyTorch: el cargador `openstl_hub.py` reconstruye el modelo desde el log y permite cargar el estado de forma estricta, lo que simplifica su uso en scripts de evaluación automatizados.
- Análisis de sensibilidad de la predicción a la resolución y a la ventana temporal: al estar fijada la rejilla a 5.625 grados y la ventana a 12→12, sirve para estudiar cómo varía la habilidad al variar estos parámetros en reentrenamientos.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentación de OpenSTL (no re-medidos por el autor del espejo):

| Configuración | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 épocas | 23,65 M | 279 G | 21 | 1,8810 | 0,9068 | 1,3715 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre el mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,66 M de parámetros y entrada 12 × 2 × 32 × 64, el modelo cabe holgadamente en menos de 1 GB en fp32, incluyendo activaciones intermedias de la recurrencia.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada reciente puede ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` proporcionado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 21 FPS según la documentación de OpenSTL (no re-medido); con 279 GFLOPs por muestra, la latencia por predicción es del orden de decenas de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Params | Contexto temporal | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN (este) | 23,66 M | 12 → 12 h | Viento 10 m u/v, 5.625° | Apache-2.0 | Hugging Face (espejo) |
| Otros métodos OpenSTL (SimVP, ConvLSTM, SwinLSTM) | Variable (no disponible en la información) | 12 → 12 h | Misma tarea WeatherBench | Apache-2.0 | Repo OpenSTL |
| PredRNN original (Wang et al.) | No disponible | No disponible | Predicción de vídeo genérica | No disponible | Repo original |

No se dispone en la información proporcionada de métricas comparativas entre estos modelos sobre el mismo checkpoint, por lo que la comparación cuantitativa queda pendiente.

## Limitaciones y advertencias

- Modelo de nicho: no es un modelo de lenguaje ni un asistente; no admite prompts textuales ni instrucciones en lenguaje natural.
- Resolución muy baja (5.625 grados): la rejilla de 32 × 64 celdas limita la utilidad para predicción operativa; es una referencia de investigación, no un sistema de pronóstico.
- Ventana fija de 12 → 12 horas: no admite contextos más largos ni horizontes distintos sin reentrenamiento.
- Solo dos variables (u y v del viento a 10 m): no predice temperatura, presión, precipitación ni otras variables.
- Riesgo de deriva y acumulación de error en predicciones autorregresivas más allá de las 12 horas; el modelo no está diseñado para horizontes extendidos.
- Licencia del modelo Apache-2.0, pero los datos ERA5/WeatherBench tienen términos propios (Copernicus Climate Change Service) que pueden restringir ciertos usos derivados; conviene revisarlos antes de uso comercial.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas por el autor del espejo.
- Sin datos publicados sobre sesgos, calibración o robustez fuera de la distribución de ERA5; no se han documentado evaluaciones de incertidumbre.
- No se documentan variantes cuantizadas ni soporte para despliegue en formatos distintos de PyTorch/safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_predrnn_cos_ep50
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- WeatherBench (Rasp et al., JAMES 2020): referencia del conjunto de datos; enlace no incluido en la información proporcionada.
- ERA5 / Copernicus Climate Change Service: enlace no incluido en la información proporcionada.
