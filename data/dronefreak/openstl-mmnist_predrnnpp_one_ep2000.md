# dronefreak/OpenSTL-mmnist_predrnnpp_one_ep2000

## Resumen

OpenSTL-mmnist_predrnnpp_one_ep2000 es un checkpoint de PredRNN++ para predicción espacio-temporal de vídeo, entrenado sobre el benchmark Moving MNIST con la tarea de predecir 10 fotogramas futuros a partir de 10 fotogramas observados (resolución 64x64, un canal). Lo publica el usuario de Hugging Face dronefreak como espejo no oficial del peso original `mmnist_predrnnpp_one_ep2000.pth` incluido en la release `mmnist-weights` del repositorio OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo no es un LLM ni un modelo multimodal generativo: es una red recurrente espacio-temporal especializada en forecasting de secuencias de imágenes.

El interés de esta ficha es acotado pero claro: sirve como referencia reproducible para evaluar métodos de predicción espacio-temporal dentro del benchmark OpenSTL, y como punto de partida para tareas de forecasting sobre vídeo sintético o datos con estructura similar (movimiento de objetos simples sobre fondo estático). Con 38,58 millones de parámetros y un tamaño de repo de 0,3 GB, es un modelo pequeño y ligero que se puede ejecutar en CPU sin dificultad.

La relevancia actual es la de un artefacto de investigación: el checkpoint se publicó en diciembre de 2026 y acumula cero descargas, y su valor está en la reproducibilidad del pipeline de OpenSTL más que en capacidades de propósito general. No soporta lenguaje natural, tool calling ni razonamiento simbólico; su única salida es una secuencia de fotogramas predichos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (red recurrente espacio-temporal con celdas ST-LSTM y memoria dual) |
| Parametros totales | 38.584.320 (38,58 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia de entrada fija de 10 fotogramas |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precisión original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |

## Arquitectura y entrenamiento

PredRNN++ es una arquitectura recurrente para predicción de vídeo que combina celdas ST-LSTM (Spatio-Temporal LSTM) con un mecanismo de memoria dual y una transición en cascada entre capas. La implementación incluida en este checkpoint es la de OpenSTL, que reimplementa el método original de Wang et al. La entrada es un tensor de forma `10 x 1 x 64 x 64` (10 fotogramas, un canal, 64x64 píxeles) y la salida es otro tensor de la misma forma con los 10 fotogramas predichos. El checkpoint incluye 38,58 M de parámetros y consume 171,7 GFLOPs por inferencia según la documentación de OpenSTL.

El entrenamiento se realizó sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético generado a partir de dígitos MNIST que se desplazan y rebotan dentro de un fotograma de 64x64. El checkpoint corresponde a 2000 épocas con schedule OneCycle. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset más allá de su origen sintético, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). La model card indica que las métricas publicadas provienen de la documentación de OpenSTL y no han sido re-medidas por el autor del espejo.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados en resolución 64x64 y un canal.
- Forecasting espacio-temporal sobre secuencias con movimiento de objetos simples y fondo estático.
- Inferencia determinista en CPU y GPU mediante PyTorch, con carga estricta verificada contra OpenSTL v0.3.0.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa texto.
- No dispone de modo thinking, visión de propósito general, audio ni otras modalidades.
- El modelo está pensado exclusivamente para la tarea de predicción de fotogramas del benchmark Moving MNIST.

## Casos de uso

