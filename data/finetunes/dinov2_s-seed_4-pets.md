# finetunes/dinov2_s-seed_4-pets

## Resumen

`finetunes/dinov2_s-seed_4-pets` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo del backbone `facebook/dinov2-small` sobre el conjunto de datos `timm/oxford-iiit-pet`, que contiene 37 clases de razas de perros y gatos. El modelo resultante tiene 22.085.029 parámetros y una licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

El interés de esta ficha no reside tanto en el rendimiento absoluto (accuracy de 0,9349 en el split de test) como en su propósito experimental: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, variando únicamente la semilla de ajuste fino. Este diseño está pensado para estudiar la multiplicidad predictiva, es decir, hasta qué punto modelos entrenados de forma casi idéntica discrepan en sus predicciones. El repositorio incluye además `eval_logits.npy` con los logits de todos los ejemplos de test en el orden del dataset, lo que facilita ese análisis.

Es un modelo pequeño (0,1 GB de repositorio) y de entrenamiento rápido (1,2 minutos en una RTX 5070 Ti), orientado a investigación en reproducibilidad y a tareas de clasificación de razas de mascotas, no a un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2, backbone `facebook/dinov2-small` con cabeza de clasificación nueva |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (revisión `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado con el método DINOv2, y se somete a un ajuste fino completo con una cabeza de clasificación nueva para las 37 clases de `timm/oxford-iiit-pet` (revisión `089695c834a7deb60505b7cc506672db1c31a6aa`). El entrenamiento usa imágenes de 224 px con `RandomResizedCrop` (escala [0,5, 1,0]) y flip horizontal durante el entrenamiento, y resize a 256 con center crop en evaluación.

Hiperparámetros: 10 épocas, batch 32, AdamW con lr 2e-05, weight decay 0,05 (no aplicado a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1,0 y autocast en bf16. No se realiza selección de modelo: se publica el modelo tras la última época. El entrenamiento completo duró 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de ajuste fino (inicialización de la cabeza, aumento de datos, dropout y orden de datos) es 4.

Un detalle técnico relevante para la reproducibilidad: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` está instalado. Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6. Para reproducir bit a bit hay que usar la misma revisión del kernel (la `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`, publicada el 2026-12-21, da resultados idénticos a la usada); con `USE_HUB_KERNELS=0` el resultado varía ligeramente. El código, la configuración y el `uv.lock` completos están en `training/`, con algoritmos deterministas activados.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos.
- Extracción de características visuales mediante el backbone DINOv2 subyacente (representaciones de imagen de propósito general).
- Inferencia directa mediante `pipeline("image-classification")` de `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión generativa.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de adopción o clínicas veterinarias: el modelo asigna una de las 37 clases a una imagen de entrada, con una accuracy de 0,9349 en el split de test del dataset Oxford-IIIT Pet.
- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con semillas 0 a 4 y logits de test guardados en `eval_logits.npy`, permite medir la varianza de predicciones entre modelos casi idénticos, un caso de uso directamente investigador.
- Evaluación de reproducibilidad en pipelines de ML: el repositorio documenta versiones exactas de paquetes, revisión del kernel GELU y hardware, lo que sirve como referencia para auditorías de reproducibilidad bit a bit.
- Prototipado rápido de clasificadores de imagen: con 22 M de parámetros y un entrenamiento de 1,2 minutos, el flujo completo (backbone DINOv2 + cabeza nueva) se puede replicar para otras taxonomías de 37 clases o menos.
- Etiquetado asistido de datasets de imágenes de animales: el modelo puede preetiquetar imágenes nuevas antes de una revisión humana, aprovechando su tamaño reducido para ejecutarse en CPU o GPU consumer.
- Componente de extracción de características en sistemas de búsqueda visual: el backbone DINOv2 small puede emplearse para generar embeddings de imagen y alimentar índices de similitud, aunque el modelo publicado está especializado en las 37 clases de pets.
- Benchmark base para comparar técnicas de ajuste fino: al fijar datos, hiperparámetros y semilla, sirve como línea base reproducible frente a variantes como LoRA o cambios en la cabeza de clasificación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Valor | Dataset / split |
|---|---|---|
| Accuracy | 0,9349 | `timm/oxford-iiit-pet`, test |
| Macro F1 | 0,9338 | `timm/oxford-iiit-pet`, test |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 22 M de parámetros en fp32 el peso ocupa aproximadamente 88 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti (1,2 minutos para 10 épocas).
- Cabe en GPU consumer: sí, por tamaño (22 M de parámetros) es apto para GPUs consumer e incluso CPU.
- Opciones de despliegue: `transformers` (pipeline de image-classification) y endpoints de Hugging Face (`endpoints_compatible`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_4-pets` | 22.085.029 | imagen 224 px | accuracy 0,9349; macro F1 0,9338 (test) | apache-2.0 | Hugging Face (33 descargas, 0 likes) |
| `facebook/dinov2-small` | no disponible en la ficha | imagen 224 px | no disponible (backbone sin cabeza de clasificación) | no disponible en la ficha | Hugging Face |
| Otras ejecuciones de la serie (semillas 0–4) | mismas que el modelo | imagen 224 px | no disponible en la información proporcionada | apache-2.0 (según la serie) | Hugging Face (no se listan enlaces) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa más allá de la del propio modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse solo con `timm/oxford-iiit-pet`, el modelo está sesgado hacia las 37 clases de ese dataset y no reconocerá otras especies o razas fuera de ellas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de clasificación errónea forzada cuando la imagen no pertenece a ninguna de las 37 clases.
- Limitaciones de contexto o idioma: el modelo es puramente visual; no procesa texto ni tiene capacidades multilingües.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial; se debe conservar el aviso de licencia.
- Caveats para producción: los resultados de benchmark están marcados como no verificados (`verified: false`) y proceden del propio autor; no hubo selección de modelo (se publica el de la última época); la reproducibilidad bit a bit depende de la GPU, el stack de software y la revisión del kernel GELU; el modelo está pensado para investigación en multiplicidad predictiva, no como clasificador de producción validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_4-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo
