# dronefreak/OpenSTL-MovingFMNIST

## Resumen

OpenSTL-MovingFMNIST es un repositorio espejo (no oficial) que reúne 23 checkpoints preentrenados del framework OpenSTL (Open SpatioTemporal Learning) para la tarea de predicción espacio-temporal sobre el benchmark Moving Fashion-MNIST. Los pesos originales fueron publicados por el CAIRI AI Lab de la Westlake University como assets de la release `mfmnist-weights` del repositorio GitHub de OpenSTL, y este espejo los reempaqueta en formato safetensors junto con sus logs de entrenamiento. No es un modelo de lenguaje: es una colección de modelos de visión por computador especializados en forecasting de vídeo.

La tarea concreta es la predicción de 10 fotogramas futuros de 64x64 píxeles (dos prendas de Fashion-MNIST en movimiento) a partir de 10 fotogramas observados, el protocolo estándar 10→10 establecido por PredRNN. El repositorio incluye implementaciones de arquitecturas clásicas de la literatura: ConvLSTM (en variantes S y L), PredNet, PhyDNet, PredRNN, PredRNN++, PredRNNv2, E3D-LSTM, MIM, CrevNet, MAU, DMVFN y variantes basadas en transformers y MLP-Mixer (MogaNet, SwinLSTM, SimVP, etc.).

Es relevante como recurso de referencia para investigadores que trabajan en spatiotemporal predictive learning, ya que centraliza pesos verificados, logs y métricas (MSE, MAE, SSIM, PSNR) de una docena de métodos bajo un mismo protocolo de evaluación, con licencia Apache-2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de arquitecturas STL: ConvLSTM, PredNet, PhyDNet, PredRNN (v1/v2/++), E3D-LSTM, MIM, CrevNet, MAU, DMVFN, SimVP, SwinLSTM, MogaNet, MLP-Mixer, entre otras |
| Parametros totales | Variable por checkpoint: desde 3,1M (PhyDNet) hasta 33,8M (ConvLSTM-L) en los métodos documentados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 10 fotogramas de 64x64 |
| Tipos de cuantizacion | No disponible (pesos en FP32 safetensors y .pth originales) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura única, sino que agrupa checkpoints de 23 variantes arquitectónicas distintas. Cada una implementa un enfoque diferente para modelar dependencias espacio-temporales: ConvLSTM sustituye las conexiones densas de LSTM por convoluciones; PredRNN introduce una memoria espacio-temporal que fluye vertical y horizontalmente entre capas; PhyDNet descompone la dinámica en componentes físicas y residuales; E3D-LSTM aplica convoluciones 3D en las transiciones recurrentes; MIM combina memoria recurrente con módulos de predicción; y las variantes más recientes (SimVP, SwinLSTM) adoptan transformers o MLP-Mixer sin recurrencia.

Todos los modelos se entrenaron con el optimizador Adam y scheduler OneCycle durante 200 épocas en una única GPU, según la documentación de OpenSTL. El dataset Moving Fashion-MNIST se sintetiza a partir de Fashion-MNIST (Xiao et al., 2017) colocando dos prendas en movimiento sobre un lienzo de 64x64. No se han publicado detalles del número de tokens de entrenamiento (no aplica) ni de técnicas de RLHF/DPO (no aplica a este dominio).

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 observados en resolución 64x64.
- Forecasting espacio-temporal: modela movimiento de objetos y dinámicas de escena en secuencias sintéticas.
- Evaluación comparativa: cada checkpoint incluye su log de entrenamiento y métricas MSE, MAE, SSIM y PSNR.
- Reconstrucción de arquitecturas: el script `openstl_hub.py` permite reconstruir cada modelo a partir de su log.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del vídeo.

## Casos de uso

- Investigación en spatiotemporal predictive learning: sirve como baseline reproducible para comparar nuevos métodos contra ConvLSTM, PredRNN o SimVP bajo el protocolo 10→10 de Moving Fashion-MNIST, con pesos ya entrenados y métricas de referencia.
- Reproducción de resultados académicos: el espejo corrige 28 enlaces erróneos de la documentación upstream y agrupa cada checkpoint con su log, lo que facilita replicar las tablas del paper de NeurIPS 2023 D&B.
- Docencia y formación: el dataset sintético de baja resolución (64x64) y los modelos pequeños (3-34M parámetros) permiten entrenar y evaluar en una única GPU consumer, ideal para cursos de visión por computador.
- Pruebas de infraestructura de inferencia: los checkpoints permiten validar pipelines de serving de modelos de vídeo (TorchServe, Triton, ONNX Runtime) con cargas ligeras.
- Desarrollo de prototipos de forecasting de vídeo: útil como punto de partida para adaptar arquitecturas STL a dominios reales (tráfico, meteorología) mediante fine-tuning.
- Benchmarking de hardware: los FPS reportados en V100 (desde 50 FPS en ConvLSTM-L hasta 659 FPS en PredNet) permiten comparar el rendimiento de GPUs alternativas.

