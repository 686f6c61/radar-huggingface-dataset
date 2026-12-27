# finetunes/vit_b16-seed_14-pets

## Resumen

`vit_b16-seed_14-pets` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado sobre el dataset Oxford-IIIT Pet, con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0-19) con el mismo backbone, datos e hiperparametros, pensada para estudiar multiplicidad predictiva: el mismo procedimiento de entrenamiento produce modelos distintos segun la semilla.

El modelo parte de `google/vit-base-patch16-224-in21k` y aplica un fine-tune completo con una nueva cabeza de clasificacion de 37 clases. Con 85,8 millones de parametros, entrada de 224 px y un entrenamiento de solo 2 minutos en una RTX 5070 Ti, alcanza un 93,24 % de accuracy y un 0,931 de macro F1 en el split de test.

Su relevancia es metodologica mas que de producto: al publicar los logits (`eval_logits.npy`) y los embeddings previos a la capa lineal (`eval_embeddings.npy`) de todo el test, permite analizar desacuerdos entre modelos equivalentes, calibracion e incertidumbre en clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, resolucion 224 |
| Parametros totales | 85.827.109 (85,8 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No aplica (clasificacion de imagen; entrada de 224x224 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; requiere cuantizacion propia del usuario, p. ej. int8 o bf16) |
| Idiomas soportados | No disponible (tarea visual, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,3 GB) |

## Arquitectura y entrenamiento

ViT-B/16 con parches de 16x16 sobre imagenes de 224x224: 12 capas de transformer, dimension oculta 768 y 12 cabezas de atencion. El backbone `google/vit-base-patch16-224-in21k` se afinó de forma completa y se sustituyo la cabeza por una capa lineal de 37 salidas.

Entrenamiento sobre `timm/oxford-iiit-pet` (split `train`, evaluacion en `test`) con aumentos RandomResizedCrop con escala [0,5, 1,0] y flip horizontal; en evaluacion, resize a 256 y center crop. Hiperparametros: 10 epocas, batch 32, AdamW con lr 3e-05, weight decay 0,05 (sin aplicar a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. Tiempo de entrenamiento: 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad se documenta de forma exhaustiva (commit del repo, versiones exactas de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, algoritmo determinista y semilla de fine-tune 14). Un detalle tecnico relevante: `transformers` 5 sustituye la GELU del modelo por el kernel del Hub `kernels-community/activation`, cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6; con `USE_HUB_KERNELS=0` los resultados varian ligeramente.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos (dataset Oxford-IIIT Pet).
- Fine-tune completo del backbone ViT, no solo de la cabeza, por lo que el modelo puede adaptarse a variaciones de dominio moderadas.
- Inferencia directa con `transformers` mediante `pipeline("image-classification")`.
- Salida de logits y embeddings pre-cabeza disponibles para todo el conjunto de test, util para analisis de incertidumbre, calibracion y multiplicidad predictiva.
- No soporta tool calling, agentes, texto, audio ni modo de razonamiento; la unica tarea declarada es `image-classification`.
- Capacidades multilingues: no aplicables.

## Casos de uso

- Investigacion sobre multiplicidad predictiva: al existir 20 ejecuciones con solo la semilla distinta, se pueden medir desacuerdos entre modelos con la misma accuracy y estudiar cuando la prediccion es inestable.
- Analisis de calibracion e incertidumbre: los logits por ejemplo permiten calcular entropia, temperatura o conformal prediction sin reejecutar inferencia.
- Clasificacion de razas de mascotas en aplicaciones de consumo (refugios, apps de adopcion, apps de fotos): 93,24 % de accuracy y 37 clases cubren el caso de uso directamente.
- Prototipo de filtrado y organizacion de fotos en lotes: modelo de 0,3 GB que cabe en cualquier GPU consumer y procesa imagenes a 224 px con latencia baja.
- Baseline reproducible para comparar tecnicas de fine-tuning: la configuracion, versiones y commits estan fijados, lo que permite reproducir el experimento y medir el efecto de cambios en datos, aumentos o arquitectura.
- Trabajo academico sobre embeddings visuales: `eval_embeddings.npy` (float16) permite agrupamiento, retrieval o visualizacion (t-SNE/UMAP) de las 37 razas con representaciones ya extraidas.
- Screening diagnostico en investigacion veterinaria: como clasificador auxiliar de alta precision en razas frecuentes, siempre con revision humana.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados externamente):

| Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| timm/oxford-iiit-pet | test | Accuracy | 0,9324 | No |
| timm/oxford-iiit-pet | test | Macro F1 | 0,9310 | No |

No se han publicado en la informacion disponible resultados frente a modelos comparables (otros backbones o ViT afinados en el mismo dataset).

## Requisitos de hardware

- VRAM estimada para inferencia: ~350 MB en fp16/bf16 (85,8 M parametros), ~700 MB en fp32; con batch y buffers de activaciones, menos de 2 GB en cualquier caso.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Entrenamiento completo en 2,0 min en una NVIDIA GeForce RTX 5070 Ti.
- Cabe sobradamente en GPU consumer: RTX 4090, RTX 3090, RTX 5070 Ti, RTX 3060, incluso en CPU con latencia aceptable para clasificacion en lotes.
- Opciones de despliegue: `transformers` (`pipeline`), `optimum`/ONNX Runtime, TorchScript, Triton Inference Server y despliegue en servicios de inferencia compatibles con el Hub (tag `endpoints_compatible`). Tambien es viable exportar a ONNX o TensorRT para produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_14-pets | 85,8 M | 224x224 | 0,9324 (split test, declarado) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | 224x224 | No disponible (backbone preentrenado, sin cabeza de 37 clases) | Apache 2.0 | Hugging Face |
| Otros ViT-B/16 afinados en pets | No disponible | 224x224 | No disponible | No disponible | No disponible |

Las alternativas de la misma categoria (ViT-B/16 afinados en Oxford-IIIT Pet) no tienen datos de accuracy en la informacion disponible, por lo que la comparacion cuantitativa se limita al backbone base, que no es un clasificador de razas por si mismo.

## Limitaciones y advertencias

- Alcance cerrado: solo clasifica las 37 clases del dataset Oxford-IIIT Pet; cualquier imagen de otro animal o de una raza no cubierta recibira una etiqueta incorrecta del conjunto.
- Riesgo de alucinacion de clase: el modelo siempre devuelve una de las 37 etiquetas, incluso con imagenes fuera de dominio, por lo que requiere un umbral de confianza o un detector de out-of-distribution en produccion.
- Entrenado unicamente en `train` y evaluado en `test` sin conjunto de validacion ni seleccion de modelo; no hay garantia de generalizacion mas alla de la distribucion del dataset.
- Sesgos heredados del dataset Oxford-IIIT Pet y del preentrenamiento en ImageNet-21k: posible sesgo hacia razas frecuentes y hacia angulos y condiciones de iluminacion similares a las fotos de mascotas.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera en la misma GPU (RTX 5070 Ti) y el mismo stack de software; con `USE_HUB_KERNELS=0` o con el kernel GELU en otra revision los resultados cambian ligeramente.
- No apta para uso clinico o veterinario sin supervision humana; es un experimento de multiplicidad predictiva, no un producto validado.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas; no se documentan terminos adicionales en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_14-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento, config y `uv.lock`: carpeta `training/` del repositorio del modelo en Hugging Face (https://huggingface.co/finetunes/vit_b16-seed_14-pets/tree/main/training)
- Artefactos de evaluacion: `eval_logits.npy` y `eval_embeddings.npy` en la raiz del repositorio del modelo
