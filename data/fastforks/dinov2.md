# fastforks/dinov2

## Resumen

DINOv2 es una familia de backbones ViT (Vision Transformer) entrenados de forma auto-supervisada por Meta AI (Oquab et al., 2023). El repositorio `fastforks/dinov2` no aloja pesos: es una model card de un paquete de inferencia (`fastforks`) que descarga los pesos originales desde los enlaces de Meta, verifica su SHA-256 y los expone mediante dos backends (`portable` y `kernels`). El pipeline declarado es `image-feature-extraction`: el modelo no genera texto ni responde a instrucciones, sino que produce caracteristicas densas por parche y una caracteristica global de imagen.

La relevancia practica de este repositorio es que estandariza el acceso a ocho variantes de DINOv2 (tamanos S, B, L y G, con y sin tokens de registro) bajo una API comun, con aceleracion mediante kernels propios y soporte para resoluciones de entrada arbitrarias. Segun la model card, la variante `dinov2-vitb14` procesa una imagen de 3000x4000 con 1,4 GiB de memoria pico en una RTX 5060 Ti de 16 GB, lo que la hace viable en hardware de consumo para tareas de extraccion de caracteristicas a alta resolucion.

Las variantes cubren desde 21 millones de parametros (ViT-S/14) hasta 1.100 millones (ViT-G/14), todas con parche de 14x14 y pesos bajo licencia Apache-2.0. El modelo es util como extractor congelado para clasificacion lineal, segmentacion semantica, recuperacion de imagenes, profundidad monocular o correspondencia densa, sin necesidad de reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parche 14x14, auto-supervisado (DINO + iBOT) |
| Parametros totales | ViT-S/14: 21 M; ViT-B/14: 86 M; ViT-L/14: 300 M; ViT-G/14: 1.100 M (aproximados, no confirmados en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de cualquier H x W >= 1 |
| Tipos de cuantizacion | fp32 y fp16 documentados en la model card; otras no disponibles |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos, segun README de facebookresearch/dinov2 en commit 7764ea0) |
| Formato de pesos | `.pth` (PyTorch) descargados desde dl.fbaipublicfiles.com; el repo no aloja pesos |
| Variantes | `dinov2-vits14`, `dinov2-vitb14`, `dinov2-vitl14`, `dinov2-vitg14` y sus equivalentes `-reg` (4 tokens de registro) |
| Salidas | `last_hidden_state`, `pooler_output`, `hidden_states` |
| Backends | `portable`, `kernels` |
| Tamano de parche | 14x14 |

## Arquitectura y entrenamiento

DINOv2 emplea un Vision Transformer estandar con parche de 14x14 y sin sesgo de posicion absoluta aprendido en el sentido clasico: usa embeddings de posicion interpolables que permiten procesar imagenes de cualquier resolucion. El entrenamiento es auto-supervisado, combinando el objetivo DINO (destilacion auto-supervisada entre vistas aumentadas) con iBOT (enmascaramiento de tokens) y regularizacion por centrado y sharpen. Las variantes `-reg` anaden cuatro tokens de registro que absorben artefactos de atencion de alta norma, un problema documentado en ViTs y que degrada la calidad de los mapas de caracteristicas densas.

El corpus de entrenamiento es LVD-142M: 142 millones de imagenes recuperadas de rastreos web por similitud con conjuntos curados (ImageNet-22k/1k train, Google Landmarks y conjuntos de grano fino), sin etiquetas. El dataset no se ha publicado. No se documenta en la model card el uso de RLHF, DPO ni ajuste por instrucciones, lo cual es coherente con un backbone de vision. La innovacion practica del paquete `fastforks` es el backend `kernels`, que acelera la inferencia entre 1,3x y 3,6x respecto al backend `portable` en entrada 224x224, y hasta 4,9x respecto al codigo original en el caso de `dinov2-vits14-reg`.

## Capacidades

- Extraccion de caracteristicas densas por parche (`last_hidden_state`) para tareas densas: segmentacion, profundidad, flujo optico.
- Extraccion de caracteristica global de imagen (`pooler_output`) para clasificacion, recuperacion y clustering.
- Soporte de resolucion arbitraria: cualquier H x W >= 1, con redimensionado o padding interno.
- Acceso a estados intermedios (`hidden_states`) para sondas lineales por capa.
- Variantes con tokens de registro (`-reg`) que mejoran la calidad de los mapas de atencion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking ni de etiquetas think.
- No procesa audio ni video de forma nativa (solo imagen RGB individual).

