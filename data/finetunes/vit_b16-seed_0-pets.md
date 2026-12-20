# finetunes/vit_b16-seed_0-pets

## Resumen

`vit_b16-seed_0-pets` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), que contiene 37 clases de razas de perros y gatos. Parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k` y se ha ajustado por completo (full fine-tune) con una nueva cabeza de clasificación de 37 salidas.

El modelo forma parte de una serie de cinco ejecuciones (seeds 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de afinado. Su propósito declarado es el estudio de la multiplicidad predictiva (predictive multiplicity), es decir, medir cuánto varían las predicciones entre modelos entrenados con idéntica configuración pero distinta aleatoriedad. El repositorio incluye además `eval_logits.npy` con los logits de cada ejemplo del split de test en orden del dataset, lo que facilita análisis de calibración, varianza y comparación entre semillas.

Con 85,8 millones de parámetros y una entrada de 224 px, es un modelo ligero y rápido de inferir, orientado a experimentación reproducible más que a despliegue de producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, entrada 224x224 |
| Parametros totales | 85.827.109 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estándar: divide la imagen de 224x224 en parches de 16x16 (196 tokens), aplica proyecciones lineales y una pila de bloques transformer con atención multi-cabeza. Se parte de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`), preentrenado en ImageNet-21k, y se sustituye la cabeza de clasificación por una nueva de 37 clases correspondientes a las razas de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`).

El ajuste fino es completo (todos los pesos se actualizan) durante 10 épocas, con batch 32, AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. El preprocesamiento usa RandomResizedCrop con escala [0.5, 1.0] y flip horizontal en entrenamiento, y resize 256 con center crop en evaluación. No hay selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, usando Python 3.13.18, torch 2.16.0, transformers 5.27.1, datasets 5.2.0 y accelerate 1.16.0. Se habilitaron algoritmos deterministas y se documenta el commit del repositorio de entrenamiento (`8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`) junto con el `uv.lock` para reproducibilidad.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Extracción de logits por clase (se distribuye `eval_logits.npy` con los logits del split de test en orden del dataset).
- Inferencia mediante `transformers.pipeline("image-classification")` y compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No incluye modo de pensamiento, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de consumo: el modelo devuelve la distribución sobre 37 razas con una precisión del 92,94 % en el split de test, suficiente para sugerir la raza en apps de fotos de mascotas con una única pasada de inferencia ligera.
- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con seeds 0–4 y los logits de test, permite medir desacuerdos entre modelos idénticos salvo por la semilla, útil en investigación sobre incertidumbre y estabilidad de clasificadores.
- Selección y comparación de checkpoints en pipelines de experimentación: el entrenamiento completo en 2 minutos sobre una GPU consumer permite iterar rápido y usar este modelo como baseline reproducible frente a otras arquitecturas o hiperparámetros.
- Filtrado previo en conjuntos de imágenes de animales: como clasificador rápido (85,8 M de parámetros, 224 px) puede etiquetar automáticamente lotes de fotos para tareas de curación de datos o anotación asistida antes de un etiquetado humano.
- Evaluación de calibración y umbrales: los logits exportados permiten ajustar umbrales de confianza y estudiar curvas de fiabilidad sin volver a ejecutar el modelo, algo útil para decidir cuándo derivar una imagen a revisión manual.
- Docencia y demostración de fine-tuning de ViT: la model card documenta hiperparámetros, versiones de librerías, hardware y commit exacto, lo que lo convierte en un ejemplo reproducible para enseñar el flujo completo de ajuste de un Vision Transformer con `transformers`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | timm/oxford-iiit-pet, test | 0,9294 |
| Macro F1 | timm/oxford-iiit-pet, test | 0,9279 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 350 MB en fp32 (85,8 M de parámetros) más el overhead de activaciones para lotes pequeños; en bf16/fp16 baja aproximadamente a la mitad. El tamaño del repositorio es de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre es suficiente; el propio autor entrenó el modelo en una NVIDIA GeForce RTX 5070 Ti, y una RTX 4090, A100 o H100 lo ejecutan con holgura.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, endpoints de Hugging Face (tag `endpoints_compatible`), y exportación a ONNX o TorchScript mediante herramientas estándar de `transformers` (no documentada en la model card).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el dato de entrenamiento (2,0 minutos para 10 épocas sobre RTX 5070 Ti) sugiere una inferencia muy rápida, pero no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_0-pets | 85,8 M | imagen 224x224 | Accuracy 0,9294; macro F1 0,9279 (test) | apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | ~86 M | imagen 224x224 | no disponible (checkpoint base preentrenado en ImageNet-21k, sin cabeza de 37 clases) | apache-2.0 | Hugging Face |
| Otras ejecuciones de la serie (seeds 1–4) | 85,8 M | imagen 224x224 | no disponible en la información proporcionada | apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de terceros en la información proporcionada para comparar con modelos como DeiT o ConvNeXt afinados en Oxford-IIIT Pet.

## Limitaciones y advertencias

- Ámbito muy restringido: solo clasifica las 37 clases de Oxford-IIIT Pet; cualquier imagen fuera de ese dominio (otras especies, objetos, escenas) recibirá una etiqueta forzada entre esas 37 clases.
- Riesgo de alucinación de etiquetas: al ser un clasificador cerrado, siempre asigna una clase con cierta confianza, aunque la imagen no corresponda a ninguna; conviene aplicar umbrales de confianza.
- Sesgos del dataset: las predicciones heredan los sesgos de composición de Oxford-IIIT Pet (distribución de razas, condiciones de fotografía, posibles sesgos de género o entorno en las imágenes de origen); no se documenta ningún análisis de sesgo.
- Sin selección de modelo: se publica el checkpoint de la última época, por lo que no hay garantía de que sea el mejor punto de la curva de validación.
- Reproducibilidad limitada al stack exacto: la igualdad bit a bit solo se espera con la misma GPU y versiones de software documentadas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no se ofrece ninguna garantía sobre el rendimiento en dominios distintos al de entrenamiento.
- Sin soporte multilingüe ni de texto: no debe emplearse en tareas de NLP ni como modelo multimodal generativo.
- Métricas no verificadas: los valores de accuracy y macro F1 proceden del autor y figuran con `verified: false` en el `model-index`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_0-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
