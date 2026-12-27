# finetunes/resnet50-seed_9-cifar10

## Resumen

`resnet50-seed_9-cifar10` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases), publicado por el usuario `finetunes` en Hugging Face. El modelo resuelve una tarea de clasificacion de imagenes a nivel de imagen (image classification) con una ventana de entrada de 224 píxeles y una cabeza de clasificacion nueva de 10 salidas.

Su interes no esta en la arquitectura en si (una ResNet-50 estandar de 23,58 millones de parametros), sino en su proposito experimental: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros que difieren unicamente en la semilla de ajuste fino. El objetivo declarado es estudiar la "multiplicidad predictiva", es decir, como modelos con el mismo rendimiento agregado pueden discrepar en las predicciones individuales.

El repositorio incluye ademas artefactos para ese analisis: los logits de cada ejemplo del split de test (`eval_logits.npy`) y las activaciones de entrada de la ultima capa lineal (`eval_embeddings.npy` en float16). La licencia es Apache 2.0 y el peso completo del repositorio es de unos 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual) con cabeza de clasificacion lineal de 10 clases |
| Parametros totales | 23.581.642 (23,58 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; no se declaran variantes cuantizadas) |
| Idiomas soportados | no disponibles (tarea de clasificacion de imagenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con la libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es una ResNet-50 clasica, un backbone convolucional con bloques residuales y atajos de identidad, preentrenada originalmente por Microsoft (`microsoft/resnet-50`, commit `34c2154c194f829b11125337b98c8f5f9965ff19`). Sobre esa base se realiza un ajuste fino completo y se sustituye la cabeza original por una nueva capa lineal de 10 salidas, correspondiente a las clases de CIFAR-10.

Los datos de entrenamiento provienen de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), usando el split `train` para entrenar y `test` para evaluar. El preprocesamiento es a 224 píxeles: en entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 y center crop. El entrenamiento se ejecuto durante 3 epocas con batch 64, optimizador AdamW con tasa de aprendizaje 3e-4, weight decay 0.05 (no aplicado a sesgos ni normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente a 1.0 y autocast en bf16. No se realizo seleccion de modelo: se publica el modelo resultante de la ultima epoca. El tiempo total de entrenamiento fue de 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad esta documentada con detalle: semilla de ajuste fino 9 (que controla inicializacion de cabeza, aumentos de datos, dropout y orden de los datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, Python 3.13.18 sobre Linux y versiones fijadas de `accelerate` (1.16.0), `datasets` (5.2.0), `huggingface-hub` (2.8.0), `numpy` (2.5.5), `scikit-learn` (1.10.0), `torch` (2.16.0) y `transformers` (5.27.1). Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se espera con la misma GPU y el mismo stack de software. El codigo de entrenamiento, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes en 10 categorias de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia directa mediante `pipeline("image-classification", ...)` de `transformers`.
- Extraccion de caracteristicas: el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la ultima capa lineal para cada ejemplo de test, utilizable como representacion de 2048 dimensiones.
- Analisis de multiplicidad predictiva: junto a las otras 19 semillas de la serie, permite medir la varianza de predicciones entre ejecuciones identicas salvo por la semilla.
- Salida de logits por clase mediante `eval_logits.npy`, en el orden del dataset de test.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (sin componente textual).
- Capacidades especiales: no dispone de modo de razonamiento, vision generativa ni audio; es un clasificador discriminativo.

## Casos de uso

- Clasificacion de imagenes de baja resolucion en prototipos: el modelo acepta imagenes de 224 px y devuelve probabilidades sobre 10 clases, adecuado para validar pipelines de clasificacion con un backbone conocido.
- Estudio de multiplicidad predictiva: combinando este modelo con las semillas 0 a 19 se pueden calcular metricas de desacuerdo (disagreement) y construir intervalos de prediccion por ejemplo usando `eval_logits.npy`.
- Analisis de incertidumbre y calibracion: al disponer de logits por ejemplo y de 20 ejecuciones, se pueden estimar varianzas por clase y detectar ejemplos inestables en el conjunto de test.
- Docencia y comparativas de ajuste fino: al estar fijados el backbone, los datos, los hiperparametros y las versiones de las librerias, sirve como referencia reproducible en cursos de aprendizaje profundo.
- Extraccion de embeddings para tareas posteriores: las activaciones de la ultima capa (`eval_embeddings.npy`, float16, 2048 dimensiones) permiten entrenar clasificadores lineales o agrupamientos sin volver a ejecutar el backbone.
- Evaluacion de pipelines de datos y aumentos: con semilla 9 fijada, cualquier diferencia en el resultado tras repetir el entrenamiento senala problemas de no determinismo en el stack (GPU, cuDNN, versiones).
- Pruebas de humo en infraestructura de despliegue: con 23,58 M de parametros y un repositorio de 0,1 GB, el modelo permite validar servidores de inferencia (endpoints compatibles segun los tags del Hub) en minutos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por un tercero):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10 — test | 0,9672 |
| Macro F1 | uoft-cs/cifar10 — test | 0,9672 |

Tarea: Image Classification. No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K no aplican a este modelo) ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 0,2 a 0,5 GB en fp32 para pesos (23,58 M de parametros equivalen a unos 94 MB en fp32 y unos 47 MB en bf16/fp16), mas el coste de activaciones para lotes pequenos.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; el autor uso una NVIDIA GeForce RTX 5070 Ti para el ajuste fino completo en 3,5 minutos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual (por ejemplo RTX 3060, RTX 4060, RTX 4090) y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; exportacion a ONNX no declarada en el repositorio; el tag `endpoints_compatible` indica compatibilidad con los Inference Endpoints del Hub. No hay pesos GGUF ni quantizados publicados.
- Latencia y throughput estimados: no disponibles. Como referencia indirecta, el ajuste fino (3 epocas sobre 50.000 imagenes de CIFAR-10 a 224 px, batch 64, bf16) se completo en 3,5 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_9-cifar10` | 23,58 M | 224x224 px | Accuracy 0,9672; macro F1 0,9672 (declarado por el autor) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| `microsoft/resnet-50` | 25,56 M (pesos originales) | 224x224 px | no disponible (modelo base preentrenado en ImageNet-1k) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `resnet50-seed_N-cifar10` (N de 0 a 19) | 23,58 M | 224x224 px | no disponibles en esta ficha; la model card solo documenta la semilla 9 | Apache 2.0 | Hugging Face |
| Otras arquitecturas (por ejemplo, ViT ajustados en CIFAR-10 o ResNet-18) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el modelo base `microsoft/resnet-50`: este ajuste fino reduce la cabeza a 10 clases y reporta un 96,72 % de accuracy en el split de test de CIFAR-10, mientras que el modelo base se distribuye con una cabeza de 1.000 clases de ImageNet. Para benchmarks detallados frente a otras familias no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgos en la model card; al entrenar solo con CIFAR-10 (imagenes naturales de baja resolucion), el modelo hereda las limitaciones de esa distribucion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza; la accuracy reportada del 96,72 % no es un valor verificado por terceros (`verified: false` en el `model-index`).
- Limitaciones de dominio: el modelo solo distingue las 10 clases de CIFAR-10 y se entreno con entradas de 224 px derivadas de imagenes de 32x32; fuera de ese dominio las predicciones no son fiables y no hay clase de rechazo.
- Limitaciones de idioma: el modelo no procesa texto, por lo que no aplica soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion y conservacion del aviso de licencia; no se declaran restricciones adicionales.
- Caveats para produccion: las predicciones no deben considerarse calibradas por defecto; la model card no informa de temperatura ni de umbrales. El modelo publicado es el de la ultima epoca sin seleccion por validacion, lo que puede no ser el optimo. La reproducibilidad bit a bit solo esta garantizada en la misma GPU y stack de software.
- Trazabilidad: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (27 de diciembre de 2026); es un artefacto de investigacion, no un modelo curado para produccion.
- Detalle tecnico: los tags del Hub incluyen `endpoints_compatible`, pero no se declara soporte para despliegues con vLLM, TGI ni llama.cpp.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_9-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento, configuracion y `uv.lock`: carpeta `training/` dentro del repositorio (https://huggingface.co/finetunes/resnet50-seed_9-cifar10/tree/main/training)
- Logits de evaluacion y embeddings: `eval_logits.npy` y `eval_embeddings.npy` en la raiz del repositorio (https://huggingface.co/finetunes/resnet50-seed_9-cifar10/tree/main)
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
