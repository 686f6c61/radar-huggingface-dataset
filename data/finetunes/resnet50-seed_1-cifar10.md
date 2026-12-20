# finetunes/resnet50-seed_1-cifar10

## Resumen

`finetunes/resnet50-seed_1-cifar10` es un modelo de clasificacion de imagenes basado en ResNet-50 (`microsoft/resnet-50`) y ajustado por completo sobre el conjunto de datos CIFAR-10 (10 clases), publicado por el usuario `finetunes`. Se trata de una red convolucional de 23.581.642 parametros con una nueva cabeza de clasificacion de 10 salidas, entrenada durante 3 epocas a resolucion de 224 px.

El modelo forma parte de una serie de 5 ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros que difieren unicamente en la semilla de ajuste fino. Su proposito declarado es el estudio de multiplicidad predictiva (predictive multiplicity), es decir, analizar como varian las predicciones entre modelos equivalentes entrenados con distintas semillas. Incluye `eval_logits.npy` con los logits de todos los ejemplos del split de test en el orden del dataset.

Es relevante como artefacto reproducible y de investigacion: documenta commit del modelo base, commit del dataset, versiones exactas de las librerias, hardware y semillas, lo que permite replicar el experimento y comparar el comportamiento entre las cinco ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) |
| Parametros totales | 23.581.642 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ResNet-50, una red convolucional con bloques residuales y una cabeza de clasificacion lineal de 10 clases. El ajuste es completo (full fine-tune) sobre el backbone `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`, con una cabeza nueva.

El entrenamiento se realizo sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluo en `test`. Preprocesado: entrada de 224 px; en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluacion, resize a 256 y center crop. Hiperparametros: 3 epocas, batch 64, AdamW con learning rate 0.0003, weight decay 0.05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No se realizo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad se documenta con la semilla de ajuste fino `1` (inicializacion de la cabeza, aumento de datos, dropout y orden de los datos), el commit del repositorio `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5` y las versiones de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. Se activaron algoritmos deterministas; la igualdad bit a bit solo se espera en el mismo modelo de GPU y stack de software. El codigo, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia mediante `pipeline("image-classification")` de la libreria `transformers`.
- Salida de logits por ejemplo, almacenados en `eval_logits.npy` para el split de test, lo que permite analisis de calibracion, desacuerdo entre semillas y multiplicidad predictiva.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues ni modos de vision generativa.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de cinco ejecuciones identicas salvo por la semilla; comparando sus logits en `eval_logits.npy` se puede medir la tasa de desacuerdo entre modelos equivalentes y cuantificar la incertidumbre epistémica en clasificacion.
- Linea base reproducible para investigacion: al documentar commits, versiones de librerias y hardware, sirve como referencia controlada para experimentos de ajuste fino en vision.
- Prototipado rapido de clasificadores de imagenes de baja resolucion: con 3,5 minutos de entrenamiento en una GPU de consumo, el modelo demuestra un flujo de trabajo completo de fine-tuning para 10 clases.
- Evaluacion de tecnicas de calibracion: los logits de test permiten aplicar temperature scaling, analisis de entropia predictiva o conformal prediction sin reentrenar.
- Docencia y formacion: ejemplo autocontenido de fine-tuning supervisado con `transformers` y `accelerate`, con configuracion y `uv.lock` incluidos.
- Deteccion de imagenes de baja resolucion en pipelines internos: clasificacion de miniaturas o recortes de 32x32 reescalados a 224 px en tareas de filtrado o etiquetado preliminar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `uoft-cs/cifar10` (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9658 |
| Macro F1 | 0.9657 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo completo (23,6 M de parametros); el tamano del repositorio es de 0,1 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), endpoints de Hugging Face (tag `endpoints_compatible`); no se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI, ya que es un modelo de vision convolucional.
- Latencia y throughput estimados: no disponibles. El tiempo de entrenamiento documentado (3,5 minutos para 3 epocas, batch 64) indica un coste de computo muy bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Rendimiento en CIFAR-10 | Licencia |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_1-cifar10` | 23,58 M | Clasificacion de imagenes (10 clases) | Imagen 224 px | Accuracy 0.9658, macro F1 0.9657 | apache-2.0 |
| `microsoft/resnet-50` (base) | 25,56 M | Clasificacion de imagenes (ImageNet-1k, 1000 clases) | Imagen 224 px | No disponible para CIFAR-10 | apache-2.0 |
| Otras ejecuciones de la serie (`seed_0` a `seed_4`) | 23,58 M | Clasificacion de imagenes (10 clases) | Imagen 224 px | No disponible en la informacion proporcionada | apache-2.0 |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las 10 clases de CIFAR-10; no generaliza a otras categorias sin reentrenar la cabeza.
- Entrenado con imagenes de baja resolucion (32x32) reescaladas a 224 px; el rendimiento puede degradarse en imagenes de alta resolucion o dominios distintos.
- No hubo seleccion de modelo: se publica el estado tras la ultima epoca, sin garantia de que sea el mejor checkpoint.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- Riesgo de alucinacion no aplicable (no es un modelo generativo), pero si de sobreconfianza en clases fuera de distribucion; se recomienda calibrar con los logits disponibles.
- La reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a perturbaciones o cambios de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_1-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
