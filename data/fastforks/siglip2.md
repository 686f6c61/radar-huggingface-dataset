# fastforks/siglip2

## Resumen

SigLIP 2 (fastforks) es una ficha de integración de las torres de imagen del modelo SigLIP 2, publicado originalmente por Google (Tschannen et al., 2025) y reempaquetado por fastforks para su uso como extractor de características de imagen. No contiene pesos propios: descarga los checkpoints oficiales alojados en repositorios de `timm` y verifica su integridad mediante SHA-256.

El repositorio expone diez variantes de encoder visual ViT (ViT-B, ViT-L, ViT-So400m y ViT-g) en resolución fija de 224, 256, 378, 384 o 512 píxeles, con parches de 14 o 16 píxeles. El modelo resuelve tareas de extracción de características de imagen: produce tanto características densas por parche (`last_hidden_state`) como una representación agregada de la imagen (`pooler_output`), con la resolución nativa indicada en el identificador de cada variante.

Su relevancia radica en que ofrece backbones de visión a los que se puede llamar con cualquier tamaño de entrada (H x W ≥ 1, redimensionado o con padding interno), con soporte para los backends `portable` y `kernels`, y bajo licencia Apache-2.0 en pesos y código, lo que facilita su adopción en pipelines de visión por computador en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parches de 14 o 16 px; variantes B, L, So400m y g (giantopt) |
| Parametros totales | No disponible de forma desglosada en la información proporcionada (familias ViT-B, ViT-L, ViT-So400m y ViT-g) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de cualquier H x W >= 1 (probado hasta 3000x4000 px) |
| Tipos de cuantizacion | No disponible (pruebas en fp16; pesos en safetensors) |
| Idiomas soportados | No disponible (modelo de visión; el entrenamiento declarado es WebLI multilingüe) |
| Licencia | Apache-2.0 (código y pesos de las variantes) |
| Formato de pesos | safetensors (descargados de los repositorios de `timm`; este repo no aloja pesos) |

## Arquitectura y entrenamiento

SigLIP 2 emplea torres de imagen basadas en Vision Transformer (ViT), con tamaños de parche de 14 o 16 píxeles y resoluciones nativas fijas por checkpoint (224, 256, 378, 384 y 512 px). Cada variante devuelve tres salidas: características densas por parche (`last_hidden_state`), una característica agregada de la imagen mediante attention pooling (`pooler_output`) y estados ocultos intermedios (`hidden_states`). La entrada es una imagen RGB, y el modelo admite redimensionado o padding interno para cualquier tamaño H x W mayor o igual que 1.

Según la información de la ficha, el entrenamiento se realizó sobre WebLI (pares imagen-texto multilingües de Google, no liberados) con pérdida contrastiva sigmoide, complementada con subtitulado (captioning), autodestilación y predicción enmascarada, tal como se describe en el artículo de SigLIP 2. El código original procede de `pytorch-image-models` (timm) en el commit `0df212b369a5`.

## Capacidades

- Extracción de características de imagen: características densas por parche y característica agregada de imagen (attention pooling).
- Soporte de resoluciones nativas múltiples por variante: 224, 256, 378, 384 y 512 px.
- Entradas de tamaño arbitrario (H x W ≥ 1) con redimensionado o padding interno.
- Backends `portable` y `kernels` para aceleración en CUDA.
- Ejecución en fp16 con consumo de memoria medido en GPU consumer (RTX 5060 Ti 16 GB).
- Verificación de integridad de pesos mediante SHA-256.
- No disponible: generación de texto, tool calling, capacidades de agentes o razonamiento multi-paso, ya que el modelo es exclusivamente un backbone de visión.

## Casos de uso

- Búsqueda de imágenes por similitud visual: usar `pooler_output` como embedding de imagen para construir un índice vectorial y recuperar imágenes visualmente cercanas a una consulta.
- Clasificación de imágenes con cabezas lineales congeladas: extraer características con `pooler_output` y entrenar un clasificador ligero sobre un dominio específico.
- Segmentación y detección con características densas: emplear `last_hidden_state` (mapa de parches) como backbone en arquitecturas que requieren representación espacial densa.
- Filtrado de contenido en pipelines de moderación: extraer embeddings de imagen para detectar duplicados, contenido NSFW o imágenes fuera de política mediante similitud con prototipos.
- Recuperación multimodal en productos: alinear productos con imágenes y texto usando las características del encoder visual para recomendadores y búsqueda en catálogos.
- Análisis de imágenes de alta resolución: procesar imágenes de hasta 3000x4000 px sin crop destructivo gracias al redimensionado/padding interno, útil en documentología o inspección industrial.
- Integración en pipelines de anotación automática: usar las características como entrada para modelos de captioning o VQA de segunda etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha proporciona, no obstante, mediciones de memoria en una RTX 5060 Ti de 16 GB con fp16 y backend `portable`, procesando imágenes de 3000x4000 px:

| Variante | Memoria pico asignada (GiB) | Memoria reservada (GiB) |
|---|---|---|
| `siglip2-b16-256` | 1,7 | 1,9 |
| `siglip2-b16-512` | 1,7 | 1,8 |
| `siglip2-l16-256` | 2,5 | 2,8 |
| `siglip2-l16-512` | 2,5 | 2,7 |
| `siglip2-so400m14-224` | 3,2 | 3,4 |
| `siglip2-so400m14-378` | 3,2 | 3,4 |
| `siglip2-so400m16-256` | 2,8 | 3,1 |
| `siglip2-so400m16-512` | 2,8 | 3,1 |
| `siglip2-g16-256` | 4,7 | 4,9 |
| `siglip2-g16-384` | 4,7 | 4,9 |

## Requisitos de hardware

- VRAM estimada por variante (fp16, imagen de 3000x4000 px): ViT-B entre 1,7 y 1,9 GiB; ViT-L entre 2,5 y 2,8 GiB; ViT-So400m entre 2,8 y 3,4 GiB; ViT-g entre 4,7 y 4,9 GiB.
- Caben en GPU consumer: todas las variantes probadas caben en una RTX 5060 Ti de 16 GB en fp16, incluidas las variantes ViT-g.
- GPU recomendadas: no se han publicado recomendaciones específicas; las pruebas se realizaron en RTX 5060 Ti 16 GB. Para lotes grandes, se puede estimar escalando la memoria por muestra indicada arriba.
- Opciones de despliegue: biblioteca `fastforks` (backends `portable` y `kernels`), con soporte CUDA y PyTorch. No se menciona integración con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un backbone de visión.
- Latencia y throughput: no disponibles más allá de las mediciones de memoria; la ficha incluye una tabla de tiempos de extracción a 224x224 que quedó truncada en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resoluciones | Licencia | Formatos |
|---|---|---|---|---|
| SigLIP 2 (fastforks) | ViT B/L/So400m/g, parches 14-16 | 224, 256, 378, 384, 512 | Apache-2.0 | safetensors (vía timm) |
| SigLIP original | ViT por confirmar | no disponible | no disponible | no disponible |
| CLIP (ViT) | ViT, parches 14/16 | 224 fijo | MIT (código) / no disponible para pesos | safetensors |
| DINOv2 | ViT S/B/L/g | 224, 518 | Apache-2.0 | safetensors |

No se han proporcionado datos de rendimiento para realizar una comparativa cuantitativa con estos modelos; las comparaciones de la tabla se limitan a características estructurales ampliamente conocidas.

## Limitaciones y advertencias

- Este repositorio es únicamente una ficha de modelo: no contiene pesos. Cualquier uso requiere descargar los checkpoints desde los repositorios de `timm` vinculados.
- La licencia del código original se registra como «research-use package»; se recomienda revisar los strings originales antes de usos distintos de la licencia Apache-2.0 declarada para pesos y código de la integración.
- Los datos de entrenamiento (WebLI) no se han publicado; no es posible auditar la composición del dataset ni sus sesgos.
- Al ser un modelo contrastivo entrenado sobre pares imagen-texto web, puede heredar sesgos presentes en esos datos (estereotipos, representación desigual de personas y culturas).
- No dispone de generación de texto ni de capacidades de diálogo; no debe usarse como modelo de lenguaje.
- Las resoluciones nativas están fijadas por checkpoint; el uso a resoluciones muy superiores puede degradar el rendimiento y aumentar el coste computacional.
- No hay información sobre cuantización cuantitativa (GGUF, int8, int4) ni benchmarks; la evaluación de rendimiento debe hacerse de forma propia antes de ponerlo en producción.
- El tiempo de latencia y el throughput no se han publicado en la información disponible.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/fastforks/siglip2
- Repositorio del código fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original (timm): https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
- Checkpoints originales de `timm` (10 repositorios `vit_*_siglip_*.v2_webli`), que aparecen listados en la model card: por ejemplo https://huggingface.co/timm/vit_base_patch16_siglip_256.v2_webli y https://huggingface.co/timm/vit_so400m_patch16_siglip_512.v2_webli
- Evidencia de licencia: https://huggingface.co/timm/vit_base_patch16_siglip_256.v2_webli/blob/ac4cc431026674dcac29e34a00d3bd2048390eb3/README.md
- Definición de variantes y hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/siglip2/card.toml
