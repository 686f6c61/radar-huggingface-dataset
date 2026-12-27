# finetunes/dinov2_s-seed_19-cifar10

## Resumen
dinov2_s-seed_19-cifar10 es un modelo de clasificacion de imagenes resultado del fine-tuning completo de facebook/dinov2-small sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario finetunes y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, diferenciandose unicamente en la semilla de fine-tuning, con el objetivo de estudiar multiplicidad predictiva.

El modelo emplea la arquitectura ViT (Vision Transformer) de DINOv2 en su variante small, con aproximadamente 22 millones de parametros, y una nueva cabeza de clasificacion lineal de 10 clases. Se evalua con entrada de 224 píxeles. Es relevante para investigacion sobre reproducibilidad, ensamblado y estudio de varianza entre ejecuciones de entrenamiento, y como ejemplo de pipeline de fine-tuning reproducible documentado con trazas completas de software y hardware.

El repositorio incluye, ademas de los pesos, los logits (`eval_logits.npy`) y las embeddings de la ultima capa (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que facilita analisis de calibracion, incertidumbre y comparacion entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv2, variante small, con cabeza de clasificacion lineal |
| Parametros totales | 22.064.266 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y aplica un fine-tuning completo del backbone con una nueva cabeza de clasificacion de 10 clases. La entrada es de 224 px. Durante el entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal; en evaluacion, resize a 256 y center crop.

El entrenamiento se realizo sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evalua en `test`. Hiperparametros: 3 epocas, batch 64, AdamW con lr 2e-05, weight decay 0.05 (sin aplicar a biases ni normas), 10% de warmup seguido de cosine decay, gradient clipping 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 3.2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La semilla de fine-tuning (inicializacion de la cabeza, augmentacion, dropout y orden de datos) es `19`. La reproducibilidad bit a bit esta documentada con versiones exactas de librerias (entre otras, torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0) y se advierte de que transformers 5 sustituye la activacion GELU por el kernel `kernels-community/activation` de Hugging Face, cuya pasada hacia delante es identica en bit a `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` el resultado varia ligeramente.

## Capacidades
- Clasificacion de imagenes en 10 clases (CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Extraccion de representaciones visuales a traves del backbone DINOv2 (embeddings de la ultima capa disponibles en el repositorio).
- Inferencia mediante la libreria `transformers` (pipeline `image-classification`).
- Exportacion de logits y embeddings por ejemplo del split de test, util para analisis de incertidumbre y calibracion.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: es un clasificador de vision puro.

## Casos de uso
- Estudio de multiplicidad predictiva: comparar las 20 semillas publicadas para medir la variabilidad de predicciones y la tasa de desacuerdo entre modelos entrenados con los mismos datos e hiperparametros.
- Construccion de ensembles: combinar los logits de las 20 ejecuciones (disponibles en `eval_logits.npy`) para reducir varianza y analizar ganancias de ensamblado.
- Analisis de calibracion y confianza: usar los logits por ejemplo para calcular entropia, temperatura y fiabilidad de la prediccion.
- Benchmark de reproducibilidad: validar pipelines propios contra este resultado de referencia (accuracy 0.9856 en test) siguiendo la configuracion y versiones documentadas.
- Prototipo de clasificacion de imagenes de bajo coste: con 22 millones de parametros y licencia Apache 2.0, sirve como base para tareas de clasificacion en 10 categorias en entornos con recursos limitados.
- Investigacion sobre inicializacion y semillas: estudiar el efecto de la semilla en la inicializacion de la cabeza y el orden de datos con el resto de variables fijadas.
- Extraccion de features para tareas downstream: reutilizar `eval_embeddings.npy` o el backbone para entrenar clasificadores lineales o clustering sobre las representaciones.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (no verificados por terceros, `verified: false`):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | uoft-cs/cifar10 | test | 0.9856 |
| Macro F1 | uoft-cs/cifar10 | test | 0.9856 |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 22 millones de parametros; aproximadamente 0.5 GB o menos en fp16/bf16.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: si, en Practicamente cualquier GPU de consumo actual (RTX 30xx, 40xx, 50xx, GTX 16xx) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline de `transformers`, integracion en endpoints compatibles (`endpoints_compatible` en los tags), exportacion a ONNX u otros formatos no documentada en la model card.
- Latencia y throughput: no disponibles; el entrenamiento completo (3 epocas sobre CIFAR-10) tardo 3.2 minutos en la GPU citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_19-cifar10 | 22,06 M | imagen 224x224 | Accuracy 0.9856 (test) | Apache 2.0 | Hugging Face |
| facebook/dinov2-small (base, sin fine-tuning) | 22,06 M | imagen 224x224 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otras semillas de la serie finetunes (0-18) | 22,06 M | imagen 224x224 | no disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de metricas de modelos alternativos en la informacion proporcionada para comparar en igualdad de condiciones.

## Limitaciones y advertencias
- Clasificador especifico de 10 clases de CIFAR-10: no es un modelo de proposito general ni reconoce categorias fuera de esas 10 clases.
- La metrica de accuracy 0.9856 no esta verificada por terceros (`verified: false`) y corresponde a una unica semilla; puede variar entre semillas de la serie.
- Posible sobreajuste al dominio CIFAR-10 (imagenes de baja resolucion, 32x32 originales reescaladas a 224): el rendimiento en imagenes naturales de mayor resolucion o dominios distintos no esta documentado.
- Reproducibilidad bit a bit limitada a la misma GPU (RTX 5070 Ti) y stack de software documentado; la sustitucion del kernel GELU por `kernels-community/activation` introduce diferencias de gradiente de hasta ~1e-6 en float32.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de la licencia del modelo base facebook/dinov2-small (tambien Apache 2.0 segun la informacion disponible).
- No se documentan sesgos conocidos ni evaluaciones por subgrupos de datos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede haber predicciones erroneas con alta confianza; se recomienda analizar calibracion con los logits incluidos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_19-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel de activacion: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: directorio `training/` dentro del repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
