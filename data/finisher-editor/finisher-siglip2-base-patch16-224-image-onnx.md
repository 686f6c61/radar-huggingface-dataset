# finisher-editor/finisher-siglip2-base-patch16-224-image-onnx

## Resumen

`finisher-siglip2-base-patch16-224-image-onnx` es la conversión no oficial a ONNX de la torre de imagen del modelo SigLIP2 base (patch 16, 224) de Google, publicada por el usuario `finisher-editor` para el proyecto Finisher. Convierte una imagen RGB de 224 × 224 píxeles en un vector de 768 dimensiones que puede compararse por similitud coseno con el vector de una frase generado por la torre de texto complementaria. El modelo está pensado para búsqueda semántica de imágenes y de momentos dentro de vídeos: el plugin `@finisher/search` lo usa para localizar el fotograma cuyo vector es más cercano a una consulta escrita.

La relevancia de esta ficha está en su formato: es un grafo ONNX (opset 17) con los pesos grandes almacenados en fp16 y ensanchados a fp32 dentro del grafo, lo que reduce el repositorio a unos 186 MB frente a los 1,5 GB del `model.safetensors` original. El autor documenta una fidelidad numérica frente al modelo PyTorch en fp32 con un coseno mínimo de 0,9999990 y una diferencia máxima de 0,00023 en vectores normalizados. La licencia es Apache-2.0, heredada del modelo de Google.

Se trata de un modelo de extracción de características visuales, no de un modelo generativo: no produce texto ni conversación, sino un embedding. Toda su utilidad depende de emparejarlo con la torre de texto de SigLIP2 y de aplicar un umbral de corte, porque el vecino más cercano siempre existe aunque no haya coincidencia real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (torre de imagen de SigLIP2, ViT base con patch 16 y resolución 224 × 224) |
| Parametros totales | No disponible de forma explícita; el fichero de pesos ocupa 185.674.752 bytes en fp16, lo que corresponde a unos 93 millones de parámetros en la torre de imagen |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada de imagen fija de 224 × 224 píxeles, sin texto) |
| Tipos de cuantizacion | Pesos grandes en fp16 redondeados desde fp32 y ensanchados a fp32 en el grafo; sesgos y valores de normalización en fp32. Cómputo en fp32 |
| Idiomas soportados | No disponible (el modelo no procesa texto; la torre de texto complementaria cubre varios idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17): `model.onnx` más `model.onnx.data` en el mismo directorio |

## Arquitectura y entrenamiento

La torre de imagen es un ViT base de SigLIP2 con parches de 16 × 16 y entrada de 224 × 224. El autor exporta únicamente esta mitad del modelo de pares imagen-texto, desde `model.safetensors` a un grafo ONNX de opset 17, manteniendo el cómputo en fp32 mientras almacena en fp16 las matrices de pesos grandes. La entrada es un tensor `pixels` fp32 de forma `[batch, 3, 224, 224]` en RGB, con la imagen deformada a 224 × 224 sin preservar la relación de aspecto (interpolación bilineal, como Pillow) y normalizada con `v / 127.5 - 1`, según el `preprocessor_config.json` original. La salida es `vector`, fp32, de forma `[batch, 768]`, correspondiente al pooled output del modelo y que no tiene norma unitaria: debe dividirse por su longitud antes de comparar.

El entrenamiento es el del modelo original de Google: SigLIP2 se entrenó con datos de imagen-texto de WebLI (arXiv 2209.06794), un conjunto web que Google no ha publicado. La model card del autor indica que el paper de SigLIP2 (arXiv 2502.14786) menciona técnicas de de-sesgo en la mezcla de datos de entrenamiento, sin detallar la composición. No hubo datos de Finisher en el entrenamiento. La preconversión no incluyó ajuste ni cuantización posterior: es una exportación estructural con reducción de precisión de los pesos.

## Capacidades

- Generación de embeddings de imagen de 768 dimensiones para búsqueda y recuperación visual.
- Búsqueda semántica imagen-texto cuando se combina con la torre de texto `finisher-siglip2-base-patch16-224-text-onnx`.
- Búsqueda de momentos en vídeo: el plugin `@finisher/search` vectoriza fotogramas o clips y los ordena frente a una consulta escrita.
- Procesamiento por lotes de imágenes (el autor verificó lotes de hasta 3 y un lote de 7).
- Inferencia en ONNX Runtime, con ejecución reproducible y sin dependencia de PyTorch en producción.
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales más allá del embedding visual.

## Casos de uso

- **Búsqueda de momentos en vídeo**: vectorizar los fotogramas de una grabación y recuperar el segmento cuyo embedding tenga mayor coseno con el de una consulta textual; el autor validó 47 de 52 consultas acertadas en el top 5 sobre 142 clips de ocho películas abiertas.
- **Indexación y recuperación de bibliotecas de imágenes**: construir un índice vectorial (FAISS, pgvector, Qdrant) con los embeddings de 768 dimensiones y servir búsquedas por lenguaje natural con latencia de milisegundos por consulta.
- **Detección de contenido duplicado o casi duplicado**: comparar embeddings para agrupar versiones escaladas, recortadas o recomprimidas de una misma imagen, aprovechando la invariancia aproximada del modelo a cambios menores.
- **Moderación asistida y clasificación por consulta**: usar consultas de texto para marcar lotes de imágenes candidatas a revisión humana; conviene combinarlo con un umbral de corte porque no hay rechazo inherente.
- **Organización automática de archivos multimedia**: asignar etiquetas descriptivas a fotos y vídeos generando consultas candidatas y midiendo la similitud contra los embeddings precalculados.
- **Retrieval aumentado para pipelines de vídeo**: alimentar un sistema de búsqueda interna o de anotación automática de archivo audiovisual con embeddings generados en lote mediante ONNX Runtime en CPU, sin necesidad de GPU.
- **Prototipado de búsqueda visual en el navegador o en el borde**: el tamaño reducido del repositorio (186 MB) permite despliegues ligeros en entornos con poca memoria comparado con el safetensors fp32 de 1,5 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, ImageNet, COCO, etc.) en la información disponible. El autor proporciona dos mediciones propias:

