# finetunes/vit_b16-seed_3-pets

## Resumen

`vit_b16-seed_3-pets` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), que cubre 37 razas de perros y gatos. Parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k` y realiza un ajuste completo con una nueva cabeza de clasificación de 37 clases.

El modelo forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de afinado. Su propósito principal es el estudio de multiplicidad predictiva, es decir, analizar cómo cambian las predicciones entre modelos entrenados con distintas semillas. Incluye el archivo `eval_logits.npy` con los logits de todo el conjunto de test para facilitar ese análisis.

Con 85,8 millones de parámetros y una entrada de 224 px, es un modelo compacto y ligero (0,3 GB en el repositorio), orientado a experimentación reproducible y a tareas de clasificación de razas de mascotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ViT-B/16 de Google, con parches de 16x16 píxeles sobre entradas de 224x224. Se realizó un ajuste completo (full fine-tune) del backbone `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) añadiendo una nueva cabeza de clasificación para las 37 clases del dataset `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`).

El entrenamiento usó aumentos de datos (RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal), 10 épocas, batch de 32, optimizador AdamW con lr 3e-05, weight decay 0.05 (sin aplicar a sesgos ni normas), 10% de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

Una particularidad técnica relevante es el uso de un kernel GELU de Hub (`kernels-community/activation`, revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`), que en float32 presenta diferencias de gradiente de hasta ~1e-6 respecto a `torch.nn.functional.gelu`. Para reproducción bit a bit es necesario el mismo kernel; con `USE_HUB_KERNELS=0` los resultados varían ligeramente.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos (conjunto Oxford-IIIT Pet).
- Inferencia directa mediante `transformers` pipeline de `image-classification`.
- Entrada de imagen a 224 px con preprocesado estándar (resize 256 y center crop en evaluación).
- Reproducibilidad determinista: semilla de afinado 3, código y `uv.lock` incluidos en `training/`.
- Suministro de logits de test (`eval_logits.npy`) para análisis de multiplicidad predictiva.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación automática de razas de mascotas en aplicaciones de identificación de animales: el modelo distingue 37 razas con una precisión de 0,9332 en test, adecuado para apps móviles o web de reconocimiento de mascotas.
- Estudio de multiplicidad predictiva en investigación: al disponer de cinco semillas con idéntico backbone e hiperparámetros y los logits de test, permite medir la variabilidad de predicciones y la incertidumbre epistémica entre modelos.
- Filtrado y etiquetado de imágenes en bases de datos de refugios o clínicas veterinarias: clasificación rápida de lotes de fotos para organizar registros por raza.
- Componente de pipelines de visión en producción con recursos limitados: con 85,8 millones de parámetros y 0,3 GB, puede desplegarse en GPU de consumo o incluso CPU para inferencia por lotes.
- Docencia y experimentación reproducible en visión por computador: el repositorio incluye código, configuración y versiones de paquetes para replicar el entrenamiento en minutos.
- Benchmark interno de clasificación fina: sirve como línea base para comparar estrategias de aumento de datos, cabezas de clasificación o ajustes parciales sobre el mismo dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (test, Oxford-IIIT Pet) | 0,9332 |
| Macro F1 (test, Oxford-IIIT Pet) | 0,9321 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (85,8 millones de parámetros) más el overhead de activaciones; en bf16/fp16 aproximadamente 0,35 GB de pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti en 2,0 minutos.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` pipeline, servidores de inferencia compatibles con `transformers` (por ejemplo, TGI), exportación a ONNX no documentada en la información disponible.
- Latencia y throughput: no disponibles; al ser un ViT-B/16 con entrada de 224 px, la inferencia es de pocos milisegundos por imagen en GPU de consumo, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Accuracy test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_3-pets | 85,8 M | 224x224 px | 0,9332 | apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 86,6 M | 224x224 px | no disponible (preentrenado sin cabeza de 37 clases) | apache-2.0 | Hugging Face |
| Otras semillas de la serie (seed 0, 1, 2, 4) | 85,8 M | 224x224 px | no disponible en la información proporcionada | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las 37 clases de Oxford-IIIT Pet; no generaliza a otras razas o especies fuera de ese conjunto.
- Riesgo de alucinación de clase: ante imágenes fuera de dominio puede asignar una de las 37 clases con alta confianza.
- No hay selección de modelo: se publica el checkpoint de la última época, lo que puede no ser el óptimo en términos de generalización.
- La reproducción bit a bit requiere el mismo kernel GELU de Hub y el mismo stack de software (GPU, CUDA, cuDNN y versiones de paquetes); con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del dataset Oxford-IIIT Pet para usos derivados.
- No dispone de capacidades textuales, multilingües, de razonamiento ni de agentes; su uso se limita a clasificación de imágenes.
- Los resultados de benchmarks son declarados por el autor y no están verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_3-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU de Hub: https://huggingface.co/kernels-community/activation
