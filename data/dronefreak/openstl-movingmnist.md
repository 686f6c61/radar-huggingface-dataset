# dronefreak/OpenSTL-MovingMNIST

## Resumen

OpenSTL-MovingMNIST es un repositorio espejo no oficial de los checkpoints preentrenados del proyecto OpenSTL (Open Spatio-Temporal Learning), desarrollado originalmente por el CAIRI AI Lab de la Westlake University y publicado en NeurIPS 2023 (Datasets and Benchmarks Track). No se trata de un modelo generativo de lenguaje, sino de una coleccion de 47 redes neuronales especializadas en prediccion espaciotemporal: dado un clip de 10 fotogramas de 64x64 píxeles del dataset Moving MNIST (dos digitos rebotando), el modelo predice los 10 fotogramas siguientes.

El repositorio agrupa implementaciones de referencia de familias arquitectonicas clasicas en este campo: ConvLSTM, PredNet, la familia PredRNN (PredRNN, PredRNN-V2, PredRNN++), E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN, SimVP, MogaNet y MLP-Mixer, entre otras. Cada checkpoint se acompana de su log de entrenamiento y de una copia en formato safetensors bit-identica al state dict original en `.pth`, ademas de un cargador (`openstl_hub.py`) que reconstruye cada arquitectura a partir de su log.

Su relevancia es fundamentalmente como material de referencia y reproduccion para investigacion en video prediction y spatiotemporal forecasting: permite comparar metodos bajo un mismo protocolo (10 a 10 fotogramas, tres repeticiones, metricas MSE, MAE, SSIM y PSNR) sin tener que reentrenar desde cero. El tamano del repo (12,1 GB) se explica por acumular los 47 checkpoints junto con sus logs y visualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: ConvLSTM, PredNet, PredRNN family, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN, SimVP, MogaNet, MLP-Mixer (47 checkpoints) |
| Parametros totales | Variable por checkpoint; rango documentado de 12,5M (PredNet) a 33,8M (ConvLSTM-L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada, 10 fotogramas de salida (64x64 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y `.pth` (PyTorch state dict) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura unica, sino que reune reimplementaciones de metodos publicados. Predominan las redes recurrentes convolucionales (ConvLSTM, PredRNN y variantes, E3D-LSTM, CrevNet), los modelos fisicamente informados (PhyDNet), los basados en atencion y transformers espacio-temporales (MAU, MIM) y los enfoques puramente convolucionales o basados en MLP (SimVP, MogaNet, MLP-Mixer). Todos operan sobre secuencias de 10 fotogramas de 64x64 y generan 10 fotogramas futuros.

El entrenamiento se realizo con el optimizador Adam y scheduler Onecycle sobre una unica GPU, segun la documentacion del proyecto. Se ofrecen dos regimenes: 200 epocas y 2000 epocas. El dataset es Moving MNIST (Srivastava et al., ICML 2015), sintetizado a partir de digitos MNIST, con dos digitos rebotando en un lienzo de 64x64. No se documenta el numero exacto de tokens ni composicion adicional del dataset, ni fases de RLHF o DPO (no aplicables a este tipo de modelo).

Entre las innovaciones tecnicas representadas estan la convolucion recurrente con compuertas (ConvLSTM), la prediccion con memoria espacio-temporal desacoplada (PredRNN), el modelado fisico con ecuaciones diferenciales parciales (PhyDNet) y los bloques de atencion multi-cabecera unificados (MAU). El repositorio anade un cargador propio que reconstruye cada arquitectura desde su log de entrenamiento, lo que facilita la reproducibilidad.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 observados en resolucion 64x64.
- Forecasting espaciotemporal sobre secuencias sinteticas de digitos en movimiento.
- Reconstruccion de multiples arquitecturas mediante `openstl_hub.py` a partir de los logs de entrenamiento.
- Evaluacion comparativa con metricas estandar (MSE, MAE, SSIM, PSNR) y medicion de parametros, FLOPs y FPS en V100.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: visualizaciones GIF incluidas, checkpoints con logs asociados, copias safetensors bit-identicas.

## Casos de uso

- Reproduccion de benchmarks academicos: cargar cada checkpoint con `openstl_hub.py` y verificar las metricas publicadas (MSE, MAE, SSIM, PSNR) sobre Moving MNIST sin reentrenar, usando los logs incluidos como referencia.
- Comparativa de arquitecturas en investigacion: evaluar ConvLSTM, PredRNN, SimVP o PhyDNet bajo el mismo protocolo 10 a 10 y las mismas tres repeticiones para aislar diferencias de rendimiento.
- Docencia en vision por computador: ilustrar el funcionamiento de modelos recurrentes convolucionales y de prediccion de video con un dataset sintetico y ligero (64x64) que entrena en una sola GPU.
- Desarrollo de pipelines de forecasting: usar los checkpoints como linea base antes de adaptar la arquitectura a datos propios (trafico, meteorologia, video vigilancia) mediante fine-tuning.
- Validacion de infraestructura de inferencia: medir FPS y FLOPs en V100 o GPUs equivalentes para calibrar el coste de despliegue de modelos espacio-temporales.
- Analisis forense de releases: los problemas documentados en el release original (checkpoints mal etiquetados, como `mmnist_mau_one_ep2000.pth` que es en realidad un MIM) sirven como caso de estudio sobre verificacion de artefactos en model zoos.

## Benchmarks y rendimiento

Resultados del model zoo de OpenSTL sobre Moving MNIST, setting 10 a 10, mejores resultados en tres repeticiones (extraidos de la documentacion del proyecto, no remedidos en este repo):

| Metodo | Setting | Params | FLOPs | FPS (V100) | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|---|
| ConvLSTM-S | 200 epoch | 15,0M | 56,8G | 113 | 29,80 | 90,64 | 0,9288 | 22,10 |
| ConvLSTM-L | 200 epoch | 33,8M | 127,0G | 50 | 27,78 | 86,14 | 0,9343 | 22,44 |
| PredNet | 200 epoch | 12,5M | 8,6G | 659 | 161,38 | 201,16 | 0,7783 | no disponible en el extracto |

El resto de metodos (PredRNN family, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN, SimVP, MogaNet, MLP-Mixer) dispone de resultados en la tabla completa del model zoo del repositorio, pero no se incluyen en el extracto disponible.

## Requisitos de hardware

- VRAM estimada: muy reducida; con 12,5M a 33,8M parametros, la inferencia en fp32 requiere del orden de decenas de MB a pocos cientos de MB, mas el buffer de los 10 fotogramas de 64x64.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 en adelante, RTX 3060, RTX 4090) es suficiente; los benchmarks oficiales se midieron en V100.
- Cabe holgadamente en GPU consumer, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo, el cargador `openstl_hub.py` del repositorio, o exportacion a ONNX/TorchScript. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: FPS en V100 documentados entre 50 (ConvLSTM-L) y 659 (PredNet); el resto de metodos varia segun FLOPs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSE (MMNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvLSTM-S (este repo) | 15,0M | 10 a 10 frames | 29,80 | Apache-2.0 | Hugging Face |
| ConvLSTM-L (este repo) | 33,8M | 10 a 10 frames | 27,78 | Apache-2.0 | Hugging Face |
| PredNet (este repo) | 12,5M | 10 a 10 frames | 161,38 | Apache-2.0 | Hugging Face |
| SimVP (repo oficial OpenSTL) | no disponible en el extracto | 10 a 10 frames | no disponible en el extracto | Apache-2.0 | GitHub |

La comparativa natural es interna al propio repositorio, ya que reune las principales familias de prediccion espaciotemporal bajo el mismo protocolo. Frente a alternativas externas como los pesos originales del repositorio OpenSTL en GitHub, este espejo anade safetensors, logs agrupados y un cargador, pero no introduce mejoras de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST sintetico (digitos rebotando en 64x64); no generaliza a video real sin reentrenamiento.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el credito y la responsabilidad del contenido original corresponden al CAIRI AI Lab.
- Errores documentados en el release upstream: `mmnist_mau_one_ep2000.pth` es byte-identico a `mmnist_mim_one_ep2000.pth` (el checkpoint MAU de 2000 epocas nunca se publico); `mmnist_e3dlstm_one_ep2000.pth` es en realidad un ConvLSTM; `mmnist_prednet_one_ep2000.pth` es en realidad un SimVP; `mmnist_crevnet_one_ep200` requiere lotes de 16.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero los modelos pueden generar predicciones fisicamente implausibles fuera de la distribucion de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero varias arquitecturas son reimplementaciones de trabajos de terceros (ConvLSTM, PredNet, PredRNN, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN) cuyas licencias originales conviene revisar.
- Los resultados de benchmarks no se han remedido en este repositorio; se copian de la documentacion de OpenSTL.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Repositorio oficial OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Documentacion del model zoo: https://github.com/chengtan9907/OpenSTL/tree/OpenSTL-Lightning/docs/en/model_zoos
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Paper Moving MNIST: http://arxiv.org/abs/1502.04681
- Paper PredRNN: https://dl.acm.org/doi/abs/10.5555/3294771.3294855
- Configuraciones MMNIST: https://github.com/chengtan9907/OpenSTL/tree/OpenSTLv0.3.0/configs/mmnist
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
