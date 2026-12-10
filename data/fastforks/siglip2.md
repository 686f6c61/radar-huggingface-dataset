# fastforks/siglip2

## Resumen

SigLIP 2 (fastforks) es una ficha de integración para los image towers de la familia SigLIP 2 publicada por Google (Tschannen et al., 2025). El repositorio `fastforks/siglip2` no aloja pesos propios: actúa como tarjeta de modelo que referencia los checkpoints originales del autor en Hugging Face (organización `timm`) y verifica su integridad mediante SHA-256. Está pensado para extracción de características de imagen (image-feature-extraction) dentro del ecosistema de la librería `fastforks`.

La familia cubre cuatro escalas de Vision Transformer —ViT-B, ViT-L, So400m y ViT-g— con resolución fija y dos variantes de tamaño de parche (patch 14 o 16) según el checkpoint. Cada variante se identifica por su resolución nativa (224, 256, 378, 384 o 512 píxeles). El modelo produce tanto features densas por parche (`last_hidden_state`) como un vector pooled de imagen (`pooler_output`), además de estados ocultos intermedios.

Es relevante para desarrolladores que necesitan un backbone visual de referencia con licencia Apache-2.0 y uso comercial permitido, sin dependencia de pesos alojados en el propio repositorio. La arquitectura es un transformer de visión estándar con atención global y pooling por atención, y admite entrada de cualquier tamaño H x W mayor o igual a 1, redimensionada o rellenada internamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con pooling por atención; parches 14 o 16 según variante |
| Parámetros totales | No disponible (depende de la variante: B, L, So400m, g) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de cualquier H x W ≥ 1) |
| Tipos de cuantización | No disponible (fp16 probado en las mediciones de memoria) |
| Idiomas soportados | No disponible (modelo de imagen; datos WebLI multilingües en entrenamiento) |
| Licencia | Apache-2.0 (código y pesos de las variantes listadas) |
| Formato de pesos | safetensors (verificados por SHA-256; no alojados en este repo) |

## Arquitectura y entrenamiento

Los image towers son Vision Transformers con parches de tamaño 14 o 16 píxeles y atención global estándar. La salida combina features densas por parche con un embedding pooled obtenido mediante attention pooling, lo que permite usar el modelo tanto para tareas densas (detección, segmentación, correspondencia) como para retrieval o clasificación a nivel de imagen. La resolución nativa está codificada en el identificador de cada variante (por ejemplo, `siglip2-so400m14-224` o `siglip2-g16-384`).

Según la model card, el entrenamiento se realizó sobre pares imagen-texto WebLI (datos web multilingües de Google, no publicados), combinando una pérdida contrastiva sigmoide con objetivos adicionales de captioning, self-distillation y predicción enmascarada, tal como describe el paper de SigLIP 2. No se detalla el número de tokens ni la composición exacta del dataset. Los pesos originales provienen de `pytorch-image-models` (timm) en el commit `0df212b369a5`, y fastforks los descarga y valida contra los hashes SHA-256 registrados en `card.toml`.

## Capacidades

- Extracción de features de imagen a nivel de parche (`last_hidden_state`) y a nivel global (`pooler_output`).
- Exposición de estados ocultos intermedios (`hidden_states`) para análisis y fine-tuning.
- Procesamiento de imágenes de cualquier resolución H x W ≥ 1, con redimensionado o padding interno.
- Backends `portable` y `kernels` (kernels optimizados publicados en `fastforks/kernels`).
- Ejecución en CUDA con PyTorch en fp16.
- Uso como backbone para tareas posteriores de visión (clasificación, retrieval, segmentación, detección).
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües de texto.

## Casos de uso

- Búsqueda visual y retrieval imagen-imagen o imagen-texto: usar `pooler_output` como embedding global para indexar un catálogo de imágenes y recuperar las más similares mediante similitud coseno.
- Clasificación de imágenes por transferencia: congelar el backbone y entrenar una cabeza lineal sobre `pooler_output` para dominios específicos con pocos datos etiquetados.
- Segmentación semántica y detección: emplear `last_hidden_state` como mapa denso de features por parche y acoplar una cabeza de segmentación o detección ligera.
- Moderación de contenido visual: extraer embeddings de imágenes subidas por usuarios y compararlos contra un conjunto de referencia de contenido no permitido.
- Control de calidad industrial: comparar features de imágenes de producto con una plantilla de referencia para detectar defectos o desviaciones en líneas de inspección.
- Preprocesado para pipelines multimodales: usar el tower visual como encoder de imagen congelado en sistemas que combinen visión y texto, aprovechando la licencia Apache-2.0 para uso comercial.
- Análisis de imágenes de alta resolución: procesar fotografías de hasta 3000x4000 píxeles con consumo de memoria medido entre 1,7 y 4,7 GiB según variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente mediciones de velocidad y memoria sobre entradas sintéticas de 224x224, parcialmente truncadas en la información proporcionada, y pruebas de memoria en RTX 5060 Ti 16 GB con imágenes de 3000x4000.

