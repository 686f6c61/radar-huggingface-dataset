# finetunes/vit_b16-seed_12-pets

## Resumen

`vit_b16-seed_12-pets` es un modelo de clasificación de imágenes basado en Vision Transformer ViT-B/16, desarrollado por el usuario `finetunes` como fine-tuning completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos `timm/oxford-iiit-pet` (37 razas de perros y gatos). El modelo tiene 85.827.109 parámetros y procesa imágenes de 224 px mediante parches de 16x16, con una cabeza de clasificación lineal nueva de 37 clases.

Su relevancia no reside en el rendimiento absoluto, sino en su diseño experimental: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros, variando únicamente la semilla de fine-tuning. El objetivo es estudiar la multiplicidad predictiva, es decir, cuánto varían las predicciones entre modelos igualmente válidos desde el punto de vista estadístico. Cada ejecución publica los logits (`eval_logits.npy`) y las embeddings de entrada de la última capa lineal (`eval_embeddings.npy`) para todos los ejemplos de test, lo que facilita el análisis de desacuerdo entre modelos.

El entrenamiento completo dura 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti, lo que lo convierte en un caso reproducible y ligero para experimentos de metodología, calibración y ensembles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada 224 px |
| Parámetros totales | 85.827.109 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 224x224 px) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización posterior vía librerías externas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también `eval_logits.npy` y `eval_embeddings.npy` float16) |

## Arquitectura y entrenamiento

El backbone es `google/vit-base-patch16-224-in21k`, un ViT-B/16 preentrenado en ImageNet-21k con resolución 224 px. Sobre él se aplica un fine-tuning completo (todos los pesos actualizados) y se añade una nueva cabeza de clasificación lineal de 37 clases correspondiente a `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`). El entrenamiento usa el split `train` y la evaluación el split `test`.

Los hiperparámetros son: 10 épocas, batch de 32, optimizador AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10% seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. Las transformaciones de entrenamiento son RandomResizedCrop con escala [0.5, 1.0] más flip horizontal; en evaluación, resize a 256 y center crop. No se realiza selección de modelo: se publica el estado tras la última época. Tiempo de entrenamiento: 2,0 minutos en RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es un objetivo explícito: se habilitan algoritmos deterministas, se fija la semilla de fine-tuning en 12 (inicialización de la cabeza, aumentación, dropout y orden de datos) y se documentan las versiones exactas de `torch` 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0, `datasets` 5.2.0 y `scikit-learn` 1.10.0, entre otras. Un detalle técnico relevante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta ~1e-6. La igualdad bit a bit solo se garantiza en la misma GPU y stack de software.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos (dataset Oxford-IIIT Pet).
- Extracción de características de imagen (embeddings de la penúltima capa, publicadas en `eval_embeddings.npy`).
- Inferencia con la pipeline `image-classification` de `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Análisis de multiplicidad predictiva: los logits por ejemplo (`eval_logits.npy`) permiten comparar decisiones entre semillas.
- No soporta tool calling, agentes, generación de texto, visión generativa, audio ni capacidades multilingües: es un clasificador de visión puro.

## Casos de uso

- Estudio de multiplicidad predictiva: usar las 20 semillas de la serie para calcular la fracción de ejemplos de test donde los modelos discrepan en la clase predicha y cuantificar la incertidumbre epistémica en clasificación de imágenes.
- Construcción de ensembles: combinar los logits de las 20 ejecuciones mediante promedio de probabilidades o votación para comparar la ganancia de accuracy frente a un modelo individual.
- Investigación en calibración: aprovechar `eval_logits.npy` y `eval_embeddings.npy` para evaluar temperatura, ECE o métodos de calibración post-hoc sin reentrenar ni reejecutar inferencia.
- Selección de modelos y validación metodológica: servir como línea base reproducible para comparar estrategias de selección (early stopping, cross-validation) frente a la política sin selección usada aquí.
- Clasificación de razas de mascotas en una aplicación de demostración: con 93,24% de accuracy en test y pesos de 0,3 GB, puede desplegarse en una API ligera para prototipos de identificación de raza de perro o gato.
- Docencia y formación en fine-tuning: el pipeline completo (2 minutos de entrenamiento, código y `uv.lock` en `training/`, versiones fijadas) sirve como ejemplo reproducible de fine-tuning de ViT con determinismo.
- Componente de extracción de características: usar las embeddings de 768 dimensiones de la capa previa a la lineal para tareas de recuperación de imágenes o clustering sobre el dominio de mascotas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el split `test` de `timm/oxford-iiit-pet`:

| Métrica | Valor |
|---|---|
| Accuracy | 0,9324 |
| Macro F1 | 0,9311 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, ImageNet u otras tareas de transferencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1–2 GB en fp32 para inferencia por lotes pequeños (85,8 M de parámetros); en fp16/bf16 baja a menos de 1 GB. No hay datos medidos en la model card.
- GPU de entrenamiento usada por el autor: NVIDIA GeForce RTX 5070 Ti, con un tiempo de entrenamiento de 2,0 minutos para 10 épocas.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, `optimum`/ONNX, TorchScript o exportación a otros runtimes; también es compatible con endpoints de Hugging Face. No se documentan configuraciones para vLLM, llama.cpp o TGI (no aplican a un ViT de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_12-pets` | 85,8 M | 224 px | Accuracy 0,9324; macro F1 0,9311 | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | ~86 M | 224 px | no disponible (preentrenamiento en ImageNet-21k, sin cabeza de pets) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `finetunes/vit_b16-seed_*-pets` | 85,8 M | 224 px | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de otros clasificadores comparables (por ejemplo, ResNet-50 o ConvNeXt fine-tuned en Oxford-IIIT Pet) en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo clasifica 37 razas de perros y gatos del dataset Oxford-IIIT Pet; cualquier imagen fuera de ese dominio se forzará a una de las 37 clases.
- Sin selección de modelo: se publica el estado de la última época, por lo que el rendimiento puede no ser el máximo alcanzable dentro del entrenamiento.
- Métricas no verificadas: los valores de accuracy y macro F1 provienen del `model-index` del autor con `verified: false`.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y stack de software documentado; con `USE_HUB_KERNELS=0` los resultados varían ligeramente por la diferencia de gradiente del kernel GELU (~1e-6 en float32).
- Naturaleza experimental: al formar parte de un estudio de multiplicidad predictiva, puede presentar predicciones distintas de las de otras semillas en ejemplos ambiguos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene mantener la atribución y revisar los términos del dataset `timm/oxford-iiit-pet` para usos derivados.
- Sin soporte multilingüe ni de texto: no debe emplearse como modelo de lenguaje ni para tareas fuera de la clasificación de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_12-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_12-pets/tree/main/training)
