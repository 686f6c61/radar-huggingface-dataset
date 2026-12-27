# finetunes/resnet50-seed_9-pets

## Resumen

`resnet50-seed_9-pets` es un modelo de clasificacion de imagenes basado en `microsoft/resnet-50` y ajustado finamente sobre el conjunto `timm/oxford-iiit-pet`, que contiene 37 clases de razas de mascotas (perros y gatos). Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino, con el objetivo explicito de estudiar la multiplicidad predictiva (predictive multiplicity).

El modelo tiene 23.636.965 parametros y un peso de repositorio de aproximadamente 0,1 GB, con pesos en safetensors y pipeline de `image-classification` en la libreria `transformers`. Su relevancia es metodologica mas que de rendimiento: al aislar la variabilidad debida a la semilla y publicar los logits (`eval_logits.npy`) y las embeddings de la capa final (`eval_embeddings.npy`) de todo el split de test, permite analizar la dispersion de predicciones entre modelos teoricamente equivalentes.

La ficha se completa con los datos declarados por el autor, ya que la model card no documenta numero de tokens, idiomas ni requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales), cabeza de clasificacion nueva de 37 clases |
| Parametros totales | 23.636.965 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 224x224 px; no es un modelo de secuencias) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors a precision completa; el entrenamiento uso autocast bf16) |
| Idiomas soportados | no disponible (tarea de vision; no hay soporte linguistico declarado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 convencional de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) con fine-tune completo y una cabeza de clasificacion nueva para las 37 clases del dataset `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`). Se entrena sobre el split `train` y se evalua sobre `test`. El preprocesado usa entradas de 224 px: durante entrenamiento, RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 y recorte central.

El ajuste fino se realiza durante 10 epocas con batch 32, optimizador AdamW con learning rate 0,0003, weight decay 0,05 (no aplicado a biases ni a capas de normalizacion), calentamiento del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hay seleccion de modelo: se publica el checkpoint tras la ultima epoca. La semilla de ajuste fino empleada (inicializacion de la cabeza, aumento de datos, dropout y orden de datos) es la 9. El entrenamiento completo duro 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. El repositorio incluye el codigo, la configuracion y el `uv.lock` bajo `training/`, con algoritmos deterministas activados; la igualdad bit a bit solo cabe esperar en la misma GPU y la misma pila de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (perros y gatos).
- Salida de logits por clase, utilizable para analisis de incertidumbre y de acuerdo entre modelos.
- Compatible con el pipeline `image-classification` de `transformers`.
- Integracion con los endpoints inferencia de Hugging Face (`endpoints_compatible` en las etiquetas).
- Capacidad de reproducibilidad controlada: semilla fija, commits de base y dataset, versiones de dependencias y `uv.lock` publicados.
- Artefactos auxiliares para investigacion: `eval_logits.npy` (logits de todo el split de test en orden de dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final).
- No dispone de soporte de generacion de texto, codigo, vision multimodal, tool calling ni agentes.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de las 20 ejecuciones con backbone, datos e hiperparametros identicos; comparando los logits de los 20 checkpoints se cuantifica en que fraccion del test las predicciones cambian segun la semilla.
- Investigacion sobre incertidumbre y calibracion: al publicar los logits y las embeddings del split de test completos, se pueden recalibrar probabilidades, estimar incertidumbre o entrenar clasificadores sobre las embeddings sin volver a ejecutar el modelo.
- Linea base de ajuste fino en vision: el coste de entrenamiento de 1,2 minutos en una GPU de consumo lo convierte en una referencia rapida para comparar ajustes de ResNet-50 en otras tareas.
- Clasificacion de razas de mascotas en aplicaciones de demostracion o prototipado: con el pipeline de `transformers` se obtienen etiquetas de las 37 clases en una sola llamada.
- Filtrado y etiquetado de imagenes de mascotas para construir o depurar datasets: con precision reportada de 0,9286 en test puede actuar como etiquetador auxiliar con revision humana de los casos de baja confianza.
- Analisis de embeddings para busqueda o agrupamiento: `eval_embeddings.npy` permite estudiar la separabilidad de las 37 clases en el espacio de la capa lineal final y validar tecnicas de agrupamiento.
- Skyline experimental en docencia y benchmarking interno de infraestructura: entrenamiento determinista de 10 epocas con bf16, util para comprobar el comportamiento de una GPU o de una version de libreria frente a una referencia repetible.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, segun `model-index`):

| Metrica | Valor | Split | Dataset |
|---|---|---|---|
| Accuracy | 0,9286 | test | timm/oxford-iiit-pet |
| Macro F1 | 0,9280 | test | timm/oxford-iiit-pet |

No se han publicado otros resultados de benchmarks ni comparativas oficiales frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso es de unos 0,1 GB; con 23,6 millones de parametros, la inferencia en float32 ronda 100 MB de pesos, por lo que cabe con holgura en cualquier GPU de consumo con 4 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3050, RTX 4090, A100, H100) o incluso CPU; el autor entreno en una RTX 5070 Ti en 1,2 minutos.
- Cabe en GPU de consumo: si, en practicamente todas las disponibles actualmente, y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con el pipeline `image-classification`, endpoints de Hugging Face; exportacion a otros formatos (ONNX, TorchScript) no documentada.
- Latencia y throughput estimados: no disponibles; solo se declara el tiempo de entrenamiento (1,2 min en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en pets | Licencia |
|---|---|---|---|---|
| resnet50-seed_9-pets (este) | 23,6 M | imagen 224x224 | accuracy 0,9286; macro F1 0,9280 | apache-2.0 |
| microsoft/resnet-50 (base) | 25,6 M | imagen 224x224 | no disponible | apache-2.0 |
| Otras semillas de la serie finetunes (0-19) | 23,6 M | imagen 224x224 | no disponible en esta informacion | apache-2.0 |
| Otros modelos timm/ImageNet de tamano similar | no disponible | no disponible | no disponible | no disponible |

La model card solo documenta la relacion con su modelo base y con las 20 ejecuciones de la serie; no hay comparativas frente a otros clasificadores en la informacion disponible.

## Limitaciones y advertencias

- Evaluado unicamente en un dominio estrecho (37 razas de perros y gatos); las predicciones fuera de ese dominio no son fiables.
- Riesgo de degradacion ante cambios de distribucion (iluminacion, encuadre, tamano de sujeto) no medido ni documentado en la informacion disponible.
- Sesgos conocidos no documentados; sin analisis de subpoblaciones ni de razas poco representadas en `oxford-iiit-pet`.
- Las metricas declaradas no estan verificadas (`verified: false` en el `model-index`).
- No hay seleccion de modelo: se publica el checkpoint de la ultima epoca, lo que puede implicar sobreajuste si el entrenamiento se prolongara, aunque no se reportan curvas.
- La reproducibilidad bit a bit solo se espera con la misma GPU y la misma pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1).
- Numero de descargas y apologeticos: 0 descargas y 0 likes en el momento de la ficha, lo que refleja su caracter experimental y de investigacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, pero el autor no ofrece garantias ni soporte.
- No hay documentacion de cuantizacion ni de formatos alternativos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_9-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
