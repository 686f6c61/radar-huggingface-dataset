# fastforks/dinov2-vitb14-reg-fp16

## Resumen

DINOv2 ViT-B/14 con registros (reg4) es un modelo de visión auto-supervisado desarrollado por Meta AI Research (Facebook AI Research) que produce representaciones visuales densas de propósito general, sin necesidad de ajuste fino supervisado. Esta ficha concreta, `fastforks/dinov2-vitb14-reg-fp16`, es una conversión a float16 del checkpoint original `dinov2_vitb14_reg4_pretrain.pth` publicada por el proyecto fastforks, sin reentrenamiento: se trata exclusivamente de una cuantización de precisión de los pesos.

El modelo es un Vision Transformer (ViT) con parches de 14x14 píxeles, tamaño base (B) y 4 tokens de registro añadidos, entrenado con el objetivo DINO (auto-destilación) más iBOT (enmascaramiento de parches) sobre el dataset LVD-142M. No es un modelo generativo de texto ni un modelo de lenguaje: es un extractor de características visuales usado como backbone en tareas de clasificación, segmentación, detección y recuperación de imágenes.

La relevancia de esta variante reside en el ahorro de memoria: el archivo safetensors ocupa 175,6 MB frente a los 346,4 MB del original float32, manteniendo la fidelidad numérica verificada por el autor de la conversión (salida idéntica bit a bit respecto al original en modo portable y kernels sobre CUDA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/14) con 4 tokens de registro |
| Parametros totales | no disponible (el archivo pesa 175,6 MB en fp16; el original 346,4 MB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | float16 (los tensores de normalización, embeddings y matrices sensibles permanecen en float32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (plano, float16/float32 mixto) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer base con patch size 14, es decir, divide la imagen en parches de 14x14 píxeles que se proyectan linealmente y se procesan con atención multi-cabeza. La variante "reg" incorpora 4 tokens de registro que se concatenan a la secuencia de parches para estabilizar el mapa de atención y eliminar artefactos de alta norma en las representaciones, una mejora introducida en la revisión de DINOv2 publicada en 2023.

El entrenamiento original combina los objetivos auto-supervisados DINO (destilación entre vistas aumentadas de la misma imagen) e iBOT (predicción de parches enmascarados), sobre el dataset curado LVD-142M. No hay información en la model card sobre número exacto de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO (no aplica a un modelo de visión). Esta conversión concreta no reentrena nada: aplica redondeo float16 a 51 de los 176 tensores flotantes y conserva en float32 las estadísticas de normalización, embeddings de posición/token, tensores 0-d/1-d y matrices donde float16 introduciría error relativo superior a 1e-3 o desbordamiento (|x| > 65504).

## Capacidades

- Extracción de características visuales densas y globales (CLS token y parches) para imágenes.
- Representaciones de propósito general útiles sin ajuste fino supervisado (linear probing, k-NN).
- Segmentación semántica densa a partir de los mapas de atención y features por parche.
- Detección de objetos y segmentación de instancias como backbone.
- Recuperación de imágenes por similitud (image retrieval) mediante embeddings.
- Estimación de profundidad monocular (con cabezas lineales entrenadas encima).
- Clasificación de imágenes con cabezas ligeras.
- No soporta tool calling, agentes, texto ni generación: es exclusivamente un encoder visual.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: usar los embeddings globales del token CLS como índice vectorial para similitud coseno en un motor de búsqueda de producto o catálogo.
- Segmentación semántica en pipelines de visión: extraer features por parche y entrenar una cabeza lineal para segmentar clases (carreteras, vegetación, edificios) en imágenes aéreas o de satélite.
- Preprocesado de datasets de imagen para clustering: agrupar millones de imágenes por similitud de embedding para deduplicación o curación de datos de entrenamiento.
- Backbone en sistemas de detección: conectar el encoder a una cabeza tipo DETR o similar para detección de objetos en tiempo real moderado.
- Estimación de profundidad monocular: congelar el backbone y entrenar una cabeza de regresión de profundidad para robótica o conducción asistida.
- Control de calidad industrial: clasificación de defectos en imágenes de fabricación usando linear probing sobre las features congeladas, con coste de entrenamiento mínimo.
- Moderación de contenido visual: clasificación de imágenes por categorías con cabezas ligeras sobre el encoder congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificación de fidelidad de la conversión float16 frente al original float32 sobre CUDA (RTX 5060 Ti, torch 2.14.1+cu130):

| Modo | Error medio / máximo (este archivo) | Error medio / máximo (original) | Salida vs original | Resultado |
|---|---|---|---|---|
| portable | 0,004199 / 0,01495 (límite 0,025 / 0,12) | 0,004199 / 0,01495 | idéntica | PASS |
| kernels | 0,01032 / 0,03738 (límite 0,025 / 0,12) | 0,01032 / 0,03738 | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada: el archivo pesa 175,6 MB; en inferencia con activaciones para lotes pequeños, menos de 1 GB en fp16.
- GPU recomendadas: cualquier GPU con soporte CUDA y fp16; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: el formato es safetensors plano con nombres de clave del autor original; se carga con `load_state_dict` en PyTorch (el `state_dict` castea los tensores fp16 al dtype del modelo). No está pensado para vLLM, llama.cpp ni Ollama (no es un modelo de lenguaje). El runner propio es fastforks.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| dinov2-vitb14-reg-fp16 (este) | ViT-B/14, 175,6 MB fp16 | imagen, parches 14x14 | apache-2.0 | Hugging Face, safetensors |
| DINOv2 ViT-B/14 reg4 original | ViT-B/14, 346,4 MB fp32 | imagen, parches 14x14 | apache-2.0 | dl.fbaipublicfiles.com, torch pickle |
| DINOv2 ViT-L/14 reg4 | ViT-L/14, mayor | imagen, parches 14x14 | apache-2.0 | Meta AI |
| CLIP ViT-B/32 | ViT-B/32 + encoder texto | imagen + texto | MIT (según variante) | OpenAI |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo extrae representaciones visuales.
- La conversión float16 puede introducir diferencias numéricas mínimas en GPUs sin soporte completo de fp16 o en operaciones acumuladas; el autor verifica identidad bit a bit solo en el runner fastforks sobre CUDA.
- Los tensores sensibles (normalización, embeddings, matrices con error relativo > 1e-3) permanecen en float32, por lo que el archivo no es fp16 puro y requiere un cargador que respete el dtype mixto.
- Riesgo de sesgo: heredado del dataset LVD-142M, con posibles sesgos geográficos y culturales en las representaciones; no documentado en la model card.
- No hay información sobre idiomas ni sobre rendimiento en dominios específicos (médico, satelital, etc.).
- La licencia Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales (Meta AI); la conversión es de los mantenedores de fastforks, que no están afiliados a Meta.
- El repo tiene 0 descargas y 0 likes: es una conversión reciente sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dinov2-vitb14-reg-fp16
- Checkpoint original: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_reg4_pretrain.pth
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Repositorio oficial DINOv2: https://github.com/facebookresearch/dinov2
- Licencia upstream: https://github.com/facebookresearch/dinov2/blob/HEAD/LICENSE
