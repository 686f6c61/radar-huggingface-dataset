# finetunes/resnet50-seed_4-cifar10

## Resumen

`finetunes/resnet50-seed_4-cifar10` es un modelo de clasificacion de imagenes basado en ResNet-50, obtenido mediante ajuste fino completo (*full fine-tune*) del checkpoint `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino, con el objetivo declarado de estudiar la *predictive multiplicity* (variabilidad predictiva entre modelos equivalentes).

El modelo tiene 23.581.642 parametros y una cabeza de clasificacion nueva de 10 clases. Alcanza un 96,41 % de exactitud y un 96,41 % de macro F1 en el split de test de CIFAR-10, segun los resultados declarados por el autor (no verificados). El repositorio ocupa 0,1 GB e incluye `eval_logits.npy` con los logits de cada ejemplo de test en el orden del dataset, lo que facilita analisis de desacuerdo entre semillas.

Su relevancia es metodologica mas que de rendimiento puntero: es un artefacto reproducible y ligero (entrenamiento de 3,5 minutos en una RTX 5070 Ti) pensado para investigacion sobre robustez, calibracion y multiplicidad predictiva, no para despliegue en produccion de vision por computador a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con bloques residuales), cabeza de clasificacion nueva de 10 clases |
| Parametros totales | 23.581.642 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estandar de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`), con ajuste fino completo y sustitucion de la cabeza por una nueva capa de clasificacion de 10 clases. No emplea mecanismos de atencion ni arquitecturas hibridas: es una red convolucional residual clasica.

El entrenamiento se realizo sobre `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), usando `train` para entrenar y `test` para evaluar. Preprocesado: entrada a 224 px; en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 y recorte central. Hiperparametros: 3 epocas, batch 64, AdamW con lr 0,0003, weight decay 0,05 (no aplicado a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. Tiempo de entrenamiento: 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad es un rasgo central: se fija la semilla de ajuste fino (4, que controla inicializacion de la cabeza, aumentacion, dropout y orden de datos), se habilita determinismo y se documenta el stack completo (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `huggingface-hub` 2.8.0, Python 3.13.18). El autor advierte que la igualdad bit a bit solo es esperable en la misma GPU y el mismo stack de software. El codigo, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes en 10 clases (correspondientes a las categorias de CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Entrada de imagen RGB a 224x224 px mediante la pipeline `image-classification` de `transformers`.
- Salida de logits por clase, con `eval_logits.npy` disponible para todos los ejemplos del split de test en orden de dataset.
- Integracion directa con `transformers` (`pipeline("image-classification", ...)`).
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento ni de procesamiento de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de cinco semillas equivalentes; comparando los logits de `eval_logits.npy` entre semillas se mide el desacuerdo en las predicciones y se cuantifica la variabilidad inducida por la semilla de entrenamiento.
- Analisis de calibracion y confianza: al disponer de logits completos por ejemplo de test, se pueden calcular metricas de calibracion (ECE, Brier) y curvas de fiabilidad sin reejecutar inferencia.
- Linea base reproducible en experimentos de vision: con 3,5 minutos de entrenamiento y un stack fijado, sirve como referencia controlada para comparar tecnicas de regularizacion, aumentacion de datos o inicializacion.
- Prototipado rapido de clasificadores de 10 clases: util como punto de partida para conjuntos propios de baja resolucion con categorias similares, reentrenando la cabeza o ajustando fino.
- Docencia y formacion en ajuste fino: el repositorio documenta versiones exactas de paquetes, hiperparametros y hardware, lo que lo convierte en un ejemplo completo de experimento reproducible.
- Evaluacion de pipelines de despliegue: su tamano reducido (0,1 GB) permite probar integraciones con `transformers`, servidores de inferencia o exportaciones a otros formatos en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), sobre el split `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9641 |
| Macro F1 | 0,9641 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23,6 M de parametros, unos 94 MB de pesos) mas el overhead de activaciones; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el entrenamiento completo dura 3,5 minutos, por lo que tambien es viable en GPUs de gama media e incluso en CPU para inferencia.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1060 o superiores, RTX 20/30/40/50, etc.).
- Opciones de despliegue: pipeline de `transformers` (libreria nativa del modelo), exportacion a ONNX o TorchScript para servidores de inferencia; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama (no aplicables a un modelo CNN de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy CIFAR-10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_4-cifar10` | 23,6 M | Imagen 224x224 | 0,9641 (declarado, no verificado) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` (base, sin ajuste a CIFAR-10) | 25,6 M | Imagen 224x224 | no disponible (entrenado en ImageNet-1k) | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (`seed_0` a `seed_3`) | 23,6 M | Imagen 224x224 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

La comparativa con arquitecturas mas modernas (ViT, ConvNeXt) no se incluye porque no hay datos de rendimiento en la informacion disponible para este conjunto de datos y configuracion.

## Limitaciones y advertencias

- Los resultados de accuracy y macro F1 son declarados por el autor y aparecen como no verificados en el `model-index`.
- El modelo esta especializado exclusivamente en las 10 clases de CIFAR-10; no generaliza a otras categorias sin reentrenamiento de la cabeza.
- No hubo seleccion de modelo: se publica el estado tras la ultima epoca, por lo que no se garantiza que sea el mejor checkpoint de la ejecucion.
- La reproducibilidad bit a bit solo es esperable en la misma GPU (RTX 5070 Ti) y el mismo stack de software; en otro hardware o versiones de librerias puede haber diferencias numericas.
- Es un artefacto de investigacion sobre multiplicidad predictiva; no se documentan evaluaciones de robustez frente a distribuciones desplazadas, sesgos demograficos ni adversariales.
- No se especifican limitaciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `microsoft/resnet-50` y del dataset CIFAR-10.
- No se proporcionan datos de cuantizacion ni de rendimiento en produccion, por lo que cualquier despliegue real requeriria una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_4-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_4-cifar10/tree/main/training)
