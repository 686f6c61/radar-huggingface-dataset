# dronefreak/OpenSTL-mmnist_cifar_simvp_convmixer_one_ep200

## Resumen

OpenSTL SimVP + ConvMixer para Moving MNIST-CIFAR es un checkpoint de investigacion para prediccion de video y forecasting espaciotemporal, publicado como espejo no oficial por el usuario dronefreak a partir de los pesos oficiales del proyecto OpenSTL (CAIRI AI Lab, Westlake University). El modelo combina la arquitectura SimVP (un codificador-decodificador convolucional puro para prediccion de frames) con bloques ConvMixer, y esta entrenado especificamente sobre el benchmark sintetico Moving MNIST-CIFAR con una ventana de 10 frames de entrada y 10 de salida, a resolucion 64x64 y 3 canales.

Con solo 3,9 millones de parametros, no es un modelo de lenguaje ni un modelo generativo de proposito general: es una pieza de referencia para evaluar metodos de aprendizaje predictivo espaciotemporal. Su relevancia es doble. Por un lado, sirve como baseline reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track). Por otro, su reducido tamano y su licencia Apache-2.0 lo convierten en un banco de pruebas comodo para validar pipelines de inferencia de video, comparar arquitecturas y experimentar con tecnicas de forecasting sin necesidad de grandes recursos de computo.

El checkpoint se distribuye en safetensors con una copia bit-identica del .pth original, junto con el log de entrenamiento y un loader (`openstl_hub.py`) que reconstruye la configuracion a partir de los hiperparametros registrados. No se han vuelto a medir las metricas: las cifras publicadas proceden de la documentacion de OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ConvMixer (codificador-decodificador convolucional espaciotemporal) |
| Parametros totales | 3.937.539 (3,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 frames de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch) |
| Resolucion y canales | 64 x 64 x 3 (entrada y salida) |
| FLOPs | 5,5 G |
| FPS | 658 |
| Epocas de entrenamiento | 200 (schedule OneCycle) |
| Libreria | PyTorch (OpenSTL v0.3.0, timm <= 0.6.11) |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de atencion y de recurrencia: usa un encoder convolucional que comprime la dimension espacial, un modulo de traduccion intermedio que modela la dinamica temporal y un decoder que reconstruye los frames futuros. En esta variante, el modulo de traduccion se sustituye por bloques ConvMixer, que mezclan informacion espacial mediante convoluciones depthwise de kernel grande y mezclan canales con convoluciones punto a punto, manteniendo la resolucion. El resultado es un modelo totalmente convolucional, barato de entrenar y de inferir, con 3,9 M de parametros y 5,5 GFLOPs por muestra.

El entrenamiento se realizo durante 200 epocas con schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintetico generado por OpenSTL que superpone digitos de MNIST en movimiento sobre fondos de imagenes de CIFAR-10. La tarea consiste en, dados 10 frames, predecir los 10 siguientes. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision predictiva. Tampoco se detalla el numero exacto de muestras de entrenamiento ni la composicion precisa del dataset mas alla de su origen sintetico.

## Capacidades

- Prediccion de video a corto plazo: genera 10 frames futuros a partir de 10 frames observados, a 64x64 y 3 canales.
- Forecasting espaciotemporal: modela el movimiento de objetos (digitos) sobre fondos estaticos (imagenes CIFAR-10).
- Inferencia determinista y rapida: 658 FPS segun la documentacion de OpenSTL, adecuada para experimentacion iterativa.
- Carga estricta y reproducible: el loader reconstruye la configuracion desde el log y hace `strict load` de los pesos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Baseline de investigacion en prediccion de video: util para comparar nuevas arquitecturas contra un resultado de referencia reproducible en Moving MNIST-CIFAR, con metricas MSE, MAE, SSIM y PSNR ya publicadas.
- Validacion de pipelines de inferencia: su tamano minimo permite verificar en minutos que un entorno con OpenSTL v0.3.0, timm y safetensors carga y ejecuta correctamente el modelo antes de escalar a checkpoints mayores.
- Pruebas de integracion en CI/CD: se puede incluir un test de forward pass en CPU con tensores aleatorios para detectar regresiones en el codigo de carga o en las dependencias.
- Docencia y divulgacion: ejemplo didactico de forecasting espaciotemporal con arquitecturas convolucionales, sin necesidad de GPU dedicada.
- Prototipado de sistemas de prediccion de movimiento en entornos controlados: sirve como punto de partida conceptual para tareas de seguimiento de objetos sobre fondos conocidos.
- Experimentos de cuantizacion y optimizacion: al ser un modelo pequeno, es un banco de pruebas para medir el impacto de tecnicas de compresion o de exportacion a otros runtimes sin coste elevado.
- Reproducibilidad de resultados academicos: permite verificar las cifras del paper de OpenSTL con los pesos exactos del release oficial.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL para el setting de 200 epocas (no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 3,9 M | 5,5 G | 658 | 59,29 | 219,76 | 0,9403 | 24,17 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos en este mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch pequeno, dado el tamano de 3,9 M de parametros y la resolucion de 64x64.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU con latencias aceptables.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 658 FPS segun la documentacion de OpenSTL; el rendimiento real dependera del hardware y del batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ConvMixer (este) | 3,9 M | 10 -> 10 frames, 64x64 | Prediccion de video en Moving MNIST-CIFAR | Apache-2.0 | Hugging Face (espejo) y release oficial de OpenSTL |
| Otros metodos de OpenSTL (p. ej. PredRNN, PhyDNet, SimVP base) | Variable, mayor en la mayoria de casos | 10 -> 10 frames | Misma tarea y benchmark | Apache-2.0 en el codigo de OpenSTL | Repositorio oficial de OpenSTL |
| SimVP original (sin ConvMixer) | Similar orden de magnitud | 10 -> 10 frames | Prediccion de video | Apache-2.0 | Repositorio oficial de OpenSTL |

No se dispone en la informacion proporcionada de una comparativa numerica detallada frente a estos metodos; las cifras de la tabla de benchmarks corresponden solo a este checkpoint.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos ambitos es inadecuado.
- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST-CIFAR sintetico; no se espera que generalice a video real, otras resoluciones u otras tareas.
- Resolucion y ventana fijas: 64x64 y 10 frames de entrada y salida; no admite contextos variables sin reentrenamiento o adaptacion.
- Riesgo de alucinacion visual: como todo modelo predictivo, puede generar frames plausibles pero incorrectos, especialmente en escenas con movimiento complejo.
- Metricas no re-medidas: las cifras de MSE, MAE, SSIM y PSNR provienen de la documentacion de OpenSTL y no han sido verificadas por el autor del espejo.
- Licencia: Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios terminos, que pueden restringir algunos usos.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; los autores pueden solicitar cambios o retirada.
- Sin soporte de cuantizacion publicada: no hay variantes GGUF, INT8 ni ONNX documentadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_convmixer_one_ep200
- Repositorio del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper de OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track): https://arxiv.org/abs/2306.11249
- Codigo de OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos oficiales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
