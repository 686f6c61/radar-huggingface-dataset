# dronefreak/OpenSTL-mmnist_simvp_s_swin_one_ep200

## Resumen

Este repositorio contiene un checkpoint del modelo SimVP con backbone Swin, entrenado para predicción de vídeo espacio-temporal sobre el conjunto de datos Moving MNIST. Forma parte del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en la track de Datasets and Benchmarks de NeurIPS 2023. El modelo resuelve la tarea de forecasting de fotogramas: dado un vídeo de 10 fotogramas de 64x64 píxeles en escala de grises, predice los 10 fotogramas siguientes. No es un modelo de lenguaje ni un modelo generativo de propósito general; es un modelo de visión por computador especializado en series temporales de imágenes.

El checkpoint original (`mmnist_simvp_s_swin_one_ep200.pth`) procede de la release oficial `mmnist-weights` del repositorio OpenSTL. Este repositorio de Hugging Face es un espejo no oficial que añade una copia en formato safetensors bit a bit idéntica, un `config.json` con los hiperparámetros registrados, un script de carga (`openstl_hub.py`) y un GIF de demostración. El modelo tiene 46,1 millones de parámetros y un tamaño de repositorio de 0,4 GB.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para investigadores que trabajan en predicción espacio-temporal, como baseline en comparativas de métodos de video prediction y como ejemplo de integración de checkpoints de OpenSTL en el ecosistema de Hugging Face mediante safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone Swin (transformer jerárquico con ventanas desplazadas) |
| Parametros totales | 46.123.841 (46,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en safetensors y .pth en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |

## Arquitectura y entrenamiento

El modelo combina SimVP (SimVP: Simpler yet Better Video Prediction) con un backbone Swin Transformer. SimVP propone una arquitectura de predictor espacio-temporal sin recurrencia explícita, basada en un encoder que comprime la dimensión temporal y espacial, un traductor que modela la dinámica y un decoder que reconstruye los fotogramas futuros. En esta variante, el componente de modelado espacial se sustituye por un Swin Transformer, que aplica atención por ventanas desplazadas para capturar dependencias locales y globales con coste cuadrático reducido respecto a atención completa.

El entrenamiento se realizó durante 200 épocas con un scheduler OneCycle sobre Moving MNIST, un dataset sintético generado a partir de dígitos MNIST (Srivastava et al., ICML 2015) en el que dos dígitos se mueven con trayectorias y rebotes sobre un lienzo de 64x64. La tarea es 10 a 10: 10 fotogramas de entrada, 10 de salida. No se documenta uso de RLHF, DPO ni datos adicionales. El checkpoint se publica como espejo no oficial con verificación de carga estricta y forward pass en CPU con OpenSTL v0.3.0, aunque las métricas no se re-evaluaron.

## Capacidades

- Predicción de vídeo espacio-temporal: genera 10 fotogramas futuros a partir de 10 fotogramas observados de 1x64x64 en escala de grises.
- Forecasting de series de imágenes: modela movimiento, trayectorias y dinámica temporal de objetos sintéticos.
- Reconstrucción de secuencias: salida con la misma forma que la entrada (10x1x64x64).
- Inferencia en CPU y GPU: el forward pass está verificado en CPU con carga estricta.
- Integración con OpenSTL: cargable mediante `openstl_hub.py` y compatible con la API `_predict` del framework.
- No soporta tool calling, function calling, agentes, multi-step reasoning ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Baseline en investigación de video prediction: sirve como referencia reproducible para comparar nuevos métodos de predicción espacio-temporal sobre Moving MNIST con métricas MSE, MAE, SSIM y PSNR ya publicadas.
- Reproducción de experimentos académicos: permite replicar los resultados del benchmark OpenSTL sin depender de la release de GitHub, gracias a la copia safetensors y al `config.json` con hiperparámetros.
- Validación de pipelines de carga de checkpoints: el script `openstl_hub.py` ejemplifica cómo integrar pesos de OpenSTL en Hugging Face con carga estricta y verificación bit a bit.
- Docencia en visión por computador: la tarea 10 a 10 sobre Moving MNIST es un problema didáctico y acotado para explicar arquitecturas encoder-traductor-decoder y atención por ventanas.
- Pruebas de infraestructura de inferencia: con 46,1 M de parámetros y 16,4 GFLOPs, el modelo es útil para validar pipelines de despliegue en CPU o GPU de gama baja antes de escalar a modelos mayores.
- Generación de demostraciones visuales: el GIF incluido y la salida del modelo permiten ilustrar comparativas cualitativas ground truth frente a predicción en artículos y presentaciones.
- Benchmarking de cuantización y optimización: al ser pequeño y determinista, sirve para medir el impacto de técnicas de compresión o aceleración en métricas de reconstrucción.

## Benchmarks y rendimiento

Datos tomados de la documentación de OpenSTL, no re-medidos en este repositorio.

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 46,1 M | 16,4 G | 294 | 29,70 | 84,05 | 0,9331 | 22,22 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos sobre el mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 46,1 M de parámetros en fp32 los pesos ocupan aproximadamente 185 MB, y el forward pass sobre lotes pequeños requiere menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en cualquier GPU de consumo actual e incluso en CPU; el forward pass en CPU está verificado por el autor del espejo.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 294 FPS según la documentación de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Params | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + Swin (este) | 46,1 M | 10x1x64x64 | Moving MNIST 10→10 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| SimVP (variante base OpenSTL) | no disponible en esta ficha | 10x1x64x64 | Moving MNIST 10→10 | Apache-2.0 | release OpenSTL |
| Otros métodos OpenSTL (ConvLSTM, PredRNN, etc.) | no disponible en esta ficha | 10x1x64x64 | Moving MNIST 10→10 | Apache-2.0 | release OpenSTL |

No se dispone de datos comparativos detallados de parámetros, contexto y rendimiento de las alternativas en la información proporcionada; la comparativa completa está en el paper de OpenSTL (NeurIPS 2023).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en predicción de vídeo sobre Moving MNIST; no generaliza a otros dominios sin reentrenamiento.
- Entrada y salida fijas de 10 fotogramas de 1x64x64; no admite resoluciones ni longitudes variables sin cambios en la arquitectura.
- Entrenado sobre datos sintéticos (dígitos MNIST en movimiento); su rendimiento en vídeo real no está validado.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento multi-step.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas en trayectorias complejas o colisiones; las métricas publicadas (MSE 29,70, PSNR 22,22) reflejan error no nulo.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no se re-evaluaron.
- La licencia Apache-2.0 cubre el código y los pesos de OpenSTL, pero los datos de entrenamiento (Moving MNIST) tienen sus propios términos que pueden restringir algunos usos.
- Requiere `timm<=0.6.11` y OpenSTL v0.3.0 para la carga estricta; versiones más recientes pueden romper la compatibilidad.
- Sin descargas ni likes en el momento de la ficha; no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_swin_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
