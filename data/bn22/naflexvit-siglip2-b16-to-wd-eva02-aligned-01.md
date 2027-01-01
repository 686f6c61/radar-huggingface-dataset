# bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-01

## Resumen

`naflexvit-siglip2-b16-to-wd-eva02-aligned-01` es un modelo de extracción de características de imagen publicado por el usuario bn22 en Hugging Face. Se trata del backbone NatFlex ViT-Base de SigLIP 2 (`timm/naflexvit_base_patch16_siglip.v2_webli`), de 92,9 millones de parámetros, cuyas embeddings han sido alineadas de forma cerrada con el espacio de embeddings del tagger WD-EVA02-large v3 de SmilingWolf.

La propuesta es poco habitual: no se ha hecho fine-tuning ni se han añadido capas o módulos nuevos. El state dict conserva exactamente las claves y formas del modelo original (`num_classes=0`) y la alineación se ha "horneado" en los pesos existentes: se anulan los pesos residuales del MLP de pooling y se pliega una proyección ortogonal en `attn_pool.proj`, ajustada mediante Procrustes alternante junto con una proyección isométrica de 1024 a 768 dimensiones del espacio EVA02.

El resultado es un modelo que devuelve embeddings de 768 dimensiones cuya geometría es comparable (coseno y kNN) con los embeddings proyectados de WD-EVA02-large, sin necesidad de reentrenar. Es relevante para pipelines de tagging, búsqueda o deduplicación de imágenes que quieran sustituir un backbone de mayor coste por un ViT-Base manteniendo un espacio de representación compartido. Se carga con el one-liner estándar de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NatFlex ViT-Base (patch 16), backbone SigLIP 2 webli con attention pooling |
| Parametros totales | 92.930.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 384x384 px tras transform de evaluación) |
| Tipos de cuantizacion | no especificados por el autor; admite las cuantizaciones estándar de timm/PyTorch (fp16, bf16, int8 según runtime) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo NatFlex (resolución/patch flexible), concretamente el backbone `timm/naflexvit_base_patch16_siglip.v2_webli` de SigLIP 2, con 92,9 millones de parámetros y pooling por atención (`attn_pool`) que devuelve un vector de 768 dimensiones. El backbone se mantiene congelado.

El entrenamiento del backbone no es obra del autor; procede del checkpoint SigLIP 2 publicado por el equipo de timm. La contribución del autor es un procedimiento de alineación sin gradientes: se ajusta de forma conjunta una proyección ortogonal del espacio de pooling de NatFlex hacia el espacio de WD-EVA02-large v3 (dimensión 1024) y una proyección isométrica de 1024 a 768 dimensiones de EVA02, mediante Procrustes alternante. La proyección ortogonal se pliega en los pesos existentes de `attn_pool.proj` y se ponen a cero los pesos residuales del MLP de pooling. El autor advierte de que anular ese residual cambia las embeddings respecto al checkpoint original `timm/naflexvit_base_patch16_siglip.v2_webli`.

La evaluación held-out se realizó con el conjunto de calibración `bn22/hc-ds` (n=1024, ajustado sobre 819). Se comparan cuatro métodos; el método "joint alternating Procrustes" obtiene cos_mean 0,439, cos_std 0,103, R@1 0,937, R@5 0,985, R@10 0,995, med_rank 0 y CKA 0,62, frente a la referencia NAFLEX raw (cos_mean 0, R@1 0,01, med_rank 109). El baseline de regresión ridge obtiene cos_mean 0,311 y R@1 0,649.

Referencias metodológicas citadas por el autor: Schönemann 1966, Kabsch 1976, Grave et al. 2019, Moschella et al. (ICLR 2023) y Huh et al. (ICML 2024).

## Capacidades

- Extracción de embeddings de imagen (pipeline `image-feature-extraction`), devuelve vectores de 768 dimensiones con pooling por atención.
- Alineación geométrica de sus embeddings con el espacio proyectado de WD-EVA02-large v3, lo que permite comparaciones cross-model (coseno y kNN) significativas.
- Procesamiento de imágenes RGB con preprocesado específico: composición sobre blanco de canal alfa, padding cuadrado en blanco, resize 384x384 bicúbico, center-crop y normalización mean/std 0,5.
- Carga directa con timm (`timm.create_model("hf-hub:...", pretrained=True)`), sin módulos ni pesos adicionales.
- No dispone de cabezal de clasificación ni de generación de texto; su uso es como extractor de características.
- Soporte de tool calling, agentes, modo thinking, visión generativa o audio: no disponible (no aplica a este tipo de modelo).

## Casos de uso

- Búsqueda de imágenes por similitud: las embeddings de 768 dimensiones se indexan y se consultan por coseno o kNN; al estar alineadas con WD-EVA02-large, se pueden mezclar resultados con un índice construido con ese tagger sin reentrenar.
- Deduplicación y detección de imágenes casi idénticas: la métrica de ranking obtenida en la evaluación (R@1 0,937, R@5 0,985, R@10 0,995) la hace adecuada para umbralizar pares near-duplicate.
- Migración de coste en pipelines de tagging: sustituir un backbone EVA02-large (1024-d) por este ViT-Base congelado de 92,9 M de parámetros, proyectando las embeddings antiguas con `wd_eva02_projection.npz` para mantener comparabilidad.
- Clasificación mediante prototipos o few-shot: construir centroides de clase en el espacio alineado y clasificar por distancia coseno sin entrenar cabezal.
- Filtrado de conjuntos de datos de imágenes: agrupar clusters temáticos con kNN sobre las embeddings para detectar duplicados o imágenes fuera de distribución antes de anotar.
- Sistemas de recomendación visual o detección de contenido: usar la similitud entre embeddings como señal de vecindad para recuperar imágenes relacionadas en un catálogo.