## Casos de uso

- Recuperacion de imagenes por similitud: usar `pooler_output` como embedding global e indexar en FAISS o Qdrant. La variante ViT-B/14 ofrece un equilibrio razonable entre calidad y coste, y el backend `kernels` reduce la latencia a 1,5 ms por imagen a 224x224.
- Segmentacion semantica con sonda lineal: congelar el backbone y entrenar una cabeza ligera sobre `last_hidden_state`. Las variantes `-reg` son preferibles porque sus mapas de atencion son mas limpios.
- Estimacion de profundidad monocular: el paper original demuestra que las caracteristicas de DINOv2 alimentan cabezas de profundidad con buen rendimiento sin ajuste del backbone.
- Clasificacion de imagenes con pocas etiquetas: entrenar una regresion logistica sobre `pooler_output` con cientos de ejemplos por clase, aprovechando la calidad de las representaciones auto-supervisadas.
- Deteccion de duplicados y near-duplicates en catalogos: extraer embeddings con ViT-S/14 (0,83 ms por imagen con `kernels`) y comparar por distancia coseno en lotes grandes.
- Correspondencia densa entre imagenes para odometria visual o SLAM: usar caracteristicas por parche de ViT-L/14 o ViT-G/14, que ofrecen mayor granularidad semantica a costa de mas memoria.
- Preprocesado para pipelines multimodales: generar caracteristicas de imagen que alimenten un LLM o un modelo de difusion, dada la compatibilidad con resoluciones altas (probado hasta 3000x4000).
- Analisis de imagenes medicas o satelitales de alta resolucion: la entrada arbitraria y el bajo consumo de memoria de ViT-S/14 y ViT-B/14 permiten procesar tiles grandes en GPU de consumo.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de calidad (ImageNet lineal, ADE20k, etc.). Si incluye mediciones de latencia y memoria en entrada sintetica 224x224, que se reproducen a continuacion.

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| `dinov2-vits14` | 3,30 | 4,40 | 2,95 | 0,827 | 4,0x | 79 / 98 |
| `dinov2-vits14-reg` | 4,11 | 5,59 | 2,98 | 0,832 | 4,9x | 80 / 98 |
| `dinov2-vitb14` | 6,90 | 4,50 | 2,92 | 1,50 | 3,0x | 205 / 226 |
| `dinov2-vitb14-reg` | 7,00 | 4,30 | 2,94 | 1,52 | 2,8x | 207 / 226 |
| `dinov2-vitl14` | 22,8 | 9,80 | 6,13 | 4,62 | 2,1x | 622 / 644 |
| `dinov2-vitl14-reg` | 22,5 | 10,7 | 6,38 | 4,60 | 2,3x | 624 / 646 |
| `dinov2-vitg14` | 86,4 | 33,9 | 18,9 | 12,8 | 2,7x | 2216 / 2230 |
| `dinov2-vitg14-reg` | 86,6 | 34,2 | 18,7 | 12,7 | 2,7x | 2217 / 2228 |

Memoria pico a 3000x4000 en RTX 5060 Ti 16 GB (fp16, backend portable): ViT-S/14 0,8 GiB asignados / 1,2 GiB reservados; ViT-B/14 1,4 / 2,2 GiB; ViT-L/14 2,2 / 3,1 GiB; ViT-G/14 4,8 / 5,9 GiB.

Tiempos de carga: ViT-S/14 0,07 s (portable) y 0,07 s (kernels); ViT-B/14 0,27 s y 0,19 s; ViT-L/14 2,30 s y 2,31 s; ViT-G/14 4,37 s y 2,22 s.

## Requisitos de hardware

