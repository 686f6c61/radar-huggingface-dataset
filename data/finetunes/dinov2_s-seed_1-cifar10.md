# finetunes/dinov2_s-seed_1-cifar10

## Resumen

`dinov2_s-seed_1-cifar10` es un ajuste fino completo de `facebook/dinov2-small` para clasificacion de imagenes en las 10 clases del conjunto CIFAR-10. Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, los mismos datos y los mismos hiperparametros, variando unicamente la semilla de ajuste. El proposito declarado es estudiar la multiplicidad predictiva: medir cuanto cambian las predicciones de un modelo ante variaciones minimas del proceso de entrenamiento.

El modelo es una red ViT pequena de DINOv2 con 22.064.266 parametros y una cabeza de clasificacion nueva de 10 clases. Se entreno durante 3 epocas sobre la particion `train` de CIFAR-10 a 224 px, con resolucion de entrada superior a la nativa del conjunto (32x32), y se evalua sobre la particion `test`. El repositorio ocupa 0,1 GB e incluye los logits de todo el conjunto de test en `eval_logits.npy`, lo que facilita analisis comparativos entre semillas.

Su relevancia es metodologica mas que de producto: ofrece un punto de referencia reproducible y con licencia Apache 2.0 para estudiar variabilidad entre ejecuciones, calibracion y solapamiento de errores en clasificacion de imagenes de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2-small con cabeza de clasificacion lineal de 10 clases |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de PyTorch/transformers no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer entrenado por Meta con el metodo de autoaprendizaje DINOv2. Sobre el se anadio una cabeza de clasificacion nueva para 10 clases y se realizo un ajuste fino completo de todos los pesos, no solo de la cabeza.

El ajuste fino usa CIFAR-10 (revision `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenando con la particion `train` y evaluando con `test`. Las imagenes se llevan a 224 px: en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 px y recorte central. El entrenamiento dura 3 epocas con batch 64, AdamW con tasa de aprendizaje 2e-05, weight decay 0.05 (sin aplicar a biases ni normas), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente 1.0 y autocast en bf16. No se realiza seleccion de modelo: se publica el resultado tras la ultima epoca. El tiempo total de entrenamiento fue de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es un objetivo explicito del autor. Se fijo la semilla 1 (inicializacion de la cabeza, aumentacion, dropout y orden de datos), se habilitaron algoritmos deterministas y se documenta el stack completo (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, entre otros). Se advierte de que `transformers` 5 sustituye la activacion GELU del modelo por el kernel `kernels-community/activation`, cuyo gradiente en float32 difiere del de PyTorch hasta aproximadamente 1e-6; la reproduccion bit a bit exige el mismo kernel (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`) y el mismo hardware.

## Capacidades

- Clasificacion de imagenes en las 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Extraccion de caracteristicas visuales mediante el backbone DINOv2, reutilizable para otras tareas de vision.
- Inferencia directa con la libreria `transformers` mediante `pipeline("image-classification")`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Registro de logits por ejemplo en `eval_logits.npy` para analisis de multiplicidad predictiva, calibracion o ensembles.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador de vision puro.
- Sin capacidades multilingues ni de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de las cinco semillas (0 a 4) sobre el mismo conjunto de test para cuantificar el solapamiento de predicciones y los ejemplos en los que las ejecuciones discrepan.
- Construccion de ensembles de bajo coste: promediar las salidas de las cinco ejecuciones para reducir varianza sin incrementar el tamano de cada modelo individual (22 M de parametros cada uno).
- Prototipado de pipelines de clasificacion de imagenes: servir como linea base reproducible en experimentos academicos de vision por computador con un coste de entrenamiento de minutos.
- Evaluacion de calibracion y analisis de errores: al disponer de logits completos por ejemplo, permite calcular metricas como entropia, margen o temperatura optima sin volver a ejecutar inferencia.
- Docencia y formacion: ejemplo completo de ajuste fino supervisado de un ViT con configuracion, semillas y `uv.lock` publicados en `training/`, adecuado para reproducir un flujo end-to-end.
- Clasificacion rapida de imagenes de 32x32 reescaladas a 224 px en entornos sin GPU de gran capacidad, ya que el modelo cabe en cualquier GPU consumer y en CPU con latencias aceptables.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados por el Hub), sobre la particion `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9865 |
| Macro F1 | 0,9865 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 (22 M de parametros, unos 88 MB de pesos) y aproximadamente 0,2-0,3 GB en fp16/bf16, mas el coste de activaciones de un ViT-small a 224 px.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor entreno en una NVIDIA GeForce RTX 5070 Ti. Para inferencia son suficientes GTX 1660, RTX 3060, RTX 4090, A100 o H100, y el modelo cabe holgadamente en todas ellas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; tambien es viable en CPU.
- Opciones de despliegue: `transformers` con `pipeline`, servidores compatibles con la libreria (TGI, endpoints de Hugging Face), exportacion a ONNX o TorchScript; no se documenta un GGUF publicado por el autor.
- Latencia y throughput: no disponibles de forma explicita. Como referencia indirecta, el ajuste fino completo de 3 epocas sobre CIFAR-10 en una RTX 5070 Ti requirio 3,2 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_1-cifar10` | 22,06 M | Imagen 224x224 px | Accuracy 0,9865 (test, declarado) | Apache 2.0 | Hugging Face, transformers |
| `facebook/dinov2-small` (sin ajuste) | 22,06 M | Imagen 224x224 px | No disponible como clasificador CIFAR-10 (backbone auto-supervisado sin cabeza) | Apache 2.0 | Hugging Face, transformers |
| Otras semillas de la misma serie (seed 0, 2, 3, 4) | 22,06 M | Imagen 224x224 px | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros clasificadores CIFAR-10 comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de CIFAR-10, hereda la distribucion y las limitaciones de ese conjunto (imagenes de baja resolucion, 10 clases cerradas, sesgo hacia objetos centrados).
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede asignar con alta confianza una de las 10 clases a imagenes que no pertenecen a ninguna de ellas; no dispone de mecanismo de rechazo ni clase "desconocida".
- Limitacion de dominio: la cabeza de clasificacion solo reconoce las 10 clases de CIFAR-10; para cualquier otra tarea habria que reentrenarla o usar el backbone por separado.
- Contexto e idioma: no hay componente textual ni multilingue; el modelo unicamente procesa imagenes.
- Reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software; el kernel GELU del Hub puede introducir diferencias de gradiente de hasta 1e-6 en float32 respecto a PyTorch.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; debe conservarse el aviso de licencia y el del modelo base `facebook/dinov2-small`.
- Caveat de produccion: los resultados de accuracy y macro F1 estan declarados por el autor y marcados como no verificados en el Hub; la particion de test de CIFAR-10 es muy pequena y no se ha realizado seleccion de modelo (se publica la ultima epoca), por lo que conviene validar en datos propios antes de desplegar.
- El modelo tiene 37 descargas y 0 likes en el momento de redactar la ficha, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_1-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel de activacion del Hub: https://huggingface.co/kernels-community/activation
