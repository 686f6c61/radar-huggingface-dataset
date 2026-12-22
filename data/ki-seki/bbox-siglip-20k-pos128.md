# Ki-Seki/BBox-SigLIP-20k-pos128

## Resumen

BBox-SigLIP-20k-pos128 es un modelo de recuperación imagen-texto con conciencia espacial, desarrollado por Ki-Seki como ajuste fino de google/siglip2-base-patch16-naflex. Su rasgo distintivo es que permite condicionar la búsqueda por una caja delimitadora (bounding box) además de la descripción textual: el usuario indica una región de la imagen (en milésimas de ancho y alto) y una descripción, y el modelo produce un embedding conjunto para recuperar imágenes o regiones relevantes.

Se trata de una variante de BBox-SigLIP-20k en la que la tabla de posiciones del codificador de texto de SigLIP2 se estira de 64 a 128 posiciones mediante interpolación, de modo que las descripciones pueden alcanzar hasta 128 tokens. El modelo tiene 376,7 millones de parámetros, se distribuye en formato safetensors con código personalizado (custom_code) y licencia Apache-2.0.

Es relevante porque demuestra que el ajuste fino de un codificador SigLIP2 permite añadir una señal espacial explícita sin sacrificar el rendimiento de recuperación: en la evaluación del autor, la variante de 128 posiciones obtiene un nDCG@10 medio de 0,529 frente a 0,534 de la versión de 64 posiciones, prácticamente equivalente pero con el doble de longitud de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 (vision transformer patch16 con naFlex + codificador de texto con tabla de posiciones interpolada a 128) |
| Parametros totales | 376.744.450 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens de texto (posiciones estiradas por interpolacion desde 64); hasta 1024 parches de imagen en el ejemplo de uso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codificador de texto de SigLIP2 es multilingue, pero la model card no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-naflex, un codificador dual imagen-texto de la familia SigLIP2 con procesamiento de parches flexible (naFlex) y codificador de texto basado en transformer. Sobre esa base, Ki-Seki añade un codificador de cajas delimitadoras (box encoder) que se combina con el texto en `encode_queries`, permitiendo consultas conjuntas de caja más descripción. En esta variante concreta, la tabla de posiciones del texto se interpola de 64 a 128 entradas para admitir consultas más largas.

El ajuste fino se realizó durante 20.000 pasos de entrenamiento (según la tabla comparativa de la model card). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; al tratarse de un modelo de recuperación, el entrenamiento es de tipo contrastivo (pérdida tipo SigLIP), no de generación. La innovación principal es la incorporación explícita de la geometría de la consulta (coordenadas normalizadas x1, y1, x2, y2 en milésimas) junto al texto.

## Capacidades

- Recuperación texto-imagen (text-to-image retrieval) y extracción de características de imagen (image-feature-extraction).
- Recuperación condicionada por caja delimitadora: consultas que combinan una región de la imagen con una descripción textual.
- Descripciones de hasta 128 tokens gracias a la interpolación de la tabla de posiciones.
- Procesamiento de imágenes con número variable de parches (naFlex, `max_num_patches` configurable, 1024 en el ejemplo).
- Codificación separada de consultas (`encode_queries`) e imágenes (`encode_images`) para búsqueda por similitud de producto escalar.
- Capacidades multilingües: no disponibles en la model card (heredadas potencialmente de SigLIP2).
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni modo thinking: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda visual con localización: un usuario describe un objeto y señala su ubicación aproximada en una imagen de referencia; el modelo recupera imágenes de la galería donde aparece ese objeto en una región similar. Es adecuado porque integra caja y texto en un único embedding.
- Recuperación en catálogos de comercio electrónico: localizar productos por descripción y región de la imagen (por ejemplo, "zapato rojo" en la zona inferior del marco) para búsqueda por similitud en grandes galerías.
- Anotación y verificación de detecciones: dado un bounding box candidato de un detector, usar el modelo para comprobar si la descripción textual coincide con el contenido de esa región.
- Indexación de archivos multimedia: generar embeddings de imagen y de consultas texto+caja para un sistema de búsqueda interna sobre repositorios de imágenes.
- Búsqueda en imágenes médicas o de satélite: consultas que combinan una región concreta (lesión, edificio, parcela) con una descripción textual para recuperar casos similares.
- Filtrado de contenido en moderación: localizar regiones de una imagen que coincidan con una descripción sensible, usando la caja como restricción espacial.
- Evaluación de sistemas de visión: servir como componente de recuperación en pipelines de benchmarking de detectores y descripciones generadas.

## Benchmarks y rendimiento

Datos publicados en la model card (nDCG@10 medio sobre seis galerías, 20.000 pasos de entrenamiento):

| Codificación de consulta | nDCG@10 medio |
|---|---:|
| Caja y descripción como un único texto JSON, 128 posiciones (BBox-SigLIP-20k-json) | 0,519 |
| Codificador de cajas, 128 posiciones (BBox-SigLIP-20k-pos128) | 0,529 |
| Codificador de cajas, 64 posiciones (BBox-SigLIP-20k) | 0,534 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB de pesos (376,7 M de parámetros) más activaciones; en fp16/bf16 alrededor de 0,75 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 sobran para cargas de indexación por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en general no están orientados a modelos de embeddings de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| BBox-SigLIP-20k-pos128 | 376,7 M | 128 tokens | Apache-2.0 | Hugging Face | nDCG@10 0,529 (seis galerías) |
| BBox-SigLIP-20k | 376,7 M (misma base) | 64 tokens | Apache-2.0 | Hugging Face | nDCG@10 0,534 |
| BBox-SigLIP-20k-json | 376,7 M (misma base) | 128 tokens | Apache-2.0 | Hugging Face | nDCG@10 0,519 |
| google/siglip2-base-patch16-naflex | ~375 M (base) | 64 tokens (original) | Apache-2.0 | Hugging Face | no disponible en la información |

La comparativa se limita a las variantes del mismo autor y al modelo base; no se dispone de datos de otros modelos de recuperación con caja delimitadora en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el codificador de texto de SigLIP2, es previsible que arrastre los sesgos de su dataset de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación puede devolver resultados espacialmente incorrectos si la caja está mal normalizada o la descripción es ambigua.
- Limitaciones de contexto o idioma: la consulta textual está limitada a 128 tokens; no se documenta el soporte multilingüe del ajuste fino.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de desplegarlo en producción.
- Caveats para producción: el modelo tiene 7 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada; el rendimiento solo está evaluado en seis galerías del autor, sin benchmarks independientes. La variante pos128 rinde ligeramente peor que la de 64 posiciones (0,529 frente a 0,534), por lo que la ganancia de longitud de consulta tiene un coste menor de precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-pos128
- Variante de 64 posiciones: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k
- Variante JSON: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-json
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-naflex
- Código, entrenamiento y evaluación: https://github.com/Ki-Seki/bbox-siglip
