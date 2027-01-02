# bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-04

## Resumen

`bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-04` es un checkpoint de extracción de características de imagen basado en la arquitectura NaFlexViT (SigLIP 2 NaFlex, variante base con patch 16) publicado por el usuario `bn22` en Hugging Face. Su particularidad es que los embeddings de 768 dimensiones que produce están alineados geométricamente con el espacio de embeddings pooled de `SmilingWolf/wd-eva02-large-tagger-v3` (dimensión oculta 1024), un modelo ampliamente usado en etiquetado de imágenes y ecosistemas WD (Danbooru).

La alineación se realiza sin reentrenamiento: el backbone `timm/naflexvit_base_patch16_siglip.v2_webli` permanece congelado y se aplica una alineación en forma cerrada (SVD, sin gradientes) mediante Procrustes alternado conjunto con una proyección isométrica 1024→768 del espacio EVA02. El resultado es un `state_dict` con exactamente las mismas claves y formas que el modelo original (sin capas nuevas), por lo que se carga con el one-liner habitual de `timm`.

Es relevante ahora porque permite reutilizar embeddings de un modelo SigLIP 2 NaFlex en pipelines que ya dependen del espacio de representación de WD-EVA02 (búsqueda por similitud, kNN, comparaciones cross-modelo) sin necesidad de rediseñar el sistema ni de ejecutar el modelo EVA02 completo. El repo pesa 0,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NaFlexViT (SigLIP 2 NaFlex, base, patch 16) |
| Parametros totales | 92.930.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada 384×384 px tras resize/crop) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto documentadas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con timm) |

Metadatos adicionales: librería `timm`, pipeline `image-feature-extraction`, dimensión de embedding de salida 768, tamaño del repo 0,4 GB, tags `region:us`.

## Arquitectura y entrenamiento

El backbone es `timm/naflexvit_base_patch16_siglip.v2_webli`, una variante NaFlexViT de SigLIP 2 en configuración base con patch size 16. El modelo original se entrenó como parte de la familia SigLIP 2 (visión-lenguaje, contrastivo), pero en este checkpoint el backbone está congelado y no se ha realizado fine-tuning; el único cambio respecto al checkpoint upstream es la alineación de los embeddings de salida.

La innovación técnica es la alineación en forma cerrada: se ajusta conjuntamente un mapa ortogonal y una proyección isométrica 1024→768 del espacio EVA02 mediante Procrustes alternado (referencias citadas en la model card: Schönemann 1966, Kabsch 1976, Grave et al. 2019, Moschella et al. ICLR 2023, Huh et al. ICML 2024). Los pesos del MLP residual de pooling se ponen a cero y el mapa ortogonal ajustado se pliega en los pesos existentes de `attn_pool.proj`. No se añaden capas ni módulos nuevos y el `state_dict` conserva las claves y formas originales (`num_classes=0`). Se advierte explícitamente de que anular el residuo del MLP de pooling modifica los embeddings respecto al checkpoint upstream `timm/naflexvit_base_patch16_siglip.v2_webli`. El mapa de proyección de EVA02 a 768 dimensiones se distribuye en `wd_eva02_projection.npz` (matriz `Z` de 1024×768 y vector `mu_y` de 768).

## Capacidades

- Extracción de características de imagen: genera embeddings pooled de forma (B, 768) a partir de lotes de imágenes.
- Alineación cross-modelo: los embeddings viven en un espacio comparable con los pooled embeddings de WD-EVA02-large (proyectados con `wd_eva02_projection.npz`), lo que habilita similitud coseno, kNN y recuperación entre modelos.
- Preprocesamiento definido: composición alfa sobre blanco, padding a cuadrado con blanco, resize bicúbico a 384², center-crop y normalización con media/desviación 0,5 en orden RGB (el orden BGR solo aplica a los modelos WD tagger, no a este).
- Integración directa con `timm`: carga mediante `timm.create_model("hf-hub:bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-04", pretrained=True)`.
- No se documentan capacidades de generación de texto, tool calling, agentes, multimodalidad conversacional ni thinking mode.

## Casos de uso

