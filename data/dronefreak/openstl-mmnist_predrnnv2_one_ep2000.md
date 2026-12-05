# dronefreak/OpenSTL-mmnist_predrnnv2_one_ep2000

## Resumen

OpenSTL-mmnist_predrnnv2_one_ep2000 es un checkpoint de PredRNN.V2 para predicción espacio-temporal de vídeo, entrenado sobre el conjunto sintético Moving MNIST con una configuración de 10 frames de entrada y 10 frames de salida a resolución 64x64 en escala de grises. No es un modelo de lenguaje: es un modelo de visión por vídeo que aprende a predecir la continuación de una secuencia de fotogramas. Lo publica el usuario dronefreak como espejo no oficial del peso original `mmnist_predrnnv2_one_ep2000.pth` de la release `mmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University.

El modelo tiene 23.855.104 parámetros (23,86 M), consume 116,6 GFLOPs por inferencia y alcanza 52 FPS según la documentación de OpenSTL. Su interés es doble: por un lado sirve como referencia reproducible de PredRNN.V2 dentro del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks); por otro, su empaquetado en safetensors con un cargador propio (`openstl_hub.py`) facilita la integración en pipelines de PyTorch sin depender del formato `.pth` original.

La relevancia práctica es acotada: es un modelo de investigación sobre un dataset sintético de dígitos en movimiento, no un modelo de producción para vídeo real. Resulta útil para reproducir resultados, validar implementaciones de PredRNN.V2 y como base para experimentos de forecasting espacio-temporal con arquitecturas recurrentes convolucionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (red recurrente espacio-temporal convolucional, reimplementación de OpenSTL) |
| Parametros totales | 23.855.104 (23,86 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 frames de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponible (modelo de visión, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y `.pth` (PyTorch) |
| Resolucion de entrada | 10 x 1 x 64 x 64 (T x C x H x W) |
| Resolucion de salida | 10 x 1 x 64 x 64 (T x C x H x W) |
| FLOPs por inferencia | 116,6 G |
| FPS documentado | 52 |
| Tamano del repo | 0,2 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

PredRNN.V2 es una red recurrente espacio-temporal que combina celdas convolucionales LSTM con una memoria espacio-temporal compartida entre capas (spatiotemporal LSTM). OpenSTL reimplementa el método original de Wang et al. y lo integra en su framework de benchmark. La entrada es un tensor de 10 frames en escala de grises de 64x64; el modelo produce 10 frames futuros de la misma forma. El checkpoint corresponde a la configuración `one_ep2000`, es decir, 2000 épocas de entrenamiento con un scheduler OneCycle.

El entrenamiento se realizó sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético generado a partir de dígitos MNIST que se desplazan por el plano con rebotes. No hay información sobre número de tokens ni sobre composición detallada del dataset más allá de su origen sintético. No se documenta RLHF, DPO ni ningún proceso de alineación, algo esperable en un modelo de predicción de vídeo. La innovación técnica destacable es la memoria espacio-temporal compartida de PredRNN.V2, que permite propagar información entre capas recurrentes, y el empaquetado en safetensors con verificación bit-exacta del round trip frente al `.pth` original.

## Capacidades

- Predicción de vídeo: genera 10 frames futuros a partir de 10 frames observados en escala de grises a 64x64.
- Forecasting espacio-temporal: modela la dinámica de movimiento de objetos simples (dígitos) sobre fondo estático.
- Reproducción de resultados: permite replicar las métricas publicadas de OpenSTL para PredRNN.V2 en Moving MNIST.
- Carga estricta en PyTorch: el cargador `openstl_hub.py` reconstruye la configuración desde el log y hace `strict load`.
- Inferencia en CPU: verificado un forward pass en CPU con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesa texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Reproducción de benchmarks: cargar el checkpoint con `openstl_hub.load_openstl` y ejecutar `_predict` sobre el split de test de Moving MNIST para verificar MSE 17,26, MAE 57,22, SSIM 0,9624 y PSNR 25,01.
- Validación de implementaciones: comparar una reimplementación propia de PredRNN.V2 contra este peso como referencia bit-exacta en safetensors.
- Docencia e investigación: ilustrar forecasting espacio-temporal con un modelo pequeño (23,86 M de parámetros) que cabe en cualquier GPU consumer y en CPU.
- Baseline en experimentos de predicción de vídeo: usar PredRNN.V2 como punto de comparación frente a arquitecturas más recientes (SimVP, ConvLSTM, etc.) dentro del mismo framework OpenSTL.
- Pruebas de pipelines de inferencia: validar integración de safetensors, carga estricta y ejecución en CPU/GPU antes de escalar a modelos mayores.
- Experimentos de data augmentation sintética: generar secuencias de dígitos en movimiento para tareas auxiliares de visión (detección de movimiento, seguimiento simple).
- Pruebas de throughput: medir FPS y latencia en distintas GPUs usando el dato de referencia de 52 FPS para calibrar entornos de despliegue.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 2000 epoch | 23,9M | 116,6G | 52 | 17,26 | 57,22 | 0,9624 | 25,01 |

Datos tomados de la documentación de OpenSTL; no han sido re-medidos por el autor del espejo. No se dispone de comparación numérica con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para un batch de 1 con entrada 10x1x64x64 y 23,86 M de parámetros; el repo completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Ejecución en CPU: verificada por el autor (forward pass en CPU con OpenSTL v0.3.0).
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 52 FPS documentados por OpenSTL; la latencia concreta depende del hardware y no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / secuencia | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN.V2 (este) | 23,86 M | 10 → 10 frames 64x64 | Moving MNIST | Apache-2.0 | Hugging Face (espejo) |
| PredRNN.V2 original (Wang et al.) | no disponible en la informacion | no disponible | Moving MNIST y otros | no disponible | repo original de los autores |
| Otros métodos OpenSTL (SimVP, ConvLSTM, etc.) | no disponible en la informacion | mismas secuencias del benchmark | Moving MNIST y otros | Apache-2.0 | release `mmnist-weights` de OpenSTL |

No se dispone de datos numéricos comparativos con esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: entrenado exclusivamente sobre Moving MNIST sintético; no generaliza a vídeo real ni a otros dominios sin reentrenamiento.
- Resolución y modalidad fijas: solo acepta 10 frames de 64x64 en escala de grises; no admite otras resoluciones, canales ni longitudes de secuencia sin cambios en la arquitectura.
- Sin capacidades de lenguaje ni de texto: no es un LLM y no debe evaluarse como tal.
- Sesgos: hereda los sesgos de MNIST (dígitos manuscritos estadounidenses) y del generador sintético de Moving MNIST; no se documentan análisis de sesgo.
- Riesgo de alucinación: en el sentido de generar frames plausibles pero incorrectos cuando la dinámica excede la distribución de entrenamiento (movimientos rápidos, múltiples objetos solapados).
- Licencia: Apache-2.0 para el código y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios términos que pueden restringir algunos usos.
- Espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas por el publicador del espejo.
- Sin garantías de soporte: 0 descargas y 0 likes en el momento de la consulta; repo de un único autor.
- Dependencia de versiones: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_predrnnv2_one_ep2000
- Repo benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0 oficial: https://www.apache.org/licenses/LICENSE-2.0
