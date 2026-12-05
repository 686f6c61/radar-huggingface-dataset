# dronefreak/OpenSTL-fmnist_predrnnpp_one_ep200

## Resumen

OpenSTL-fmnist_predrnnpp_one_ep200 es un checkpoint de predicción espacio-temporal (spatiotemporal forecasting) que implementa el método PredRNN++ dentro del framework de benchmarking OpenSTL. Lo publica el usuario dronefreak como espejo no oficial del peso original `fmnist_predrnnpp_one_ep200.pth` incluido en la release `mfmnist-weights` del repositorio OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es una red recurrente convolucional entrenada para predecir los 10 fotogramas siguientes a partir de 10 fotogramas de entrada de vídeo sintético de 64x64 píxeles en escala de grises.

El modelo resuelve una tarea muy acotada: previsión de secuencias de vídeo sobre el benchmark Moving Fashion-MNIST, un dataset sintético generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que las prendas se desplazan por el plano de la imagen. Su interés es fundamentalmente académico y de reproducción: permite validar resultados del paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track) sin tener que reconstruir el entorno de entrenamiento, y sirve como referencia para comparar arquitecturas de predicción espacio-temporal.

Con 38,58 millones de parámetros, una ventana de entrada y salida de 10 fotogramas de 1 canal a 64x64 y un coste de 171,7 GFLOPs por muestra, es un modelo ligero pensado para investigación en visión por computador, no para despliegue en producción de cara al usuario. La licencia es Apache-2.0, aunque los términos del dataset de entrenamiento pueden imponer restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (RNN convolucional espacio-temporal con memoria dual y transición de gradiente causal) |
| Parametros totales | 38.584.320 (38,58 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida, 1 canal, 64x64 píxeles |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; el repo solo incluye safetensors y el .pth original en fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-exacta) y .pth original de PyTorch |

## Arquitectura y entrenamiento

PredRNN++ es una red neuronal recurrente convolucional diseñada específicamente para predicción de vídeo. Su innovación principal es la unidad Causal LSTM, que combina una memoria temporal y una memoria espacial con una transición de gradiente causal que mitiga el desvanecimiento del gradiente en secuencias largas. OpenSTL reimplementa este método dentro de su framework unificado, de modo que el checkpoint aquí publicado corresponde a esa implementación, no al código original de los autores de PredRNN++.

El entrenamiento se realizó durante 200 épocas con un scheduler OneCycle sobre Moving Fashion-MNIST, un dataset sintético derivado de Fashion-MNIST en el que cada muestra es una secuencia de 20 fotogramas (10 de entrada, 10 de predicción) de 64x64 píxeles en un único canal. No se documenta en la información disponible el número de tokens ni la composición exacta del dataset más allá de su origen sintético, ni si hubo fases de ajuste fino adicionales. El checkpoint se distribuye con un `config.json` que recoge los hiperparámetros registrados en el log de entrenamiento y un script `openstl_hub.py` que reconstruye el modelo y realiza una carga estricta.

## Capacidades

- Predicción de los 10 fotogramas siguientes a partir de 10 fotogramas de entrada de vídeo de 64x64 píxeles y 1 canal.
- Modelado de dinámicas espacio-temporales en secuencias cortas, con memoria recurrente convolucional.
- Generación de secuencias de vídeo sintético coherente en el dominio Moving Fashion-MNIST.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades fuera del vídeo en escala de grises.

## Casos de uso

- Reproducción de resultados del paper OpenSTL: cargar el checkpoint con `openstl_hub.py` y ejecutar `_predict` sobre lotes de prueba para verificar las métricas publicadas (MSE 21,71; MAE 91,97; SSIM 0,9097; PSNR 23,45) sin reentrenar.
- Benchmarking de arquitecturas de predicción espacio-temporal: usar este PredRNN++ como línea base frente a otros métodos de OpenSTL (SimVP, ConvLSTM, PredRNN, etc.) sobre el mismo dataset y la misma ventana 10 a 10.
- Docencia e investigación en visión por computador: ilustrar el funcionamiento de las RNN convolucionales con memoria dual en un caso controlado y de bajo coste computacional (171,7 GFLOPs por muestra).
- Validación de pipelines de inferencia: comprobar la integración de safetensors, la carga estricta y el forward en CPU con OpenSTL v0.3.0 antes de escalar a otros checkpoints del benchmark.
- Estudio de la degradación de predicciones a largo plazo: analizar cómo se difuminan los fotogramas generados en los últimos pasos de la ventana de salida y compararlo con métodos de difusión o transformers de vídeo.
- Pruebas de infraestructura de serving para modelos de vídeo: desplegar el modelo con un servidor PyTorch sencillo para medir latencia y throughput (38 FPS reportados en la documentación de OpenSTL) en distintas GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentación de OpenSTL y no re-medidos por el autor del espejo:

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 38,6 M | 171,7 G | 38 | 21,71 | 91,97 | 0,9097 | 23,45 |

No se han publicado en la información disponible resultados comparativos con otros modelos del benchmark en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 38,58 M de parámetros en fp32 el peso ocupa aproximadamente 154 MB, y un lote pequeño de 10 fotogramas de 64x64 añade una fracción mínima. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El cuello de botella es la recurrencia secuencial, no la memoria.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas de los últimos años, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` del repo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. Para serving se puede envolver en TorchServe, FastAPI o un script propio.
- Latencia y throughput estimados: 38 FPS según la documentación de OpenSTL; la latencia por muestra depende del hardware y no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredRNN++ (este checkpoint) | 38,58 M | 10 a 10 fotogramas, 64x64, 1 canal | Predicción espacio-temporal | Apache-2.0 | Hugging Face (espejo) y release de OpenSTL |
| Otros métodos de OpenSTL (SimVP, ConvLSTM, PredRNN) | no disponible en esta ficha | misma ventana 10 a 10 | Predicción espacio-temporal | Apache-2.0 | Repositorio OpenSTL |
| PredRNN++ original (Wang et al.) | no disponible en esta ficha | no disponible | Predicción de vídeo | según implementación original | Repositorio de los autores |

No se dispone en la información proporcionada de datos comparativos de rendimiento entre estos modelos sobre Moving Fashion-MNIST.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo predice secuencias de 64x64 en escala de grises del dataset sintético Moving Fashion-MNIST; no generaliza a vídeo real ni a otras resoluciones sin reentrenamiento.
- No es un modelo de lenguaje ni un modelo multimodal: no procesa texto, audio ni imágenes estáticas de forma aislada.
- Riesgo de degradación progresiva: las predicciones recurrentes tienden a difuminarse en los últimos fotogramas de la ventana de salida; las métricas publicadas (SSIM 0,9097, PSNR 23,45) reflejan ese compromiso.
- Es un espejo no oficial: el autor del repo no está afiliado a OpenSTL ni a los autores de PredRNN++; los pesos son una copia bit-exacta del release original, pero las métricas no se han re-evaluado.
- Restricciones de licencia: el código y los pesos son Apache-2.0, pero el dataset de entrenamiento (Fashion-MNIST y su versión sintética Moving Fashion-MNIST) tiene sus propios términos, que pueden limitar algunos usos.
- Sin garantías de producción: no hay documentación sobre sesgos, robustez ante entradas fuera de distribución ni comportamiento en lotes grandes.
- Fecha de creación del repo (2026-12-05) y cero descargas: no hay evidencia de uso comunitario ni validación externa más allá de la comprobación de carga estricta y forward en CPU realizada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_predrnnpp_one_ep200
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving Fashion-MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