- Búsqueda por similitud de imágenes en producción: usar los embeddings de 768 dimensiones en índices vectoriales (FAISS, Qdrant, Milvus) para recuperación semántica; el modelo es adecuado porque sustituye a un backbone SigLIP 2 NaFlex sin alterar el formato de salida y con pesos compatibles con timm.
- Migración desde pipelines WD-EVA02: proyectos que ya almacenan embeddings EVA02 proyectados a 768 dimensiones pueden incorporar este modelo como alternativa más ligera manteniendo comparabilidad cross-modelo gracias a la alineación Procrustes.
- Moderación y clasificación de contenido visual: la evaluación held-out sobre `bn22/CLIP-UNSAFE-DS` (n=1024, ajuste en 819) muestra R@1 de 0,883 y med_rank 0 frente a la referencia EVA02 proyectada, lo que respalda su uso como extractor en pipelines de búsqueda de contenido sensible.
- Deduplicación y clustering de imágenes: la proximidad coseno en el espacio alineado permite agrupar imágenes casi idénticas o de temática común sin ejecutar EVA02-large.
- Sistemas de etiquetado asistido: al estar alineado con el espacio del tagger WD-EVA02, puede servir como extractor auxiliar para recuperar candidatos antes de aplicar el tagger completo, reduciendo coste de cómputo en ranking por vecinos.
- Investigación en representaciones visuales: comparación de espacios de embedding entre arquitecturas (NaFlexViT frente a EVA02) usando CKA y R@k documentados (CKA 0,738 en la evaluación held-out).

## Benchmarks y rendimiento

Evaluación held-out del autor de la model card sobre `bn22/CLIP-UNSAFE-DS` (n=1024, ajuste en 819):

| Método | cos_mean | cos_std | R@1 | R@5 | R@10 | med_rank | CKA | rel_agree |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| EVA02→PCA-768 + Procrustes sobre NAFLEX | 0,464 | 0,095 | 0,888 | 0,927 | 0,980 | 0 | 0,738 | 0,540 |
| Procrustes alternado conjunto (este modelo) | 0,465 | 0,094 | 0,883 | 0,927 | 0,980 | 0 | 0,738 | 0,540 |
| Ridge LS lineal (baseline) | 0,310 | 0,099 | 0,761 | 0,898 | 0,961 | 0 | 0,524 | 0,561 |
| EVA02→PCA-768, NAFLEX sin alinear (referencia) | 0,002 | 0,034 | 0,000 | 0,010 | 0,049 | 95 | 0,738 | 0,540 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet, COCO) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia por tamaño de pesos, el repo ocupa 0,4 GB en safetensors, por lo que en fp32 el modelo ronda ~0,37 GB de parámetros y en fp16/bf16 ~0,19 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU consumer: no disponible de forma explícita; por el tamaño de parámetros (92,9 M) cabría en cualquier GPU consumer con al menos ~1-2 GB de VRAM en inferencia, aunque el dato no está confirmado en la fuente.
- Opciones de despliegue: `timm` (carga directa desde Hugging Face hub); no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-04` (este) | 92.930.304 | 384² px tras resize/crop | R@1 0,883; CKA 0,738 (CLIP-UNSAFE-DS, n=1024) | Apache-2.0 | Hugging Face, vía timm |
| `timm/naflexvit_base_patch16_siglip.v2_webli` (backbone upstream) | No disponible en la fuente | No disponible | Espacio distinto (cos 0,002 frente a EVA02 proyectado) | No disponible en la fuente | timm / Hugging Face |
| `SmilingWolf/wd-eva02-large-tagger-v3` (referencia de alineación) | No disponible en la fuente | Dimensión pooled 1024 | Referencia en la tabla; usado como espacio objetivo | No disponible en la fuente | Hugging Face |

## Limitaciones y advertencias

- El residuo del MLP de pooling se ha anulado; los embeddings no son intercambiables con los del checkpoint upstream `timm/naflexvit_base_patch16_siglip.v2_webli` sin recalibrar.
- La evaluación se limita a un dataset (`bn22/CLIP-UNSAFE-DS`, 1024 muestras); no hay validación en otros dominios ni benchmarks estándar publicados.
- Requiere un preprocesamiento específico (composición alfa sobre blanco, padding a cuadrado con blanco, resize 384² bicúbico, center-crop, normalización 0,5, orden RGB); desviaciones degradan la comparabilidad.
- La alineación con EVA02 solo es válida si el lado EVA02 se proyecta con `wd_eva02_projection.npz`; comparar embeddings EVA02 en 1024 dimensiones con este modelo no es directamente posible.
- El modelo no genera texto ni etiquetas: es únicamente un extractor de características; los pipelines de etiquetado deben usar además un cabezal o el tagger WD completo.
- El repositorio no registra descargas ni likes y el autor no ofrece soporte documentado; el modelo no está validado en producción por terceros según la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-04
- Modelo de referencia de alineación: https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3
- Backbone upstream citado: `timm/naflexvit_base_patch16_siglip.v2_webli` (referencia por nombre en la model card; sin URL directa en la fuente)
- Dataset de calibración citado: `bn22/CLIP-UNSAFE-DS` (referencia por nombre en la model card; sin URL directa en la fuente)
- Repositorio del código del modelo: no disponible en la información proporcionada
- Papers y blogs adicionales: no disponibles en la información proporcionada
