# dronefreak/OpenSTL-mmnist_cifar_simvp_vit_one_ep200

## Resumen

OpenSTL SimVP + ViT sobre Moving MNIST-CIFAR es un checkpoint de investigación para predicción espacio-temporal de vídeo: recibe 10 fotogramas de entrada (3 canales, 64x64 píxeles) y genera los 10 siguientes. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino un modelo de visión especializado en forecasting de secuencias de vídeo, entrenado y evaluado sobre el benchmark sintético Moving MNIST-CIFAR. Lo publica el autor de Hugging Face `dronefreak` como espejo no oficial del checkpoint `mmnist_cifar_simvp_vit_one_ep200.pth` del release `mmnist-cifar-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University).

La arquitectura combina SimVP (un encoder-decoder convolucional de predicción espacio-temporal) con un bloque ViT (Vision Transformer) como componente de atención en el cuello de botella. El modelo tiene 46,10 millones de parámetros, un coste de 16,9 GFLOPs por inferencia y alcanza 290 FPS según la documentación de OpenSTL. La ventana de contexto es fija: exactamente 10 fotogramas de entrada y 10 de salida, sin variabilidad posible.

Su relevancia es acotada y de nicho: sirve como referencia reproducible para investigar predicción de vídeo, como baseline en comparativas de modelos espacio-temporales y como ejemplo didáctico de integración de ViT en pipelines de forecasting. No está pensado para producción general ni para tareas de lenguaje, código o razonamiento. La licencia es Apache-2.0, lo que facilita su reutilización y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) + ViT (Vision Transformer) |
| Parametros totales | 46.103.555 (46,10 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada fijos (10 x 3 x 64 x 64); salida de 10 fotogramas |
| Tipos de cuantizacion | no disponible (checkpoint en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_cifar_simvp_vit_one_ep200.pth`) |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP con un bloque ViT integrado. SimVP es una arquitectura de predicción espacio-temporal que sustituye las capas recurrentes (LSTM/ConvLSTM) por un encoder convolucional que comprime la dimensión temporal y espacial, un módulo de traducción en el espacio latente y un decoder que reconstruye la secuencia futura. En esta variante, el módulo de traducción incorpora atención tipo Vision Transformer, lo que permite modelar dependencias globales entre parches latentes. La entrada es un tensor de forma (batch, 10, 3, 64, 64) con valores en [0, 1] y la salida tiene la misma forma para los 10 fotogramas predichos.

El entrenamiento se realizó durante 200 épocas con schedule OneCycle sobre el dataset sintético Moving MNIST-CIFAR, generado por OpenSTL a partir de dígitos MNIST y imágenes CIFAR-10 superpuestas en movimiento. No se documenta el número exacto de tokens ni la composición detallada del dataset más allá de esa descripción. No hay información sobre RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de visión predictiva. La innovación técnica principal es la combinación de SimVP con atención ViT para forecasting de vídeo, evaluada en el benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track).

## Capacidades

- Predicción de fotogramas futuros de vídeo: dado un clip de 10 fotogramas de 64x64, genera los 10 siguientes.
- Forecasting espacio-temporal en dominios sintéticos con objetos en movimiento (dígitos MNIST sobre fondos CIFAR-10).
- Reconstrucción de trayectorias y dinámicas simples de movimiento en secuencias cortas.
- Inferencia por lotes en CPU y GPU mediante PyTorch.
- Carga estricta del checkpoint con el loader `openstl_hub.py` proporcionado en el repo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Baseline de investigación en predicción de vídeo: usar el checkpoint como referencia reproducible para comparar nuevas arquitecturas espacio-temporales sobre Moving MNIST-CIFAR con las métricas publicadas (MSE 64,94; MAE 234,01; SSIM 0,9354; PSNR 23,90).
- Docencia y divulgación: ilustrar cómo se integra un bloque ViT en un pipeline SimVP y cómo se evalúa con métricas de imagen (SSIM, PSNR) y de error (MSE, MAE).
- Validación de pipelines de carga: el repo incluye `config.json` y `openstl_hub.py` para verificar que un entorno OpenSTL v0.3.0 carga el checkpoint de forma estricta, útil en tests de integración.
- Pruebas de reproducibilidad: comparar la salida del checkpoint safetensors con el `.pth` original para confirmar la conversión bit a bit, como ya hizo el autor del espejo.
- Experimentos de forecasting a baja resolución: prototipar técnicas de predicción de movimiento en vídeo de 64x64 antes de escalar a resoluciones mayores.
- Benchmarking de hardware: medir FPS y latencia en distintas GPU con un modelo pequeño (46 M de parámetros, 16,9 GFLOPs) para calibrar entornos de inferencia.
- Generación de datos sintéticos de vídeo: usar las predicciones como augmentation o como material de entrenamiento en tareas de detección de movimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 46,1 M | 16,9 G | 290 | 64,94 | 234,01 | 0,9354 | 23,90 |

No se han publicado en la información disponible resultados comparativos con otros modelos en formato de tabla.

## Requisitos de hardware

- VRAM estimada: muy baja. Con 46,1 M de parámetros en FP32, el checkpoint ocupa aproximadamente 184 MB; la inferencia con lotes pequenos cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve. Una RTX 3060, RTX 4060 o superior es más que suficiente; también A100, H100 o L4 para despliegues por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 290 FPS reportados en la documentación de OpenSTL; el dato depende del hardware y no se especifica la GPU utilizada.

## Comparativa con modelos similares

| Modelo | Params | Contexto (frames in/out) | MSE (Moving MNIST-CIFAR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + ViT (este) | 46,1 M | 10 / 10 | 64,94 | Apache-2.0 | Hugging Face (espejo) |
| Otros métodos OpenSTL (p. ej. ConvLSTM, PredRNN) | no disponible en la información | 10 / 10 | no disponible en la información | Apache-2.0 | Repo OpenSTL |
| SimVP sin ViT | no disponible en la información | 10 / 10 | no disponible en la información | Apache-2.0 | Repo OpenSTL |

No se dispone en la información proporcionada de cifras concretas de los modelos alternativos de OpenSTL para esta misma tarea, por lo que la comparativa numérica queda incompleta.

## Limitaciones y advertencias

- Modelo de visión especializado: no procesa texto, no responde preguntas y no sirve para tareas de lenguaje, código o razonamiento.
- Contexto fijo: solo acepta exactamente 10 fotogramas de 64x64; no admite secuencias más largas ni resoluciones distintas sin reentrenamiento.
- Entrenado en un dataset sintético (Moving MNIST-CIFAR): generaliza mal a vídeo real, escenas naturales o dominios distintos.
- Riesgo de alucinación visual: puede generar fotogramas plausibles pero incorrectos en dinámicas complejas o fuera de distribución.
- Sesgos: hereda los sesgos de MNIST y CIFAR-10 (dígitos y clases concretas); no se documenta un análisis de sesgo.
- Licencia Apache-2.0 permite uso comercial del código y pesos, pero los datos de entrenamiento (MNIST, CIFAR-10) tienen sus propios términos que pueden restringir ciertos usos.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas por el autor del espejo.
- Sin mantenimiento ni soporte: 0 descargas y 0 likes en el momento de la consulta; no hay garantía de actualizaciones.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_vit_one_ep200
- Repo benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- GIF de resultados: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_vit_one_ep200/resolve/main/assets/moving_mnist_cifar_SimVP_ViT.gif
