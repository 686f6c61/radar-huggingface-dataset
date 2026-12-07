# fastforks/pe-spatial-s16-512-fp16

## Resumen

`fastforks/pe-spatial-s16-512-fp16` es una conversión a float16 de los pesos del modelo `timm/vit_pe_spatial_small_patch16_512.fb`, un Vision Transformer (ViT) de tipo "perception encoder" con atención espacial, parches de 16x16 y resolución de entrada de 512x512. No es un modelo entrenado desde cero: es un reempaquetado determinista del checkpoint original en float32 a float16, sin reentrenamiento ni ajuste fino, publicado por el mantenedor del proyecto fastforks (github.com/kleinicke/fastforks), que no tiene afiliación con los autores originales.

El modelo base es un encoder visual de Meta (familia Perception Encoder, distribuido vía timm) pensado para extraer características visuales densas, no para generar texto. Se usa como backbone en pipelines de visión: clasificación, segmentación, recuperación multimodal, detección y tareas que requieren representaciones espaciales de la imagen. Este repositorio concreto sirve para cargar los pesos en fp16 en CUDA ocupando la mitad de memoria que el original (44,9 MB frente a 87,9 MB), manteniendo la fidelidad numérica verificada contra el checkpoint float32.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni una mejora de capacidades, sino un artefacto de empaquetado. Su interés práctico está en el ahorro de memoria y en la verificación incluida (comparación byte a byte de tensores y test golden), útil para quien quiera desplegar el encoder en GPU con fp16 sin reescribir el proceso de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo perception encoder, atención espacial, patch 16x16, entrada 512x512 |
| Parametros totales | no disponible (pesos fp16 de 44,9 MB; el original fp32 ocupa 87,9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 512x512) |
| Tipos de cuantizacion | float16 (conversión parcial: 49 de 149 tensores en fp16, el resto permanece en float32) |
| Idiomas soportados | no disponible (encoder visual, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`pe-spatial-s16-512-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un ViT con atención espacial (spatial attention) y parches de 16x16 sobre imágenes de 512x512, perteneciente a la familia Perception Encoder de Meta distribuida a través de timm. La conversión a fp16 no altera la arquitectura: los nombres de claves, las formas y los tensores enteros se mantienen idénticos. Solo 49 de los 149 tensores en coma flotante se convierten a float16; los 100 restantes permanecen en float32 por decisión explícita del script de conversión: estadísticas de normalización, embeddings de posición y de token, tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma apreciable (valores con |x| > 65504 o error relativo > 1e-3).

No hay información sobre el entrenamiento original en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO). El proceso de conversión sí está documentado: el script `convert_fp16.py` (commit `858bf2383` del repositorio fastforks) es determinista y produce un fichero con SHA-256 `68025a4a16eb22e78f79a319cd92c5e2cc9f28872059f3b5819c9972c8364b6c`. La verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130: todos los tensores que el runner mantiene en memoria son byte-idénticos en modo portable y kernels, y el test golden pasa con los mismos errores medios y máximos que el original.

## Capacidades

- Extracción de características visuales: genera representaciones densas de imágenes de 512x512, aptas para tareas de visión por computador.
- Clasificación de imágenes mediante cabecera lineal sobre el embedding del modelo.
- Segmentación y tareas densas que aprovechan la atención espacial del encoder.
- Recuperación multimodal (image-text retrieval) cuando se combina con un encoder de texto en un pipeline separado.
- Detección de objetos y regiones, usando las características espaciales como backbone.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-step: es exclusivamente un encoder visual.
- No tiene capacidades multilingües ni modo thinking.
- Carga directa en fp16 sobre CUDA mediante fastforks; sin fastforks, se puede cargar como safetensors estándar y `load_state_dict` castea los tensores fp16 al dtype del modelo.

## Casos de uso

- Clasificación de imágenes a escala: cargar el encoder en fp16 y añadir una cabeza lineal; el ahorro de memoria (44,9 MB frente a 87,9 MB) permite desplegar varias instancias por GPU en servicios de clasificación.
- Backbone para segmentación semántica: las características espaciales de 512x512 y la atención espacial del modelo encajan con decodificadores tipo U-Net o Mask2Former para segmentación de imágenes médicas o satelitales.
- Recuperación de imágenes por similitud: usar los embeddings del encoder para indexar un catálogo visual y buscar por vecino más cercano; el fp16 reduce el coste de almacenamiento y de inferencia en GPU.
- Detección de objetos en pipelines de visión: integrar el encoder como extractor de características en un detector de dos etapas, aprovechando la resolución 512x512 para objetos pequeños.
- Moderación de contenido visual: clasificar imágenes en categorías de riesgo con un clasificador ligero sobre el embedding, con despliegue en GPUs de consumo.
- Investigación en representaciones visuales: comparar el comportamiento de los pesos fp16 frente al float32 original usando el test golden incluido, como base para experimentos de cuantización.
- Preprocesado en pipelines multimodales: servir como torre visual de un sistema VLM que combine este encoder con un modelo de lenguaje separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de fidelidad de la conversión frente al checkpoint original:

| Modo | Este fichero: error medio / máximo | Original: error medio / máximo | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | last_hidden_state: 0,002878 / 0,01033 (límite 0,0044 / 0,016) | last_hidden_state: 0,002878 / 0,01033 (límite 0,0044 / 0,016) | idéntica | PASS |
| kernels | last_hidden_state: 0,004083 / 0,01398 (límite 0,0062 / 0,021) | last_hidden_state: 0,004083 / 0,01398 (límite 0,0062 / 0,021) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 44,9 MB; con activaciones y buffers de un ViT small a 512x512, el consumo total es de unos pocos cientos de MB, dependiendo del tamaño de lote.
- GPU recomendadas: cualquier GPU CUDA con soporte fp16; la verificación se hizo en una RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2-4 GB de VRAM para lotes pequeños.
- Opciones de despliegue: fastforks (carga nativa fp16 en CUDA), PyTorch estándar con `load_state_dict`, timm para cargar el modelo base. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fastforks/pe-spatial-s16-512-fp16 | no disponible (44,9 MB fp16) | imagen 512x512 | Apache-2.0 | Hugging Face | Conversión fp16 del checkpoint timm |
| timm/vit_pe_spatial_small_patch16_512.fb | no disponible (87,9 MB fp32) | imagen 512x512 | Apache-2.0 | Hugging Face | Original float32 del que deriva |
| Otros ViT small de timm (p. ej. vit_small_patch16) | ~22 M | imagen variable | Apache-2.0 | Hugging Face | Alternativa genérica; no disponible comparación de rendimiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso en esos escenarios es inadecuado.
- La conversión es parcial: 100 de 149 tensores permanecen en float32, por lo que el ahorro de memoria es menor que una conversión fp16 completa.
- El autor del reempaquetado no está afiliado a los autores originales; la licencia Apache-2.0 se hereda del checkpoint timm, pero la responsabilidad del uso recae en el usuario.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de errores de clasificación o segmentación según la tarea y los datos.
- No hay información sobre sesgos del modelo base en la documentación proporcionada.
- La verificación se realizó en una única GPU (RTX 5060 Ti) y una única versión de torch; no se garantiza el mismo comportamiento en otros entornos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción.
- Para uso comercial, la licencia Apache-2.0 lo permite, pero conviene revisar la licencia del checkpoint timm original y los términos de los datos de entrenamiento del modelo base, no disponibles aquí.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/pe-spatial-s16-512-fp16
- Modelo base en timm: https://huggingface.co/timm/vit_pe_spatial_small_patch16_512.fb/tree/bde8c2a1ca579f414140672d311c3a4fcf1058a7
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` del repositorio fastforks (commit `858bf2383`)
- Evidencia de licencia timm: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb
