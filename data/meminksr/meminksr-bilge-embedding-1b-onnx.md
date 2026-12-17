# meminksr/meminksr-Bilge-embedding-1B-ONNX

## Resumen

meminksr-Bilge-embedding-1B-ONNX es una conversión comunitaria a ONNX del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, que a su vez es un derivado de Llama de 1B de parámetros adaptado como modelo de sentence-similarity. El paquete incluye dos variantes: FP32 (ONNX) e INT8 con cuantización dinámica QUInt8 de las capas MatMul y Gemm, además de utilidades para cuantizar los vectores de salida a INT8 calibrado y a embeddings binarios (ubinary), con el objetivo de reducir el consumo de memoria en bases de datos vectoriales entre 4x y 32x.

El modelo está orientado a recuperación de información (retrieval) y similitud semántica en turco e inglés, con un cuerpo Llama bidireccional y pooling por media seguido de normalización L2 integrados en el propio grafo ONNX. La relevancia de esta versión radica en que elimina la dependencia de PyTorch y Transformers en producción: solo requiere `onnxruntime`, `tokenizers` y `numpy`, lo que facilita el despliegue en CPU y en entornos con recursos limitados.

No es un lanzamiento oficial de TÜBİTAK BİLGEM ni está afiliado o respaldado por dicha institución; se trata de un derivado independiente mantenido por la comunidad y sujeto a la licencia `bilge-community-1.0`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama bidireccional (encoder) con mean pooling y normalización L2 integrados en el grafo ONNX |
| Parámetros totales | 1B (según el nombre del modelo base; no se detalla el desglose exacto) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (ONNX), INT8 dinámico QUInt8 en MatMul/Gemm; cuantización de vectores de salida a INT8 calibrado y ubinary (bit-packed) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | ONNX (`onnx/model.onnx` FP32 y `onnx/model_int8.onnx` INT8) |

## Arquitectura y entrenamiento

El modelo base es un Llama de 1B de parámetros reconvertido como encoder bidireccional para generar embeddings de frases. En esta versión ONNX, el pooling por media y la normalización L2 están embebidos directamente en el grafo, de modo que la salida ya es un vector normalizado listo para similitud coseno. El paquete incluye además un archivo de calibración `calibration/int8_ranges.npy` de dimensiones (2, 2048) calculado sobre un conjunto de calibración turco multidisciplinar de 167 ejemplos, que permite cuantizar los vectores de salida a INT8 y a binario sin pérdida apreciable de calidad de recuperación.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión a ONNX se realizó con scripts de exportación, cuantización, calibración y benchmark incluidos en el propio repositorio, lo que permite reproducir el proceso completo. La cuantización INT8 se aplica únicamente a las capas MatMul y Gemm mediante cuantización dinámica QUInt8 orientada a CPU x86. El paquete también corrige el `config.json` añadiendo `pad_token_id: 2` (`<|pad|>`) y eliminando la referencia `auto_map` a `modeling_llama_bidirect.py`, que no existe en el paquete ONNX.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica (pipeline `sentence-similarity`).
- Recuperación de información (retrieval) en turco e inglés, con soporte de búsqueda semántica sobre corpus multidisciplinares.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), con similitud coseno integrada.
- Cuantización de vectores de salida a INT8 calibrado (4x de compresión) y a ubinary bit-packed (32x de compresión), con opción de búsqueda en dos etapas (ubinary + INT8).
- Ejecución sin PyTorch ni Transformers: solo `onnxruntime`, `tokenizers` y `numpy`.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles según las etiquetas del repositorio.
- No se mencionan capacidades de generación de texto, tool calling, agentes, visión ni audio; el modelo es exclusivamente de extracción de características y embeddings.

## Casos de uso

- Búsqueda semántica en corpus turcos: el modelo genera embeddings normalizados que permiten indexar documentos y recuperar los más relevantes ante consultas en lenguaje natural, con la ventaja de que la variante INT8 reduce el tamaño en disco a 2054 MB y acelera la carga 4x respecto a FP32.
- Sistemas de preguntas y respuestas sobre documentación técnica: usando `encode_query` y `encode_document` por separado, se puede construir un pipeline de recuperación aumentada (RAG) en turco e inglés sin dependencias de PyTorch en producción.
- Deduplicación y agrupamiento de textos: los embeddings permiten calcular similitud coseno entre pares y aplicar clustering; los benchmarks del autor reportan métricas de clustering interno de 0.6277 y externo de 0.4763 en la variante INT8.
- Clasificación de textos por similitud a prototipos: con embeddings de frases representativas por clase, se puede clasificar documentación o tickets de soporte; el autor reporta 0.7458 de precisión interna y 0.4274 externa en la variante INT8.
- Despliegue en entornos con CPU y memoria limitada: al no requerir PyTorch, el paquete se puede integrar en contenedores ligeros con `onnxruntime` y `tokenizers`, y la cuantización ubinary reduce el almacenamiento de 1 millón de vectores de 7.629 GiB a 0.238 GiB.
- Búsqueda en dos etapas a gran escala: combinando ubinary para una primera fase de filtrado rápido y INT8 para la reordenación, se obtiene un equilibrio entre memoria (3.56x de compresión) y precisión de recuperación.
- Integración con bases de datos vectoriales: los vectores INT8 calibrados y binarios son compatibles con índices que soportan cuantización binaria, lo que permite reducir costes de almacenamiento en producción.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor se midieron en un entorno Windows local: PyTorch BF16 en una NVIDIA GeForce RTX 3060 Laptop GPU, y ONNX FP32 e INT8 en CPU con `CPUExecutionProvider`. El conjunto de evaluación incluye ejemplos del README, un mini-benchmark turco de retrieval de 8 consultas y 20 documentos en cinco dominios (salud, derecho, finanzas, tecnología y deporte), y pares de STS, clasificación y clustering.

