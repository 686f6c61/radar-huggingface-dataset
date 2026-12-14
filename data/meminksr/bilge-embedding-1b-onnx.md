# meminksr/Bilge-embedding-1B-ONNX

## Resumen

Bilge-embedding-1B-ONNX es una conversión optimizada a formato ONNX del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, publicada por el usuario meminksr. El paquete incluye variantes FP32 e INT8, además de utilidades para cuantización calibrada de los vectores de salida (INT8 a 4x y binaria empaquetada a 32x). Su propósito es facilitar el despliegue en producción sin dependencia de PyTorch ni de la librería Transformers, empleando únicamente onnxruntime, tokenizers y numpy.

El modelo base es un transformer bidireccional de tipo Llama con 1B de parámetros, orientado a similitud semántica y recuperación de información (retrieval), con soporte para turco e inglés. La conversión conserva la cabeza de Mean Pooling y la normalización L2 dentro del grafo ONNX, lo que permite obtener embeddings listos para indexar en bases de datos vectoriales con una única pasada de inferencia.

La relevancia de esta ficha radica en que documenta un caso práctico de optimización de embeddings para CPU: reduce el tamaño en disco de 4837,95 MB (FP32) a 2054,33 MB (INT8), acelera la carga 4,0x y la codificación 1,69x, manteniendo un 100% de Top-1 en el mini-benchmark de retrieval turco y una correlación de coseno de 0,981226 frente al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo Llama con Mean Pooling y normalizacion L2 embebidos en el grafo ONNX |
| Parametros totales | 1B (heredados del modelo base Bilge-embedding-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX FP32, ONNX INT8 (QUInt8 dinamica en MatMul y Gemm), embeddings calibrados INT8 (4x) y binarios empaquetados ubinary (32x) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX (model.onnx FP32, model_int8.onnx INT8) y calibration/int8_ranges.npy |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B emplea una arquitectura transformer bidireccional derivada de Llama, adaptada para generar embeddings de frases mediante Mean Pooling sobre la secuencia de tokens y normalización L2 posterior. La conversión a ONNX integra ambas operaciones dentro del grafo, de modo que la salida del modelo ya es un vector normalizado listo para similitud coseno. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La innovación técnica principal de este paquete es la cuantización calibrada de los vectores de salida, calculada sobre un conjunto de calibración turco multidisciplinar de 167 ejemplos que produce rangos de dimensión (2, 2048) almacenados en calibration/int8_ranges.npy. Esto permite reducir el almacenamiento en bases de datos vectoriales entre 4x y 32x con pérdida mínima de calidad (Pearson 0,98744 para INT8 y 0,98292 para binario frente a FP32). El paquete incluye además todos los scripts de exportación, cuantización, calibración y benchmark para garantizar la reproducibilidad completa.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación de información.
- Extracción de características (feature-extraction) para pipelines de clasificación, clustering y búsqueda semántica.
- Soporte de búsqueda en dos etapas: pre-filtrado rápido con vectores binarios empaquetados (256 bytes por vector) y re-puntuación con vectores INT8 (2048 bytes por vector).
- Inferencia en CPU sin PyTorch ni Transformers, únicamente con onnxruntime, tokenizers y numpy.
- Multilingüe limitado a turco e inglés.
- Compatible con bases de datos vectoriales que acepten vectores float32, int8 o binarios empaquetados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Motor de búsqueda semántica en turco para documentación técnica o bases de conocimiento: el modelo genera embeddings normalizados que pueden indexarse en FAISS o Qdrant y consultarse con similitud coseno, con la ventaja de ejecutarse en CPU sin GPU dedicada.
- Recuperación aumentada (RAG) sobre corpus legales o financieros en turco: los ejemplos de la model card cubren dominios de salud, derecho, finanzas, tecnología y deporte, lo que sugiere un ajuste razonable para dominios especializados.
- Deduplicación y clustering de documentos a gran escala: la cuantización binaria de 32x permite almacenar un millón de vectores en aproximadamente 244 MiB, lo que hace viable el clustering sobre corpus masivos en memoria.
- Sistemas de recomendación basados en contenido: los embeddings de documentos permiten calcular similitud entre ítems y generar recomendaciones sin depender de infraestructura GPU.
- Filtrado de candidatos en pipelines de moderación o clasificación: la búsqueda en dos etapas (binaria + INT8) reduce el coste computacional en la primera fase y mantiene precisión en la re-puntuación.
- Despliegue en entornos con restricciones de dependencias (contenedores ligeros, funciones serverless): al no requerir PyTorch, el paquete reduce el tamaño de la imagen y el tiempo de arranque en frío, con una carga del modelo INT8 de 2,787 s frente a 11,164 s del FP32.
- Búsqueda bilingüe turco-inglés en atención al cliente: el modelo puede indexar FAQs y artículos de ayuda en ambos idiomas y recuperar la respuesta más relevante para consultas de usuarios.

## Benchmarks y rendimiento

Los datos proceden de la model card y se midieron en un entorno Windows local con GPU NVIDIA GeForce RTX 3060 Laptop para PyTorch BF16 y CPUExecutionProvider para ONNX.

| Version | Tamano en disco | Tiempo de carga | Tiempo de encode (retrieval) | Coseno vs PyTorch | Mini-retrieval Top-1 |
|---|---:|---:|---:|---:|---:|
| PyTorch BF16 (CUDA) | 2418,64 MB | 1,666 s | 0,195 s | 1,000000 | 100,0% |
| ONNX FP32 (CPU) | 4837,95 MB | 11,164 s | 4,567 s | 0,999960 | 100,0% |
| ONNX INT8 (CPU) | 2054,33 MB | 2,787 s | 2,706 s | 0,981226 | 100,0% |

| Version | STS positivo medio | STS negativo medio | Margen STS | Clasificacion (intra/inter) | Clustering (intra/inter) |
|---|---:|---:|---:|---:|---:|
| PyTorch BF16 (CUDA) | 0,7794 | 0,2940 | 0,4854 | 0,7517 / 0,4227 | 0,6409 / 0,4778 |
| ONNX FP32 (CPU) | 0,7816 | 0,2956 | 0,4860 | 0,7529 / 0,4228 | 0,6412 / 0,4777 |
| ONNX INT8 (CPU) | 0,7790 | 0,3020 | 0,4770 | 0,7458 / 0,4274 | 0,6277 / 0,4763 |

| Precision del vector | Tamano por vector | Compresion | Memoria para 1M vectores | Mini-retrieval Top-1 | Pearson vs FP32 | Spearman vs FP32 |
|---|---:|---:|---:|---:|---:|---:|
| float32 | 8192 B | 1x | 7,629 GiB | 100,0% | 1,00000 | 1,00000 |
| int8 (calibrado) | 2048 B | 4x | 1,907 GiB | 100,0% | 0,98744 | 0,94323 |
| ubinary (bit-packed) | 256 B | 32x | 0,238 GiB (~244 MiB) | 100,0% | 0,98292 | 0,92482 |
| ubinary + int8 (dos etapas) | 256 + 2048 B | 3,56x | 2,146 GiB | 100,0% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B parámetros en BF16 requiere aproximadamente 2,4 GB en GPU; la variante ONNX INT8 ocupa 2054,33 MB en disco y está pensada para ejecución en CPU, por lo que no requiere VRAM dedicada.
- GPU recomendadas: el benchmark de referencia emplea una NVIDIA GeForce RTX 3060 Laptop para PyTorch BF16; cualquier GPU con al menos 3 GB de VRAM puede ejecutar la variante FP32 o BF16. Para la variante INT8 no se necesita GPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; la variante INT8 está optimizada para CPU.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider o CUDAExecutionProvider), con el wrapper propio bilge_onnx.py incluido en el paquete. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de embeddings y no generativo.
- Latencia y throughput estimados: en el benchmark de referencia, ONNX INT8 en CPU tarda 2,706 s en codificar el conjunto de retrieval y 2,787 s en cargar el modelo; ONNX FP32 tarda 4,567 s y 11,164 s respectivamente; PyTorch BF16 en GPU tarda 0,195 s y 1,666 s. No se proporcionan métricas de throughput (vectores por segundo) más allá de estos tiempos agregados.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings en la información proporcionada. A continuación se comparan características estructurales con alternativas conocidas de la misma categoría, indicando cuando un dato no está disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-embedding-1B-ONNX | 1B | no disponible | tr, en | no disponible | ONNX FP32/INT8 |
| BILGEM-AI/Bilge-embedding-1B (base) | 1B | no disponible | tr, en | no disponible | PyTorch BF16 |
| Alternativas multilingues de embeddings de ~1B (p. ej. familia BGE-M3) | no disponible en esta ficha | no disponible | multilingue | no disponible | safetensors, ONNX |
| Alternativas ligeras de embeddings (p. ej. MiniLM) | ~22M-118M | no disponible | multilingue | no disponible | safetensors, ONNX |

