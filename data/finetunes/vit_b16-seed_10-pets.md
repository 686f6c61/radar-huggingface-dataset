# finetunes/vit_b16-seed_10-pets

## Resumen

`finetunes/vit_b16-seed_10-pets` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos Oxford-IIIT Pet, con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` y parte de `google/vit-base-patch16-224-in21k`, un ViT preentrenado en ImageNet-21k con resolución de 224 px y parches de 16x16.

El modelo no busca ser un clasificador de mascotas de propósito general, sino una pieza de un estudio de multiplicidad predictiva: es una de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de afinado. El repositorio incluye los logits (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`) para cada ejemplo de test, lo que permite analizar la variabilidad entre semillas.

Con 85,8 millones de parámetros, licencia Apache 2.0 y un tamaño de repositorio de 0,3 GB, el modelo es ligero y fácil de desplegar. Su relevancia actual radica en su carácter reproducible y en servir como referencia para estudiar cómo la aleatoriedad del entrenamiento afecta a las predicciones en un problema de clasificación fino.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches 16x16, resolución 224 px |
| Parametros totales | 85.827.109 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estándar) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 con 85,8 millones de parámetros, inicializado desde `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y afinado por completo con una nueva cabeza de clasificación de 37 clases. La entrada es de 224 px; en entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal, y en evaluación resize a 256 y center crop.

El afinado se realizó sobre el split `train` de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), evaluando en `test`. Se entrenó 10 épocas con batch 32, AdamW con lr 3e-05, weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1.0 y autocast bf16. No hubo selección de modelo: se publica el modelo tras la última época. El entrenamiento tardó 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es un aspecto central: se fijó la semilla de afinado 10 (inicialización de la cabeza, aumentación, dropout y orden de datos), se activaron algoritmos deterministas y se documentan las versiones de todas las dependencias (`accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0, `transformers` 5.27.1) y el commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`). Se advierte de que `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo gradiente en float32 difiere de `torch.nn.functional.gelu` hasta aproximadamente 1e-6; la igualdad bit a bit solo se espera en la misma GPU y stack de software.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos del conjunto Oxford-IIIT Pet.
- Extracción de características visuales mediante el backbone ViT-B/16 (embeddings de la última capa lineal incluidas en el repositorio).
- Inferencia con `transformers` mediante el pipeline `image-classification`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo: es un clasificador de imágenes puro.
- Sin modo de pensamiento ni capacidades de audio o vídeo.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de identificación: el modelo distingue 37 clases de perros y gatos con una precisión del 92,91 % en test, suficiente para apps de reconocimiento de razas en fotos de usuarios.
- Estudio de multiplicidad predictiva: al ser una de 20 semillas con los mismos datos e hiperparámetros, permite comparar predicciones entre ejecuciones usando los logits almacenados en `eval_logits.npy`.
- Análisis de incertidumbre y calibración: las embeddings de la última capa (`eval_embeddings.npy`) permiten entrenar clasificadores alternativos o medir la separabilidad de clases sin reejecutar el modelo.
- Prototipado rápido de pipelines de visión: con 85,8 millones de parámetros y 0,3 GB de repositorio, se puede desplegar en una GPU consumer o incluso en CPU para pruebas.
- Benchmark de reproducibilidad en entornos de investigación: el repositorio documenta versiones exactas de dependencias y hardware, útil como referencia para validar stacks de entrenamiento deterministas.
- Filtrado o etiquetado automático de imágenes en conjuntos de datos de mascotas: el modelo puede preetiquetar imágenes nuevas con las 37 clases antes de una revisión humana.
- Docencia y experimentación con Vision Transformers: el código de entrenamiento completo, configuración y `uv.lock` están en `training/`, lo que facilita reproducir el afinado en un aula o laboratorio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `timm/oxford-iiit-pet` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9291 |
| Macro F1 | 0.9278 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8 M de parámetros) y menos de 0,2 GB en fp16/bf16, más el espacio de activaciones para imágenes de 224x224 (del orden de decenas de MB por lote pequeño).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia cabe en GPUs muy modestas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), endpoints de Hugging Face (`endpoints_compatible`), y exportación a ONNX o TorchScript mediante herramientas estándar; no se documentan integraciones específicas con vLLM, llama.cpp u Ollama (no aplicables a un ViT).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo de 10 épocas tardó 2,0 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_10-pets` | 85,8 M | Imagen 224x224 | Accuracy 0.9291, macro F1 0.9278 (test) | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 85,8 M | Imagen 224x224 | No disponible (preentrenado en ImageNet-21k, sin cabeza de 37 clases) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/vit_b16-seed_*-pets` | 85,8 M | Imagen 224x224 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (20 ejecuciones, semillas 0-19) |

No se dispone de datos de benchmarks de otros clasificadores de Oxford-IIIT Pet en la información proporcionada para una comparación numérica adicional.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente con Oxford-IIIT Pet; su comportamiento fuera de ese dominio (otras especies, razas no incluidas, imágenes de baja calidad) no está caracterizado.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar con alta confianza una clase incorrecta en imágenes fuera de distribución; no se documentan umbrales de confianza.
- Limitaciones de contexto o idioma: la entrada es una imagen de 224x224; no hay soporte multilingüe ni de texto. Las etiquetas de clase no se detallan en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: los resultados de benchmarks están marcados como no verificados; la reproducibilidad bit a bit depende del kernel GELU del Hub (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`) y del mismo stack de GPU; con `USE_HUB_KERNELS=0` los resultados pueden diferir ligeramente. El modelo se publicó tras la última época sin selección de modelo, por lo que no hay garantía de que sea el mejor checkpoint de la ejecución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_10-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: incluido en el repositorio del modelo, carpeta `training/` (no se proporciona URL directa en la información disponible)
