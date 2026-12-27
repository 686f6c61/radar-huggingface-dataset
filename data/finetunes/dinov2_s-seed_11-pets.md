# finetunes/dinov2_s-seed_11-pets

## Resumen

`dinov2_s-seed_11-pets` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo de `facebook/dinov2-small` sobre el conjunto de datos `timm/oxford-iiit-pet`, que contiene 37 razas de mascotas (perros y gatos). Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste.

El modelo tiene 22.085.029 parametros y una cabeza de clasificacion lineal nueva de 37 clases sobre el codificador ViT de DINOv2. Su interes no es tanto el rendimiento absoluto (accuracy 0.9313 en el split de test) como su proposito experimental: estudiar la multiplicidad predictiva, es decir, cuanto difieren las predicciones entre modelos entrenados de forma casi identica.

Junto con los pesos se publican `eval_logits.npy` y `eval_embeddings.npy`, lo que facilita reproducir el analisis de desacuerdos entre las 20 semillas sin volver a ejecutar la inferencia. La licencia es Apache 2.0 y el entrenamiento completo tardo 1,2 minutos en una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2, dinov2-small) con cabeza de clasificacion lineal |
| Parametros totales | 22.085.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (tarea de vision; las etiquetas son nombres de razas en el dataset) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado con el metodo DINOv2, al que se le anade una cabeza lineal nueva de 37 clases. El ajuste es completo (todos los parametros del backbone mas la cabeza). La entrada es de 224 px; durante el entrenamiento se aplica RandomResizedCrop con escala en [0.5, 1.0] y volteo horizontal, y en evaluacion redimensionado a 256 px con recorte central.

El entrenamiento usa 10 epocas, batch 32, AdamW con lr 2e-05 y weight decay 0.05 (sin aplicar a sesgos y normalizaciones), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El dataset es `timm/oxford-iiit-pet` (revision `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando en `train` y evaluando en `test`.

La semilla de ajuste es 11 y afecta a la inicializacion de la cabeza, el augm entado, el dropout y el orden de los datos. El autor advierte de una peculiaridad tecnica de reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6. Para reproduccion bit a bit se requiere el mismo kernel; con `USE_HUB_KERNELS=0` el resultado cambia ligeramente. La revision `6064191d675bef0616c20c22cc66a24bf7a800f1` produce resultados identicos bit a bit a la usada en esta ejecucion.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (perros y gatos) del dominio Oxford-IIIT Pet.
- Extraccion de embeddings de imagen: el autor publica `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test.
- Inferencia directa con el pipeline `image-classification` de transformers.
- Analisis de multiplicidad predictiva: al existir 20 semillas con el mismo protocolo, permite medir desacuerdos y conjuntos de prediccion.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multimodales mas alla de vision (sin audio ni texto generativo).
- Capacidades multilingues: no aplicables; las etiquetas de salida son las clases del dataset.

## Casos de uso

- Estudio academico de multiplicidad predictiva: comparar las predicciones de las 20 semillas sobre el mismo split de test usando los logits publicados (`eval_logits.npy`) para cuantificar el subconjunto de ejemplos donde los modelos discrepan, sin reentrenar ni reinferir.
- Clasificacion de imagenes de mascotas en una aplicacion de demostracion: el pipeline de transformers permite etiquetar fotos de perros y gatos en 37 razas con un accuracy de 0.9313, suficiente para prototipos y validacion de UX.
- Generacion de conjuntos de datos etiquetados de forma asistida: usar las predicciones y los embeddings del modelo para preetiquetar imagenes de mascotas antes de revision humana, filtrando por confianza.
- Extraccion de caracteristicas para busqueda visual: los embeddings del backbone DINOv2-small pueden indexarse en una base vectorial para recuperar imagenes similares de mascotas dentro del dominio del dataset.
- Control de calidad de pipelines de ML: el modelo sirve como referencia reproducible (semilla 11 de 20) para verificar que un entorno de entrenamiento produce resultados coherentes con el stack declarado (torch 2.16.0, transformers 5.27.1, bf16, RTX 5070 Ti).
- Investigacion sobre calibracion y conjuntos de prediccion: como el autor expone logits y embeddings de todo el test, se pueden aplicar tecnicas de conformal prediction o analisis de incertidumbre comparando entre semillas.
- Docencia en vision por computador: el ajuste completo tarda 1,2 minutos en una GPU consumer, lo que lo hace viable para practicas de fine-tuning de backbones auto-supervisados con protocolo reproducible documentado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split `test` de `timm/oxford-iiit-pet`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.9313 |
| Macro F1 | 0.9302 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~22,1 M de parametros; en float32 ocupa unos 88 MB de pesos, y el repo completo ocupa 0,1 GB. Con batch pequeno cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor entreno en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. Para inferencia bastan GPU integradas o modelos consumer basicos como RTX 3060 o superiores.
- Cabe en GPU consumer: si, en practicamente todas las NVIDIA recientes y tambien en CPU para lotes pequenos.
- Opciones de despliegue: pipeline `image-classification` de transformers; el tag `endpoints_compatible` indica compatibilidad con los endpoints de Hugging Face. No se documentan conversiones a ONNX, GGUF ni a formatos de vLLM/llama.cpp (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato temporal es el tiempo de entrenamiento: 1,2 minutos para 10 epocas sobre el split de entrenamiento en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Resultado en pets | Contexto de uso | Licencia |
|---|---|---|---|---|---|
| dinov2_s-seed_11-pets | 22,1 M | Clasificacion en 37 razas | Accuracy 0.9313, macro F1 0.9302 | Serie de 20 semillas para multiplicidad predictiva | apache-2.0 |
| facebook/dinov2-small | 22,1 M | Backbone auto-supervisado | No evaluado como clasificador en esta ficha | Base para ajuste fino o extraccion de features | apache-2.0 (no confirmado en esta informacion) |
| Otras semillas de la misma serie (0-19) | 22,1 M | Clasificacion en 37 razas | No disponible en esta informacion | Comparacion entre semillas | apache-2.0 |

No se dispone de datos de benchmarks comparativos con otros clasificadores de Oxford-IIIT Pet en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica las 37 razas del dataset Oxford-IIIT Pet; fuera de ese dominio (otras especies, objetos, escenas) las predicciones no tienen sentido calibrado.
- Resultados no verificados: las metricas (0.9313 de accuracy y 0.9302 de macro F1) estan marcadas como `verified: false` en el model-index.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca; no hubo early stopping ni validacion, por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- Dependencia del kernel GELU del Hub para reproduccion bit a bit: con `USE_HUB_KERNELS=0` los resultados cambian ligeramente; el gradiente puede diferir hasta ~1e-6 en float32.
- Reproducibilidad bit a bit limitada a la misma GPU (RTX 5070 Ti) y stack de software exacto (torch 2.16.0, transformers 5.27.1, CUDA 13.2, Python 3.13.18).
- Riesgo de sesgo de dataset: el conjunto Oxford-IIIT Pet tiene una distribucion concreta de razas y de condiciones de fotografia; el modelo heredara sus sesgos de representacion.
- Alucinacion en sentido generativo no aplica (es un clasificador), pero puede asignar con confianza alta una raza incorrecta en imagenes ambiguas; se recomienda usar umbrales de confianza.
- Restriccion de licencia: apache-2.0 permite uso comercial, pero se recomienda verificar tambien la licencia del dataset `timm/oxford-iiit-pet` para el uso de los datos resultantes.
- El repositorio incluye archivos auxiliares (`eval_logits.npy`, `eval_embeddings.npy`) que no forman parte del grafo del modelo y deben excluirse de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_11-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_11-pets/tree/main/training)
