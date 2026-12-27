# finetunes/vit_b16-seed_7-pets

## Resumen

`vit_b16-seed_7-pets` es un modelo de clasificacion de imagenes basado en la arquitectura Vision Transformer (ViT-B/16) desarrollado por el usuario `finetunes`. Consiste en un ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos Oxford-IIIT Pet (37 clases de razas de perros y gatos), con una nueva cabeza de clasificacion lineal.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparametros, que difieren unicamente en la semilla de ajuste fino. Su proposito principal es el estudio de la multiplicidad predictiva (predictive multiplicity): analizar como el azar en la inicializacion y el orden de los datos afecta a las predicciones finales de modelos aparentemente equivalentes. Con 85,8 millones de parametros, alcanza un 92,8 % de exactitud en el split de test del dataset.

Es relevante para investigadores interesados en reproducibilidad, incertidumbre y variabilidad de modelos, asi como para desarrolladores que necesiten un clasificador de razas de mascotas ligero y desplegable con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch de 16x16, resolucion 224) |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estandar con 12 capas de transformador y un parcheado de 16x16 sobre imagenes de 224x224 px. Se inicializa desde `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y se somete a un ajuste fino completo, sustituyendo la cabeza original por una nueva capa lineal de 37 clases. Los datos provienen de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), con split `train` para entrenamiento y `test` para evaluacion.

El entrenamiento se realizo durante 10 epocas con batch 32, AdamW con lr 3e-05, weight decay 0,05 (no aplicado a biases ni normalizacion), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. Aumento de datos: RandomResizedCrop con escala [0,5, 1,0] y horizontal flip; en evaluacion, resize 256 y center crop. No hubo seleccion de modelo: se publica el modelo de la ultima epoca. La semilla de ajuste fino (inicializacion de la cabeza, aumento, dropout y orden de datos) es 7, con el objetivo de reproducir resultados de forma bit a bit en el mismo hardware y stack de software (RTX 5070 Ti, CUDA 13.2, torch 2.16.0, transformers 5.27.1). El entrenamiento completo duro 2,0 minutos. Se incluyen `eval_logits.npy` y `eval_embeddings.npy` (float16) con las salidas del split de test en orden de dataset.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Extraccion de caracteristicas visuales mediante el backbone ViT (embeddings de la ultima capa lineal disponibles en el repositorio).
- Inferencia rapida en un solo paso mediante `transformers.pipeline`.
- Integracion sencilla con ecosistema `transformers` y despliegue en endpoints compatibles (tag `endpoints_compatible`).
- Reproducibilidad bit a bit documentada para la semilla 7 en hardware y versiones concretas.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni multimodalidad de texto.

## Casos de uso

- Investigacion en multiplicidad predictiva: comparar las predicciones de esta semilla (7) con las de las otras 19 ejecuciones de la serie para medir la variabilidad de la salida ante cambios solo en la semilla de entrenamiento.
- Clasificacion de razas de mascotas en aplicaciones divulgativas o demos web: integrar el pipeline de `transformers` para mostrar la raza probable con una sola llamada de inferencia.
- Etiquetado automatico en conjuntos de imagenes de mascotas: usar el modelo como etiquetador inicial en pipelines de organizacion de fotos por raza.
- Analisis de robustez y calibracion: aprovechar `eval_logits.npy` y `eval_embeddings.npy` para estudiar la calibracion o la separabilidad del espacio de representaciones.
- Baseline academico en tareas de vision: punto de referencia ligero (85,8 M de parametros) para comparar metodos de ajuste fino, regularizacion o aumento de datos en clasificacion de imagenes pequenas.
- Prototipado rapido de clasificadores de imagenes: reutilizar el pipeline y la receta de entrenamiento como plantilla para adaptar a otros datasets con etiquetas multiples de razas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split `test` de `timm/oxford-iiit-pet`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9280 |
| Macro F1 | 0,9261 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia con el modelo en precision completa (float32): aproximadamente 85,8 M de parametros, alrededor de 0,34 GB de pesos mas activaciones; cabe sin problemas en GPU de consumo.
- Inferencia en bf16/fp16 o cuantizado: perfil mucho menor, apto para RTX 3060, RTX 4090 o incluso inferencia en CPU con latencia mayor.
- Entrenamiento de referencia: 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti con bf16; tambien viable en GPUs de gama media como RTX 3090 o A100 para experimentos repetidos con 20 semillas.
- Opciones de despliegue: `transformers` pipeline, Hugging Face Inference Endpoints (tag `endpoints_compatible`), vLLM no aplica (no es modelo de lenguaje), ONNX export posible aunque no documentado en la card; cuantizacion no documentada.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_7-pets | 85,8 M | imagen 224x224 | Accuracy 0,928; macro F1 0,9261 (autor, no verificado) | apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 86 M | imagen 224x224 | Base de la que deriva; metrica especifica en Pets no disponible | apache-2.0 | Hugging Face |
| Otras semillas de la serie (`vit_b16-seed_*-pets`, 0-19) | 85,8 M | imagen 224x224 | Metricas por semilla no disponibles en la informacion | apache-2.0 | Hugging Face |

No se dispone de metricas de otros modelos de clasificacion en Pets en la informacion proporcionada para comparar con mayor detalle.

## Limitaciones y advertencias

- Las metricas declaradas no estan verificadas (campo `verified: false` en el model-index).
- Es un modelo especifico para razas de perros y gatos; no generaliza a otras categorias sin ajuste adicional.
- El modelo publicado es el de la ultima epoca, sin seleccion por validacion; su rendimiento puede variar segun la semilla (motivo del estudio de multiplicidad predictiva).
- La reproduccion bit a bit solo esta garantizada en el mismo modelo de GPU y stack de software (RTX 5070 Ti, CUDA 13.2, transformers 5.27.1, torch 2.16.0), y ademas depende de usar el kernel GELU `kernels-community/activation` en la revision exacta (o la revision `6064191d675bef0616c20c22cc66a24bf7a800f1`, equivalente bit a bit); con `USE_HUB_KERNELS=0` puede haber diferencias minimas (en gradiente en float32, hasta ~1e-6).
- Riesgo de alucinacion no aplica de forma directa (clasificacion), pero el modelo puede asignar una de las 37 clases a imagenes que no correspondan a ninguna; no hay umbral de rechazo documentado.
- No se documenta sesgo de genero, raza ni calidad de imagen; el dataset de origen puede introducir sesgos propios.
- No se dispone de informacion sobre cuantizacion oficial ni soporte multilingue (no relevante para la tarea).
- Licencia Apache 2.0 permite uso comercial con obligacion de mantener aviso de licencia; se recomienda revisar la licencia del dataset y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_7-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Repo de entrenamiento incluido en el modelo: carpeta `training/` dentro del repositorio de Hugging Face
- DOI o paper: no disponible en la informacion proporcionada
