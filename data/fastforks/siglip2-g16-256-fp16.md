# fastforks/siglip2-g16-256-fp16

## Resumen

siglip2-g16-256-fp16 es una conversión a float16 del checkpoint SigLIP 2 en su variante ViT-gigante con parches de 16x16 y resolución de entrada de 256x256, publicado originalmente por Google en el re-host de timm (`timm/vit_giantopt_patch16_siglip_256.v2_webli`). No es un modelo nuevo ni ha sido reentrenado: el repositorio fastforks contiene exclusivamente el mismo conjunto de pesos convertidos de float32 a float16, con los tensores sensibles a la precisión mantenidos en float32. El autor de la conversión es el proyecto fastforks, sin afiliación con los autores originales del modelo.

SigLIP 2 es una familia de modelos de visión-lenguaje de tipo contraste (image-text matching) que sustituye la pérdida softmax de CLIP por una pérdida sigmoide por pares, lo que permite entrenar con batches mayores y mejora el rendimiento en tareas de recuperación y clasificación de imágenes. La variante `g16-256` corresponde a un Vision Transformer de tipo "giant" con patch size 16 y resolución 256, pensada para extracción de características visuales de alta calidad.

La relevancia de esta ficha es acotada: se trata de un artefacto de infraestructura (un fork de pesos en fp16) más que de un modelo con capacidades generativas. Su interés práctico reside en que reduce el tamaño del checkpoint de 4.652,7 MB a 2.328,8 MB, facilitando el despliegue en memoria de GPU sin pérdida medible de calidad según la verificación del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo SigLIP 2, patch size 16, resolución 256x256 |
| Parametros totales | no disponible (el repo pesa 2,3 GB en fp16; el original 4,65 GB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | float16 (con 167 de 498 tensores flotantes retenidos en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`siglip2-g16-256-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer de la familia SigLIP 2, con parches de 16x16 sobre imágenes de 256x256 y una torre de texto asociada en el checkpoint original de timm. La innovación arquitectónica de SigLIP frente a CLIP es la función de pérdida sigmoide aplicada por pares imagen-texto, que elimina la necesidad de normalización global sobre el batch y permite escalar el número de negativos por paso de entrenamiento. El checkpoint re-hostado por timm corresponde a la variante entrenada sobre el dataset WebLI (`v2_webli`), aunque la model card de esta conversión no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

Esta conversión concreta no introduce cambios arquitectónicos: mantiene nombres de claves, formas e tensores enteros idénticos al original. El script `convert_fp16.py` (commit `5151c55e1`) redondea cada valor float32 a float16 y conserva en float32 las estadísticas de normalización, los embeddings de posición y token, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma apreciable (valores absolutos mayores que 65504 o error relativo superior a 1e-3). La conversión es determinista y verificable mediante SHA-256.

## Capacidades

- Extracción de características visuales (embeddings de imagen) para tareas de recuperación, clasificación y búsqueda multimodal.
- Emparejamiento imagen-texto (image-text matching) mediante similitud coseno entre embeddings de ambas modalidades.
- Clasificación zero-shot de imágenes usando prompts textuales.
- Recuperación imagen-a-texto y texto-a-imagen.
- Base para sistemas de búsqueda visual y deduplicación de imágenes.
- No es un modelo generativo: no produce texto ni imágenes.
- No dispone de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades multilingües específicas en esta ficha.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda visual en catálogos de producto: indexar embeddings de imágenes de un catálogo y recuperar las más similares a una consulta visual o textual, aprovechando la naturaleza contrástica del modelo.
- Moderación y deduplicación de imágenes: calcular embeddings de un flujo de imágenes entrantes y detectar duplicados o contenido visualmente cercano mediante distancia coseno.
- Clasificación zero-shot de imágenes en pipelines de datos: definir categorías mediante prompts de texto y etiquetar lotes de imágenes sin entrenamiento adicional.
- Enriquecimiento de datasets multimodales: generar embeddings de imagen para alinear pares imagen-texto en la construcción de corpus de entrenamiento.
- Sistemas de recomendación visual: usar los embeddings como representación latente de ítems visuales en un motor de recomendación.
- Análisis de contenido en investigación: extraer representaciones de imágenes para estudios de similitud visual o clustering a gran escala.
- Preprocesamiento para modelos generativos multimodales: servir como codificador visual congelado en arquitecturas que requieran una torre de visión preentrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la verificación numérica de la conversión frente al original:

| Modo | Este archivo: error medio / máximo | Original: error medio / máximo | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | last_hidden_state: 0,01321 / 0,1003 (límite 0,02 / 0,16) | last_hidden_state: 0,01321 / 0,1003 (límite 0,02 / 0,16) | idéntica | PASS |
| kernels | last_hidden_state: 0,03118 / 0,2124 (límite 0,047 / 0,32) | last_hidden_state: 0,03118 / 0,2124 (límite 0,047 / 0,32) | idéntica | PASS |

La verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comparando cada tensor retenido por el runner (parámetros, buffers y copias de kernel plegadas y repackadas) byte a byte entre el archivo convertido y el original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB solo para los pesos en fp16, más activaciones; en la práctica se recomienda reservar entre 4 y 6 GB para imágenes de 256x256 con batches pequeños.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son adecuadas.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más, incluyendo la RTX 5060 Ti empleada en la verificación.
- Opciones de despliegue: el modelo se carga con la librería `fastforks`, que detecta el archivo fp16 en CUDA; sin fastforks puede cargarse como safetensors estándar con `load_state_dict`, que convierte los tensores float16 al dtype del modelo. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| siglip2-g16-256-fp16 (este) | no disponible (2,3 GB fp16) | 256x256, patch 16 | Apache-2.0 | Hugging Face (fastforks) |
| timm/vit_giantopt_patch16_siglip_256.v2_webli (original) | no disponible (4,65 GB fp32) | 256x256, patch 16 | Apache-2.0 | Hugging Face (timm) |
| SigLIP 2 variantes base/large | no disponible | 256x256 o 384x384 | Apache-2.0 | Hugging Face (Google) |
| CLIP ViT-L/14 | no disponible | 224x224, patch 14 | MIT (según checkpoint) | Hugging Face (openai) |

La comparación cuantitativa de rendimiento entre estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto, código ni imágenes; su uso se limita a representaciones y similitud.
- La model card no documenta sesgos del dataset WebLI ni evaluaciones de equidad; se desconoce el comportamiento en dominios alejados de la distribución de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en emparejamientos imagen-texto con prompts ambiguos.
- El modelo está entrenado principalmente sobre datos web en inglés; el soporte multilingüe no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales; la conversión fp16 es responsabilidad de los mantenedores de fastforks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.
- La verificación se limita a una única GPU (RTX 5060 Ti) y a los modos portable y kernels de fastforks; no se garantiza equivalencia byte a byte en otros backends.
- Algunos tensores permanecen en float32 dentro del archivo fp16, por lo que el consumo de memoria no se reduce exactamente a la mitad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/siglip2-g16-256-fp16
- Modelo base en timm: https://huggingface.co/timm/vit_giantopt_patch16_siglip_256.v2_webli/tree/f52e08e13d44e2bd84779ab3520fec29455b9a29
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` en el repositorio fastforks (commit `5151c55e1`)
- Referencia de licencia en timm: https://huggingface.co/timm/vit_base_patch16_siglip_256.v2_webli