| Prueba | Resultado |
|---|---|
| Fidelidad frente al original en PyTorch fp32 (coseno mínimo entre vectores de una misma entrada) | 0,9999990 |
| Diferencia máxima por componente con vectores normalizados | 0,00023 |
| Consultas respondidas en el top 5 (52 consultas, 142 clips de 8 películas abiertas) | 47 de 52 |
| Inglés | 13 de 13 |
| Español | 13 de 13 |
| Alemán | 12 de 13 |
| Ucraniano | 9 de 13 |
| Coincidencia con `@finisher/search` en fp32 | 47 de 52, mismo desglose por idioma |

El propio autor advierte que siete de las ocho películas son animadas, que hubo un único anotador y que una de las consultas es ambigua, por lo que las cifras deben leerse como una medida aproximada y no como un benchmark independiente.

## Requisitos de hardware

- **VRAM estimada**: los pesos ocupan unos 186 MB en el repositorio; durante la inferencia se ensanchan a fp32 en el grafo, por lo que la huella en memoria de trabajo se sitúa en torno a 400 MB para lotes pequeños.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 y H100, y también funciona en CPU.
- **GPU de consumo**: sí, cabe en cualquier GPU de consumo moderna e incluso en placas integradas con varios GB de memoria compartida.
- **Opciones de despliegue**: ONNX Runtime (CPU o GPU) es la vía natural; el formato no es directamente compatible con vLLM, TGI ni Ollama, que están orientados a modelos generativos. Se puede integrar en servicios propios con `onnxruntime` en Python o en C++.
- **Latencia y throughput**: no disponibles en la información proporcionada. El autor solo documenta que la conversión y la autocomprobación se ejecutaron en Linux x86_64 con Python 3.12 y ONNX Runtime 1.31.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finisher-siglip2-base-patch16-224-image-onnx` | ~93 M (torre de imagen) | Imagen 224 × 224, salida 768 | Coseno 0,9999990 frente a PyTorch fp32; 47/52 en top 5 sobre clips de vídeo | Apache-2.0 | Hugging Face, ONNX |
| `google/siglip2-base-patch16-224` | ~93 M (torre de imagen) + torre de texto | Imagen 224 × 224 y texto | Referencia original; el autor declara paridad numérica | Apache-2.0 | Hugging Face, safetensors, PyTorch |
| `google/siglip-base-patch16-224` | ~86 M (torre de imagen) | Imagen 224 × 224 | Generación anterior de SigLIP; el autor no compara directamente | Apache-2.0 | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ~88 M (torre de imagen) | Imagen 224 × 224, salida 512 | No disponible en la información proporcionada | MIT (según el modelo original; no verificado aquí) | Hugging Face, ONNX |

## Limitaciones y advertencias

- **Siempre hay un vecino más cercano**: la similitud no distingue una coincidencia de un falso positivo. En la evaluación del autor, 8 consultas no encajaban con ninguna película y, con el umbral de corte de 80 milésimas que usa Finisher, 7 de ellas seguían devolviendo resultados.
- **Elección no independiente de fp16**: el formato fp16 se eligió sobre esas mismas consultas, por lo que la evaluación no es una prueba independiente de esa decisión.
- **Debilidades semánticas conocidas**: el modelo lee mal el texto presente en las imágenes y tiene dificultades con el recuento, la orientación izquierda-derecha y los objetos pequeños en planos abiertos.
- **No está diseñado para reconocimiento de personas**: `@finisher/search` no ofrece búsqueda facial, pero una consulta con un nombre puede devolver imágenes de una persona conocida.
- **Sesgos**: el paper de SigLIP2 menciona técnicas de de-sesgo en los datos de entrenamiento, pero el autor advierte de que las búsquedas pueden seguir devolviendo estereotipos.
- **Conversión no oficial**: Google no ha revisado ni avalado esta conversión; el autor lo indica expresamente en la model card.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia. Conviene revisar los derechos sobre los datos de entrenamiento (WebLI), que Google no ha publicado y sobre los cuales el autor declara que "no se especifican los derechos de cada imagen".
- **Entrada rígida**: la imagen debe deformarse a 224 × 224 sin mantener la relación de aspecto y normalizarse con `v / 127.5 - 1`; cualquier desviación de ese preprocesado degrada los embeddings.
- **Normalización obligatoria de la salida**: el vector de salida no tiene norma unitaria; si no se divide por su longitud antes de comparar, los cosenos no son válidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finisher-editor/finisher-siglip2-base-patch16-224-image-onnx
- Torre de texto complementaria: https://huggingface.co/finisher-editor/finisher-siglip2-base-patch16-224-text-onnx
- Modelo original de Google: https://huggingface.co/google/siglip2-base-patch16-224
- Paper de SigLIP2: https://arxiv.org/abs/2502.14786
- Paper de WebLI: https://arxiv.org/abs/2209.06794
- Repositorio Finisher (referido en la model card): no disponible como URL directa en la información proporcionada
- Resultados de la búsqueda web: https://www.finishers.com/, https://www.finishers.com/courses, https://www.finisherpix.com/, https://www.thefinisher.com/fr/, https://www.youtube.com/watch?v=PgTEsybXw-4 (todos ellos no relacionados con el modelo; la búsqueda no devolvió páginas técnicas relevantes)
