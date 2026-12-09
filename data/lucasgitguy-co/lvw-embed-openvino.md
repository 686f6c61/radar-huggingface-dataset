# Lucasgitguy-co/LvW-Embed-OpenVINO

## Resumen

LvW-Embed-OpenVINO es la conversión a formato OpenVINO IR del modelo de embeddings multimodales LvW-Embed, desarrollado por Lucasgitguy-co a partir de EmbeddingGemma 2 de Google. El modelo añade a EmbeddingGemma 2 un codificador visual reentrenado específicamente para leer el texto presente en imágenes (páginas escaneadas, capturas de pantalla, diapositivas o carteles), de modo que una búsqueda por las palabras contenidas en una imagen encuentra esa imagen con mayor frecuencia. Los pesos del codificador de texto y del codificador de audio son idénticos bit a bit a los del modelo base, por lo que un índice de texto existente de EmbeddingGemma 2 sigue siendo válido y los vectores de imagen caen en el mismo espacio de 768 dimensiones.

El modelo resuelve el problema de la recuperación visual de documentos (visual document retrieval) y el OCR semántico: en lugar de extraer texto mediante OCR y después indexarlo, el codificador visual genera directamente un vector que representa la imagen y su contenido textual. Esta versión OpenVINO está pensada para despliegue en CPU y hardware Intel, con pesos FP16 e INT8, y se distribuye bajo licencia Apache 2.0.

Es relevante porque el autor documenta de forma transparente un fallo en su propia puerta de calidad previa al entrenamiento: aunque la búsqueda de texto en páginas completas y párrafos mejora notablemente, la ganancia media de OCR se queda justo por debajo del objetivo de +5 puntos y el rendimiento en ViDoRe DocVQA e InfoVQA empeora en el presupuesto de 560 tokens. Esta ficha recoge esos resultados tal cual, sin ocultarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (EmbeddingGemma 2) con codificador visual reentrenado; conversión a OpenVINO IR |
| Parametros totales | no disponible (el repo pesa 2,1 GB; componentes: audio 559 MB FP16, modelo principal 517 MB FP16, vision 320 MB FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (carpeta `openvino/`) e INT8 para texto y audio con vision en FP16 (carpeta `openvino-int8/`) |
| Idiomas soportados | multilingüe (17 idiomas en los conjuntos de evaluación OCR) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); también disponible en safetensors, ONNX y GGUF en repos separados |

## Arquitectura y entrenamiento

El modelo parte de EmbeddingGemma 2 (Google), un modelo de embeddings con codificadores separados de texto, audio y visión que proyectan a un espacio común de 768 dimensiones. LvW-Embed sustituye únicamente el codificador visual por uno reentrenado mediante destilación de dos profesores: Granite Embedding 748M vision r2 de IBM (multivector, fuerte en documentos renderizados) para texto renderizado y páginas, y Mistral Multimodal Embed 1B para fotografías con texto incrustado. Los codificadores de texto y audio no se tocaron, lo que garantiza compatibilidad total con índices de texto preexistentes.

El entrenamiento usó los conjuntos wikimedia/wikipedia, google/docci y lmms-lab-encoder/TextCaps. La evaluación OCR se hizo sobre 400 renders retenidos por conjunto, en 17 idiomas, con fuentes DejaVu y Liberation y artículos de Wikipedia no vistos en entrenamiento; la consulta es el título del artículo (30 % de los casos) o un fragmento de 5 a 10 palabras del texto mostrado (10 a 20 caracteres en chino, japonés y coreano). La conversión a OpenVINO se generó a partir de los grafos ONNX, y el codificador visual se validó contra el modelo safetensors con coseno por token de imagen ≥ 0,99 en presupuestos de 280 y 1120 tokens. No se aplicaron pesos INT8 al codificador visual porque la cuantización simétrica degradaba el coseno por token hasta 0,39.

## Capacidades