## Requisitos de hardware

- VRAM estimada (fp16, entrada 3000x4000, RTX 5060 Ti 16 GB): `siglip2-b16-256` y `b16-512` unos 1,7 GiB asignados (1,9 reservados); `l16-256` y `l16-512` unos 2,5 GiB (2,8 reservados); `so400m16-256` y `so400m16-512` unos 2,8 GiB (3,1 reservados); `so400m14-224` y `so400m14-378` unos 3,2 GiB (3,4 reservados); `g16-256` y `g16-384` unos 4,7 GiB (4,9 reservados).
- GPU recomendadas: cualquier GPU con al menos 5 GiB de VRAM para las variantes giant en fp16; las variantes base caben en GPUs de gama media con 2 GiB o más.
- Cabe en GPU de consumo: sí, todas las variantes probadas caben en una RTX 5060 Ti de 16 GB; las variantes base y large caben en GPUs con 3-4 GiB.
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels`; pesos compatibles con `pytorch-image-models` (timm); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponible en la información proporcionada (la tabla de velocidad aparece truncada).

## Comparativa con modelos similares

| Modelo | Tipo | Variantes | Resolución de entrada | Licencia | Pesos alojados en el repo |
|---|---|---|---|---|---|
| SigLIP 2 (fastforks) | ViT con attention pooling | B, L, So400m, g | Cualquier H x W ≥ 1 | Apache-2.0 | No (referencia a timm) |
| CLIP (OpenAI) | ViT + text encoder | B, L | Fija (224, 336) | MIT (código), pesos con términos propios | No disponible en la información |
| EVA-CLIP | ViT + text encoder | Diversas | Fija | No disponible en la información | No disponible en la información |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con CLIP o EVA-CLIP en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo una tarjeta de modelo; la descarga y verificación de pesos depende de los enlaces a `timm` y de los hashes SHA-256.
- El modelo es exclusivamente visual (extracción de features); no genera texto, no soporta tool calling ni razonamiento multi-paso.
- No se documentan sesgos específicos, pero los datos de entrenamiento (WebLI) son datos web no publicados, con los sesgos habituales de ese tipo de corpus.
- Riesgo de degradación en dominios muy alejados de la distribución de entrenamiento (imágenes médicas, satelitales especializadas, etc.).
- La licencia Apache-2.0 figura para código y pesos de las variantes listadas, pero la model card advierte que las cadenas de licencia originales deben revisarse antes de cualquier uso; el paquete se describe como de uso de investigación.
- No hay información sobre cuantizaciones oficiales ni sobre rendimiento en otras precisiones distintas de fp16.
- El identificador de cada variante incluye la resolución nativa; usar una resolución muy distinta puede afectar a la calidad de las features.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/siglip2
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original (pytorch-image-models, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Pesos de autor (timm):
  - https://huggingface.co/timm/vit_base_patch16_siglip_256.v2_webli
  - https://huggingface.co/timm/vit_base_patch16_siglip_512.v2_webli
  - https://huggingface.co/timm/vit_large_patch16_siglip_256.v2_webli
  - https://huggingface.co/timm/vit_large_patch16_siglip_512.v2_webli
  - https://huggingface.co/timm/vit_so400m_patch14_siglip_224.v2_webli
  - https://huggingface.co/timm/vit_so400m_patch14_siglip_378.v2_webli
  - https://huggingface.co/timm/vit_so400m_patch16_siglip_256.v2_webli
  - https://huggingface.co/timm/vit_so400m_patch16_siglip_512.v2_webli
  - https://huggingface.co/timm/vit_giantopt_patch16_siglip_256.v2_webli
  - https://huggingface.co/timm/vit_giantopt_patch16_siglip_384.v2_webli
- Hashes completos (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/siglip2/card.toml