- VRAM para inferencia a 224x224: ViT-S/14 ~80 MiB, ViT-B/14 ~205 MiB, ViT-L/14 ~620 MiB, ViT-G/14 ~2,2 GiB (backend portable, fp16).
- VRAM a 3000x4000: ViT-S/14 ~0,8 GiB, ViT-B/14 ~1,4 GiB, ViT-L/14 ~2,2 GiB, ViT-G/14 ~4,8 GiB (asignados; reservados hasta 5,9 GiB).
- GPU recomendadas: RTX 4090, RTX 5060 Ti 16 GB, A100, H100. ViT-S/14 y ViT-B/14 caben en cualquier GPU de consumo con 4 GB o mas; ViT-L/14 requiere 4-8 GB; ViT-G/14 requiere 8 GB o mas para resoluciones altas.
- Cabe en GPU de consumo: si, todas las variantes, con ViT-G/14 limitado a resoluciones moderadas en tarjetas de 8-12 GB.
- Opciones de despliegue: paquete `fastforks` (backends `portable` y `kernels`), PyTorch nativo, exportacion a ONNX y TensorRT (documentada en la model card), `torch.compile`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un backbone de vision.
- Latencia estimada a 224x224 con `kernels`: 0,83 ms (ViT-S/14), 1,50 ms (ViT-B/14), 4,62 ms (ViT-L/14), 12,8 ms (ViT-G/14). Throughput aproximado en una sola GPU: 1.200 img/s (ViT-S/14), 660 img/s (ViT-B/14), 216 img/s (ViT-L/14), 78 img/s (ViT-G/14), sin tener en cuenta el preprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv2 (este repo) | 21 M - 1.100 M | ViT auto-supervisado | Imagen H x W arbitraria | Apache-2.0 | Pesos en dl.fbaipublicfiles.com |
| CLIP ViT-L/14 (OpenAI) | ~428 M | ViT + texto, contraste | Imagen 224x224 (interpolable) | MIT (pesos) | Hugging Face |
| SigLIP ViT-L/16 (Google) | ~878 M | ViT + texto, sigmoide | Imagen 384x384 | Apache-2.0 | Hugging Face |
| DINOv2 original (facebookresearch) | 21 M - 1.100 M | ViT auto-supervisado | Imagen H x W arbitraria | Apache-2.0 | GitHub + dl.fbaipublicfiles.com |

No se dispone en la informacion proporcionada de resultados de benchmarks que permitan comparar la calidad de las representaciones frente a CLIP o SigLIP. La ventaja diferencial de DINOv2 es que no requiere texto para el entrenamiento y produce caracteristicas densas de alta calidad, mientras que CLIP y SigLIP estan optimizados para alineamiento imagen-texto.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de la disponibilidad de dl.fbaipublicfiles.com para descargarlos. Si los enlaces de Meta caen, el paquete no puede funcionar.
- La model card indica que el codigo original es un "research-use package" y que las cadenas de licencia deben revisarse antes de otros usos, pese a que la seccion License del README de Meta declara Apache-2.0 para codigo y pesos.
- No hay datos de benchmarks de calidad en la informacion disponible; no se puede afirmar el rendimiento en ImageNet, ADE20k o tareas densas sin verificacion externa.
- Riesgo de sesgo: el corpus LVD-142M se recupero de rastreos web, por lo que puede heredar sesgos de representacion geografica, demograficos y de dominio. La model card no documenta analisis de sesgo.
- El modelo no genera texto ni responde a instrucciones: cualquier uso que requiera descripcion o razonamiento linguistico necesita un modelo adicional.
- Limitacion de resolucion: aunque la entrada es arbitraria, resoluciones muy altas incrementan el coste cuadraticamente en atencion; la model card solo prueba hasta 3000x4000.
- Las variantes `-reg` requieren 4 tokens adicionales y pueden alterar ligeramente la dimensionalidad de las salidas; verificar la compatibilidad con cabezas entrenadas sobre variantes sin registro.
- No se documentan cuantizaciones int8 ni int4; el despliegue en GPUs con menos de 4 GB se limita a ViT-S/14 en fp16.
- La fecha de creacion del repo (2026-10-28) es posterior a la publicacion del paper; conviene verificar que los SHA-256 de los pesos coinciden con los archivos oficiales antes de usarlos en produccion.

## Enlaces

- Repositorio del paquete: https://huggingface.co/fastforks/dinov2
- Codigo del paquete: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original de DINOv2 (commit 7764ea0): https://github.com/facebookresearch/dinov2
- README original con seccion de licencia: https://github.com/facebookresearch/dinov2/blob/7764ea0/README.md
- Pesos ViT-S/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vits14/dinov2_vits14_pretrain.pth
- Pesos ViT-B/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_pretrain.pth
- Pesos ViT-L/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Pesos ViT-G/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitg14/dinov2_vitg14_pretrain.pth
- Hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/dinov2/card.toml
