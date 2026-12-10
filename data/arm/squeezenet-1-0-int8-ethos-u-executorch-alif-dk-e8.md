# Arm/squeezenet-1-0-int8-ethos-u-executorch-alif-dk-e8

## Resumen

SqueezeNet 1.0 INT8 para Ethos-U es una version optimizada del clasico modelo de vision SqueezeNet 1.0 de PyTorch (torchvision), convertida por Arm y Nota AI mediante el Arm AI Model Optimizer para su ejecucion en NPUs Ethos-U. El resultado es un programa ExecuTorch en formato `.pte` con cuantizacion estatica W8A8 (pesos INT8 simetricos por canal, activaciones INT8), pensado para sistemas embebidos con NPU, en concreto el kit de desarrollo Alif Ensemble E8 (Cortex-M55 + Ethos-U85).

El modelo resuelve clasificacion de imagenes sobre ImageNet-1k (1000 clases) en el extremo mas restringido del espectro: 1,22 MB de pesos y 2,65 MB de memoria pico, con una latencia p50 de 22,92 ms y un throughput de 43,63 imagenes por segundo en el hardware de referencia. La precision Top-1 es del 54,80% sobre 5.000 imagenes de validacion de ImageNet-1k, solo 0,14 puntos porcentuales por debajo del baseline flotante.

Su relevancia actual es practica: demuestra un flujo completo de despliegue de vision por computador en microcontroladores con acelerador neuronal, un escenario donde hasta hace poco solo cabian modelos triviales. No es un modelo de lenguaje ni un modelo generativo; es una pieza de referencia para evaluar cargas de trabajo de inferencia en Cortex-M y Ethos-U.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SqueezeNet 1.0 (modulos fire con convoluciones 1x1 y 3x3), exportada a ExecuTorch con delegado Ethos-U |
| Parametros totales | no disponible (pesos cuantizados de 1,22 MB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224x3) |
| Tipos de cuantizacion | INT8 simetrica por canal en pesos, INT8 en activaciones (W8A8 estatica post-entrenamiento) |
| Idiomas soportados | no aplica (clasificacion de imagenes, etiquetas en ingles de ImageNet-1k) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ExecuTorch `.pte` con delegado Ethos-U; metadatos en `metadata.yaml` |

## Arquitectura y entrenamiento

La arquitectura subyacente es SqueezeNet 1.0, una CNN compacta disenada para minimizar parametros mediante modulos fire que combinan una convolucion 1x1 de compresion con una expansion paralela de convoluciones 1x1 y 3x3. El modelo original fue entrenado por PyTorch sobre ImageNet-1k y distribuido via torchvision; esta version no ha sido reentrenada ni afinada, tal como declara la model card.

La optimizacion consiste en tres pasos: exportacion del grafo PyTorch a ExecuTorch, cuantizacion estatica post-entrenamiento W8A8 calibrada con 1.000 muestras aleatorias (`imagenet1k_calib_seed42_n1000`) y seleccion del backend Ethos-U como delegado de ejecucion. El artefacto resultante es un programa `.pte` que el runtime ExecuTorch 1.1.0 descarga sobre la NPU Ethos-U85. No hay innovaciones de decodificacion ni mecanismos de atencion: es una CNN convolucional clasica compilada para hardware embebido.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k a resolucion 224x224.
- Inferencia INT8 de baja latencia en NPU Ethos-U85 (22,92 ms p50, 43,63 FPS en el kit Alif Ensemble E8).
- Ejecucion en sistemas con restricciones severas de memoria: 2,65 MB de memoria pico y 1,22 MB de pesos.
- Despliegue mediante runtime ExecuTorch 1.1.0 con delegado Ethos-U.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision generativa, audio ni modo de razonamiento.
- No genera texto: su salida es una distribucion sobre clases de ImageNet.

## Casos de uso

- Clasificacion de imagenes en microcontroladores: el modelo cabe en 2,65 MB de memoria pico y se ejecuta sobre Cortex-M55 con Ethos-U85, lo que permite etiquetar imagenes en dispositivos sin sistema operativo completo ni GPU.
- Referencia de benchmark para pipelines de cuantizacion: sirve para validar el flujo Arm AI Model Optimizer (exportacion, calibracion, delegacion) antes de aplicar el mismo proceso a modelos propios.
- Prototipado de vision en wearables y sensores: con 43,63 FPS y 1,22 MB de pesos, es viable en dispositivos alimentados por bateria que necesitan clasificar escenas o objetos de forma continua.
- Deteccion de presencia o categoria de objeto en camaras industriales: la latencia p50 de 22,92 ms permite procesar un flujo de video a mas de 40 imagenes por segundo en el propio nodo de captura.
- Evaluacion de hardware Ethos-U: util como carga de trabajo estandar para comparar el rendimiento de distintas placas con NPU Ethos-U85 y verificar el soporte del delegado en versiones concretas de ExecuTorch.
- Clasificacion previa en pipelines en cascada: usar el modelo como primer filtro barato en el dispositivo y derivar solo las imagenes ambiguas a un modelo mayor en el servidor, reduciendo ancho de banda y consumo.
- Educacion y prototipos de TinyML: ejemplo reproducible de extremo a extremo (PyTorch, cuantizacion, ExecuTorch, NPU) para cursos y talleres de despliegue en embebidos.