- Generación de embeddings de texto con los pesos originales de EmbeddingGemma 2 (sin modificar).
- Generación de embeddings de audio con los pesos originales de EmbeddingGemma 2 (sin modificar).
- Embeddings de imagen en el mismo espacio de 768 dimensiones que el texto, lo que permite búsqueda cruzada texto-imagen e imagen-texto.
- OCR semántico: recuperación de imágenes por las palabras que contienen (líneas sueltas, párrafos, páginas completas).
- Recuperación visual de documentos (ViDoRe): DocVQA, InfoVQA, ArxivQA, TabFQuAD.
- Similitud semántica de frases (sentence-similarity).
- Extracción de características (feature-extraction) y extracción de características de imagen.
- Soporte multilingüe en los 17 idiomas evaluados en OCR.
- Ejecución en CPU Intel mediante OpenVINO, sin necesidad de GPU.

## Casos de uso

- Búsqueda en archivos escaneados: indexar un fondo documental de PDFs escaneados generando un vector por página y permitiendo consultas por palabras del contenido sin pipeline OCR separado, gracias a la mejora en recuperación de páginas completas (R@5 de 93,5 frente a 87,5 del base a 560 tokens).
- Recuperación de capturas de pantalla y diapositivas: un buscador interno que localice la captura o diapositiva que contiene un término concreto, usando el presupuesto de 280 tokens para latencia baja.
- Búsqueda en carteles y señalética fotografiada: el codificador visual entrenado con Mistral Multimodal Embed 1B maneja fotos con texto incrustado, útil para catálogos de imágenes de campo.
- Deduplicación y clustering de documentos visuales: comparar vectores de páginas para agrupar documentos similares en un espacio común con el texto.
- Enriquecimiento de índices de texto existentes: al ser los pesos de texto idénticos al base, se puede añadir la capacidad de imagen a un índice EmbeddingGemma 2 ya desplegado sin reindexar el texto.
- Despliegue en servidores sin GPU: la versión INT8 reduce el modelo principal a 260 MB y el de audio a 280 MB, lo que permite ejecutar la búsqueda semántica completa en CPU Intel de forma económica.
- Moderación y auditoría de contenido visual con texto: detectar imágenes que contienen determinadas cadenas mediante similitud vectorial.

## Benchmarks y rendimiento

Resultados del autor, ejecutados en un Apple M4 con el mismo código para ambos modelos. 280 y 560 son los presupuestos de tokens visuales por imagen. ViDoRe es v1, nDCG@5 con consulta simple.

| Test | EmbeddingGemma 2 @280 | LvW-Embed @280 | EmbeddingGemma 2 @560 | LvW-Embed @560 |
|---|---:|---:|---:|---:|
| Líneas sueltas, query → image R@1 | 99,75 | 99,75 | 99,5 | 99,5 |
| Párrafos, query → image R@1 | 83,75 | 93 | 85 | 92,75 |
| Páginas completas, query → image R@1 | 54 | 55,25 | 62,75 | 69,75 |
| Páginas completas, query → image R@5 | 82,25 | 87,75 | 87,5 | 93,5 |
| Páginas completas, image → su texto R@1 | 91 | 95,25 | 95,75 | 95,75 |
| ViDoRe DocVQA nDCG@5 | 35,31 | 34,55 | 36,34 | 31,75 |
| ViDoRe InfoVQA nDCG@5 | 75,43 | 71,52 | 79,46 | 72,66 |
| ViDoRe ArxivQA nDCG@5 | 56,82 | 64,73 | 63,93 | 66,69 |
| ViDoRe TabFQuAD nDCG@5 | 85,49 | 89,02 | 88,25 | 87,05 |
| TextCaps val, text → image R@1 | 95,5 | 96,1 | no ejecutado | no ejecutado |
| TextCaps val, image → text R@1 | 94,9 | 95,9 | no ejecutado | no ejecutado |
| COCO 1k, text → image R@1 | 75,76 | 72,78 | no ejecutado | no ejecutado |
| COCO 1k, image → text R@1 | 87,8 | 89,6 | no ejecutado | no ejecutado |
| DOCCI 1k, text → image R@1 | 99,2 | 99 | no ejecutado | no ejecutado |
| DOCCI 1k, image → text R@1 | 98,6 | 98,8 | no ejecutado | no ejecutado |
| OCR medio, query → image R@1 | 79,17 | 82,67 | 82,42 | 87,33 |
| ViDoRe medio nDCG@5 | 63,26 | 64,95 | 67 | 64,54 |

