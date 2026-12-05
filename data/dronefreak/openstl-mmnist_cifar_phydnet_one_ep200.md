# dronefreak/OpenSTL-mmnist_cifar_phydnet_one_ep200

## Resumen

OpenSTL-mmnist_cifar_phydnet_one_ep200 es un checkpoint de prediccion video-espaciotemporal (spatiotemporal forecasting) que implementa el metodo PhyDNet dentro del benchmark OpenSTL. No es un modelo de lenguaje: es una red neuronal convolucional recurrente que, dada una secuencia de 10 fotogramas de entrada de 3x64x64 pixeles, predice los 10 fotogramas siguientes. Lo desarrolla el CAIRI AI Lab de la Westlake University como parte de OpenSTL, y este repositorio concreto es un espejo no oficial publicado por el usuario dronefreak con una copia bit-identica en safetensors del checkpoint original.

El modelo se entrena y evalua sobre Moving MNIST-CIFAR, un dataset sintetico generado por OpenSTL que combina digitos de MNIST con imagenes de fondo de CIFAR-10 en movimiento. Su relevancia es acotada: sirve como referencia reproducible para investigacion en prediccion de video y como baseline dentro del benchmark OpenSTL, no como modelo de proposito general. El checkpoint tiene 3,09 millones de parametros segun la model card (5.831.917 segun el recuento de safetensors, que incluye buffers y parametros auxiliares), 15,3 GFLOPs por inferencia y una tasa de 182 FPS.

La licencia es Apache-2.0, lo que permite uso comercial del codigo y pesos, aunque los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios terminos. El checkpoint se entreno durante 200 epocas con schedule OneCycle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (CNN recurrente con rama fisica de dinamica latente), reimplementacion de OpenSTL |
| Parametros totales | 3,09 M (model card) / 5.831.917 (recuento safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| Resolucion de entrada/salida | 10 x 3 x 64 x 64 (entrada) y 10 x 3 x 64 x 64 (salida) |
| FLOPs | 15,3 G |
| FPS | 182 |

## Arquitectura y entrenamiento

PhyDNet combina una red convolucional recurrente con una rama de "dinamica fisica" que separa la evolucion latente en un componente fisico (modelado con ecuaciones diferenciales parciales aprendidas) y un componente residual libre. OpenSTL reimplementa este metodo y lo integra en su framework de entrenamiento unificado. La entrada es una secuencia de 10 fotogramas de 3x64x64 y la salida son los 10 fotogramas siguientes, en un esquema de prediccion multi-paso.

El entrenamiento se realizo durante 200 epocas con un schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintetico que superpone digitos en movimiento de MNIST sobre fondos de CIFAR-10. La model card no detalla el numero de tokens ni la composicion exacta del dataset mas alla de su origen sintetico. No se documenta RLHF, DPO ni tecnicas de alineacion, ya que no es un modelo generativo de texto. La innovacion principal es la separacion explicita entre dinamica fisica y residual, que mejora la extrapolacion temporal en secuencias con movimiento predecible.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados.
- Forecasting espaciotemporal sobre secuencias sinteticas de 3x64x64.
- Modelado de movimiento de objetos superpuestos (digitos sobre fondos CIFAR-10).
- Extrapolacion temporal multi-paso con una sola pasada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido linguistico.
- Sin capacidades multilingues (no procesa texto).
- Sin modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Investigacion en prediccion de video: sirve como baseline reproducible para comparar metodos de spatiotemporal forecasting dentro del benchmark OpenSTL, con metricas estandar (MSE, MAE, SSIM, PSNR).
- Reproduccion de experimentos academicos: al ser una copia bit-identica del checkpoint oficial, permite validar resultados de papers que citan OpenSTL o PhyDNet sin depender de la release original de GitHub.
- Prototipado de pipelines de forecasting: util para probar infraestructura de inferencia (carga de safetensors, forward pass en CPU/GPU) antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo didactico de red recurrente convolucional con rama fisica, adecuado para explicar prediccion espacio-temporal en cursos de deep learning.
- Pruebas de integracion de OpenSTL v0.3.0: el loader `openstl_hub.py` incluido permite verificar la compatibilidad del framework con checkpoints externos.
- Benchmarking de hardware: con 15,3 GFLOPs y 182 FPS, sirve para medir throughput y latencia de GPUs en cargas de vision de baja resolucion.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 3,1M | 15,3G | 182 | 142,54 | 700,37 | 0,8276 | 19,92 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint (3,09 M de parametros) mas el buffer de activaciones para una secuencia de 10x3x64x64; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 182 FPS segun la model card, equivalente a unos 5,5 ms por inferencia en el hardware de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyDNet (este checkpoint) | 3,09 M | 10 -> 10 frames, 3x64x64 | Prediccion video | Apache-2.0 | Hugging Face (espejo) y GitHub OpenSTL |
| Otros metodos OpenSTL (p. ej. ConvLSTM, SimVP) | no disponible en la informacion | 10 -> 10 frames | Prediccion video | Apache-2.0 | GitHub OpenSTL |
| PhyDNet original (paper de los autores) | no disponible en la informacion | variable | Prediccion video | no disponible | Repositorio de los autores originales |

No se dispone de datos de rendimiento de los metodos alternativos en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto ni mantiene conversaciones; no debe evaluarse como un LLM.
- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST-CIFAR sintetico; no generaliza a video real sin reentrenamiento.
- Resolucion fija de 64x64 y horizonte fijo de 10 fotogramas; no admite entradas de otra forma sin adaptacion.
- Riesgo de degradacion en predicciones multi-paso: los errores se acumulan en horizontes largos, comportamiento tipico de los modelos de forecasting.
- Sesgos inhererentes a los datos: MNIST y CIFAR-10 tienen sus propios sesgos de clase y distribucion; el dataset sintetico no representa escenas naturales.
- Licencia Apache-2.0 para codigo y pesos, pero los datos de entrenamiento (MNIST, CIFAR-10) tienen terminos propios que pueden restringir ciertos usos.
- Es un espejo no oficial: no esta avalado por los autores de OpenSTL; las metricas no se re-evaluaron tras la conversion a safetensors.
- Sin garantias de soporte ni mantenimiento por parte del publicador original.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_phydnet_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