## Benchmarks y rendimiento

Resultados medidos en el kit Alif Ensemble E8 (Cortex-M55 + Ethos-U85), ExecuTorch 1.1.0, batch 1, entrada 224x224, 200 ejecuciones:

| Metrica | Baseline | Optimizado | Mejora |
|---|---:|---:|---:|
| Latencia p50 extremo a extremo | 61,05 ms | 22,92 ms | 2,66x |
| Throughput | no disponible | 43,63 imagenes/s | no disponible |
| Memoria pico | 2,65 MB | 2,65 MB | 1,00x |
| Tamano del modelo | 1,22 MB | 1,22 MB | 1,00x |

Precision sobre 5.000 imagenes de validacion de ImageNet-1k:

| Metrica | Baseline | Optimizado | Cambio |
|---|---:|---:|---:|
| Top-1 accuracy | 54,94% | 54,80% | -0,14 pp |
| Top-5 accuracy | no disponible | 78,94% | no disponible |

## Requisitos de hardware

- Memoria: 2,65 MB de memoria pico en el dispositivo de referencia; pesos de 1,22 MB en INT8.
- Hardware de referencia: kit Alif Ensemble E8 con CPU Cortex-M55 y NPU Ethos-U85.
- GPU dedicada: no aplica; el modelo esta compilado para el delegado Ethos-U, no para CUDA.
- GPU de consumo: no aplica; no esta pensado para ejecutarse en tarjetas graficas.
- Runtime: ExecuTorch 1.1.0 con backend Ethos-U.
- Opciones de despliegue: ejecucion del fichero `model.pte` mediante el runtime ExecuTorch en la plataforma objetivo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este artefacto.
- Latencia y throughput: 22,92 ms p50 y 43,63 imagenes/s en la configuracion de referencia; el rendimiento varia segun dispositivo, version del runtime, soporte del backend, configuracion de memoria y carga del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 (ImageNet-1k) | Formato / destino | Licencia |
|---|---|---|---|---|---|
| SqueezeNet 1.0 INT8 Ethos-U (este) | 1,22 MB en INT8 | 224x224 | 54,80% (5.000 muestras) | ExecuTorch `.pte`, NPU Ethos-U85 | BSD-3-Clause |
| SqueezeNet 1.0 original (torchvision) | 1,24 M aprox. (FP32) | 224x224 | 54,94% (5.000 muestras) | PyTorch, CPU/GPU | BSD-3-Clause |
| MobileNetV2 | no disponible en la informacion proporcionada | 224x224 | no disponible en la informacion proporcionada | PyTorch / TF Lite / ONNX | Apache-2.0 |
| MobileNetV3-Small | no disponible en la informacion proporcionada | 224x224 | no disponible en la informacion proporcionada | PyTorch / TF Lite / ONNX | Apache-2.0 |

La comparacion con MobileNetV2 y MobileNetV3-Small es cualitativa: son las alternativas habituales en clasificacion de imagenes para embebidos, pero no se dispone de sus cifras de precision ni latencia en este hardware dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La precision se midio sobre una submuestra de 5.000 imagenes del conjunto de validacion de ImageNet-1k, no sobre las 50.000 completas; los valores pueden no ser representativos del rendimiento global.
- El rendimiento depende del dispositivo, la version del runtime, el soporte del backend, la configuracion de memoria y la carga del sistema; los resultados no garantizan cifras identicas en otras placas Arm.
- El modelo se limita a las 1.000 clases de ImageNet-1k; no detecta objetos, no segmenta y no genera descripciones.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si puede asignar clases con alta confianza a imagenes fuera de la distribucion de ImageNet.
- La calibracion de cuantizacion uso 1.000 muestras aleatorias con semilla fija; dominios visuales muy distintos pueden degradar la precision de forma no medida.
- La model card recomienda reevaluar el modelo con datos propios antes de usarlo en produccion.
- Licencia BSD-3-Clause, permisiva para uso comercial, pero sujeta a los terminos del modelo original de PyTorch y a las licencias de terceros aplicables.
- No se realizo reentrenamiento ni afinamiento; el modelo no debe considerarse una mejora de comportamiento respecto al original, solo una conversion para hardware Arm.
- El repositorio no sustituye la documentacion del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arm/squeezenet-1-0-int8-ethos-u-executorch-alif-dk-e8
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/squeezenet-1-0-int8-ethos-u-executorch-alif-dk-e8/squeezenet-1.0-int8-pte
- Arm AI Model Optimizer: https://developer.arm.com/dev-docs/ai-model-optimizer/
- Modelo original SqueezeNet 1.0 (torchvision): https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.squeezenet1_0.html
- Licencia BSD-3-Clause: https://opensource.org/license/bsd-3-clause
