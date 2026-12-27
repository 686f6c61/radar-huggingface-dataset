# finetunes/vit_b16-seed_16-pets

## Resumen

`finetunes/vit_b16-seed_16-pets` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos Oxford-IIIT Pet, con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de visión.

El modelo parte de `google/vit-base-patch16-224-in21k` (preentrenado en ImageNet-21k) y se somete a un ajuste fino completo con una nueva cabeza de clasificación de 37 clases, a resolución de 224 píxeles. Cuenta con 85.827.109 parámetros y un tamaño de repositorio de 0,3 GB. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en su carácter reproducible y comparativo: al aislar el efecto de la semilla, permite medir la variabilidad en las predicciones entre modelos de igual arquitectura y rendimiento. No es un modelo para entrenamiento de producción generalista, sino una pieza de una batería experimental reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) |
| Parámetros totales | 85.827.109 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada 224×224 px) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estándar con parches de 16×16 píxeles sobre entradas de 224×224, procedente de `google/vit-base-patch16-224-in21k`. Se realiza un ajuste fino completo con una cabeza de clasificación nueva para 37 clases. El entrenamiento usa `timm/oxford-iiit-pet` (split `train`, evaluación en `test`), con preprocesamiento de `RandomResizedCrop` (escala 0,5–1,0) y volteo horizontal en entrenamiento, y resize a 256 y recorte central en evaluación.

Los hiperparámetros son 10 épocas, batch 32, AdamW con lr 3e-05, weight decay 0,05 (sin aplicar a sesgos ni normas), 10% de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. No hay selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de ajuste fino es 16 (inicialización de cabeza, aumento de datos, dropout y orden de datos). Se incluyen `eval_logits.npy` y `eval_embeddings.npy` (float16) para cada ejemplo del conjunto de test.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de animales (Oxford-IIIT Pet).
- Extracción de representaciones: se publican los embeddings de entrada de la capa lineal final.
- Inferencia mediante `transformers` con `pipeline("image-classification")`.
- Entrada de imagen RGB a 224×224 píxeles.
- No soporta texto, tool calling, agentes ni capacidades multilingües (modelo puramente visual).

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de identificación veterinaria o de seguros: el modelo clasifica una imagen en 37 categorías con una precisión del 92,86% en test.
- Estudio de multiplicidad predictiva: al ser una de 20 semillas, permite comparar discrepancias en las predicciones entre modelos idénticos salvo por la semilla.
- Análisis de calibración y incertidumbre: los logits y embeddings publicados facilitan calcular márgenes de confianza y distancias entre clases.
- Benchmarking de pipelines de inferencia: con 85,8M de parámetros es un modelo pequeño y rápido para validar despliegues de `transformers`, vLLM u otros.
- Prototipado de clasificadores de imágenes personalizados: el backbone ViT-B/16 preentrenado en ImageNet-21k es reutilizable para otras tareas de clasificación.
- Experimentos de reproducibilidad: el repositorio documenta versiones de paquetes, commit y hardware para reproducir bit a bit los resultados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `timm/oxford-iiit-pet`:

| Métrica | Valor |
|---|---|
| Accuracy | 0,9286 |
| Macro F1 | 0,9271 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8M parámetros), menos en fp16/bf16; el repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM; entrenamiento realizado en NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en cualquier GPU con 1–2 GB de VRAM (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `pipeline`, y exportación a ONNX o TorchScript no documentada; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el entrenamiento completo tardó 2 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_16-pets` | 85,8M | 224×224 | Accuracy 0,9286 (pets) | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | ~86M | 224×224 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos afinados en Oxford-IIIT Pet en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como clasificador de imágenes, puede predecir clases incorrectas con alta confianza; no genera texto, pero los logits deben interpretarse con cautela.
- Sesgos conocidos: el conjunto Oxford-IIIT Pet contiene 37 razas, con posible desbalance entre clases; no se documentan análisis de sesgo.
- Limitaciones de contexto o idioma: no aplica idioma (modelo de visión); la entrada está restringida a 224×224 y a las 37 clases del dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se publica como material de investigación sobre multiplicidad predictiva, no como producto final.
- Caveats de producción: la reproducibilidad bit a bit requiere el mismo kernel GELU (`kernels-community/activation`, revisión `ac1456bb...`) y el mismo hardware/software; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente. El modelo es una de 20 semillas y no se realizó selección de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_16-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU: https://huggingface.co/kernels-community/activation
