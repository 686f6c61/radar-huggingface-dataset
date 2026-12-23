# archive-index/models-small

## Resumen

`archive-index/models-small` es un repositorio que reúne cuatro modelos de extracción de características visuales (image embeddings) convertidos a precisión de 16 bits, orientados a búsqueda y comparación de imágenes. El repositorio no entrena modelos propios: empaqueta copias reducidas de cuatro encoders publicados por terceros (SigLIP 2, CLIP ViT-L/14 LAION-2B, DINOv2 ViT-B/14 y CSD ViT-L) en archivos safetensors individuales, listos para usar con `open_clip` y `timm`.

La relevancia práctica está en el ahorro de espacio y ancho de banda sin pérdida apreciable de calidad: los pesos pasan de 32 a 16 bits, reduciendo el tamaño del repositorio a 3,9 GB en total. El autor verificó con 800 imágenes que la similitud coseno mínima entre los vectores del original y los de la copia es de 0,9999 en los cuatro modelos.

No es un modelo generativo ni un LLM: no hay contexto de texto, ni parámetros de lenguaje, ni capacidades de razonamiento. Es una colección de encoders visuales para pipelines de búsqueda por similitud, clasificación zero-shot y recuperación multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cuatro encoders ViT independientes: SigLIP 2 ViT-SO400M/16, CLIP ViT-L/14, DINOv2 ViT-B/14 y CSD ViT-L/14 |
| Parámetros totales | No disponible de forma agregada; por archivo: SigLIP 2 (2,27 GB en fp16), CLIP ViT-L/14 (0,86 GB), DINOv2 ViT-B/14 (0,17 GB), CSD ViT-L (0,61 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión; resolución de entrada: 256 px en SigLIP 2, 224 px en CLIP y DINOv2) |
| Tipos de cuantización | Pesos en fp16 (16 bits) guardados en safetensors; sin cuantizaciones GGUF/INT8/INT4 publicadas |
| Idiomas soportados | No disponible (los encoders de texto asociados a SigLIP 2 y CLIP soportan inglés principalmente; el repositorio no documenta idiomas) |
| Licencia | Por archivo: Apache 2.0 (SigLIP 2 y DINOv2), MIT (CLIP LAION-2B), CC BY 4.0 (CSD) |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

Los cuatro modelos son Vision Transformers (ViT) preentrenados por terceros y únicamente convertidos a fp16 por el autor del repositorio, sin reentrenamiento ni fine-tuning adicional:

- **SigLIP 2 ViT-SO400M-16-256**: encoder de visión-lenguaje de Google con objetivo sigmoide de contraste, entrenado para alinear imágenes y texto. Se usa para búsqueda de imágenes mediante consultas en lenguaje natural.
- **CLIP ViT-L/14 LAION-2B**: encoder CLIP entrenado por OpenCLIP sobre LAION-2B, con torre de texto e imagen para similitud multimodal general.
- **DINOv2 ViT-B/14**: encoder auto-supervisado de Meta AI, especializado en representaciones de composición y forma, sin componente de texto.
- **CSD ViT-L**: encoder de estilo visual (Measuring Style Similarity in Diffusion Models) que combina un ViT-L/14 estilo OpenAI con una proyección lineal de 1024×768 para obtener un vector de estilo.

El único cambio técnico aplicado es la conversión de pesos fp32 a fp16 y, en CSD, la eliminación de todo lo que no sea el encoder de imagen y la proyección de estilo (renombrando las claves a `tower.*` y `style`). No se documentan datos de entrenamiento, número de tokens, ni procesos de RLHF/DPO, ya que el repositorio no entrena modelos.

## Capacidades

- Extracción de embeddings de imagen para búsqueda por similitud y recuperación visual.
- Búsqueda de imágenes mediante texto (SigLIP 2 y CLIP, que incluyen torre de texto).
- Comparación de similitud general entre imágenes (CLIP).
- Análisis de composición y forma (DINOv2).
- Medición de similitud de estilo visual (CSD).
- No soporta generación de texto, razonamiento, código, matemáticas ni tool calling.
- No dispone de modo de pensamiento ni capacidades de audio.
- Capacidades multilingües no documentadas; los encoders de texto asociados están orientados al inglés.

## Casos de uso