### Comparativa de runtime

| Versión | Tamaño en disco | Tiempo de carga | Tiempo de encode en retrieval | Similitud coseno con PyTorch | Argmax README | Mini-retrieval Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| PyTorch BF16 (CUDA) | 2418.64 MB | 1.666 s | 0.195 s | 1.000000 | [0, 2] | 100.0% |
| ONNX FP32 (CPU) | 4837.95 MB | 11.164 s | 4.567 s | 0.999960 | [0, 2] | 100.0% |
| ONNX INT8 (CPU) | 2054.33 MB | 2.787 s (4.0x más rápido) | 2.706 s (1.69x más rápido) | 0.981226 | [0, 2] | 100.0% |

### Métricas por tarea (STS, clasificación y clustering)

| Versión | STS positivo medio | STS negativo medio | Margen STS | Clasificación (interno / externo) | Clustering (interno / externo) |
|---|---:|---:|---:|---:|---:|
| PyTorch BF16 (CUDA) | 0.7794 | 0.2940 | 0.4854 | 0.7517 / 0.4227 | 0.6409 / 0.4778 |
| ONNX FP32 (CPU) | 0.7816 | 0.2956 | 0.4860 | 0.7529 / 0.4228 | 0.6412 / 0.4777 |
| ONNX INT8 (CPU) | 0.7790 | 0.3020 | 0.4770 | 0.7458 / 0.4274 | 0.6277 / 0.4763 |

### Cuantización de vectores de embeddings (salidas ONNX INT8)

| Precisión | Tamaño del vector | Compresión | Memoria para 1M vectores | Mini-retrieval Top-1 | Pearson (vs FP32) | Spearman (vs FP32) |
|---|---:|---:|---:|---:|---:|---:|
| float32 | 8192 B | 1x | 7.629 GiB | 100.0% | 1.00000 | 1.00000 |
| int8 (calibrado) | 2048 B | 4x | 1.907 GiB | 100.0% | 0.98744 | 0.94323 |
| ubinary (bit-packed) | 256 B | 32x | 0.238 GiB (~244 MiB) | 100.0% | 0.98292 | 0.92482 |
| ubinary + int8 (dos etapas) | 256 + 2048 B | 3.56x | 2.146 GiB | 100.0% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra explícita de VRAM; los benchmarks se ejecutaron en CPU para ONNX y en una RTX 3060 Laptop GPU para PyTorch BF16.
- Tamaño en disco: 4837.95 MB para ONNX FP32 y 2054.33 MB para ONNX INT8.
- GPU recomendadas: no se especifican; el paquete está orientado a ejecución en CPU mediante `CPUExecutionProvider` de ONNX Runtime.
- Compatibilidad con GPU de consumo: no hay datos publicados para GPUs concretas más allá de la RTX 3060 Laptop usada con PyTorch BF16.
- Opciones de despliegue: ONNX Runtime (CPU), Text Embeddings Inference (TEI) y endpoints compatibles, según las etiquetas del repositorio; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: en CPU, el encode de retrieval tarda 4.567 s en FP32 y 2.706 s en INT8; la carga tarda 11.164 s en FP32 y 2.787 s en INT8. No se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| meminksr-Bilge-embedding-1B-ONNX | 1B | no disponible | tr, en | bilge-community-1.0 | ONNX (FP32, INT8) | Derivado comunitario, sin PyTorch |
| BILGEM-AI/Bilge-embedding-1B | 1B | no disponible | tr, en | bilge-community-1.0 | PyTorch (BF16) | Modelo base oficial |
| Alternativas de embeddings de 1B en turco | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han proporcionado datos de benchmarks de modelos alternativos de la misma categoría en la información disponible, por lo que no es posible establecer una comparativa cuantitativa con otros modelos de embeddings.

## Limitaciones y advertencias

- El modelo está orientado principalmente a turco e inglés; el rendimiento en otros idiomas no está documentado.
- La cuantización INT8 introduce una pérdida de similitud coseno de aproximadamente 0.019 respecto a PyTorch BF16 (0.981226 frente a 1.000000), lo que puede afectar a tareas de alta precisión.
- La cuantización de vectores a ubinary reduce la correlación de Spearman a 0.92482 frente a FP32, por lo que puede degradar la calidad en escenarios de recuperación muy exigentes.
- No se dispone de información sobre sesgos del modelo base ni sobre riesgos de alucinación, ya que el modelo es de embeddings y no genera texto.
- La licencia `bilge-community-1.0` es una licencia comunitaria de TÜBİTAK Bilge; es necesario revisar sus términos antes de cualquier uso comercial.
- Este repositorio no es un lanzamiento oficial de TÜBİTAK BİLGEM ni está afiliado o respaldado por dicha institución.
- El número de descargas (28) y likes (2) indica un uso muy limitado y poca validación comunitaria.
- La longitud de contexto no está documentada, lo que dificulta planificar el truncado de documentos largos.
- Los benchmarks se realizaron en un entorno local con conjuntos pequeños (8 consultas, 20 documentos), por lo que los resultados pueden no generalizar a corpus mayores.

## Enlaces

- Hugging Face: https://huggingface.co/meminksr/meminksr-Bilge-embedding-1B-ONNX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