- Reproducción de resultados del benchmark OpenSTL: cargar el checkpoint con `openstl_hub.load_openstl` y ejecutar `_predict` sobre el conjunto de test de Moving MNIST para verificar las métricas publicadas (MSE 14,07, MAE 48,91, SSIM 0,9698, PSNR 26,37). Es adecuado porque el espejo garantiza una carga bit-exacta del peso original.
- Baseline en investigación de predicción espacio-temporal: usar este checkpoint como referencia frente a métodos más recientes (SimVP, TAU, PredNet) dentro del mismo benchmark y con la misma configuración de entrada y salida.
- Prototipado de pipelines de forecasting sobre vídeo sintético: validar la infraestructura de carga, preprocesado y postprocesado antes de sustituir el modelo por uno entrenado con datos propios.
- Docencia y divulgación: demostrar el funcionamiento de una red recurrente espacio-temporal con un modelo pequeño (38,58 M de parámetros) que se ejecuta en CPU y produce visualizaciones comparables ground truth frente a predicción.
- Pruebas de integración en entornos sin GPU: al ser un modelo de 0,3 GB, se puede desplegar en contenedores ligeros o máquinas sin acelerador para validar el flujo de inferencia.
- Análisis de degradación a largo plazo: estudiar cómo se acumula el error al encadenar predicciones sucesivas (rollout) sobre secuencias Moving MNIST, ya que la tarea 10 a 10 permite iterar la salida como nueva entrada.

## Benchmarks y rendimiento

Los datos provienen de la documentación de OpenSTL y no han sido re-medidos por el autor del espejo.

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas | 38,6 M | 171,7 G | 38 | 14,07 | 48,91 | 0,9698 | 26,37 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos del benchmark (SimVP, TAU, PredNet, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un batch de tamaño 1 en precisión completa; el modelo tiene 38,58 M de parámetros y la entrada es de 10x1x64x64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; una RTX 4090, A100 o H100 funcionan sin problema, aunque están sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo actual (GTX 1050, RTX 2060, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido en el repo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 38 FPS según la documentación de OpenSTL, medidos en el hardware de referencia del benchmark; no se especifica la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | MSE (Moving MNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredRNN++ (este checkpoint) | 38,58 M | 10 fotogramas 64x64 | 14,07 | Apache-2.0 | Hugging Face (espejo) |
| SimVP | no disponible en la informacion | 10 fotogramas 64x64 | no disponible en la informacion | Apache-2.0 (OpenSTL) | Repo OpenSTL |
| TAU | no disponible en la informacion | 10 fotogramas 64x64 | no disponible en la informacion | Apache-2.0 (OpenSTL) | Repo OpenSTL |
| PredNet | no disponible en la informacion | 10 fotogramas 64x64 | no disponible en la informacion | Apache-2.0 (OpenSTL) | Repo OpenSTL |

No se dispone en la información proporcionada de los valores concretos de parámetros y MSE de los métodos alternativos del benchmark OpenSTL; se indican como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre Moving MNIST, un dataset sintético de dígitos en movimiento; no generaliza a vídeo real ni a dominios distintos sin reentrenamiento.
- La resolución está fijada a 64x64 y un canal; no admite entradas de mayor resolución ni vídeo en color sin modificaciones arquitectónicas.
- La ventana de predicción es fija de 10 fotogramas; no es un modelo autorregresivo de contexto largo.
- Riesgo de acumulación de error en rollouts: al realimentar predicciones como entrada, la calidad decae rápidamente, como es habitual en modelos de predicción de vídeo.
- No procesa texto ni lenguaje natural; no es adecuado para tareas de NLP, razonamiento o generación de código.
- La licencia Apache-2.0 cubre el código y los pesos de OpenSTL, pero los datos de entrenamiento (Moving MNIST) tienen sus propios términos y pueden restringir algunos usos.
- Es un espejo no oficial: el autor del repo no está afiliado ni respaldado por los autores de OpenSTL, y las métricas no han sido re-evaluadas.
- El checkpoint se publicó sin descargas ni validación comunitaria; conviene verificar la integridad de los ficheros (SHA-256) antes de usarlo en producción.
- No se documentan sesgos específicos más allá de los inherentes al dataset MNIST y a la distribución sintética de Moving MNIST.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_predrnnpp_one_ep2000
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper original de PredRNN++: no disponible en la información proporcionada (citado en la model card sin enlace directo)
- Paper de Moving MNIST (Srivastava et al., ICML 2015): no disponible en la información proporcionada
