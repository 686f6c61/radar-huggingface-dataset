# fastforks/perception-encoder

## Resumen

Perception Encoder es un conjunto de torres de imagen (image towers) basadas en Vision Transformer con RoPE 2D, publicadas por Meta en el paper de Bolya et al. (2025). Este repositorio, `fastforks/perception-encoder`, no aloja pesos: es una model card que actúa como envoltorio para descargar los pesos originales de `timm` desde Hugging Face, verificarlos contra un SHA-256 y ejecutarlos con la librería `fastforks`, que ofrece dos backends (`portable` y `kernels`).

El modelo resuelve dos tareas de extracción de características de imagen. La variante PE core produce embeddings contrastivos de imagen completa mediante attention pooling, mientras que PE spatial devuelve características densas por parche para tareas de detección y segmentación. Ambas variantes existen en cinco tamaños (tiny, small, base, large y gigantic) y diez variantes totales de pesos.

Es relevante porque proporciona un backbone multimodal de calidad publicada bajo licencia Apache-2.0 con uso comercial permitido en los pesos, y con soporte de entrada de tamaño arbitrario: cualquier H x W mayor o igual que 1, redimensionado o rellenado dentro del modelo. El repositorio ocupa el espacio de los modelos de visión de Meta que necesitan tanto representación global como características densas de alta resolución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con RoPE 2D (attention pooling en PE core; sin pooler aprendido en PE spatial) |
| Parametros totales | No disponible por variante; escalas tiny, small, base, large y gigantic |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de cualquier H x W mayor o igual que 1, redimensionada o rellenada internamente |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | Apache-2.0 para los pesos y el código; package de investigación, revisar restricciones antes de otros usos |
| Formato de pesos | safetensors (pesos en los repositorios `timm` enlazados) |

## Arquitectura y entrenamiento

Las torres de imagen son Vision Transformers con RoPE 2D, sin pooler aprendido en la variante spatial (allí `pooler_output` es la media de los token emparcados, como en timm). PE core genera un embedding contrastivo de imagen completa mediante attention pooling, mientras que PE spatial produce características densas por parche para detección y segmentación. Las salidas del modelo son `last_hidden_state`, `pooler_output` y `hidden_states`, con backends `portable` y `kernels`.

PE core se entrenó con miles de millones de pares imagen-texto web curados con el pipeline MetaCLIP, seguido de afinado con datos video-texto. PE spatial se obtuvo destilando PE core-G con alineación de características de máscaras de SAM 2 (según el paper de Perception Encoder). Los datos de entrenamiento no se han publicado.

## Capacidades

- Extracción de características densas por parche a cualquier resolución, sin límite de H x W.
- Embeddings globales de imagen para búsqueda y clasificación (PE core, attention pooling).
- Características para detección y segmentación (PE spatial, alineadas con máscaras de SAM 2).
- Soporte de entrada de imagen RGB única con reescalado o relleno interno.
- Compatible con `timm` y con la librería `fastforks`; backends `portable` y `kernels`.
- Salidas múltiples: `last_hidden_state`, `pooler_output` y `hidden_states`.

## Casos de uso

