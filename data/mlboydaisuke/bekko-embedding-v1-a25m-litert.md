# mlboydaisuke/bekko-embedding-v1-a25m-LiteRT

## Resumen

bekko-embedding-v1-a25m-LiteRT es la conversión a LiteRT (`.tflite`) del modelo de embeddings `hotchpotch/bekko-embedding-v1-a25m`, publicada por el usuario mlboydaisuke. Se trata de un modelo de embeddings de frase ultraligero orientado a inferencia en dispositivo (on-device), pensado para recuperación de información y pipelines RAG que deben funcionar completamente offline sobre CPU. El modelo original deriva de la familia ModernBERT y produce vectores de 384 dimensiones con normalización L2 integrada en el grafo.

El dato técnico más relevante es su reparto de parámetros: 123M totales, de los cuales solo 25M son activos por token, ya que el resto corresponde a la tabla de embeddings. Esta asimetría permite un modelo con vocabulario amplio y coste de cómputo reducido, algo adecuado para entornos con memoria y CPU limitadas. La conversión incluye mean pooling y normalización L2 dentro del grafo, de modo que una llamada devuelve directamente un embedding listo para comparar por producto escalar.

La relevancia actual reside en la combinación de tamaño reducido (artefacto de 142 MB en la variante int8 recomendada), soporte de más de 100 idiomas con especial solidez en japonés, y compatibilidad de espacio vectorial con el modelo PyTorch original, lo que permite indexar en servidor y consultar en dispositivo sin reconstruir el índice. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) porque no es un modelo generativo, sino un encoder de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder estilo ModernBERT (modelo base: hotchpotch/bekko-embedding-v1-a25m) |
| Parametros totales | 123M |
| Parametros activos | 25M por token (el resto corresponde a la tabla de embeddings) |
| Longitud de contexto | 512 tokens en el grafo estático LiteRT (el modelo original admite 8192) |
| Tipos de cuantizacion | int8 dynamic-range (FC + tabla de embeddings); tabla de embeddings int8 con cómputo float |
| Idiomas soportados | Más de 100 idiomas, con rendimiento destacado en japonés |
| Licencia | MIT |
| Formato de pesos | `.tflite` (LiteRT); tokenizador disponible vía `transformers` desde el repo base |
| Dimension de embedding | 384 (normalizado L2); truncable Matryoshka a 256 / 128 / 64 |
| Firmas de entrada | `embed_64`, `embed_128`, `embed_256`, `embed_512` (batch 1, shapes estáticos) |
| Tamano del artefacto | 142 MB (wi8fc, recomendado) / 214 MB (embt8) |
| RAM pico al cargar | 225 MiB (wi8fc) / 575 MiB (embt8), con las cuatro firmas cargadas |
| Prefijos de tarea | Ninguno (entrenado sin `query:` / `passage:`) |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder transformer de la familia ModernBERT, adaptado como sentence-transformer para producir embeddings de frase. La característica estructural más singular es la relación entre parámetros totales y activos: de los 123M parámetros, únicamente 25M participan en el cómputo por token, mientras que el grueso restante corresponde a la tabla de embeddings del vocabulario multilingüe. Esto reduce el coste de FLOPs por token a costa de un mayor peso en disco y memoria de la tabla.

La conversión a LiteRT aplica cuantización int8 en dos recetas: `wi8fc` cuantiza tanto las capas fully-connected como la tabla de embeddings (142 MB), mientras que `embt8` cuantiza solo la tabla y mantiene el cómputo en float (214 MB), siendo el análogo exacto de los artefactos ONNX/OpenVINO por defecto del repositorio original. El grafo incorpora mean pooling sobre posiciones válidas y normalización L2, y las posiciones de padding quedan completamente enmascaradas, de forma que el resultado es idéntico bit a bit independientemente de la firma utilizada. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de embeddings de frase de 384 dimensiones, normalizados L2, listos para similitud coseno mediante producto escalar.
- Recuperación de información y búsqueda semántica multilingüe (más de 100 idiomas), con rendimiento especialmente cuidado en japonés.
- Soporte de truncamiento Matryoshka: los vectores pueden recortarse a 256, 128 o 64 dimensiones y renormalizarse, verificado sobre JSTS para todas las variantes.
- Inferencia completamente offline en CPU, sin dependencia de red ni de aceleradores.
- Compatibilidad de espacio vectorial con el modelo PyTorch de referencia: un índice construido con el modelo original puede consultarse con el artefacto int8.
- Procesamiento por lotes de tamaño 1 con shapes estáticos en cuatro longitudes (64, 128, 256, 512), enrutando cada texto a la firma más pequeña que lo contenga.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de extracción de características.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: el artefacto de 142 MB y 225 MiB de RAM pico permite indexar y consultar documentación local en un teléfono o tableta sin conexión, usando similitud coseno sobre vectores de 384 dimensiones.
- RAG en el borde con índice en servidor: los documentos se codifican con el modelo PyTorch en el backend y las consultas se resuelven en dispositivo con el artefacto int8, esquema validado con nDCG@10 de 0.9186 frente al control de 0.9179.
- Asistentes de atención al cliente offline: la ausencia de prefijos de tarea simplifica la integración, ya que tanto consultas como pasajes se codifican como texto plano, y el modelo cubre conversaciones en más de 100 idiomas.
- Deduplicación y agrupamiento de documentos en pipelines de ingesta: la normalización L2 integrada en el grafo permite comparar directamente las salidas y usar umbrales de similitud fijos sin preprocesado adicional.
- Búsqueda multilingüe en catálogos japoneses: con JSTS en 0.8179 y capacidad de recuperación cross-lingual verificada, resulta adecuado para comercio electrónico o bases de conocimiento con contenido mixto japonés-inglés.
- Filtrado previo en sistemas de recomendación de bajo consumo: la latencia de 23 ms en `embed_128` sobre un M4 Max con 16 hilos permite puntuar candidatos en tiempo real dentro de un proceso de aplicación.
- Indexación de contenido con restricciones de memoria en dispositivos empotrados: la variante `embt8` con 575 MiB pico cubre escenarios donde se prioriza la fidelidad vectorial sobre el ahorro de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de generación. Los datos de evaluación facilitados son de recuperación y similitud semántica:

