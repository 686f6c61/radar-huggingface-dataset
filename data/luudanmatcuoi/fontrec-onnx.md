# luudanmatcuoi/fontrec-onnx

## Resumen

fontrec-onnx es una exportación a ONNX del modelo seproDev/fontrec, un extractor de características de imagen orientado al reconocimiento e identificación de tipografías (fuentes) a partir de líneas de texto presentes en imágenes. Lo publica el usuario luudanmatcuoi como modelo derivado cuantizado del original, y su propósito es habilitar inferencia multiplataforma y en navegador mediante ONNX Runtime y ONNX Runtime Web.

El modelo base emplea una arquitectura ConvNeXt-Base con average pooling y una capa lineal final que proyecta a un vector de 512 dimensiones L2-normalizado. Se entrenó con pérdida CosFace sobre aproximadamente 300.000 clases de fuentes, principalmente con imágenes sintéticas de texto superpuesto a fotogramas de vídeo con efectos y compresión. La entrada es una imagen RGB de 128x512 píxeles en formato uint8 (0..255), y la salida es un embedding de 512 float32.

Es relevante ahora porque permite ejecutar identificación de fuentes sin GPU y sin servidor, con variantes INT8 de ~84,9 MB y FP16 de ~168,2 MB, y porque no incluye un catálogo de fuentes: nuevas tipografías se añaden sin reentrenar, comparando el embedding de la imagen con los embeddings de una colección propia. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Base con average pooling y capa lineal a 512 dimensiones (base: seproDev/fontrec) |
| Parametros totales | 88M (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 128x512x3 (uint8 RGB). Las líneas más largas se dividen en ventanas y se promedian |
| Tipos de cuantizacion | FP16 (float16) e INT8 (QUInt8, cuantización dinámica) |
| Idiomas soportados | no disponible como campo de idiomas; el modelo base se entrenó con texto en latino, japonés, coreano y chino |
| Licencia | Apache 2.0 (pesos ConvNeXt preentrenados de Meta, MIT) |
| Formato de pesos | ONNX (fontrec_q8.onnx y fontrec_fp16.onnx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ConvNeXt-Base con average pooling global y una capa lineal que reduce a 512 dimensiones, con un total de 88M de parámetros. La entrada es un tensor `image` uint8 de forma `[batch, 128, 512, 3]` en RGB con rango 0..255; la permutación de canales y la normalización ImageNet están embebidas dentro del grafo ONNX. La salida es un tensor `embedding` float32 de forma `[batch, 512]` con vectores unitarios L2-normalizados. Para líneas de texto más largas que 512 píxeles, el modelo base divide la línea en ventanas y promedia los resultados.

El entrenamiento del modelo base usó pérdida CosFace sobre aproximadamente 300.000 clases de fuentes, mayoritariamente con imágenes sintéticas: texto renderizado sobre fotogramas de vídeo con efectos (contornos, sombras, distorsión) y daño por compresión. Al final del entrenamiento se mezclaron imágenes reales con fuentes conocidas. La exportación ONNX no introdujo reentrenamiento ni modificación de pesos más allá de la conversión de precisión: primero se exportó a FP32 con `torch.onnx.export` (opset 17, eje de batch dinámico), luego se convirtió a FP16 con `onnxconverter_common.float16.convert_float_to_float16` y finalmente se cuantizó a INT8 con `onnxruntime.quantization.quantize_dynamic` usando `QuantType.QUInt8`.

## Capacidades

- Extracción de embeddings de imagen de 512 dimensiones L2-normalizados para búsqueda por similitud.
- Identificación de tipografías mediante comparación de vectores contra una colección propia de fuentes (sin catálogo incluido en el modelo).
- Aprendizaje métrico (metric learning): imágenes de la misma fuente o fuentes similares producen vectores cercanos.
- Tolerancia a efectos propios de vídeo: contornos, sombras, distorsión y artefactos de compresión.
- Soporte de texto en latino, japonés, coreano y chino según el entrenamiento del modelo base.
- Inferencia en navegador y cliente mediante ONNX Runtime / ONNX Runtime Web, con eje de batch dinámico.
- No dispone de generación de texto, tool calling, capacidades de agente ni modo de razonamiento; su tarea es exclusivamente de extracción de características.

## Casos de uso

- Identificación de fuentes en catálogos editoriales: se precalculan embeddings de la colección de fuentes licenciadas y se compara el embedding de una imagen de muestra para recuperar las candidatas más cercanas (top-k por similitud coseno).
- Búsqueda inversa de tipografías en aplicaciones web: con ONNX Runtime Web y la variante INT8 (~84,9 MB), el usuario puede subir una imagen de texto y obtener fuentes similares directamente en el navegador sin enviar datos a un servidor.
- Análisis de tipografía en vídeo y señalética: el entrenamiento con texto superpuesto a fotogramas, efectos y compresión hace al modelo adecuado para detectar fuentes en rótulos, carteles de título y subtítulos de vídeo.
- Catalogación y moderación de contenido gráfico: extraer embeddings de miles de imágenes para agruparlas por familia tipográfica y detectar uso sistemático de una fuente concreta en una plataforma.
- Herramientas de diseño para desarrolladores: sugerir fuentes alternativas de código abierto a partir de una captura de pantalla, comparando el embedding contra un índice de fuentes libres.
- Indexación offline en dispositivos con CPU: la cuantización dinámica INT8 y el modelo de 88M permiten integrar la extracción de características en pipelines locales o en servidores sin GPU para procesamiento por lotes.
- Investigación en recuperación de imágenes por similitud: servir como codificador base en experimentos de metric learning y evaluación de recuperación top-k sobre colecciones de fuentes.

## Benchmarks y rendimiento

La model card del modelo base publica precisión de recuperación (porcentaje de veces que la fuente correcta aparece en top 1, 5 y 20) buscando imágenes reales contra un índice de 1,3M fuentes (las copias renombradas de la fuente correcta cuentan como acierto):

| Imágenes | Top 1 | Top 5 | Top 20 |
|---|---|---|---|
| Japonés, coreano, chino | 64% | 80% | 86% |
| Latino | 29% | 45% | 58% |
| Imágenes de producto de una tienda de fuentes | 79% | 87% | 90% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas específicas de las variantes ONNX cuantizadas frente al original.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 88M de parámetros; la variante FP16 (~168,2 MB en disco) requiere aproximadamente 0,2-0,4 GB de memoria en inferencia; la variante INT8 (~84,9 MB) reduce esa huella. No se han publicado cifras oficiales de VRAM.
- GPU recomendadas: no hay GPU específicas indicadas en la información disponible; el modelo está pensado para CPU y para inferencia en navegador con ONNX Runtime Web.
- Cabe en GPU de consumo: sí, por tamaño (88M de parámetros), cualquier GPU con al menos 1 GB de memoria libre debería poder ejecutarlo; no hay pruebas publicadas en modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: ONNX Runtime (Python, C++, móvil) y ONNX Runtime Web para navegador, con las variantes fontrec_q8.onnx y fontrec_fp16.onnx. La model card del export recomienda la variante INT8 para web y CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de identificación de fuentes con los que realizar una comparativa cuantitativa. El único punto de referencia explicitado es el propio modelo base:

| Modelo | Parametros | Entrada | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| luudanmatcuoi/fontrec-onnx (INT8) | 88M (base) | 128x512x3 uint8 RGB | embedding 512 L2-normalizado | Apache 2.0 | ONNX (~84,9 MB) |
| luudanmatcuoi/fontrec-onnx (FP16) | 88M (base) | 128x512x3 uint8 RGB | embedding 512 L2-normalizado | Apache 2.0 | ONNX (~168,2 MB) |
| seproDev/fontrec (base) | 88M | 128x512x3 uint8 RGB | embedding 512 L2-normalizado | Apache 2.0 | safetensors (FP16) |

Otros modelos de identificación de tipografías: no disponible.

## Limitaciones y advertencias

- Texto muy pequeño (por debajo de aproximadamente 24 px de altura) y texto vertical fueron los casos menos precisos en las pruebas del modelo base.
- Letras con acentos apilados, como en vietnamita, estaban en su mayoría ausentes del texto de entrenamiento.
- Otros sistemas de escritura, como cirílico, árabe o tailandés, no han sido probados.
- La precisión en alfabeto latino es baja frente a un índice de 1,3M fuentes (top 1 del 29%); el propio autor indica que una colección de fuentes más pequeña da mejores resultados.
- El modelo no contiene un catálogo de fuentes: requiere construir y mantener un índice propio de embeddings de fuentes para comparar.
- Riesgo de confusión entre tipografías visualmente muy similares, inherente a la tarea y acentuado con colecciones grandes.
- No se han publicado métricas de degradación tras la cuantización INT8 ni de las variantes ONNX respecto al modelo base.
- La licencia Apache 2.0 permite uso comercial; debe conservarse el aviso de licencia MIT de los pesos ConvNeXt preentrenados de Meta (véanse `LICENSE` y `NOTICE` del modelo base).
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-30: es una publicación reciente sin validación comunitaria conocida.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/luudanmatcuoi/fontrec-onnx
- Modelo base: https://huggingface.co/seproDev/fontrec
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la búsqueda web proporcionada.