- Búsqueda de imágenes a escala: usar PE core para generar un embedding global por imagen y almacenarlo en un índice vectorial; el attention pooling y el entrenamiento contrastivo lo hacen adecuado para recuperación semántica.
- Detección de objetos como backbone: PE spatial devuelve características densas por parche, aptas para conectar una cabeza de detección sin rediseñar el preprocesado de entrada.
- Segmentación guiada por referencias: la alineación de PE spatial con características de máscaras de SAM 2 permite usarlo como extractor de características con una máscara de la referencia.
- Clasificación de imágenes de alta resolución: la entrada admite cualquier H x W, por lo que se puede alimentar directamente una imagen 3000 x 4000 en lugar de reducirla; documentado con uso de VRAM medido por variante.
- Extracción de características en pipelines de producción con `kernels`: el backend `kernels` permite usar kernels optimizados manteniendo la verificación SHA-256 de los pesos.
- Prototipado rápido con `portable`: el backend `portable` funciona sin kernels específicos; en una RTX 5060 Ti de 16 GB se alcanzan 3000 x 4000 con 0,8 GiB (tiny) y hasta 7,7 GiB (gigantic) pico asignado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (medido en RTX 5060 Ti 16 GB, portable, fp16, entrada hasta 3000 x 4000): pe-core-t16-384 0,8 GiB pico (1,1 reservado); pe-core-s16-384 y pe-spatial-s16-512 1,2 GiB; pe-core-b16-224 y pe-spatial-b16-512 2,0 GiB; pe-spatial-l14-448 3,4 GiB; pe-core-l14-336 3,5 GiB; pe-spatial-g14-448 5,6 GiB (hasta 1988 x 2880); pe-core-g14-448 7,7 GiB pico (10,2 reservado).
- Todas las variantes caben en una GPU de consumo de 16 GB (RTX 5060 Ti) en fp16 con entrada grande; las de gama alta necesitan más margen en resolución máxima.
- GPU recomendadas: cualquier NVIDIA con CUDA (El etiquetado incluye `cuda`); RTX 5060 Ti 16 GB y superiores funcionan. Para gigantic y resolución muy alta, se recomienda 24 GB o más.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), o directamente a través de `timm`/PyTorch (código original en `pytorch-image-models` en el commit `0df212b369a5`).
- Latencia y throughput: no disponibles más allá de las cifras de tiempo parciales incluidas en la model card (tabla de 224 x 224 truncada en la información recibida).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada flexible | Licencia pesos | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|
| Perception Encoder (este, 10 variantes) | ViT con RoPE 2D, core o spatial | Si, cualquier H x W | Apache-2.0 | Si, según la licencia registrada | Via `timm` + `fastforks` |
| Backbones ViT estándar en timm (referencia) | ViT con pos embeddings fijos | Normalmente resolución fija o limitada | Según cada repo | Variable | Hugging Face / timm |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una model card sin pesos: hay que descargar los safetensors desde los diez repositorios `timm` enlazados y verificar el SHA-256; si el hash no coincide con el registrado, los pesos podrían estar alterados.
- El package `fastforks` se autodeclara "research-use package"; revisar las cadenas de licencia originales antes de usos comerciales o de otro tipo.
- Los datos de entrenamiento no se han publicado: no es posible auditar sesgos de dataset ni composición.
- No hay información sobre idiomas ni sobre tareas de texto: es exclusivamente un codificador de imágenes.
- Riesgo de alucinación (en el sentido de características erróneas): no se han publicado tasas de error, benchmarks ni datos de robustez.
- PE spatial-G se ha probado solo hasta 1988 x 2880 (entrada; 5,6 GiB pico), no hasta 3000 x 4000 como el resto.
- Las variantes gigantic requieren 7,7–10,2 GiB de VRAM en entrada grande, lo que puede superar GPUs de consumo con memoria inferior.
- La model card original está truncada en la tabla de tiempos: no se pueden confirmar velocidades de referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/perception-encoder
- Código de la librería: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Código original (pytorch-image-models, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Hash completo en `card.toml`: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/perception_encoder/card.toml
- Pesos PE core: https://huggingface.co/timm/vit_pe_core_tiny_patch16_384.fb, https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb, https://huggingface.co/timm/vit_pe_core_base_patch16_224.fb, https://huggingface.co/timm/vit_pe_core_large_patch14_336.fb, https://huggingface.co/timm/vit_pe_core_gigantic_patch14_448.fb
- Pesos PE spatial: https://huggingface.co/timm/vit_pe_spatial_tiny_patch16_512.fb, https://huggingface.co/timm/vit_pe_spatial_small_patch16_512.fb, https://huggingface.co/timm/vit_pe_spatial_base_patch16_512.fb, https://huggingface.co/timm/vit_pe_spatial_large_patch14_448.fb, https://huggingface.co/timm/vit_pe_spatial_gigantic_patch14_448.fb
- Evidencia de licencia (ejemplo): https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb/blob/255fa76e26fdf8daa47e0d607da46b7051879045/README.md