## Benchmarks y rendimiento

Evaluación held-out del autor (calibración `bn22/hc-ds`, n=1024, ajuste sobre 819):

| Metodo | cos_mean | cos_std | R@1 | R@5 | R@10 | med_rank | cka | rel_agree |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| EVA02→PCA-768 + Procrustes sobre NAFLEX | 0,438 | 0,103 | 0,937 | 0,985 | 0,995 | 0 | 0,62 | 0,475 |
| joint alternating Procrustes (este modelo) | 0,439 | 0,103 | 0,937 | 0,985 | 0,995 | 0 | 0,62 | 0,475 |
| ridge LS linear (baseline) | 0,311 | 0,137 | 0,649 | 0,868 | 0,898 | 0 | 0,489 | 0,52 |
| EVA02→PCA-768, NAFLEX raw (referencia) | 0 | 0,036 | 0,01 | 0,034 | 0,054 | 109 | 0,62 | 0,475 |

Nota: la métrica `rel_agree` de este modelo (0,475) es inferior a la del baseline ridge (0,52), un extremo que el autor no discute. No hay benchmarks estándar (ImageNet, etc.) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,4 GB en safetensors (92,9 M de parámetros en fp32 ≈ 0,37 GB); en fp16/bf16 se reduce a unos 0,19 GB de pesos, más activaciones para un lote de 384x384 (del orden de 1-2 GB con lote moderado).
- GPU recomendadas: cabe holgadamente en cualquier GPU consumer (RTX 3060 8 GB en adelante), así como en T4, L4, A10, A100 y H100 para lotes grandes.
- Cabe en consumer GPU: sí, en todas las GPU actuales con al menos 4 GB de VRAM.
- Opciones de despliegue: `timm` + PyTorch; exportación a ONNX y ejecución con ONNX Runtime o TensorRT; también puede ejecutarse con TorchScript. No hay GGUF publicado ni instrucciones de llama.cpp/Ollama; `transformers` no es la librería declarada (`library_name: timm`). vLLM/TGI no están orientados a este tipo de modelo y no se mencionan.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naflexvit-siglip2-b16-to-wd-eva02-aligned-01` | 92,9 M | 768 (alineado a EVA02) | 384 px | Apache 2.0 | HF (timm), 0 descargas, 0 likes |
| `timm/naflexvit_base_patch16_siglip.v2_webli` (upstream) | 92,9 M | 768 (sin alinear) | 384 px | no disponible en la información | timm / HF |
| `SmilingWolf/wd-eva02-large-tagger-v3` | no disponible | 1024 | no disponible | no disponible | HF |

Diferencia clave frente al upstream: este modelo anula el residual del MLP de pooling y pliega la proyección de alineación, por lo que sus embeddings no son intercambiables con las del checkpoint original; la referencia `wd_eva02_projection.npz` permite proyectar las de EVA02-large a 768 dimensiones para comparar.

## Limitaciones y advertencias

- El modelo no ha sido entrenado ni ajustado por el autor; la alineación se evalúa con un conjunto de calibración de 1024 muestras y el ajuste se hace sobre 819, por lo que la generalización a otros dominios de imagen no está garantizada.
- El embedding resultante ya no coincide con el original de `timm/naflexvit_base_patch16_siglip.v2_webli`: si se sustituye el checkpoint en un pipeline existente, las embeddings cambiarán.
- La alineación con WD-EVA02-large tiene una similitud coseno media de 0,439 con desviación de 0,103 y CKA de 0,62, lejos de una correspondencia exacta; no cabe esperar equivalencia entre las respuestas de ambos modelos.
- `rel_agree` (0,475) es inferior al del baseline ridge (0,52), lo que sugiere desacuerdos relativos en algunas muestras pese a mejor ranking global.
- el preprocesado es sensible: requiere composición sobre blanco de canal alfa, padding cuadrado en blanco, resize bicúbico a 384x384, center-crop y normalización mean/std 0,5, además de orden de canales RGB (no BGR). Saltarse este proceso degrada la alineación.
- No se declaran idiomas ni aplicaciones fuera de visión; no es un modelo multimodal ni tiene generación de texto.
- Licencia Apache 2.0 permite uso comercial, con la obligación de mantener avisos y atribuciones de la licencia.
- La ficha no documenta sesgos conocidos, riesgos de alucinación (no aplica a un extractor), ni comportamiento en dominios fuera de la web de SigLIP; todo ello queda como no disponible.
- La ficha no documenta benchmarks estándar de visión ni un esquema de cuantización verificado.

## Enlaces

- Hugging Face: https://huggingface.co/bn22/naflexvit-siglip2-b16-to-wd-eva02-aligned-01
- Backbone upstream: https://huggingface.co/timm/naflexvit_base_patch16_siglip.v2_webli
- Modelo de referencia del espacio de embeddings: https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3
- Conjunto de calibración citado: bn22/hc-ds (no se ha facilitado URL directa; disponible en el espacio del autor bn22)
- Referencias metodológicas citadas: Schönemann 1966, Kabsch 1976, Grave et al. 2019, Moschella et al. ICLR 2023, Huh et al. ICML 2024