Puerta de calidad fijada antes del entrenamiento: falló en OCR a 280 (82,67 frente a 84,17 requerido), OCR a 560 (87,33 frente a 87,42), y ViDoRe a 560 (64,54 frente a 67). Pasó en ViDoRe a 280, COCO 1k a 280, TextCaps a 280 e identidad bit a bit de pesos de texto y audio.

## Requisitos de hardware

- VRAM o memoria RAM estimada: en FP16 el conjunto completo ocupa aproximadamente 1,4 GB (audio 559 MB + modelo 517 MB + visión 320 MB); en INT8, aproximadamente 860 MB (audio 280 MB + modelo 260 MB + visión 320 MB).
- GPU recomendadas: no requiere GPU; está diseñado para CPU Intel mediante OpenVINO. Puede ejecutarse también en GPU Intel integradas o discretas compatibles con OpenVINO.
- Cabe en cualquier equipo consumer: los pesos INT8 caben en menos de 1 GB de RAM, por lo que funciona en portátiles modestos y en placas de un solo board con CPU Intel.
- Opciones de despliegue: OpenVINO Runtime (compilación de los `.xml`), y alternativas del mismo modelo en ONNX, GGUF y safetensors/sentence-transformers.
- Latencia y throughput: no disponible; el autor solo indica que los benchmarks se ejecutaron en un Apple M4, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OCR medio q→i R@1 | ViDoRe medio nDCG@5 | Licencia | Formato |
|---|---|---|---|---|---|---|
| LvW-Embed-OpenVINO @560 | no disponible | no disponible | 87,33 | 64,54 | Apache 2.0 | OpenVINO IR |
| EmbeddingGemma 2 @560 (base) | no disponible | no disponible | 82,42 | 67 | no disponible | safetensors |
| Granite Embedding 748M vision r2 | 748M | no disponible | no disponible | no disponible | no disponible | no disponible |
| Mistral Multimodal Embed 1B | 1B | no disponible | no disponible | no disponible | no disponible | no disponible |

Los dos profesores se citan como referencia de escala; el autor advierte que se ejecutaron una sola vez en una NVIDIA L40S con ajustes por defecto y que sus cifras no son directamente comparables con la tabla del M4. Granite en modo multivector almacena un vector por parche de imagen, con un índice mucho mayor que un único vector de 768 números.

## Limitaciones y advertencias

- La puerta de calidad previa al entrenamiento falló: la mejora media de OCR no alcanza el objetivo de +5 puntos y ViDoRe a 560 tokens empeora respecto al base (64,54 frente a 67).
- ViDoRe DocVQA e InfoVQA bajan respecto a EmbeddingGemma 2 en ambos presupuestos; el modelo no es adecuado para QA sobre documentos visuales si se prioriza esa métrica.
- COCO text → image R@1 baja de 75,76 a 72,78: el reentrenamiento del codificador visual penaliza ligeramente la recuperación de fotografías genéricas.
- El codificador visual no se distribuye en INT8: la cuantización simétrica degrada el coseno por token hasta 0,39, por lo que la carpeta INT8 mantiene visión en FP16 y no ahorra memoria en ese componente.
- Los resultados se midieron en un Apple M4 con código propio del autor; no hay validación independiente ni cifras de latencia o throughput en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en producción ni reportes de terceros.
- Riesgo de alucinación inherente a los modelos de embeddings: la similitud vectorial puede devolver imágenes semánticamente próximas pero sin el texto buscado, especialmente en páginas densas.
- La evaluación OCR se limita a 17 idiomas y a fuentes DejaVu y Liberation sobre Wikipedia; el rendimiento en otras tipografías, idiomas o dominios no está medido.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base EmbeddingGemma 2 de Google antes de uso comercial, ya que la ficha no las detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Embed-OpenVINO
- Versión safetensors: https://huggingface.co/Lucasgitguy-co/LvW-Embed
- Versión ONNX: https://huggingface.co/Lucasgitguy-co/LvW-Embed-ONNX
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Embed-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Profesor Granite: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Profesor Mistral: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