| Prueba | Referencia PyTorch fp32 | wi8fc (int8) | embt8 |
|---|---|---|---|
| JSTS Spearman, 384 dims | 0.8175 | 0.8179 | 0.8175 |
| JSTS Spearman, 256 dims | 0.8169 | 0.8174 | 0.8167 |
| JSTS Spearman, 128 dims | 0.8190 | 0.8192 | 0.8189 |
| JSTS Spearman, 64 dims | 0.8178 | 0.8173 | 0.8176 |
| JSQuAD retrieval nDCG@10 | 0.9179 | 0.9310 | 0.9179 |
| JSQuAD retrieval hit@1 | 0.840 | 0.873 | 0.840 |
| STS17 en-en (100 pares) | referencia | 0.886 | no disponible |
| STS17 ko-ko (100 pares) | referencia | 0.885 | no disponible |
| STS17 es-en (100 pares) | referencia | 0.767 | no disponible |
| STS17 en-ar (100 pares) | referencia | 0.733 | no disponible |

En latencia, medida en CPU con XNNPACK y mediana de 10 ejecuciones sobre firmas al 75% de ocupación en un M4 Max con 16 hilos: 23 ms para `embed_128` y 36 ms para `embed_512` en wi8fc; 23 ms y 38 ms respectivamente en embt8. El autor advierte que el corpus de JSQuAD es una submuestra y que con 150 consultas no se resuelven diferencias por debajo de un par de puntos porcentuales, por lo que la afirmación sostenible es "no peor que la referencia".

## Requisitos de hardware

- VRAM/RAM estimada: 225 MiB de pico en la variante wi8fc y 575 MiB en embt8, con las cuatro firmas cargadas simultáneamente.
- La memoria escala con las firmas presentes en el fichero, no con las que se invocan: el intérprete asigna y empaqueta con XNNPACK todos los subgrafos al crear la instancia.
- No requiere GPU: está diseñado para CPU con XNNPACK. Funciona en Apple Silicon (medido en M4 Max), x86 y ARM de consumo.
- Cabe holgadamente en cualquier GPU de consumo y en dispositivos móviles; no se proporcionan datos de inferencia en GPU.
- Opciones de despliegue: intérprete LiteRT (`ai_edge_litert.interpreter.Interpreter`) con `get_signature_runner`; tokenizador mediante `transformers.AutoTokenizer` desde el repositorio base.
- Throughput: no disponible como métrica agregada; la latencia por embedding individual es de 23 a 38 ms según firma en el hardware citado.
- Se construyó y midió una variante fp16 que no se distribuye: XNNPACK expande los pesos fp16 a fp32 por firma, alcanzando 2,4 GiB de pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| bekko-embedding-v1-a25m-LiteRT | 123M totales, 25M activos | 512 en grafo (8192 en original) | 384, Matryoshka | MIT | `.tflite` on-device |
| hotchpotch/bekko-embedding-v1-a25m (original) | 123M totales, 25M activos | 8192 | 384, Matryoshka | MIT | PyTorch / ONNX / OpenVINO |
| Modelos de embeddings multilingües de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más pertinente es con el modelo base del que deriva: misma arquitectura, mismos parámetros y misma licencia, con la diferencia de que la versión LiteRT limita el contexto a 512 tokens por el grafo estático y gana portabilidad on-device. No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Contexto limitado a 512 tokens en el artefacto LiteRT: los textos más largos deben trocearse y combinarse (media o máximo por fragmento), aunque el modelo original admite 8192.
- El grafo estático calcula todas las posiciones de la firma elegida, por lo que conviene enrutar cada texto a la firma más pequeña que lo contenga para no desperdiciar cómputo.
- La memoria pico depende de las firmas incluidas en el fichero y no de las utilizadas; cargar las cuatro implica el consumo completo indicado.
- No es un modelo generativo: no produce texto, no razona en múltiples pasos y no soporta tool calling ni function calling.
- Riesgo de alucinación no aplicable en sentido estricto, pero sí de recuperación incorrecta cuando la consulta cae fuera del dominio o del idioma cubierto; los resultados de STS17 es-en (0.767) y en-ar (0.733) son notablemente inferiores a los de en-en (0.886) y ko-ko (0.885).
- Los números de JSQuAD proceden de un corpus submuestreado y de 150 consultas, por lo que no son comparables con benchmarks publicados.
- No se han publicado datos sobre sesgos del modelo ni sobre la composición del dataset de entrenamiento en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones del modelo base y de las dependencias de LiteRT en producción.
- Las descargas del repositorio son muy bajas (50) y no consta validación externa, lo que desaconseja adoptarlo en producción sin una evaluación propia sobre el dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/bekko-embedding-v1-a25m-LiteRT
- Modelo base: https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- LiteRT (documentación de Google AI Edge): https://ai.google.dev/edge/litert
- JGLUE (benchmark de japonés, incluye JSTS): https://github.com/yahoojapan/JGLUE
