# lizzary/fg-clip2-so400m-ONNX

## Resumen

FG-CLIP 2 So400M ONNX es una exportación independiente a formato ONNX del modelo multimodal qihoo360/fg-clip2-so400m, desarrollado por el equipo de 360 (Qihoo 360). Se trata de un modelo de visión-lenguaje de tipo CLIP orientado a recuperación imagen-texto bilingüe (inglés y chino) y a matching de grano fino, con una dimensión de embedding de 1152. La exportación la firma el usuario lizzary y está pensada para ejecutarse con ONNX Runtime sin necesidad de PyTorch ni del código original del modelo.

El modelo resuelve tareas de zero-shot image classification, image-text retrieval y feature extraction multimodal, incluyendo matching local por regiones y features densas por patch. Su relevancia radica en que ofrece una alternativa de despliegue portable (grafo ONNX, opset 20, IR 9) que conserva los pesos en FP32 y reproduce el comportamiento del checkpoint original con una diferencia máxima de logits de 4,3869e-05 en las pruebas de conversión.

La arquitectura subyacente combina un codificador de texto (tokenizador Gemma) y un codificador de visión tipo SigLIP 2 con procesamiento por patches de 16×16 píxeles RGB y presupuestos de patches configurables (128, 256, 576, 784 y 1024). El repositorio ocupa 4,7 GB e incluye seis grafos ONNX con pesos compartidos en dos ficheros `.onnx_data`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto tipo CLIP (codificador de texto + codificador de visión SigLIP 2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (texto corto) o 196 tokens (texto largo) |
| Tipos de cuantizacion | FP32 (todos los parametros de inferencia en FP32) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 20, IR 9) con pesos externos `.onnx_data` |
| Dimension de embedding | 1152 |
| Libreria | onnx / onnxruntime |
| Pipeline | zero-shot-image-classification, image-text-retrieval, feature-extraction |
| Tamano del repositorio | 4,7 GB |

## Arquitectura y entrenamiento

El modelo base qihoo360/fg-clip2-so400m es un modelo de alineación imagen-texto con dos torres: un codificador de texto basado en el tokenizador Gemma y un codificador de visión tipo SigLIP 2. La exportación ONNX mantiene los encoders separados (`text_model.onnx`, `vision_model.onnx`) y un grafo conjunto (`model.onnx`) que calcula `logits_per_image`, `logits_per_text` y embeddings normalizados. Existen además grafos específicos para matching local: `text_model_box.onnx` (texto con padding a 64), `vision_model_dense.onnx` (features densas por patch) y `vision_model_region.onnx` (features por región a partir de cajas en coordenadas de píxel).

El procesamiento de imagen se realiza sobre patches de 16×16 píxeles RGB aplanados con `pixel_values` de forma [I, P, 768], máscara de atención de patches y `spatial_shapes` en filas y columnas. El presupuesto de patches es configurable entre 128, 256, 576, 784 y 1024. El grafo conjunto aplica una calibración aprendida: `logits = cosine * exp(4.71875) + (-15.9375)`. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; el paper asociado es arXiv:2510.10921.

## Capacidades

- Generación de embeddings de imagen y texto (dimensión 1152) para recuperación y matching.
- Clasificación de imagen zero-shot mediante comparación de logits texto-imagen.
- Recuperación imagen-texto bilingüe inglés-chino.
- Matching de grano fino a nivel de región mediante `vision_model_region.onnx` y cajas en coordenadas de píxel.
- Extracción de features densas por patch con `vision_model_dense.onnx`.
- Soporte de texto corto (64 tokens) y texto largo (196 tokens) con cabeceras separadas.
- Batching independiente de imágenes y textos.
- Ejecución en CPU con ONNX Runtime (validado con ONNX Runtime 1.32.0).
- No soporta tool calling, agentes ni generación de texto libre: es un modelo de embeddings, no un LLM.

## Casos de uso

