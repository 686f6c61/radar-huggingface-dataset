# finetunes/resnet50-seed_19-cifar10

## Resumen

`resnet50-seed_19-cifar10` es un ajuste fino completo de la red convolucional ResNet-50 (`microsoft/resnet-50`) sobre el conjunto de datos CIFAR-10 (10 clases), desarrollado por el usuario `finetunes` y publicado en Hugging Face. El modelo resuelve una tarea acotada de clasificacion de imagenes de 32x32 redimensionadas a 224x224, con una exactitud declarada de 0,9678 en el split de test.

Su relevancia no radica en el rendimiento, sino en su proposito experimental: forma parte de una serie de 20 ejecuciones (semillas 0-19) con el mismo backbone, datos e hiperparametros que difieren unicamente en la semilla de ajuste fino. El repo incluye los logits (`eval_logits.npy`) y las embeddings de la capa final (`eval_embeddings.npy`) de todo el test, lo que lo convierte en un recurso para estudiar multiplicidad predictiva y repetibilidad en pipelines de aprendizaje profundo.

Con 23.581.642 parametros y un peso de repositorio de 0,1 GB, es un modelo pequeno, de licencia Apache 2.0 y despliegue sencillo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (transformers, `ResNetForImageClassification`) |
| Parametros totales | 23.581.642 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen; no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16/fp32 no declarado) |
| Idiomas soportados | no aplica (clasificacion de imagenes); no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y realiza un ajuste fino completo con una nueva cabeza de clasificacion de 10 clases. La entrada es de 224x224 px; en entrenamiento se aplican `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y en evaluacion redimensionado a 256 y recorte central. El entrenamiento usó el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluó sobre `test`.

Hiperparametros: 3 epocas, batch 64, AdamW con lr 0.0003, weight decay 0.05 (no aplicado a sesgos ni normas), calentamiento del 10% seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el checkpoint tras la ultima epoca. El tiempo de entrenamiento fue de 3,5 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con Python 3.13.18 y stack fijado (`transformers` 5.27.1, `torch` 2.16.0, `accelerate` 1.16.0, `datasets` 5.2.0, `scikit-learn` 1.10.0). Se habilitaron algoritmos deterministas, si bien la igualdad bit a bit solo se garantiza en la misma GPU y stack software.

## Capacidades

- Clasificacion de imagenes en 10 clases (CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Modelo determinista y reproducible (semilla de ajuste fino 19), apto para estudios de repetibilidad.
- Exportacion de logits y embeddings de la capa final para analisis posterior (multiplicidad predictiva, calibracion, ensembles).
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni generacion de texto.
- Capacidades multilingues no aplican.

## Casos de uso

- Investigacion sobre multiplicidad predictiva: comparar este modelo con las otras 19 semillas de la misma serie usando `eval_logits.npy` para medir cuantos ejemplos de test tienen predicciones discrepantes entre ejecuciones. Es el caso de uso disenado para el modelo.
- Ensembles de clasificacion de bajo coste: combinar los logits de las 20 semillas (cada checkpoint ocupa 0,1 GB) para construir un ensemble con mayor robustez que un solo modelo.
- Linea base docente de fine-tuning de vision: su entrenamiento de 3,5 minutos y configuracion detallada en `training/` sirven como plantilla reproducible para practicas con `transformers` y `accelerate`.
- Prototipado rapido de clasificacion de imagenes de 10 clases: para tareas cercanas a CIFAR-10 (tipologias de bajo numero de clases) se puede reutilizar la cabeza y reentrenar con pocos minutos de GPU.
- Validacion de pipelines de datos e ingestas: al incluir logits y embeddings en orden de dataset, permite verificar que la carga y el preprocesamiento de test son correctos.
- Estudio de calibracion: a partir de los logits exportados se puede evaluar temperatura de escalado y fiabilidad de confianzas sin reejecutar el modelo.
- Referencia para comparacion de hardware: al documentarse tiempos y stack, se puede cuantificar el efecto de cambiar GPU o versiones de `torch`/`transformers` sobre el resultado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (dataset `uoft-cs/cifar10`, split `test`, sin verificacion externa):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9678 |
| Macro F1 | 0,9678 |

No se han publicado otros resultados de benchmarks (por ejemplo, modelos comparables o tareas de transferencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23,5 M de parametros, aproximadamente 94 MB de pesos) mas el sobrecoste de activaciones con batch pequeno; en fp16/bf16, alrededor de la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se validó entrenamiento en NVIDIA GeForce RTX 5070 Ti, pero la inferencia cabe en GPUs integradas y en CPU.
- Cabe en GPU de consumo: si, desde GTX 1050 o iGPUes modernas; tambien en CPU con latencia de decenas de milisegundos por imagen.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), exportacion a ONNX, `torchscript`, y servidores con soporte de endpoints compatibles (el repo esta marcado como `endpoints_compatible`). No se proporcionan pesos GGUF, por lo que `llama.cpp`/Ollama no aplican de forma directa.
- Latencia y throughput estimados: no disponibles en la documentacion; el entrenamiento completo (3 epocas sobre 50.000 imagenes) tardo 3,5 minutos en RTX 5070 Ti, lo que da una idea del coste computacional del ajuste fino, no de la latencia en servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Resultado en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_19-cifar10` | 23,58 M | imagen 224x224 | 0,9678 accuracy / macro F1 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` (base) | 25,56 M | imagen 224x224 | no disponible (clasificacion en ImageNet-1k) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (`seed_0` a `seed_19`) | 23,58 M | imagen 224x224 | no disponible en esta ficha | Apache 2.0 | mismo autor en Hugging Face |
| ResNet-18 ajustado a CIFAR-10 | aproximadamente 11,2 M | imagen 224x224 | no disponible en la informacion | variable | no disponible |

La comparativa con otros modelos de la misma categoria queda limitada porque la informacion disponible solo detalla el modelo base y la serie de semillas del autor; no se han aportado resultados de terceros.

## Limitaciones y advertencias

- Dominio muy acotado: la cabeza esta entrenada para las 10 clases de CIFAR-10; fuera de ese dominio la salida es arbitraria.
- Resolucion nativa de CIFAR-10: las imagenes originales son 32x32 y se reescalan a 224x224, lo que puede degradar o duplicar informacion en imagenes de mayor resolucion.
- Riesgo de alucinacion en sentido clasico no aplica, pero si existe riesgo de predicciones de alta confianza incorrectas en clases fuera de distribucion.
- Metricas no verificadas: el `model-index` marca `verified: false`; no hay evaluacion independiente.
- Sin seleccion de modelo: se publica la ultima epoca, por lo que no hay garantia de que sea el mejor checkpoint en validacion.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y el mismo stack software documentado.
- Sesgos de datos: los sesgos de CIFAR-10 (clases equilibradas artificialmente, baja resolucion, tematicas cotidianas) se heredan al modelo.
- Uso comercial: permitido bajo Apache 2.0 con atribucion y conservacion de avisos; revisar tambien las condiciones del modelo base `microsoft/resnet-50`.
- Limitaciones de idioma no aplican, ya que no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_19-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (enlace relativo en la model card)
- Repositorio de codigo fuente de la serie de semillas: no disponible
- Paper o blog del autor: no disponible
