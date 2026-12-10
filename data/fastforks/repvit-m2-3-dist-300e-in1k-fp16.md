# fastforks/repvit-m2-3-dist-300e-in1k-fp16

## Resumen

repvit-m2-3-dist-300e-in1k-fp16 es una versión cuantizada a float16 del modelo de clasificación de imágenes RepViT-M2.3, originalmente publicado por el equipo de timm (PyTorch Image Models) bajo el identificador `timm/repvit_m2_3.dist_300e_in1k`. La conversión la ha realizado el proyecto fastforks, que no tiene relación con los autores originales. El modelo resultante conserva la arquitectura y los pesos del original, pero reduce el tamaño del fichero de 95,5 MB a 80,7 MB mediante la fusión de capas BatchNorm en las convoluciones precedentes y la conversión selectiva a float16.

RepViT (Revisiting Vision Transformer from the Perspective of Mobile CNN) es una familia de modelos de visión eficientes que combinan ideas de ViT y de CNN móviles. Este checkpoint concreto está entrenado con destilación (sufijo `dist`) durante 300 épocas sobre ImageNet-1k, lo que lo sitúa como un clasificador de imágenes ligero pensado para despliegue en entornos con recursos limitados. No es un modelo generativo ni de lenguaje: es exclusivamente un clasificador de imágenes.

