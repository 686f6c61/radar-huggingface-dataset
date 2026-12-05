# dronefreak/OpenSTL-fmnist_predrnn_one_ep200

## Resumen

OpenSTL-fmnist_predrnn_one_ep200 es un checkpoint de predicción espaciotemporal entrenado con el método PredRNN sobre el benchmark Moving Fashion-MNIST, dentro del framework OpenSTL desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de visión por vídeo que, a partir de 10 fotogramas observados de 64×64 píxeles en escala de grises, predice los 10 fotogramas siguientes. El repositorio es un espejo no oficial del peso original `fmnist_predrnn_one_ep200.pth` publicado en la release `mfmnist-weights` del repositorio GitHub de OpenSTL, convertido a safetensors con verificación bit a bit.

El modelo tiene 23,84 millones de parámetros y una ventana fija de entrada/salida de 10 → 10 fotogramas con forma (10, 1, 64, 64). Se entrenó durante 200 épocas con schedule OneCycle. Su relevancia es acotada: sirve como referencia reproducible para evaluar métodos de forecasting espaciotemporal y como pieza de comparación dentro del benchmark OpenSTL, no como modelo de propósito general.

La licencia es Apache-2.0, heredada de OpenSTL, aunque los datos de entrenamiento (Fashion-MNIST, sintetizado en secuencias de movimiento) tienen sus propios términos. El checkpoint se publicó en diciembre de 2026 y no registra descargas ni interacciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PredRNN (red recurrente espaciotemporal con memoria dual, reimplementación de OpenSTL) |
| Parámetros totales | 23.838.720 (23,84 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantización | no disponible (pesos en safetensors y PyTorch nativo, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`fmnist_predrnn_one_ep200.pth`) |

## Arquitectura y entrenamiento

PredRNN es una familia de redes recurrentes espaciotemporales que combina convoluciones con celdas LSTM modificadas para propagar el estado tanto en el tiempo como en la profundidad de la red (memoria espacial y memoria temporal acopladas). OpenSTL reimplementa el método y lo integra en un pipeline común de entrenamiento y evaluación, de modo que el checkpoint es compatible con la API `method._predict(x, y)` del framework.

El entrenamiento se realizó sobre Moving Fashion-MNIST, un dataset sintético generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que las imágenes se desplazan a lo largo de secuencias de vídeo. Se ejecutaron 200 épocas con schedule OneCycle. La model card no detalla el número de tokens ni la composición exacta del dataset más allá de su origen sintético, ni indica si hubo RLHF, DPO u otras fases de ajuste (no aplicables en este dominio). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de fotogramas futuros en vídeo: dado un tensor de entrada (batch, 10, 1, 64, 64), genera (batch, 10, 1, 64, 64) con los fotogramas siguientes.
- Forecasting espaciotemporal sobre secuencias sintéticas de dígitos de moda en movimiento.
- Integración con el framework OpenSTL v0.3.0 mediante el cargador `openstl_hub.py` incluido en el repo.
- Carga estricta verificada en CPU con forward pass correcto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Evaluación de métodos de predicción de vídeo: sirve como baseline PredRNN reproducible para comparar con otros métodos de OpenSTL (SimVP, ConvLSTM, SwinLSTM, etc.) sobre el mismo benchmark Moving Fashion-MNIST.
- Reproducción de resultados académicos: permite replicar la fila de 200 épocas de la tabla de resultados de OpenSTL sin reentrenar, cargando el checkpoint con `load_openstl` y ejecutando `_predict`.
- Docencia e investigación en forecasting espaciotemporal: ejemplo compacto (23,84 M de parámetros) para estudiar el comportamiento de memorias recurrentes en secuencias cortas de 64×64.
- Pruebas de pipelines de inferencia: al ser pequeño, se puede usar para validar integraciones de carga de safetensors, forward en CPU/GPU y medición de FPS (54 FPS reportados) antes de escalar a modelos mayores.
- Prototipado de sistemas de predicción de movimiento en dominios sintéticos: útil para verificar preprocesado de secuencias, normalización a [0, 1] y formas de tensor antes de aplicar el mismo esquema a datos reales.
- Comparación de coste computacional: con 116,0 GFLOPs y 54 FPS, sirve para calibrar presupuestos de cómputo frente a alternativas más pesadas del mismo benchmark.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos):

| Configuración | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 épocas | 23,8 M | 116,0 G | 54 | 22,01 | 91,74 | 0,9091 | 23,42 |

No se han publicado resultados comparativos adicionales con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,84 M de parámetros en fp32 el peso ocupa aproximadamente 95 MB, y un batch pequeño de 10 fotogramas de 64×64 añade pocos megabytes. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en cualquier modelo moderno e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y el cargador `openstl_hub.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 54 FPS reportados en la documentación de OpenSTL; la latencia concreta por batch no se especifica.

## Comparativa con modelos similares

| Modelo | Params | Contexto/ventana | MSE (Moving FMNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-fmnist_predrnn_one_ep200 | 23,84 M | 10 → 10 fotogramas, 64×64 | 22,01 | Apache-2.0 | Hugging Face (espejo) y release GitHub de OpenSTL |
| Otros métodos de OpenSTL (SimVP, ConvLSTM, SwinLSTM) | no disponible en la información proporcionada | misma ventana del benchmark | no disponible | Apache-2.0 | repo OpenSTL |
| PredRNN original (paper de referencia) | no disponible | no disponible | no disponible | no disponible | publicación académica |

No se dispone de datos comparativos medidos para el resto de métodos en la información proporcionada; la comparación cuantitativa requeriría consultar la tabla completa del benchmark OpenSTL.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo predice secuencias sintéticas de Moving Fashion-MNIST a 64×64 en escala de grises; no generaliza a vídeo real ni a otras resoluciones sin reentrenamiento.
- Ventana fija de 10 fotogramas de entrada y 10 de salida; no admite longitudes variables sin adaptación.
- No es un modelo de lenguaje: carece de capacidades de texto, código, razonamiento, tool calling o agentes.
- Riesgo de degradación acumulada en predicciones a largo plazo, típico de modelos recurrentes espaciotemporales; los 10 fotogramas de salida son el límite evaluado.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no se re-evaluaron tras la conversión a safetensors.
- La licencia Apache-2.0 cubre el código y los pesos de OpenSTL, pero los datos de entrenamiento (Fashion-MNIST y su síntesis en movimiento) tienen sus propios términos que pueden restringir ciertos usos.
- No se documentan sesgos específicos más allá de los inherentes al dataset Fashion-MNIST; no hay información sobre evaluación de sesgos en la model card.
- Uso comercial: permitido por Apache-2.0, sujeto a las condiciones de los datos de entrenamiento y a la atribución a los autores de OpenSTL y de PredRNN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_predrnn_one_ep200
- Repo benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
