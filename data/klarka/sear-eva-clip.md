# Klarka/SEAR-EVA-CLIP

## Resumen

SEAR-EVA-CLIP es un codificador de regiones (region encoder) desarrollado por Klarka Janouskova y colaboradores (VRG Prague) dentro del proyecto SEAR-VLM: Semantic Embedding for Any Region Learned with Structured MLLM Annotations. Resuelve el problema de la clasificación de regiones de imagen en vocabulario abierto (open-vocabulary region recognition): codifica una imagen una sola vez y agrupa (pooling) los tokens de patch cacheados sobre una máscara o caja de consulta para producir un embedding que se compara directamente con embeddings de texto.

El modelo se construye como un adaptador sobre el backbone congelado EVA02-CLIP-B/16 a 224 px (timm/eva02_base_patch16_clip_224.merged2b_s8b_b131k). Solo se entrenan 7,49 millones de parámetros (26 tensores) correspondientes a la cabeza de pooling, el último bloque de visión, la normalización final, la cabeza de proyección y la escala de logits; el resto del tower de visión y todo el tower de texto permanecen congelados.

Es relevante porque ofrece un enfoque ligero y eficiente para reconocimiento de regiones sin necesidad de reentrenar el backbone completo, con una licencia MIT permisiva y un flujo de evaluación reproducible sobre el benchmark LVIS. El repositorio pesa 0,0 GB porque solo contiene los pesos aprendidos, no el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (EVA02-CLIP-B/16) con cabeza de pooling entrenable; adaptador sobre backbone congelado |
| Parámetros totales | 7,49 M entrenables (26 tensores en `sear_weights.safetensors`); el backbone base no está incluido en el repo |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada 224 px) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo visión-lenguaje; el tower de texto es el de EVA-CLIP) |
| Licencia | MIT (pesos aprendidos); el modelo base tiene su propia licencia (EVA-CLIP, BAAI-Vision) |
| Formato de pesos | safetensors (`sear_weights.safetensors`), más `config.yaml` y `sear_release.json` |

## Arquitectura y entrenamiento

SEAR-EVA-CLIP parte de EVA02-CLIP-B/16 a 224 px como backbone congelado. La innovación consiste en un mecanismo de region pooling: la imagen se codifica una vez y los tokens de patch cacheados se agrupan sobre una máscara booleana o una caja (x1, y1, x2, y2 en píxeles) para generar un embedding de región. Ese embedding se compara con embeddings de texto para realizar clasificación zero-shot en vocabulario abierto. Solo se entrena la cabeza de pooling (último bloque de visión, normalización final, cabeza de proyección) y la escala de logits; el resto queda congelado.

El entrenamiento se realizó sobre el dataset STRAP (vrg-prague/STRAP) con anotaciones estructuradas de región-texto, usando la receta `conf/finetune/aaai_s1_qwen_eva02_hn.yaml`. El checkpoint liberado es el seleccionado sobre el conjunto de desarrollo, en el paso de entrenamiento 18.207. El repositorio incluye huellas (fingerprints) de los pesos base congelados para verificar su integridad al construir el modelo. No se dispone de información sobre el número total de tokens de entrenamiento, composición detallada del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Codificación de imágenes una sola vez con pooling de tokens de patch sobre máscaras o cajas para obtener embeddings de región.
- Clasificación de regiones en vocabulario abierto mediante comparación de embeddings de región con embeddings de texto (zero-shot image classification a nivel de región).
- Soporte de consultas por caja delimitadora (`encode_boxes`) y por máscara booleana (`encode_masks`).
- Reconocimiento de regiones denso (dense region recognition) evaluado sobre LVIS.
- Integración con el framework sear-vlm mediante `SEAR.from_pretrained`.
- No se dispone de información sobre tool calling, capacidades de agente, razonamiento multi-paso ni modo thinking.
- Capacidades multilingües: no disponibles (dependen del tower de texto de EVA-CLIP).

## Casos de uso

