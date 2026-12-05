# dronefreak/OpenSTL-mmnist_cifar_simvp_moganet_one_ep200

## Resumen

Este repositorio contiene un checkpoint de SimVP con backbone MogaNet, entrenado dentro del benchmark OpenSTL para la tarea de prediccion espacio-temporal de video sobre el dataset sintetico Moving MNIST-CIFAR. No es un modelo de lenguaje: es un modelo de vision para forecasting de fotogramas, que recibe 10 frames de entrada de 3x64x64 y genera los 10 frames siguientes. Lo publica el usuario dronefreak como espejo no oficial de los pesos liberados por el laboratorio CAIRI AI Lab de la Universidad de Westlake en el release `mmnist-cifar-weights` del proyecto OpenSTL.

El modelo tiene 46,78 millones de parametros y se distribuye en formato safetensors con una copia bit-identica del `.pth` original, ademas de un `config.json` con los hiperparametros registrados y un script `openstl_hub.py` para reconstruir y cargar el modelo de forma estricta con OpenSTL v0.3.0. La relevancia es acotada: sirve como referencia reproducible para investigacion en prediccion de video y como baseline del benchmark OpenSTL, no como modelo de proposito general.

La licencia es Apache-2.0, heredada de OpenSTL, aunque los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios terminos que pueden restringir algunos usos. El checkpoint fue entrenado 200 epocas con schedule OneCycle y no se han re-evaluado las metricas en este espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone MogaNet (CNN espacio-temporal para prediccion de video) |
| Parametros totales | 46.795.243 (46,78 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 frames de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

Otros datos tecnicos: shape de entrada y salida 10 x 3 x 64 x 64, FLOPs 16,5 G, FPS 255 (segun la documentacion de OpenSTL, no re-medidos en este espejo), tamano del repo 0,4 GB.

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puro basado en convoluciones: un encoder que comprime la secuencia de entrada, un traductor que modela la evolucion temporal en el espacio latente y un decoder que reconstruye los frames futuros. En esta variante el encoder y el decoder se sustituyen por bloques MogaNet, una familia de CNN modernas con modulos de agregacion de contexto multiorden que mejoran la mezcla de informacion espacial frente a convoluciones clasicas. El modelo no usa atencion ni mecanismos de lenguaje; es un regresor de video determinista.

El entrenamiento se realizo sobre Moving MNIST-CIFAR, un dataset sintetico generado por OpenSTL combinando digitos de MNIST y fotografias de CIFAR-10 en secuencias en movimiento. Se entrenaron 200 epocas con schedule OneCycle. No se documenta en la informacion disponible el numero exacto de tokens o muestras, la composicion detallada del dataset ni si hubo etapas de refinamiento posteriores; tampoco se reportan innovaciones como decodificacion especulativa, atencion lineal o modos de razonamiento, que no aplican a este tipo de modelo.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 frames de 64x64 en RGB, genera los 10 frames siguientes.
- Forecasting espacio-temporal determinista, sin muestreo estocastico.
- Modelado de movimiento de objetos sinteticos (digitos en movimiento) sobre fondos de imagenes naturales.
- Reconstruccion de secuencias con calidad medida por MSE, MAE, SSIM y PSNR.
- Inferencia en CPU y GPU mediante PyTorch; el autor verifica un forward pass en CPU con carga estricta.
- No soporta tool calling, function calling, agentes, multi-step reasoning, vision general, audio ni capacidades multilingues.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Baseline de investigacion en prediccion de video: util para comparar nuevas arquitecturas espacio-temporales contra un resultado reproducible del benchmark OpenSTL con metricas publicadas.
- Reproduccion de experimentos: el `config.json` y el log permiten reconstruir la configuracion exacta y validar resultados de papers que citan OpenSTL.
- Docencia y formacion: ejemplo compacto (46,78 M de parametros) para explicar pipelines de video prediction, entrenamiento con OneCycle y evaluacion con SSIM/PSNR.
- Pruebas de infraestructura de inferencia: su bajo coste computacional (16,5 GFLOPs, 255 FPS) lo hace adecuado para validar pipelines de serving de vision antes de escalar a modelos mayores.
- Generacion de datos sinteticos de video para aumentar datasets de entrenamiento en tareas de tracking o deteccion sobre secuencias sinteticas.
- Validacion de tecnicas de compresion o cuantizacion: sirve como banco de pruebas controlado para medir el impacto de optimizaciones en la calidad de reconstruccion.
- Estudio de robustez ante fondos naturales: Moving MNIST-CIFAR mezcla digitos con imagenes de CIFAR-10, lo que permite analizar como afecta el ruido de fondo a la prediccion de movimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 46,8 M | 16,5 G | 255 | 49,48 | 184,11 | 0,9521 | 25,07 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo split mas alla de esta fila.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB para un batch pequeno en precision FP32; el modelo pesa unos 187 MB en FP32 (46,78 M de parametros x 4 bytes).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU. Para lotes grandes, una RTX 3060 o superior es mas que suficiente.
- Cabe en cualquier GPU consumer, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 255 FPS segun la documentacion de OpenSTL, lo que equivale a unos 3,9 ms por muestra en el hardware de referencia (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + MogaNet (este) | 46,78 M | 10 -> 10 frames 3x64x64 | Video prediction | Apache-2.0 | Hugging Face (espejo) |
| SimVP original (OpenSTL) | no disponible en la informacion | 10 -> 10 frames | Video prediction | Apache-2.0 | GitHub OpenSTL |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | 10 -> 10 frames | Video prediction | Apache-2.0 | GitHub OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento entre estos metodos; la comparativa se limita a la disponibilidad y la licencia.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no razona, no soporta instrucciones ni dialogos; no debe confundirse con un LLM.
- Entrenado exclusivamente sobre Moving MNIST-CIFAR sintetico; no se espera generalizacion a video real sin reentrenamiento.
- Resolucion fija de 64x64 y ventana fija de 10 frames; no admite entradas de otra forma sin adaptacion.
- Riesgo de artefactos y desenfoque en predicciones a partir de los primeros frames, habitual en modelos deterministas de video prediction.
- Sesgos heredados de MNIST y CIFAR-10, incluidos posibles sesgos de representacion en las clases de CIFAR-10.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento tienen sus propios terminos que pueden restringir usos comerciales o de redistribucion.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL ni a la Universidad de Westlake; las metricas no han sido re-evaluadas.
- Requiere la version OpenSTL v0.3.0 y `timm<=0.6.11` para la carga estricta; versiones distintas pueden fallar.
- No hay garantia de mantenimiento ni soporte por parte del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_moganet_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