La relevancia de esta ficha radica en que documenta una conversión técnica poco habitual: no es un simple cast a float16, sino una fusión de 116 capas BatchNorm con verificación de identidad bit a bit en las partes críticas, manteniendo en float32 los tensores que float16 degradaría. Es un ejemplo de optimización de pesos para inferencia en producción con trazabilidad criptográfica (SHA-256) del origen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RepViT (CNN híbrida con bloques de atención tipo ViT y convoluciones) |
| Parámetros totales | no disponible (el fichero de pesos ocupa 80,7 MB en fp16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | float16 (61 de 901 tensores en fp16; el resto en float32) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `timm/repvit_m2_3.dist_300e_in1k` es un RepViT-M2.3, una arquitectura que revisa el diseño de los Vision Transformers desde la perspectiva de las CNN móviles. Combina bloques de mezcla de canales (channel mixer) y de mezcla de tokens (token mixer) organizados en cuatro etapas (`stages.0` a `stages.3`) con capas de downsample entre ellas. El entrenamiento original se realizó sobre ImageNet-1k durante 300 épocas con destilación de conocimiento desde un modelo profesor, de ahí el sufijo `dist_300e_in1k`.

La conversión de fastforks no reentrena el modelo. Aplica dos transformaciones: primero pliega 116 capas BatchNorm en la convolución o capa lineal precedente usando la fórmula `w' = w * gamma / sqrt(var + eps)`, `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, y elimina los tensores de BatchNorm del fichero (quedan registrados en los metadatos `fastforks_folded_bn`). Después convierte a float16 solo los tensores donde el redondeo no altera la salida de forma apreciable: los 61 tensores convertidos son los que superan la verificación de identidad bit a bit del runner de fastforks. Permanecen en float32 las estadísticas de normalización, embeddings, tensores 0-d y 1-d, matrices con valores fuera de rango de fp16 (|x| > 65504 o error relativo > 1e-3) y todos los tensores bajo los prefijos `head.`, `stages.0.*`, `stages.1.*`, `stages.2.*` y `stages.3.*` que el runner computa en float32. Los nombres de claves, formas y tensores enteros se mantienen sin cambios.

## Capacidades

- Clasificación de imágenes en 1000 categorías de ImageNet-1k.
- Extracción de características visuales (embeddings) para tareas downstream como detección o segmentación, dado que el backbone es reutilizable.
- Inferencia eficiente en CPU y GPU de gama baja gracias al tamaño reducido (80,7 MB) y a la arquitectura móvil.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni otras capacidades multimodales más allá de la clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el modelo cabe en 80,7 MB y puede ejecutarse en Raspberry Pi o móviles para etiquetar fotos en local sin conexión, gracias a su arquitectura RepViT optimizada para latencia.
- Filtrado automático de contenido en pipelines de moderación: clasificar imágenes entrantes en categorías ImageNet para descartar contenido irrelevante antes de pasarlo a modelos más costosos.
- Preetiquetado en anotación de datasets: usar el modelo como primer paso para generar etiquetas automáticas que los anotadores humanos revisan, reduciendo el coste de etiquetado manual.
- Extracción de features para búsqueda visual: congelar el backbone y usar los embeddings de la penúltima capa para construir un índice de similitud de imágenes en un motor de búsqueda interno.
- Clasificación en tiempo real en vídeo: al ser un modelo ligero, puede procesar fotogramas a alta frecuencia en una GPU consumer para tareas de conteo o categorización en directo.
- Prototipado rápido de modelos de visión: servir como baseline en experimentos de transfer learning sobre dominios específicos (medicina, industria) antes de escalar a arquitecturas mayores.
- Validación de pipelines de conversión de pesos: el fichero incluye SHA-256 del origen y metadatos de fusión, lo que lo hace útil como caso de prueba para verificar herramientas de cuantización propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (top-1, top-5) ni comparaciones con el modelo original. El único dato verificable es la reducción de tamaño: de 95,5 MB (float32) a 80,7 MB (fp16 selectivo), con 61 de 901 tensores convertidos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16; el fichero de pesos son 80,7 MB y el pico de memoria durante el forward es bajo para una CNN móvil.
- GPU recomendadas: cualquier GPU con soporte fp16, incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovecha las GPU de gama alta por su tamaño reducido.
- Cabe en cualquier GPU consumer, incluso en iGPU y en CPU. También es viable en dispositivos embebidos.
- Opciones de despliegue: el modelo se distribuye con la librería `fastforks`, por lo que el runner de fastforks es la vía natural. Al mantener nombres y formas de tensores, puede cargarse con timm si se reconstruyen las capas BatchNorm o se usa el runner que las pliega al cargar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| repvit-m2-3-dist-300e-in1k-fp16 (este) | no disponible (80,7 MB fp16) | no aplica | apache-2.0 | safetensors fp16 | Hugging Face, 0 descargas |
| timm/repvit_m2_3.dist_300e_in1k (original) | no disponible (95,5 MB fp32) | no aplica | apache-2.0 | safetensors fp32 | Hugging Face, mantenido por timm |
| Otros clasificadores ligeros de timm (MobileNetV3, EfficientNet-B0) | no disponible | no aplica | apache-2.0 | safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativo (top-1, top-5, latencia) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona y no soporta conversación. Cualquier uso como modelo de lenguaje es inválido.
- La conversión a float16 es selectiva y verificada bit a bit, pero no se han publicado métricas de precisión tras la conversión; se asume equivalencia funcional por la verificación del runner, no por evaluación empírica en un dataset.
- El modelo está entrenado sobre ImageNet-1k, por lo que su vocabulario de clases es fijo (1000 categorías) y su rendimiento en dominios fuera de distribución (imágenes médicas, satelitales, industriales) puede degradarse sin fine-tuning.
- Riesgo de sesgos heredados de ImageNet-1k: el dataset tiene desequilibrios demográficos y de representación conocidos que el modelo puede reproducir.
- La licencia apache-2.0 permite uso comercial, pero el proyecto fastforks no está afiliado a los autores originales; conviene citar ambos orígenes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería `fastforks` es poco común; verificar la compatibilidad del runner antes de integrarlo en producción.
- El SHA-256 del fichero y del origen están documentados, lo que permite verificar integridad, pero no hay garantía de mantenimiento futuro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/repvit-m2-3-dist-300e-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/repvit_m2_3.dist_300e_in1k/tree/e240f615d1bf7e53a85663f50120811cdcd75502
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Script convert_fp16.py: https://github.com/kleinicke/fastforks (commit `2d336cac4`, ruta `tools/convert_fp16.py`)
