# dronefreak/OpenSTL-MovingMNIST-CIFAR

## Resumen

OpenSTL-MovingMNIST-CIFAR es un repositorio espejo no oficial de 23 checkpoints preentrenados del framework OpenSTL (Open SpatioTemporal Learning), desarrollado por el CAIRI AI Lab de la Westlake University y publicado originalmente como assets de una release de GitHub. El modelo no es un modelo de lenguaje: es una coleccion de arquitecturas de prediccion espacio-temporal que resuelven la tarea de predecir 10 fotogramas futuros (64x64 RGB) de digitos MNIST en movimiento sobre fondos CIFAR-10, a partir de 10 fotogramas observados. La relevancia actual radica en que el autor del espejo ha convertido los pesos originales `.pth` a `safetensors` (bit-identicos) y ha anadido un cargador (`openstl_hub.py`) que reconstruye cada arquitectura a partir de su log de entrenamiento, facilitando la reproducibilidad y la disponibilidad a largo plazo de estos pesos.

El repositorio agrupa metodos clasicos de video-prediction como ConvLSTM, PredNet, PredRNN, PredRNN.V2, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN, MoGA, MLP-Mixer y variantes, cada uno con su checkpoint y su log de entrenamiento. El benchmark Moving MNIST-CIFAR fue disenado por OpenSTL como una version avanzada de Moving MNIST con fondos complejos, siguiendo el protocolo de PredRNN con ventana 10 a 10.

El repositorio tiene 6,4 GB, no registra descargas ni likes en el momento de la consulta y se distribuye bajo licencia Apache-2.0. No es un modelo generativo de proposito general ni soporta texto, codigo o tool calling; su utilidad es exclusivamente la investigacion en prediccion de video y forecasting espacio-temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: ConvLSTM (S/L), PredNet, PredRNN, PredRNN.V2, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN, MoGA, MLP-Mixer y variantes (23 checkpoints) |
| Parametros totales | Variable por checkpoint; rango aproximado 12,5M (PredNet) a 34,4M (ConvLSTM-L) segun la model zoo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 10 fotogramas de entrada y 10 de salida, resolucion 64x64 RGB |
| Tipos de cuantizacion | No disponible (pesos en safetensors y `.pth` en precision original) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y `.pth` (PyTorch state dicts) |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino 23 checkpoints correspondientes a distintas familias de arquitecturas de prediccion espacio-temporal. Predominan las redes recurrentes convolucionales (ConvLSTM en variantes S y L, PredRNN y PredRNN.V2, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU), junto con enfoques basados en transformers y mixers (MoGA, MLP-Mixer) y metodos de flujo optico/deformacion (DMVFN). La tarea comun es la prediccion de video auto-supervisada: dado un tensor de 10 fotogramas de 64x64x3, generar los 10 siguientes.

El entrenamiento se realizo sobre el benchmark Moving MNIST-CIFAR, sintetizado por OpenSTL a partir de digitos MNIST superpuestos sobre imagenes de CIFAR-10. Todos los metodos se entrenaron con optimizador Adam y scheduler Onecycle durante 200 epocas en una unica GPU, segun la model zoo. No se especifica el numero de tokens ni la composicion exacta del dataset mas alla de la sintesis MNIST+CIFAR-10, ni se documenta el uso de RLHF o DPO (no aplica a este tipo de modelos). La innovacion tecnica destacable del espejo es la conversion bit-identica a safetensors y el cargador `openstl_hub.py`, que reconstruye cada arquitectura a partir de su log de entrenamiento.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros de 64x64 RGB a partir de 10 observados.
- Forecasting espacio-temporal sobre fondos complejos (CIFAR-10) con digitos en movimiento.
- Multiples familias de arquitectura para comparacion controlada bajo el mismo protocolo (10 a 10).
- Metricas de evaluacion reportadas: MSE, MAE, SSIM y PSNR en tres ensayos.
- Inferencia en GPU unica (los autores reportan FPS en V100 para cada metodo).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en prediccion de video: comparar el rendimiento de ConvLSTM, PredRNN, PhyDNet, etc. bajo el mismo benchmark Moving MNIST-CIFAR con metricas homogeneas (MSE, SSIM, PSNR).
- Reproducibilidad de experimentos: usar los checkpoints y logs incluidos para replicar los resultados publicados en el paper de NeurIPS 2023 D&B sin reentrenar.
- Baseline para nuevos metodos de forecasting espacio-temporal: emplear estos pesos como referencia contra la que medir arquitecturas propias.
- Docencia y divulgacion: el benchmark sintetico MNIST+CIFAR-10 permite ilustrar tareas de video-prediction con datos ligeros y controlados.
- Prototipado de sistemas de prediccion de trayectorias: los modelos recurrentes convolucionales pueden adaptarse a seguimiento de objetos en movimiento sobre fondos estaticos.
- Evaluacion de eficiencia: los datos de FLOPs y FPS en V100 permiten estudiar el compromiso precision-coste computacional entre familias de modelos.
- Desarrollo de herramientas de carga: el `openstl_hub.py` sirve como ejemplo de reconstruccion de arquitecturas desde logs de entrenamiento para integraciones en pipelines de PyTorch.