No se han publicado resultados de benchmarks comparativos con modelos de la competencia en la información disponible.

## Limitaciones y advertencias

- La licencia no está disponible en la model card, por lo que no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base BILGEM-AI/Bilge-embedding-1B antes de desplegarlo en producción.
- El soporte de idiomas se limita a turco e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- La cuantización INT8 introduce una pérdida de fidelidad frente a FP32 (coseno 0,981226 frente a PyTorch BF16), aceptable para retrieval pero potencialmente problemática en tareas que requieran alta precisión semántica.
- La cuantización binaria ubinary reduce la correlación de Spearman a 0,92482 frente a FP32; se recomienda usar la búsqueda en dos etapas para mitigar la pérdida de ranking.
- El conjunto de calibración es exclusivamente turco (167 ejemplos), lo que puede sesgar los rangos de cuantización para consultas en inglés.
- No se documentan sesgos conocidos del modelo base ni evaluaciones de robustez frente a alucinaciones o contenido sensible.
- El modelo es de embeddings, no generativo: no soporta tool calling, agentes ni razonamiento multi-paso, a pesar de que la ficha genérica de modelos suela asumirlo.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; conviene realizar una evaluación propia antes de adoptarlo.
- El autor de la conversión (meminksr) no es el desarrollador del modelo base (BILGEM-AI), por lo que la responsabilidad sobre la calidad del artefacto ONNX recae en el conversor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meminksr/Bilge-embedding-1B-ONNX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
