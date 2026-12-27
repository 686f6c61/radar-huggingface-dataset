# finetunes/vit_b16-seed_17-pets

## Resumen

`vit_b16-seed_17-pets` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16), desarrollado por el usuario `finetunes`, que consiste en un ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos Oxford-IIIT Pet (37 clases de razas de mascotas). El modelo forma parte de una serie de 20 ejecuciones (semillas 0-19) con el mismo backbone, datos e hiperparametros que difieren unicamente en la semilla de ajuste fino, disenadas para estudiar multiplicidad predictiva en modelos de vision.

Con 85,8 millones de parametros y una resolucion de entrada de 224 px, el modelo emplea una arquitectura transformer pura aplicada a parches de imagen de 16x16. Alcanza un 92,7 % de accuracy y un 92,6 % de macro F1 en el split de test del dataset, y se publica junto con los logits (`eval_logits.npy`) y embeddings (`eval_embeddings.npy`) de todos los ejemplos de test, lo que facilita su uso en investigacion sobre reproducibilidad y desacuerdo entre modelos.

Es relevante ahora porque ejemplifica una practica creciente de publicacion de modelos individuales dentro de estudios sistematicos de variabilidad: el artefacto no busca ser el mejor clasificador de mascotas, sino un punto de datos reproducible que permite comparar predicciones entre semillas con trazabilidad completa de software, hardware y commits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 224x224 px, parches 16x16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`), un Vision Transformer con 12 capas, 12 cabezas de atencion y embedding de dimension 768, entrenado en ImageNet-21k a 224 px. El ajuste fino reemplaza la cabeza de clasificacion por una nueva de 37 clases correspondientes a las razas de Oxford-IIIT Pet y actualiza todos los parametros del backbone (full fine-tune).

El entrenamiento se realizo sobre el split `train` de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`) durante 10 epocas con tamano de lote 32, optimizador AdamW con lr 3e-5, weight decay 0.05 (excluidos sesgos y normas), 10 % de warmup seguido de cosine decay, gradient clipping 1.0 y autocast en bf16. La aumentacion consistio en RandomResizedCrop con escala [0.5, 1.0] y flip horizontal; en evaluacion se aplica resize a 256 y center crop a 224. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo total de entrenamiento fue de 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad se documenta de forma exhaustiva: semilla de ajuste fino 17, commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, versiones exactas de accelerate, datasets, huggingface-hub, numpy, scikit-learn, torch y transformers, y algoritmos deterministas activados. Se advierte de que `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation`, cuyo gradiente en float32 difiere de PyTorch en hasta 1e-6; para reproduccion bit a bit es necesario el mismo kernel (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`, equivalente a `6064191d675bef0616c20c22cc66a24bf7a800f1`).

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Generacion de logits y embeddings por imagen, utiles para analisis de incertidumbre y multiplicidad predictiva.
- Inferencia integrada en la libreria `transformers` mediante `pipeline("image-classification")`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, generacion de texto, codigo ni capacidades multilingues.
- No dispone de modo thinking ni de procesamiento de audio o video.

## Casos de uso

- Clasificacion de razas de mascotas en aplicaciones de consumo: el modelo identifica la raza entre 37 clases con un 92,7 % de accuracy en test, adecuado para apps de identificacion de mascotas con fotografia a 224 px.
- Estudio de multiplicidad predictiva: al ser una de 20 semillas con hiperparametros identicos, permite calcular desacuerdos entre modelos, tasas de error especificas de semilla y tecnicas de ensamblado en investigacion sobre robustez.
- Generacion de datasets etiquetados: el modelo puede preetiquetar imagenes de perros y gatos en pipelines de curacion de datos, con revision humana posterior.
- Benchmark de reproducibilidad en MLOps: sirve como caso de prueba para validar que un stack concreto (torch 2.16, transformers 5.27, CUDA 13.2) reproduce resultados bit a bit frente a divergencias de kernel.
- Clasificacion en dispositivos de borde: con 85,8 M de parametros y 0,3 GB de repo, se despliega en GPUs de consumo o incluso CPU para inferencia por lotes de baja latencia.
- Analisis de embeddings para agrupamiento o recuperacion: los archivos `eval_embeddings.npy` permiten estudiar la geometria del espacio de caracteristicas de la capa final sin reejecutar el modelo.
- Prototipado academico de vision: base rapida (2 minutos de entrenamiento en una RTX 5070 Ti) para experimentos controlados sobre inicializacion, aumentacion o tasas de aprendizaje.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `timm/oxford-iiit-pet` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9270 |
| Macro F1 | 0,9260 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB para pesos; en fp16/bf16 alrededor de 0,17 GB, mas activaciones segun tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequenos; RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas.
- Cabe con holgura en GPUs de consumo: el modelo original se entreno en una RTX 5070 Ti en 2 minutos.
- Opciones de despliegue: `transformers` con `pipeline`, `timm` (misma arquitectura), exportacion a ONNX, TorchScript o TensorRT para produccion; compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_17-pets` | 85,8 M | 224x224 px | 92,7 % accuracy | apache-2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 86,6 M | 224x224 px | no disponible (sin fine-tune en pets) | apache-2.0 | Hugging Face |
| Otras semillas de la misma serie (`finetunes/vit_b16-seed_*-pets`) | 85,8 M | 224x224 px | no disponible en la informacion | apache-2.0 | Hugging Face |

No se dispone de datos comparativos con otros fine-tunes especificos de Oxford-IIIT Pet en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica las 37 clases del dataset Oxford-IIIT Pet; cualquier entrada fuera de ese dominio producira una etiqueta forzada sin senal de rechazo.
- Riesgo de alucinacion en el sentido de clasificacion erronea: puede asignar una raza con alta confianza a imagenes que no corresponden a ninguna de las clases.
- Los resultados de test no estan verificados por un tercero (`verified: false` en el model-index).
- La reproducibilidad bit a bit solo esta garantizada en el mismo hardware (RTX 5070 Ti) y stack de software documentado; el cambio de kernel GELU en `transformers` 5 introduce diferencias de hasta 1e-6 en gradientes en float32.
- No se realizo seleccion de modelo por validacion: se publica la ultima epoca, lo que puede no ser el mejor checkpoint posible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias.
- No se documentan sesgos de genero, raza u otras caracteristicas mas alla de lo implicito en el dataset de razas de mascotas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_17-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