- **Búsqueda de imágenes por descripción textual**: usar SigLIP 2 o CLIP para indexar un catálogo de imágenes y recuperar las más relevantes a una consulta en lenguaje natural, gracias a sus torres de texto e imagen alineadas.
- **Deduplicación y clustering de imágenes**: generar embeddings con CLIP o DINOv2 y agrupar por similitud coseno para detectar duplicados o imágenes casi idénticas en grandes archivos.
- **Recuperación visual por similitud de estilo**: emplear CSD para encontrar imágenes con estilo artístico o fotográfico similar, útil en herramientas de inspiración creativa o control de estilo en pipelines de generación.
- **Búsqueda por composición y forma**: usar DINOv2 para recuperar imágenes con estructura o disposición espacial parecida, independientemente del contenido semántico.
- **Clasificación zero-shot de imágenes**: con SigLIP 2 o CLIP, comparar el embedding de una imagen contra descripciones textuales de categorías para etiquetar sin entrenamiento adicional.
- **Sistemas de recomendación visual**: indexar un catálogo de productos o contenidos y recomendar elementos similares a partir del embedding de la imagen consultada.
- **Filtrado y moderación de contenido visual**: agrupar imágenes por similitud para detectar contenido duplicado o fuera de política en plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la fidelidad de la conversión a fp16: con 800 fotografías y escaneos, la similitud coseno mínima entre los vectores del modelo original y los de la copia fue de 0,9999 en los cuatro modelos, evaluada únicamente en tareas de búsqueda de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia (fp16): SigLIP 2 ≈ 2,3 GB de pesos; CLIP ViT-L/14 ≈ 0,9 GB; DINOv2 ViT-B/14 ≈ 0,2 GB; CSD ≈ 0,6 GB. Con activaciones y batch, añadir entre 0,5 y 1 GB adicionales según resolución y tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para SigLIP 2; 2 GB para CLIP, DINOv2 y CSD. Funciona en RTX 3060, RTX 4090, A100, H100 y GPUs integradas de gama media.
- Cabe en GPU de consumo: sí, los cuatro modelos caben en GPUs de consumo con 4-6 GB de VRAM.
- Opciones de despliegue: `open_clip` (SigLIP 2, CLIP y CSD) y `timm` (DINOv2), con carga de pesos vía `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a encoders de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño (fp16) | Licencia | Uso principal |
|---|---|---|---|---|
| SigLIP 2 ViT-SO400M-16-256 (este repo) | ViT visión-lenguaje | 2,27 GB | Apache 2.0 | Búsqueda texto-imagen |
| CLIP ViT-L/14 LAION-2B (este repo) | ViT visión-lenguaje | 0,86 GB | MIT | Similitud general imagen-texto |
| DINOv2 ViT-B/14 (este repo) | ViT auto-supervisado | 0,17 GB | Apache 2.0 | Composición y forma |
| CSD ViT-L (este repo) | ViT + proyección | 0,61 GB | CC BY 4.0 | Similitud de estilo |
| Originales en fp32 | Mismos modelos | 4,54 / 1,71 / 0,35 / 2,44 GB | Ídem | Ídem, sin reducción |

La comparativa relevante es frente a los originales en fp32: las copias ocupan aproximadamente la mitad de espacio con una similitud coseno mínima de 0,9999. No se dispone de comparación con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los sesgos y limitaciones de los modelos originales se heredan íntegramente; el autor recomienda leer las páginas originales antes de usar.
- La página de CLIP LAION describe el modelo como resultado de investigación y excluye de su alcance usos desplegados, vigilancia y reconocimiento facial.
- El autor no ha evaluado nada más allá de la búsqueda de imágenes; el rendimiento en otras tareas no está verificado.
- Las licencias son por archivo y distintas entre sí (Apache 2.0, MIT, CC BY 4.0); es necesario revisar `LICENSE.md` antes de uso comercial.
- Los modelos no fueron creados, revisados ni avalados por el repositorio; las citas deben referirse a los papers originales.
- No hay información sobre idiomas soportados ni sobre sesgos específicos más allá de los de los modelos originales.
- Los pesos están en fp16; para aplicaciones que requieran precisión fp32 habrá que recargarlos en 32 bits, como hizo el autor en su validación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/archive-index/models-small
- SigLIP 2 (paper): https://arxiv.org/abs/2502.14786
- SigLIP 2 (código): https://github.com/google-research/big_vision
- SigLIP 2 ViT-SO400M-16-256 (modelo original): https://huggingface.co/timm/ViT-SO400M-16-SigLIP2-256
- CLIP (paper original): https://arxiv.org/abs/2103.00020
- OpenCLIP (código): https://github.com/mlfoundations/open_clip
- CLIP ViT-L/14 LAION-2B (modelo original): https://huggingface.co/laion/CLIP-ViT-L-14-laion2B-s32B-b82K
- DINOv2 (paper): https://arxiv.org/abs/2304.07193
- DINOv2 (código): https://github.com/facebookresearch/dinov2
- DINOv2 ViT-B/14 (modelo original): https://huggingface.co/timm/vit_base_patch14_dinov2.lvd142m
- CSD (paper): https://arxiv.org/abs/2404.01292
- CSD (código): https://github.com/learn2phoenix/CSD
- CSD ViT-L (modelo original): https://huggingface.co/tomg-group-umd/CSD-ViT-L