- Búsqueda multimodal en catálogos: indexar imágenes de producto con `vision_model.onnx` y consultar con texto en inglés o chino usando `text_model.onnx`, comparando embeddings normalizados por similitud coseno.
- Moderación y etiquetado zero-shot: clasificar imágenes en categorías definidas por prompts de texto sin reentrenamiento, aprovechando la calibración de logits del grafo conjunto.
- Detección de regiones relevantes: usar `vision_model_region.onnx` con cajas candidatas para localizar qué zona de una imagen corresponde a una descripción textual concreta.
- Sistemas de accesibilidad: generar descripciones alternativas o emparejar descripciones con regiones de una imagen para interfaces que requieren localización espacial.
- Recuperación en corpus bilingües: indexar un archivo documental con imágenes y metadatos en inglés y chino, y recuperar por consulta en cualquiera de los dos idiomas.
- Fine-grained matching en comercio electrónico: comparar una foto de usuario con imágenes de catálogo usando los grafos densos y de región para distinguir productos visualmente similares.
- Despliegue en entornos sin PyTorch: integrar el modelo en servicios ONNX Runtime en CPU para pipelines de inferencia portables, con los seis grafos y los dos ficheros `.onnx_data` en el mismo directorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta validación numérica de la conversión: diferencia absoluta máxima de logits de 4,3869e-05 frente al modelo original en PyTorch 2.8.0 con Transformers 4.57.3, sobre entradas preprocesadas idénticas en chino e inglés, ambas longitudes de secuencia y cinco presupuestos de patches.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 4,7 GB en FP32, por lo que la inferencia requiere del orden de varios GB de memoria en función del presupuesto de patches y del tamaño de batch.
- GPU recomendadas: no disponibles en la información proporcionada; la validación se realizó en CPU con ONNX Runtime 1.32.0.
- Cabe en GPU consumer: no confirmado; el tamaño en FP32 (4,7 GB de pesos) sugiere que puede caber en GPUs con 8 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (CPU validado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota de despliegue: es obligatorio mantener el directorio `onnx/` completo, ya que cada grafo lee pesos por ruta relativa y comparte `text_model.onnx_data` y `vision_model.onnx_data`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| fg-clip2-so400m-ONNX (este) | no disponible | 64 / 196 tokens | en, zh | apache-2.0 | ONNX FP32 |
| qihoo360/fg-clip2-so400m | no disponible | 64 / 196 tokens | en, zh | apache-2.0 | PyTorch |
| CLIP ViT-L/14 | no disponible en la información | 77 tokens | en | MIT (según versión) | PyTorch / ONNX |
| SigLIP 2 So400M | no disponible en la información | no disponible | multilingüe | Apache 2.0 (según versión) | PyTorch |

Los datos de los modelos alternativos no provienen de la información proporcionada y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Modelo de embeddings: no genera texto ni mantiene conversaciones; no sirve para tareas generativas.
- Contexto de texto limitado a 64 o 196 tokens según la cabecera; no admite prompts largos.
- Solo inglés y chino; el rendimiento en otros idiomas no está garantizado.
- Los embeddings de los grafos de encoder único y de región no están normalizados; es necesario aplicar normalización L2 antes de calcular similitud coseno.
- El grafo conjunto aplica una calibración fija (`cosine * exp(4.71875) - 15.9375`) que puede no ser adecuada si se cambia el dominio de datos.
- Riesgo de alucinación en el sentido de falsos positivos en matching: los logits no son probabilidades calibradas para todas las distribuciones.
- Restricciones de licencia: Apache 2.0 para el modelo; los datasets y checkpoints upstream conservan sus propios términos.
- Caveat de producción: los seis grafos dependen de rutas relativas a los ficheros `.onnx_data`; mover o renombrar ficheros rompe la carga.
- La validación reportada es numérica sobre entradas de muestra, no una evaluación exhaustiva de calidad en benchmarks下游.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una exportación comunitaria sin soporte oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lizzary/fg-clip2-so400m-ONNX
- Modelo base: https://huggingface.co/qihoo360/fg-clip2-so400m
- Paper FG-CLIP 2: https://arxiv.org/abs/2510.10921
- Revisión del checkpoint fuente: d57d30fe94a107dd6a2610eb4e9a135004d823a4
- Checksums de ficheros: ./SHA256SUMS (en el repositorio)
- Licencia: ./LICENSE (Apache 2.0, en el repositorio)
