# Aanuoluwapo65/vit-base-oxford-iiit-pets

## Resumen

vit-base-oxford-iiit-pets es un modelo de clasificación de imágenes obtenido mediante fine-tuning de google/vit-base-patch16-224 sobre el conjunto de datos Oxford-IIIT Pets (pcuenq/oxford-pets). Lo desarrolla el usuario Aanuoluwapo65 y se publica bajo licencia Apache 2.0. El problema que resuelve es acotado y específico: clasificar imágenes de mascotas en las 37 razas de perros y gatos que componen el dataset Oxford-IIIT Pets.

Arquitectura Vision Transformer (ViT) de tipo base, con parches de 16x16 y resolución de entrada de 224x224 píxeles, heredada íntegramente del checkpoint original de Google. El modelo cuenta con 85.827.109 parámetros totales y un tamaño de repositorio de 1,7 GB en formato safetensors. No es un modelo generativo ni multimodal: es un clasificador de imagen pura, por lo que no admite prompts de texto ni tool calling.

Su relevancia es fundamentalmente práctica y docente: sirve como ejemplo canónico de fine-tuning de ViT con Hugging Face Trainer y como baseline ligero para tareas de clasificación de razas de animales. La model card declara una accuracy de 0,9364 en el conjunto de evaluación, aunque el bloque model-index no incluye resultados formales registrados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224) |
| Parámetros totales | 85.827.109 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible (compatible con cuantización estándar de PyTorch/safetensors, no documentada por el autor) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-Base estándar: transformer de 12 capas con atención multi-cabeza, embedding de parches de 16x16 píxeles, dimensión oculta de 768 y 12 cabezas de atención, sobre el que se sustituye la cabeza de clasificación original de ImageNet (1000 clases) por una nueva de 37 clases correspondientes a las razas de Oxford-IIIT Pets. La entrada se redimensiona a 224x224 y se normaliza con las estadísticas de ImageNet.

El entrenamiento se realizó con Hugging Face Trainer durante 5 épocas, con learning rate 3e-4, scheduler lineal, batch de entrenamiento de 16, batch de evaluación de 8, semilla 42 y el optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-8). No se documenta el número de tokens ni la composición exacta del dataset más allá de la referencia a pcuenq/oxford-pets, ni se menciona RLHF, DPO ni ninguna innovación técnica adicional. Las versiones de framework declaradas son Transformers 5.22.1, PyTorch 2.14.1+cpu, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de imágenes de mascotas en 37 clases (razas de perro y gato del dataset Oxford-IIIT Pets).
- Salida de logits por clase mediante pipeline image-classification de Transformers.
- Inferencia sobre imágenes RGB redimensionadas a 224x224.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.
- No es un modelo de propósito general: su utilidad queda restringida al dominio de razas de mascotas.

## Casos de uso

- Clasificación automática de razas en aplicaciones de adopción: el modelo etiqueta fotos subidas por refugios o usuarios para categorizar animales por raza, agilizando la búsqueda y los filtros en portales de adopción.
- Moderación y organización de galerías fotográficas: permite etiquetar y agrupar automáticamente grandes volúmenes de imágenes de mascotas por raza, facilitando la búsqueda y la gestión de bibliotecas.
- Baseline en investigación y docencia: sirve como referencia reproducible para comparar estrategias de fine-tuning de ViT (learning rates, épocas, aumentación de datos) en tareas de clasificación fina.
- Prototipado rápido de pipelines de visión: al ser un checkpoint pequeño (85,8 M de parámetros) y con licencia permisiva, es adecuado para validar extremo a extremo un pipeline de clasificación antes de invertir en modelos mayores.
- Verificación en aplicaciones veterinarias o de seguros: como clasificador auxiliar para categorizar la especie y raza declarada en formularios, con revisión humana posterior dada la precisión limitada fuera del dominio del dataset.
- Filtrado previo en datasets de imágenes: permite separar imágenes de perros y gatos del resto de contenido en procesos de curación de datos, usando la confianza de la predicción como criterio.

## Benchmarks y rendimiento

El bloque model-index de la model card no contiene resultados formales registrados. El autor declara en el texto de la model card las siguientes métricas sobre el conjunto de evaluación:

| Métrica | Valor |
|---|---|
| Loss (evaluación final) | 0,1860 |
| Accuracy (evaluación final) | 0,9364 |

Evolución durante el entrenamiento según la model card:

| Época | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1 | 370 | 0,4041 | 0,2898 | 0,9337 |
| 2 | 740 | 0,2140 | 0,2185 | 0,9418 |
| 3 | 1110 | 0,1638 | 0,1922 | 0,9432 |
| 4 | 1480 | 0,1554 | 0,1851 | 0,9459 |
| 5 | 1850 | 0,1277 | 0,1837 | 0,9486 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 350 MB para los pesos (85,8 M de parámetros), más activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16: aproximadamente 175 MB de pesos, con requisitos de memoria aún menores.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer sin problema, incluidas tarjetas de gama baja y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: pipeline image-classification de Transformers, TorchServe, ONNX Runtime tras exportación, o servicios gestionados de Hugging Face Inference Endpoints (el modelo está marcado como endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit-base-oxford-iiit-pets | 85,8 M | Imagen 224x224 | Accuracy 0,9364 (evaluación declarada) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224 | 85,8 M | Imagen 224x224 | Preentrenado en ImageNet-21k/1k; no específico de razas | Apache 2.0 | Hugging Face |
| ResNet-50 (ImageNet) | ~25,6 M | Imagen 224x224 | No específico de razas de mascotas | BSD-3 / Apache según implementación | Amplia disponibilidad |
| Otros fine-tunes de ViT sobre Oxford-IIIT Pets | ~85,8 M | Imagen 224x224 | Variable según autor; no disponible para comparación directa | Variable | Hugging Face |

La comparación con alternativas específicas para Oxford-IIIT Pets no está disponible con datos verificables en la información proporcionada. Frente al checkpoint base de Google, la diferencia clave es la cabeza de clasificación de 37 clases y el ajuste al dominio; frente a CNN clásicas como ResNet-50, el ViT ofrece mayor capacidad representacional a costa de más parámetros y de requerir fine-tuning para tareas específicas.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica las 37 razas de Oxford-IIIT Pets; cualquier imagen fuera de ese conjunto (otras especies, razas no incluidas, escenas complejas) producirá predicciones sin sentido con alta confianza.
- Riesgo de alucinación en sentido clasificatorio: el modelo siempre asigna una de las 37 clases, sin opción de "desconocido", por lo que puede forzar etiquetas erróneas en imágenes ambiguas.
- Sesgos del dataset: Oxford-IIIT Pets tiene un número de imágenes por raza limitado y desbalanceado, además de sesgos de iluminación, fondo y composición que el modelo hereda.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed") en descripción, usos previstos y datos de entrenamiento; no hay documentación sobre composición del dataset ni evaluación externa.
- No se documentan limitaciones de idioma porque el modelo no procesa texto; las etiquetas de salida están en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el rendimiento en el dominio concreto antes de producción.
- El bloque model-index no registra resultados, por lo que las métricas declaradas en el texto no están verificadas de forma independiente.
- No apto para diagnóstico veterinario ni para decisiones que requieran precisión taxonómica fina sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aanuoluwapo65/vit-base-oxford-iiit-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- Dataset de entrenamiento: https://huggingface.co/datasets/pcuenq/oxford-pets
- Paper de ViT (An Image is Worth 16x16 Words): https://arxiv.org/abs/2010.11929
- Documentación de Transformers para clasificación de imágenes: https://huggingface.co/docs/transformers/tasks/image_classification
