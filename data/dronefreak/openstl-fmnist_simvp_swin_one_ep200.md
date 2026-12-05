# dronefreak/OpenSTL-fmnist_simvp_swin_one_ep200

## Resumen

OpenSTL SimVP + Swin sobre Moving Fashion-MNIST es un checkpoint de investigación para predicción espacio-temporal de vídeo, concretamente para la tarea de forecasting de 10 fotogramas futuros a partir de 10 fotogramas observados. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un modelo de visión por computador entrenado específicamente sobre el benchmark Moving Fashion-MNIST, una versión sintética con movimiento del conocido dataset Fashion-MNIST (Xiao et al., 2017). Lo desarrolla el CAIRI AI Lab de la Universidad de Westlake en el marco del proyecto OpenSTL, presentado en NeurIPS 2023 (Datasets and Benchmarks Track).

El modelo combina la arquitectura SimVP (SimVP: Simpler yet Better Video Prediction) con un backbone Swin Transformer como extractor de características espaciales. Con 46,11 millones de parámetros, procesa tensores de entrada de forma 10 × 1 × 64 × 64 (10 fotogramas, 1 canal, 64 × 64 píxeles) y produce la misma forma como salida. El checkpoint se entrenó durante 200 épocas con un schedule OneCycle.

Este repositorio de Hugging Face es un espejo no oficial del peso original `fmnist_simvp_swin_one_ep200.pth`, publicado en el release `mfmnist-weights` del repositorio GitHub de OpenSTL. El autor del espejo (dronefreak) ha añadido una copia bit-idéntica en safetensors, un `config.json` con los hiperparámetros registrados, un script de carga (`openstl_hub.py`) y el GIF de comparación cualitativa. Su relevancia es la de un artefacto reproducible para investigación en predicción de vídeo, no la de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + Swin Transformer (predicción espacio-temporal de vídeo) |
| Parametros totales | 46.123.841 (46,11 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada (10 × 1 × 64 × 64) |
| Tipos de cuantizacion | no disponible (checkpoint en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y PyTorch `.pth` (original) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma SimVP: un encoder espacial, un traductor temporal y un decoder que reconstruye los fotogramas futuros. En esta variante, el extractor espacial es un Swin Transformer, que aporta atención jerárquica por ventanas deslizantes en lugar de las convoluciones típicas de las variantes CNN de SimVP. La entrada es un tensor de 10 fotogramas monocromos de 64 × 64 píxeles y la salida es la predicción de los 10 fotogramas siguientes. El cómputo reportado es de 16,4 GFLOPs por inferencia.

El entrenamiento se realizó sobre Moving Fashion-MNIST, un dataset sintético generado a partir de Fashion-MNIST en el que los objetos se desplazan por el plano de la imagen, lo que permite evaluar la capacidad del modelo para modelar movimiento. Se usaron 200 épocas con un schedule OneCycle. No se documenta en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO (no aplicables a este tipo de modelo). La innovación técnica destacable es la integración de un backbone Swin dentro del framework SimVP, evaluada de forma sistemática en el benchmark OpenSTL.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados, en escala de grises y 64 × 64 píxeles.
- Forecasting espacio-temporal: modela el movimiento de objetos en secuencias sintéticas de dígitos de moda (prendas) desplazándose.
- Reconstrucción de secuencias: produce salidas con la misma forma que la entrada (10 × 1 × 64 × 64).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del vídeo monocromo de baja resolución.

## Casos de uso

- Investigación en predicción de vídeo: sirve como baseline reproducible para comparar variantes de SimVP con distintos backbones (CNN, ViT, Swin) sobre Moving Fashion-MNIST dentro del benchmark OpenSTL.
- Reproducción de experimentos: el `config.json` y el log permiten reconstruir la configuración exacta de entrenamiento y verificar resultados publicados sin reentrenar.
- Docencia y formación: ejemplo didáctico de pipeline completo de forecasting espacio-temporal (carga de checkpoint, preprocesado de secuencias, inferencia y evaluación con MSE/MAE/SSIM/PSNR).
- Pruebas de infraestructura de inferencia: con 46 M de parámetros y 16,4 GFLOPs, es útil para validar pipelines de despliegue (exportación, carga estricta, forward en CPU/GPU) antes de escalar a modelos mayores.
- Desarrollo de sistemas de predicción de movimiento en dominios controlados: como punto de partida para adaptar la arquitectura a secuencias sintéticas o de baja resolución en robótica o simulación.
- Evaluación de métricas de calidad de vídeo: permite practicar el cálculo de SSIM y PSNR sobre predicciones frente a ground truth en un entorno acotado.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentación de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 46,1 M | 16,4 G | 294 | 28,66 | 108,93 | 0,8815 | 22,08 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre el mismo benchmark más allá de esta fila.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 46 M de parámetros en FP32 el peso ocupa aproximadamente 185 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes se puede usar A100, H100 o RTX 4090, pero no son necesarias.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, etc.).
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` proporcionado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: 294 FPS reportados en la documentación de OpenSTL; la latencia exacta depende del hardware y no se detalla.

## Comparativa con modelos similares

| Modelo | Params | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + Swin (este) | 46,1 M | 10 × 1 × 64 × 64 | Predicción de vídeo | Apache-2.0 | Hugging Face (espejo) y GitHub OpenSTL |
| Otras variantes SimVP de OpenSTL | no disponible en la información | 10 × 1 × 64 × 64 | Predicción de vídeo | Apache-2.0 | GitHub OpenSTL |
| Otros checkpoints de OpenSTL-MovingFMNIST | no disponible en la información | 10 × 1 × 64 × 64 | Predicción de vídeo | Apache-2.0 | Hugging Face (dronefreak/OpenSTL-MovingFMNIST) |

No se dispone en la información proporcionada de datos de rendimiento de las alternativas para una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de propósito general ni un LLM; solo predice secuencias de vídeo monocromo de 64 × 64 píxeles.
- Dominio muy restringido: entrenado exclusivamente sobre Moving Fashion-MNIST sintético; no se espera una generalización directa a vídeo real, color o alta resolución.
- Resolución y canales fijos: la entrada debe ser 10 × 1 × 64 × 64; no admite otras resoluciones ni vídeo en color sin reentrenamiento.
- Riesgo de alucinación: como todo modelo generativo de vídeo, puede producir predicciones plausibles pero incorrectas en secuencias fuera de distribución.
- Sesgos: los derivados del dataset Fashion-MNIST y de la síntesis de movimiento; no se documentan análisis de sesgo específicos.
- Licencia: Apache-2.0 permite uso comercial del código y pesos, pero los términos del dataset de entrenamiento (Fashion-MNIST y su síntesis) pueden imponer restricciones adicionales; la model card advierte explícitamente de ello.
- Es un espejo no oficial: el autor no está afiliado a los autores originales de OpenSTL; las métricas no se han re-evaluado y proceden de la documentación oficial.
- Requiere la rama `OpenSTLv0.3.0` del repositorio y `timm<=0.6.11` para la carga estricta; versiones distintas pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_swin_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- GIF de comparación: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_swin_one_ep200/resolve/main/assets/moving_fashionmnist_SimVP_Swin.gif
