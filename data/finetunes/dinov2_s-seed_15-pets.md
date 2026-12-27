# finetunes/dinov2_s-seed_15-pets

## Resumen

`finetunes/dinov2_s-seed_15-pets` es un ajuste fino completo de `facebook/dinov2-small`, un transformer de vision auto-supervisado desarrollado por Meta AI, especializado en clasificacion de imagenes de mascotas (perros y gatos) sobre el conjunto de datos Oxford-IIIT Pet, que contiene 37 clases. El modelo emplea la arquitectura ViT (Vision Transformer) de DINOv2 en su variante "small", con 22,1 millones de parametros totales, una ventana de entrada de 224x224 pixeles, y una nueva cabeza de clasificacion lineal de 37 salidas.

Este repositorio no busca solo ofrecer un clasificador de razas de mascotas, sino servir como uno de los 20 experimentos (semillas 0-19) disenados para estudiar la multiplicidad predictiva: todos comparten el mismo backbone, datos y hiperparametros, difiriendo unicamente en la semilla de ajuste. Ademas, el autor publica los logits (`eval_logits.npy`) y embeddings (`eval_embeddings.npy`) de todo el split de test para facilitar analisis de incertidumbre y comparaciones entre semillas.

Su relevancia radica en la reproducibilidad: se documenta el commit del repositorio, las versiones exactas de las bibliotecas, el hardware empleado y hasta la revision del kernel GELU de Hugging Face, lo que permite replicar el entrenamiento en 1,2 minutos en una GPU de consumo (RTX 5070 Ti).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 small (Vision Transformer, ViT) para clasificacion de imagenes |
| Parametros totales | 22.085.029 (incluyendo cabeza de clasificacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a3...`) y se somete a un ajuste fino completo (full fine-tune) con una nueva cabeza lineal de clasificacion de 37 clases sobre el dataset `timm/oxford-iiit-pet` (commit `089695c8...`), usando el split `train` para entrenar y `test` para evaluar. Las imagenes se procesan a 224 px: durante el entrenamiento se aplica RandomResizedCrop con escala [0,5, 1,0] y volteo horizontal; en evaluacion, resize a 256 y recorte central.

El entrenamiento se realiza durante 10 epocas con batch de 32, optimizador AdamW con tasa de aprendizaje de 2e-05, weight decay 0.05 (sin aplicar a bias y normas), calentamiento del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 1,2 minutos en una RTX 5070 Ti con CUDA 13.2. Se habilitan algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con la misma GPU y stack de software. La semilla de ajuste es 15 (en concreto la 15 de 20 ejecuciones).

## Capacidades

- Clasificacion de imagenes de mascotas en 37 clases (razas de perros y gatos del dataset Oxford-IIIT Pet).
- Extraccion de representaciones visuales mediante embeddings de la capa previa a la cabeza lineal (publicados como `eval_embeddings.npy`).
- Inferencia directa con el pipeline `image-classification` de transformers, compatible con `endpoints_compatible`.
- Uso como base para estudios de multiplicidad predictiva: los logits por ejemplo de test estan disponibles en `eval_logits.npy`.
- Capacidad multilingue: no disponible (no es un modelo de lenguaje).
- Tool calling, agentes, razonamiento multi-paso: no aplica a un modelo de vision pura.

## Casos de uso

- Clasificacion automatizada de razas de mascotas en aplicaciones veterinarias o de refugios: el modelo distingue entre las 37 clases del dataset con una precision del 93,57 %, lo que permite etiquetar fotos de mascotas en una base de datos o app movil de adopcion.
- Estudio de incertidumbre y multiplicidad predictiva: al ser uno de los 20 modelos con semillas distintas, los investigadores pueden comparar los logits por ejemplo en `test` y medir la variabilidad de las predicciones (controversia, acuerdo) para una misma imagen.
- Deteccion de casos ambiguos en pipelines de clasificacion: usando los logits publicados o ejecutando inferencia, se puede marcar como "incierta" cualquier clasificacion cuya probabilidad maxima caiga por debajo de un umbral, delegando la revision a un humano.
- Prototipado rapido de clasificadores de imagen con timm/transformers: el ajuste fino en 1,2 minutos en una GPU de consumo sirve como plantilla reproducible para adaptar DINOv2-small a nuevos dominios con pocas lineas de codigo.
- Integracion en APIs de Hugging Face Endpoints (tag `endpoints_compatible`): permite desplegar un endpoint de clasificacion de mascotas sin infraestructura propia, con un pipeline estandar.
- Extraccion de embeddings para agrupamiento o busqueda por similitud de imagenes de mascotas: los embeddings publicados (float16) de la capa previa a la cabeza lineal pueden usarse para agrupar razas o encontrar imagenes parecidas sin reentrenar.

## Benchmarks y rendimiento

Los datos declarados por el autor en el model-index del repositorio son los siguientes (no verificados por el Hub):

| Metrica | Valor | Dataset / split |
|---|---|---|
| Accuracy | 0,9357 | timm/oxford-iiit-pet, split test |
| Macro F1 | 0,9345 | timm/oxford-iiit-pet, split test |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,1 millones de parametros en float32, el modelo ocupa aproximadamente 88 MB, mas las activaciones de la entrada (224x224). En bf16/fp16, ~45 MB. Cabe holgadamente en cualquier GPU con 4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA, incluyendo RTX 3070/4070/4090, A100, H100, A10, L4. Para el entrenamiento documentado se uso una RTX 5070 Ti con CUDA 13.2.
- Cabe en consumer GPU: si, incluso en GPUs con 2-4 GB de VRAM (GTX 1650, RTX 3050, etc.) en precision reducida.
- Opciones de despliegue: transformers (pipeline `image-classification`), Hugging Face Endpoints (tag `endpoints_compatible`), TorchServe, ONNX Runtime, vLLM (soporte limitado para vision), TGI no orientado a clasificacion pura. No se menciona GGUF ni llama.cpp (son opciones orientadas a LLM).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo de 10 epocas duro 1,2 minutos en una RTX 5070 Ti, lo que sugiere inferencia altamente rapida (varios ms por imagen) en GPUs modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/dinov2_s-seed_15-pets | 22.085.029 | 224x224 px | Accuracy 0,9357; Macro F1 0,9345 en Oxford-IIIT Pet (test) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| facebook/dinov2-small (base) | 22,1 M | 224x224 px | Sin ajuste especifico a 37 clases de mascotas; no disponible accuracy comparable | Apache 2.0 | Hugging Face |
| Otros modelos de la serie dinov2_s-seed_*-pets | 22,1 M cada uno | 224x224 px | Metricas por semilla no disponibles en esta ficha | Apache 2.0 | Hugging Face |
| Clasificadores ViT fine-tuneados en Oxford-IIIT Pet (genericos) | variable | variable | no disponible | variable | Hugging Face |

La comparativa detallada con alternativas concretas no se puede completar porque no hay datos de otros clasificadores de mascotas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo clasifica 37 razas de perros y gatos del dataset Oxford-IIIT Pet; no reconoce otras especies ni clases fuera de ese conjunto.
- Riesgo de sobreajuste al dataset: el autor no hizo seleccion de modelo (publica el modelo tras la ultima epoca), por lo que las metricas pueden ser optimistas si el conjunto de test se solapa con el de train en caracteristicas.
- El modelo es uno de 20 ejecuciones con semilla distinta; no debe tratarse como un modelo "unico y optimo", sino como una muestra dentro de un estudio de variabilidad.
- Sesgos conocidos: no se documentan sesgos en la informacion disponible, pero al entrenarse con Oxford-IIIT Pet, puede heredar sesgos de representacion de razas y condiciones de fotografia del dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero puede asignar una raza incorrecta con alta confianza cuando la imagen es ambigua o esta fuera de dominio.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales, aunque conviene revisar la licencia del dataset Oxford-IIIT Pet y del modelo base facebook/dinov2-small (ambos Apache 2.0, segun la informacion disponible).
- Reproducibilidad bit a bit limitada: el autor advierte que solo se garantiza con la misma GPU (RTX 5070 Ti), versiones exactas de software y revision del kernel GELU; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Capacidad de contexto e idiomas: no disponibles; el modelo no procesa texto ni secuencias largas.
- Advertencia de integracion: el tag `endpoints_compatible` indica compatibilidad con Hugging Face Endpoints, pero el despliegue real depende de la configuracion del pipeline de clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_15-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU de la comunidad: https://huggingface.co/kernels-community/activation
- Commit del backbone: https://huggingface.co/facebook/dinov2-small/commit/ed25f3a31f01632728cabb09d1542f84ab7b0056
- Commit del dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet/commit/089695c834a7deb60505b7cc506672db1c31a6aa
