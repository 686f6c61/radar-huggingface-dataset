# gatheluck/dinov3-7b-action40-probes

## Resumen

DINOv3-7B Action40 Probes es un conjunto de cabezas de clasificación (probes) lineales entrenadas sobre el modelo base facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7.000 millones de parámetros desarrollado por Meta AI dentro de la familia DINOv3. El autor del repositorio es el usuario gatheluck, que publica estas sondas como parte de un conjunto de líneas base (vision-model-baselines) para tareas de clasificación de imágenes. El repositorio no contiene un modelo generativo ni un modelo de lenguaje, sino pesos de clasificación que se acoplan a las representaciones congeladas del backbone DINOv3.

El problema que resuelve es la evaluación rápida de la calidad de las representaciones aprendidas por DINOv3 en una tarea concreta de clasificación de acciones (40 clases, de ahí el sufijo "action40"), sin necesidad de reentrenar el backbone completo. Este tipo de probes son habituales en la literatura de representación visual autosupervisada para medir la transferibilidad de los features. Es relevante ahora porque DINOv3 se ha consolidado como referencia en visión autosupervisada y la comunidad necesita líneas base reproducibles para comparar.

La información disponible es limitada: el repositorio está vacío (0.0 GB), tiene acceso restringido (gated) y no se publican resultados de benchmarks, licencia detallada ni composición del dataset de las 40 clases. Los datos que siguen se derivan de la model card, los tags de Hugging Face y las características conocidas del modelo base DINOv3 ViT-7B/16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con backbone DINOv3 ViT-7B/16 y cabezas lineales de clasificación (probes) |
| Parametros totales | Aproximadamente 7.000 millones en el backbone (ViT-7B); las cabezas de clasificación son lineales y de tamaño despreciable |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); resolución de entrada 16x16 patches, tamaño nativo 256x256 en el backbone |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | DINOv3 (licencia específica de Meta, etiquetada como "other" en Hugging Face); acceso restringido (gated) |
| Formato de pesos | No disponible (repositorio de 0.0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento

El backbone es el DINOv3 ViT-7B/16 preentrenado por Meta AI sobre el dataset LVD-1689M (1.689 millones de imágenes) mediante destilación de representaciones autosupervisada. DINOv3 emplea un esquema de autoaprendizaje con teacher-student, pérdida de destilación tipo DINO y regularización por centrado y sharpening, junto con un mecanismo de "Gram anchoring" que estabiliza las representaciones densas a lo largo del entrenamiento. El patch size es 16x16 y el backbone produce embeddings de 4.096 dimensiones por token.

Las probes aquí publicadas son cabezas de clasificación lineales (o multicapa, no especificado) entrenadas sobre las representaciones congeladas del backbone para una tarea de 40 clases de acciones. No hay información pública sobre el dataset concreto empleado, el número de imágenes, la estrategia de congelación o los hiperparámetros de entrenamiento. El autor las enmarca como "vision-model-baselines", es decir, como referencia para comparar la calidad de features de distintos modelos de visión sobre la misma tarea.

## Capacidades

- Clasificación de imágenes en 40 clases de acciones (según el nombre del repositorio).
- Extracción de representaciones visuales de propósito general mediante el backbone DINOv3 subyacente.
- Transferencia de features: las probes permiten evaluar la calidad de las representaciones de DINOv3 sin reentrenar el backbone.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Evaluación de representaciones visuales: usar las probes como línea base para medir cuánta información semántica capturan los features de DINOv3 ViT-7B en una tarea de 40 clases, comparando con otros backbones.
- Benchmarking de modelos de visión: integrar estas cabezas en un pipeline de evaluación que compare DINOv3 con alternativas (CLIP, SigLIP, ViT-MAE) sobre el mismo conjunto de acciones.
- Prototipado de clasificación de acciones: desplegar el backbone congelado más la probe para clasificar imágenes en las 40 categorías sin necesidad de entrenamiento adicional.
- Investigación en aprendizaje autosupervisado: analizar la linealidad de las representaciones de DINOv3, es decir, cuánto de la tarea se resuelve con una sonda lineal sobre features congelados.
- Filtrado y etiquetado de datasets: usar la clasificación para preetiquetar imágenes de acciones en un corpus mayor y reducir el coste de anotación manual.
- Extracción de embeddings para búsqueda visual: emplear el backbone DINOv3 para indexar imágenes y recuperar por similitud, usando las probes solo como validación de la calidad del espacio latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ViT-7B en precisión FP16 requiere aproximadamente 14 GB solo para los pesos, más activaciones; en FP32, unos 28 GB. Las probes lineales añaden un coste despreciable.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con batch pequeño; en RTX 3090 (24 GB) también, con margen ajustado. En GPUs de 16 GB o menos requeriría cuantización o descarga parcial de capas.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers (si el backbone está soportado), ONNX Runtime o TensorRT para optimización. No se dispone de versión GGUF ni de soporte en llama.cpp/Ollama (no aplica a visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-action40-probes | ~7B (backbone) | 256x256, patch 16 | Clasificación 40 clases | DINOv3 (other) | Gated |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | 256x256, patch 16 | Backbone visual general | DINOv3 (other) | Público |
| CLIP ViT-L/14 | ~428M | 224x224, patch 14 | Visión-lenguaje | MIT | Público |
| SigLIP ViT-SO400M | ~877M | 384x384, patch 14 | Visión-lenguaje | Apache 2.0 | Público |

La comparación es aproximada: las probes de acción no son directamente comparables con backbones generales, ya que solo tienen sentido sobre la tarea concreta de 40 clases. No se dispone de métricas de precisión para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio está vacío (0.0 GB) en el momento de la consulta, por lo que los pesos pueden no estar disponibles o no haberse subido todavía.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face y disponer de token de acceso.
- Licencia DINOv3 con términos específicos de Meta; es imprescindible revisar las restricciones de uso comercial antes de desplegar en producción.
- No se documenta el dataset de las 40 clases, el número de imágenes ni el procedimiento de entrenamiento, lo que impide reproducir los resultados.
- Riesgo de sobreajuste a la tarea concreta: las probes solo clasifican las 40 clases para las que fueron entrenadas y no generalizan a otras categorías.
- No hay información sobre sesgos del dataset de acciones; es probable que hereden sesgos de género, etnia o contexto de las imágenes de entrenamiento.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento ni tareas multimodales.
- Alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-action40-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Paper DINOv3 (Meta AI): no disponible en la información proporcionada
- Repositorio oficial DINOv3: no disponible en la información proporcionada
- Demo o Space: no disponible en la información proporcionada
