# Lucasgitguy-co/LvW-Embed-OpenVINO

## Resumen

LvW-Embed-OpenVINO es la conversión a formato OpenVINO IR del modelo de embeddings multimodales LvW-Embed, desarrollado por Lucasgitguy-co sobre la base de google/embeddinggemma-2. El modelo parte de EmbeddingGemma 2 y sustituye su codificador visual por uno reentrenado para leer el texto contenido en imágenes: páginas escaneadas, capturas de pantalla, diapositivas o carteles. El objetivo es que una búsqueda por las palabras de una página encuentre esa imagen con más frecuencia, manteniendo intactos los embeddings de texto y audio del modelo original.

La relevancia de esta variante concreta es el empaquetado para inferencia en CPU mediante OpenVINO. Incluye los grafos del codificador visual (`vision_encoder.xml`) y del modelo de texto que agrupa características de texto e imagen en un único embedding de 768 dimensiones (`model.xml`), con pesos FP16 e INT8. Al no tocar los pesos de texto ni de audio, un índice de texto existente de EmbeddingGemma 2 sigue siendo válido y los vectores de imagen caen en el mismo espacio de 768 dimensiones.

El autor declara que la puerta de calidad fijada antes del entrenamiento no se superó: la búsqueda de texto en páginas completas mejoró notablemente con presupuesto de 560 tokens de imagen y los párrafos mejoraron en ambos presupuestos, pero la ganancia media en OCR quedó justo por debajo del objetivo de +5 y el rendimiento en ViDoRe document QA empeoró con 560 tokens. La licencia es Apache 2.0 y el repositorio ocupa 2,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de embeddings (EmbeddingGemma 2 con codificador visual reentrenado); grafos OpenVINO IR separados para vision y texto |
| Parametros totales | no disponible (pesos: modelo de texto 517 MB en FP16, codificador visual 320 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; presupuestos de tokens visuales de 280, 560 y 1120 por imagen |
| Tipos de cuantizacion | FP16 (directorio `openvino/`) e INT8 para el modelo de texto con vision en FP16 (directorio `openvino-int8/`) |
| Idiomas soportados | multilingue (sin lista cerrada en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); tambien existen variantes safetensors, ONNX y GGUF del mismo modelo |
| Dimension del embedding | 768 |
| Libreria | openvino (preprocesado via sentence-transformers) |
| Modelo base | google/embeddinggemma-2 |
| Tamano del repositorio | 2,9 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de EmbeddingGemma 2 (modelo de embeddings multimodal con proyeccion a un espacio comun de 768 dimensiones) y sustituye únicamente el codificador visual. Ese codificador se reentrenó con dos profesores: Granite Embedding 748M vision r2 de IBM, con representacion multi-vector y buen rendimiento en documentos, para texto renderizado y páginas, y Mistral Multimodal Embed 1B para fotografías con texto incrustado. Los pesos de texto y audio no se modificaron.

Los datos de entrenamiento citados en la model card incluyen wikimedia/wikipedia, google/docci y lmms-lab-encoder/TextCaps. Los conjuntos de evaluación OCR son 400 renders retenidos por conjunto, en 17 idiomas, generados con las fuentes DejaVu y Liberation y artículos de Wikipedia no usados en entrenamiento; la consulta es el título del artículo (30 % de los casos) o un fragmento de 5 a 10 palabras del texto mostrado (10 a 20 caracteres en chino, japonés y coreano). No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

La conversión a OpenVINO introduce dos particularidades técnicas. Primero, OpenVINO 2026.5 lee mal los nodos `RotaryEmbedding` del grafo de texto de onnx-community (coseno de texto de 0,86 frente a ONNX Runtime), por lo que `model.xml` se convirtió desde una copia que asigna posiciones explícitas a esos nodos. Segundo, no hay codificador de audio: OpenVINO producía características de audio incorrectas (coseno medio por token de 0,62 a 0,85 frente a ONNX Runtime), así que para audio hay que usar las variantes ONNX o safetensors.

## Capacidades

- Generación de embeddings de texto en 768 dimensiones, idénticos a los de EmbeddingGemma 2.
- Embeddings de imagen con lectura del texto contenido: OCR implícito sobre páginas escaneadas, capturas, diapositivas y carteles.
- Búsqueda texto-a-imagen y recuperación visual de documentos (visual document retrieval).
- Similitud semántica de frases (sentence-similarity) y extracción de características (feature-extraction).
- Espacio de embedding compartido entre texto e imagen, lo que permite mezclar ambos tipos en un mismo índice.
- Soporte multilingüe heredado del modelo base, con evaluación OCR específica en 17 idiomas.
- Preprocesado mediante sentence-transformers (tokenizador, formato de prompt y procesador de imagen) con presupuestos de tokens visuales configurables (280, 560, 1120).
- No dispone de codificador de audio en esta variante OpenVINO.

## Casos de uso

- Búsqueda en archivos escaneados: indexar páginas de PDF e imágenes de facturas o contratos y recuperarlas por el texto que contienen, usando el presupuesto de 560 tokens que mejora el R@1 en páginas completas de 62,75 a 69,75 frente al modelo base.
- Recuperación de párrafos en documentos: localizar el párrafo exacto dentro de una página escaneada; el modelo sube el R@1 de 83,75 a 93 con 280 tokens y mantiene 92,75 con 560.
- Búsqueda en capturas de pantalla y diapositivas: un equipo de soporte puede indexar capturas de errores y presentaciones internas y buscar por palabras visibles en la imagen.
- Índices mixtos texto-imagen: al compartir el espacio de 768 dimensiones con EmbeddingGemma 2, se pueden añadir vectores de imagen a un índice de texto ya existente sin reindexar, útil en motores de búsqueda documental.
- Despliegue en CPU sin GPU: la conversión OpenVINO permite ejecutar la inferencia en servidores sin acelerador dedicado, con el modelo de texto en INT8 (260 MB) para reducir memoria.
- Digitalización con lectura de carteles o señalética: buscar fotografías de carteles por el texto que muestran, aprovechando el entrenamiento con Mistral Multimodal Embed 1B para fotos con texto.
- Filtrado y deduplicación de documentación visual: comparar embeddings de imágenes para agrupar páginas o capturas similares en pipelines de gestión documental.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en un Apple M4 con el mismo código para ambos modelos. Los presupuestos 280 y 560 indican tokens visuales por imagen; ViDoRe usa los subconjuntos de test v1 con consulta simple y nDCG@5.

| Test | EmbeddingGemma 2 @280 | LvW-Embed @280 | EmbeddingGemma 2 @560 | LvW-Embed @560 |
|---|---:|---:|---:|---:|
| Líneas sueltas, query → image R@1 | 99,75 | 99,75 | 99,5 | 99,5 |
| Párrafos, query → image R@1 | 83,75 | 93 | 85 | 92,75 |
| Páginas completas, query → image R@1 | 54 | 55,25 | 62,75 | 69,75 |

La model card indica además que la ganancia media en OCR quedó por debajo del objetivo de +5 y que ViDoRe document QA empeoró con 560 tokens, pero los valores numéricos de ViDoRe y del resto de conjuntos (COCO, TextCaps, DOCCI a 280 tokens) no aparecen completos en la información disponible.

Pruebas de paridad de la conversión OpenVINO frente al modelo safetensors, con dos imágenes y dos textos a presupuestos 280, 560 y 1120 (coseno del embedding final): `openvino/` alcanza 0,99998 o más y `openvino-int8/` 0,9996 o más.

## Requisitos de hardware

- Inferencia en CPU: es el objetivo de esta variante; los grafos OpenVINO están pensados para ejecutarse en CPU con `INFERENCE_PRECISION_HINT` en f32 para `model.xml`.
- Memoria: pesos FP16 de 517 MB (texto) más 320 MB (visión); la variante INT8 reduce el modelo de texto a 260 MB y mantiene la visión en FP16.
- GPU: no se especifican GPU recomendadas en la información disponible; el autor ejecutó las pruebas en un Apple M4.
- GPU de consumo: no hay datos publicados sobre encaje en RTX 4090 u otras GPU de consumo para esta variante OpenVINO.
- Despliegue: OpenVINO Runtime con los grafos `model.xml` y `vision_encoder.xml`; el preprocesado se hace con sentence-transformers cargando la variante safetensors LvW-Embed. Alternativas del mismo modelo: ONNX (incluye audio) y GGUF.
- Advertencia de precisión: `model.xml` debe compilarse en f32; en f16 o bf16 las activaciones desbordan y la salida es NaN. El codificador visual funciona bien con la precisión por defecto (0,999).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tokens visuales | Enfoque | Licencia | Formatos |
|---|---|---|---|---|---|
| LvW-Embed-OpenVINO | no disponible (pesos 517 MB + 320 MB) | 280/560/1120 tokens visuales | Embeddings multimodales con OCR, optimizado para CPU | Apache 2.0 | OpenVINO IR |
| EmbeddingGemma 2 (google) | no disponible | 280/560 tokens visuales | Embeddings multimodales base, sin OCR reforzado | no disponible en la información | no disponible en la información |
| Granite Embedding 748M vision r2 (IBM) | 748 M | no disponible | Embeddings visuales multi-vector, fuerte en documentos | no disponible en la información | no disponible en la información |
| Mistral Multimodal Embed 1B | 1 B | no disponible | Embeddings multimodales para fotos con texto | no disponible en la información | no disponible en la información |

Los dos últimos se usaron como profesores en el entrenamiento del codificador visual, por lo que son referencias directas de la tarea, aunque no se dispone de sus cifras comparativas en la información proporcionada.

## Limitaciones y advertencias

- La puerta de calidad fijada antes del entrenamiento no se superó: la ganancia media en OCR quedó por debajo del objetivo de +5.
- ViDoRe document QA empeoró con 560 tokens visuales, lo que desaconseja ese presupuesto para preguntas sobre documentos si se prioriza esa métrica.
- El codificador de audio no está disponible en esta variante: OpenVINO producía características de audio incorrectas (coseno medio por token de 0,62 a 0,85). Para audio hay que usar LvW-Embed-ONNX o LvW-Embed.
- `model.xml` debe compilarse en f32; con f16 o bf16 la salida es NaN.
- La cuantización INT8 solo se aplicó al modelo de texto; los pesos visuales en INT8 movían algunos tokens de imagen demasiado lejos del original (coseno mínimo por token de 0,95 con INT8 asimétrico y 0,39 con simétrico).
- No hay datos publicados sobre sesgos, tasas de alucinación ni rendimiento por idioma más allá de la evaluación OCR en 17 idiomas.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base EmbeddingGemma 2.
- El repositorio tiene pocas descargas (21) y ningún like en el momento de la consulta, lo que indica poca validación externa.
- El uso como recuperador exige verificar la paridad de la conversión en el hardware de destino; el autor solo reporta pruebas en Apple M4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Embed-OpenVINO
- Variante safetensors: https://huggingface.co/Lucasgitguy-co/LvW-Embed
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/LvW-Embed-ONNX
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Embed-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Profesor de documentos: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Profesor de fotos con texto: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset DOCCI: https://huggingface.co/datasets/google/docci
- Dataset TextCaps: https://huggingface.co/datasets/lmms-lab-encoder/TextCaps