## Benchmarks y rendimiento

Resultados copiados de la model zoo de OpenSTL (no re-medidos en el espejo). Metricas en tres ensayos; FPS medidos en V100.

| Metodo | Epocas | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|---|
| ConvLSTM-S | 200 | 15,5M | 58,8G | 113 | 73,31 | 338,56 | 0,9204 | 23,09 |
| ConvLSTM-L | 200 | 34,4M | 130,0G | 50 | 62,86 | 291,05 | 0,9337 | 23,83 |
| PredNet | 200 | 12,5M | 8,6G | 945 | 286,70 | 514,14 | 0,8139 | 17,49 |

El resto de metodos (PredRNN, PredRNN.V2, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN, MoGA, MLP-Mixer) figuran en la model zoo del repositorio con sus metricas, aunque la informacion proporcionada solo detalla las tres filas anteriores. No se han publicado en la informacion disponible resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K), ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de los checkpoints (12,5M a 34,4M parametros) la inferencia cabe holgadamente en cualquier GPU consumer moderna (menos de 1 GB en fp32 para la mayoria de variantes).
- GPU recomendadas: los autores reportan FPS en NVIDIA V100; cualquier GPU con soporte CUDA es suficiente, incluidas RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer con CUDA.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de video-prediction).
- Latencia y throughput: FPS en V100 reportados por metodo (PredNet 945 FPS, ConvLSTM-S 113 FPS, ConvLSTM-L 50 FPS); no se dispone de datos de latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | MSE (MMNIST-CIFAR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvLSTM-S (este repo) | 15,5M | 10 a 10 frames, 64x64 | 73,31 | Apache-2.0 | Hugging Face (espejo) |
| ConvLSTM-L (este repo) | 34,4M | 10 a 10 frames, 64x64 | 62,86 | Apache-2.0 | Hugging Face (espejo) |
| PredNet (este repo) | 12,5M | 10 a 10 frames, 64x64 | 286,70 | Apache-2.0 | Hugging Face (espejo) |
| PredRNN / PredRNN.V2 | ~24,5M | 10 a 10 frames, 64x64 | no disponible en la informacion | Apache-2.0 | Release original OpenSTL |

La comparativa se limita a variantes del mismo benchmark; no se dispone de datos de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; cualquier uso en esos dominios es inadecuado.
- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST-CIFAR sintetico (digitos sobre fondos CIFAR-10); la generalizacion a video real no esta demostrada.
- Resolucion fija de 64x64 y ventana fija de 10 a 10 fotogramas; no admite otras configuraciones sin reentrenamiento.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; posibles problemas de mantenimiento o retirada.
- Se documentan inconsistencias en la release original: el checkpoint `mmnist_cifar_dmvfn_one_ep200` nunca se subio; PredRNN y PredRNN.V2 tienen recuentos de parametros distintos a los de la documentacion (24,56M y 24,58M frente a 23,8M y 23,9M).
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero los modelos pueden generar fotogramas plausibles pero incorrectos; las metricas MSE/SSIM cuantifican ese error.
- Sesgos conocidos: no documentados; el dataset sintetico puede introducir sesgos en la distribucion de digitos y fondos.
- Licencia Apache-2.0 permite uso comercial, pero varios metodos son reimplementaciones de trabajos de otros autores (ConvLSTM, PredNet, PredRNN, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN) que conviene citar y verificar.
- Sin descargas ni validacion comunitaria en el momento de la consulta; no hay garantia de soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release original `mmnist-cifar-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Model zoo (docs): https://github.com/chengtan9907/OpenSTL/tree/OpenSTL-Lightning/docs/en/model_zoos
- Configs MMNIST-CIFAR: https://github.com/chengtan9907/OpenSTL/tree/OpenSTLv0.3.0/configs/mmnist_cifar
- Paper Moving MNIST: http://arxiv.org/abs/1502.04681
- Paper PredRNN (referencia del protocolo 10 a 10): https://dl.acm.org/doi/abs/10.5555/3294771.3294855
- Paper referenciado (arXiv:2211.12509): https://arxiv.org/abs/2211.12509
- Paper referenciado (arXiv:2111.11418): https://arxiv.org/abs/2111.11418
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