## Benchmarks y rendimiento

Resultados sobre Moving Fashion-MNIST (10→10 frames), extraídos de la model card y de la documentación de OpenSTL. Métricas en tres ensayos; FPS medidos en V100.

| Método | Épocas | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|---|
| ConvLSTM-S | 200 | 15,0M | 56,8G | 113 | 28,87 | 113,20 | 0,8793 | 22,07 |
| ConvLSTM-L | 200 | 33,8M | 127,0G | 50 | 25,51 | 104,85 | 0,8928 | 22,67 |
| PredNet | 200 | 12,5M | 8,6G | 659 | 185,94 | 318,30 | 0,6713 | 14,83 |
| PhyDNet | 200 | 3,1M | 15,3G | 182 | 34,75 | 125,66 | 0,8567 | 22,03 |

El resto de métodos (PredRNN, PredRNN++, PredRNNv2, E3D-LSTM, MIM, CrevNet, MAU, DMVFN, SimVP, SwinLSTM, MogaNet, MLP-Mixer) tienen checkpoints disponibles en el repositorio, pero sus métricas no se incluyen en la información proporcionada. El método DMVFN aparece en la documentación upstream con enlaces a archivos que nunca se subieron a la release (`fmnist_dmvfn_one_ep200.pth`), por lo que figura como "not released".

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para todos los checkpoints documentados, dado que el mayor (ConvLSTM-L, 33,8M parámetros) ocupa aproximadamente 135 MB en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; los FPS reportados se midieron en NVIDIA V100.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1050, RTX 3060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (carga directa de safetensors o .pth), exportación a ONNX Runtime o TorchScript; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje).
- Latencia y throughput: según la tabla, entre 50 FPS (ConvLSTM-L) y 659 FPS (PredNet) en V100 para una secuencia de 10 fotogramas de salida.

## Comparativa con modelos similares

| Modelo | Params | Contexto / entrada | MSE (MFMNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvLSTM-L (este repo) | 33,8M | 10 frames 64x64 | 25,51 | Apache-2.0 | Hugging Face (espejo) |
| PhyDNet (este repo) | 3,1M | 10 frames 64x64 | 34,75 | Apache-2.0 | Hugging Face (espejo) |
| PredNet (este repo) | 12,5M | 10 frames 64x64 | 185,94 | Apache-2.0 | Hugging Face (espejo) |
| SimVP (paper original) | No disponible en la información | 10 frames 64x64 | No disponible en la información | Apache-2.0 (OpenSTL) | GitHub release oficial |

La comparativa se limita a los métodos con métricas publicadas en la información disponible. No se dispone de datos de modelos externos al ecosistema OpenSTL para establecer comparaciones cruzadas.

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; cualquier problema debe reportarse al repositorio original.
- Dominio muy restringido: solo funciona con secuencias sintéticas de 64x64 con dos prendas en movimiento; no generaliza a vídeo real sin fine-tuning.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; las expectativas deben ajustarse a forecasting visual.
- Riesgo de sobreajuste al benchmark: los pesos están entrenados específicamente para Moving Fashion-MNIST y su rendimiento en otros datasets no está documentado.
- Enlaces rotos en la release upstream: el método DMVFN no tiene checkpoint publicado (`fmnist_dmvfn_one_ep200.pth` nunca se subió), y la documentación original contiene 28 enlaces con nombres de archivo incorrectos.
- Licencia Apache-2.0 permite uso comercial, pero varios métodos son reimplementaciones de trabajos de otros autores (ConvLSTM, PredNet, PredRNN, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN) que conviene citar adecuadamente.
- Sin información sobre sesgos: al ser un dataset sintético de prendas, no aplican sesgos sociales típicos, pero tampoco hay análisis de robustez ante perturbaciones.
- Tamaño del repo: 6,3 GB, lo que requiere espacio en disco considerable para clonar los 23 checkpoints completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Repositorio GitHub de OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release original de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Paper Moving MNIST: http://arxiv.org/abs/1502.04681
- Paper PredRNN (referencia del protocolo 10→10): https://dl.acm.org/doi/abs/10.5555/3294771.3294855
- Documentación de model zoos: https://github.com/chengtan9907/OpenSTL/tree/OpenSTL-Lightning/docs/en/model_zoos
- Configs de MFMNIST: https://github.com/chengtan9907/OpenSTL/tree/OpenSTLv0.3.0/configs/mfmnist
- Paper Fashion-MNIST (Xiao et al., 2017): https://arxiv.org/abs/1708.07747