- Reconocimiento de regiones en vocabulario abierto: dado un conjunto de cajas o máscaras sobre una imagen, el modelo genera embeddings de región que se comparan con descripciones textuales arbitrarias para etiquetar cada región sin reentrenamiento.
- Anotación asistida de datasets: en pipelines de etiquetado, el modelo puede proponer etiquetas de clase para regiones candidatas generadas por un detector, acelerando la revisión humana.
- Búsqueda visual a nivel de objeto: indexar embeddings de región de una base de imágenes y recuperar regiones que coincidan con una consulta textual, útil en catálogos de producto o archivos fotográficos.
- Segmentación guiada por texto: combinar las máscaras de un segmentador con el region encoder para asignar etiquetas semánticas abiertas a cada máscara en tareas de análisis de escenas.
- Evaluación de modelos de visión-lenguaje: servir como componente de referencia para comparar enfoques de reconocimiento de regiones sobre LVIS u otros benchmarks densos.
- Sistemas de inspección visual industrial: codificar una imagen una vez y consultar múltiples regiones con descripciones textuales de defectos o componentes, aprovechando el coste reducido del pooling sobre tokens cacheados.
- Investigación en adaptadores eficientes: el modelo es un ejemplo reproducible de adaptación con solo 7,49 M de parámetros entrenables sobre un backbone congelado, útil como base para experimentos de fine-tuning ligero.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| LVIS v1 val (subconjunto de 5.000 imágenes, 1.203 clases, GT masks, readout region_pool) | Micro top-1 region recognition | 33,36 |

El checkpoint completo de entrenamiento obtiene 33,36 bajo las mismas condiciones. No se han publicado en la información disponible resultados adicionales de benchmarks ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un backbone EVA02-CLIP-B/16 a 224 px con solo 7,49 M de parámetros entrenables, el consumo vendrá dominado por el backbone base descargado de timm, no por los pesos del adaptador.
- GPU recomendadas: no disponibles en la información proporcionada. El ejemplo de uso indica `device="cuda"`, por lo que se asume ejecución en GPU NVIDIA.
- Cabe en GPU consumer: no disponible de forma explícita; el tamaño del backbone B/16 a 224 px es compatible con GPUs consumer, pero no se confirma en la documentación.
- Opciones de despliegue: el modelo se carga mediante la librería `sear-vlm` desde un checkout del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información disponible. El modelo pertenece a la categoría de codificadores de región open-vocabulary basados en CLIP; como referencia estructural, su backbone es EVA02-CLIP-B/16, pero no se dispone de cifras comparativas publicadas en esta ficha.

| Modelo | Parámetros entrenables | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| SEAR-EVA-CLIP | 7,49 M (adaptador) | 224 px | MIT (pesos aprendidos) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no incluye el modelo base: es necesario descargar `timm/eva02_base_patch16_clip_224.merged2b_s8b_b131k` de su fuente upstream, y su licencia propia aplica además de la MIT de los pesos aprendidos.
- El modelo requiere la librería `sear-vlm` y un checkout del repositorio de GitHub para su uso; no es un modelo autónomo cargable con transformers estándar.
- Solo se entrena la cabeza de pooling; el rendimiento depende fuertemente de la calidad y dominio del backbone EVA-CLIP congelado.
- El resultado de LVIS (33,36 micro top-1) es moderado y se ha medido con máscaras ground truth y un readout concreto (`region_pool`); el rendimiento en condiciones reales con máscaras o cajas imperfectas puede ser inferior.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura lingüística ni comportamiento fuera del dominio de entrenamiento (STRAP).
- El modelo tiene 10 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se dispone de información sobre cuantización ni sobre requisitos de hardware verificados en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Klarka/SEAR-EVA-CLIP
- Paper (arXiv): https://arxiv.org/abs/2612.35003
- Código: https://github.com/klarajanouskova/SEAR-VLM
- Página del proyecto: https://klarajanouskova.github.io/SEAR-VLM/
- Dataset STRAP: https://huggingface.co/datasets/vrg-prague/STRAP
- Modelo base: https://huggingface.co/timm/eva02_base_patch16_clip_224.merged2b_s8b_b131k
- Receta de entrenamiento: https://github.com/klarajanouskova/SEAR-VLM/blob/main/conf/finetune/aaai_s1_qwen_eva02_hn.yaml
