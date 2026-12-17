# meminksr/Bilge-embedding-1B-ONNX

## Resumen

Bilge-embedding-1B-ONNX es una exportación optimizada a ONNX del modelo de embeddings `BILGEM-AI/Bilge-embedding-1B`, desarrollado por BILGEM (TÜBİTAK, Turquía) y empaquetado por el usuario `meminksr`. El objetivo es ofrecer un paquete de despliegue sin dependencia de PyTorch ni de `transformers`, pensado para producción en CPU mediante `onnxruntime`, con variantes FP32 e INT8 y soporte de embeddings binarios calibrados.

El modelo subyacente es un transformer bidireccional basado en la arquitectura Llama, con pooling por media y normalización L2 embebidos directamente en el grafo ONNX. Genera vectores de 2048 dimensiones (8192 bytes en FP32) orientados a similitud semántica, recuperación (retrieval), clasificación y clustering en turco e inglés.

Su relevancia actual radica en la reducción de huella: la versión INT8 ocupa 2054,33 MB frente a 4837,95 MB del FP32 (2,36x menor), carga 4,0x más rápido y codifica 1,69x más rápido en CPU, con una concordancia coseno de 0,981226 respecto al modelo PyTorch BF16 original. Además, la cuantización calibrada de los vectores de salida reduce la memoria en bases vectoriales entre 4x y 32x manteniendo un 100% de Top-1 en el mini-benchmark de retrieval del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo Llama (base: BILGEM-AI/Bilge-embedding-1B) |
| Parametros totales | 1B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX FP32, ONNX INT8 (QUInt8 dinámico en capas MatMul y Gemm); cuantización de vectores de salida a int8 calibrado (4x) y ubinary bit-packed (32x) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | ONNX (`onnx/model.onnx` FP32, `onnx/model_int8.onnx` INT8); calibración en `calibration/int8_ranges.npy` |

## Arquitectura y entrenamiento

El paquete se construye sobre `BILGEM-AI/Bilge-embedding-1B`, un modelo de embeddings con cuerpo Llama bidireccional. La exportación ONNX incluye en el propio grafo el mean pooling y la normalización L2, de modo que la salida es directamente el vector de embedding normalizado, sin post-procesado en Python. El paquete INT8 aplica cuantización dinámica QUInt8 sobre las capas MatMul y Gemm, orientada a CPU x86.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO para el modelo base. Sí se documenta que la cuantización de vectores de salida emplea un conjunto de calibración multidisciplinar de 167 ejemplos en turco, que produce rangos `(2, 2048)` almacenados en `calibration/int8_ranges.npy`. El paquete también corrige el `config.json`: añade `"pad_token_id": 2` (`<|pad|>`) coherente con el tokenizer y elimina el campo `auto_map` que referenciaba `modeling_llama_bidirect.py`, ausente en el paquete ONNX.

## Capacidades

- Generación de embeddings de texto para similitud semántica (pipeline `sentence-similarity`).
- Recuperación de información (retrieval) sobre corpus en turco e inglés.
- Clasificación de pares de texto y clustering semántico.
- Codificación separada de consultas y documentos (`encode_query` / `encode_document`) mediante la clase `BilgeOnnxEmbedder`.
- Cuantización de los vectores de salida a int8 calibrado y a ubinary bit-packed, con búsqueda en dos etapas (pre-filtrado Hamming con ubinary y reordenación con int8).
- Inferencia sin PyTorch ni `transformers`: solo requiere `onnxruntime`, `tokenizers` y `numpy`.
- Compatibilidad con `text-embeddings-inference` y endpoints (según los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica en corpus turcos: el modelo permite indexar documentos en turco y recuperar los más relevantes ante consultas en lenguaje natural, con la ventaja de que la versión INT8 reduce el coste de codificación en CPU 1,69x frente a FP32.
- Sistemas de preguntas y respuestas sobre base documental (RAG): `encode_query` y `encode_document` separan las representaciones de consulta y pasaje, lo que encaja con el patrón habitual de pipelines RAG; el paquete ONNX evita desplegar PyTorch en el servidor de inferencia.
- Deduplicación y agrupamiento de documentos: los vectores normalizados permiten clustering por similitud coseno; en el benchmark del autor, la métrica de clustering interna es 0,6277 en INT8 frente a 0,6409 en PyTorch BF16.
- Búsqueda vectorial a gran escala con memoria limitada: la cuantización ubinary reduce cada vector a 256 bytes (32x menos que FP32), de modo que 1 millón de vectores ocupan aproximadamente 0,238 GiB, y el pre-filtrado Hamming seguido de reordenación int8 mantiene el 100% de Top-1 en el mini-benchmark.
- Clasificación de textos por similitud: la tabla de benchmarks reporta 0,7458 de precisión interna en clasificación con INT8, lo que permite usar el modelo como clasificador zero-shot por comparación con prototipos.
- Filtrado de contenido en plataformas en turco: la combinación de embeddings binarios para cribado rápido y vectores int8 para verificación permite descartar candidatos en dos etapas con un coste de memoria bajo.
- Despliegue en entornos sin GPU: al ejecutarse con `CPUExecutionProvider` y sin dependencias de PyTorch, es adecuado para servidores x86 o contenedores ligeros donde no hay acelerador disponible.

## Benchmarks y rendimiento

Los datos provienen del mini-benchmark del autor, medido en Windows local: PyTorch BF16 sobre una NVIDIA GeForce RTX 3060 Laptop GPU, y ONNX FP32 e INT8 sobre CPU (`CPUExecutionProvider`). El conjunto de evaluación incluye los ejemplos del README (2 consultas / 4 documentos), un mini-benchmark de retrieval en turco con 8 consultas y 20 documentos de 5 dominios (salud, derecho, finanzas, tecnología y deporte), y pares de STS, clasificación y clustering.

### Comparativa de runtime

| Versión | Tamaño en disco | Tiempo de carga | Tiempo de encode (retrieval) | Concordancia coseno con PyTorch | Mini-retrieval Top-1 |
|---|---:|---:|---:|---:|---:|
| PyTorch BF16 (CUDA) | 2418,64 MB | 1,666 s | 0,195 s | 1,000000 | 100,0% |
| ONNX FP32 (CPU) | 4837,95 MB | 11,164 s | 4,567 s | 0,999960 | 100,0% |
| ONNX INT8 (CPU) | 2054,33 MB | 2,787 s | 2,706 s | 0,981226 | 100,0% |

### Métricas por tarea

| Versión | STS positivo (media) | STS negativo (media) | Margen STS | Clasificación (dentro / fuera) | Clustering (dentro / fuera) |
|---|---:|---:|---:|---:|---:|
| PyTorch BF16 (CUDA) | 0,7794 | 0,2940 | 0,4854 | 0,7517 / 0,4227 | 0,6409 / 0,4778 |
| ONNX FP32 (CPU) | 0,7816 | 0,2956 | 0,4860 | 0,7529 / 0,4228 | 0,6412 / 0,4777 |
| ONNX INT8 (CPU) | 0,7790 | 0,3020 | 0,4770 | 0,7458 / 0,4274 | 0,6277 / 0,4763 |

### Cuantización de los vectores de salida (sobre salidas ONNX INT8)

| Precisión | Tamaño de vector | Compresión | Memoria para 1M de vectores | Mini-retrieval Top-1 | Pearson (vs FP32) | Spearman (vs FP32) |
|---|---:|---:|---:|---:|---:|---:|
| float32 | 8192 B | 1x | 7,629 GiB | 100,0% | 1,00000 | 1,00000 |
| int8 (calibrado) | 2048 B | 4x | 1,907 GiB | 100,0% | 0,98744 | 0,94323 |
| ubinary (bit-packed) | 256 B | 32x | 0,238 GiB (~244 MiB) | 100,0% | 0,98292 | 0,92482 |
| ubinary + int8 (dos etapas) | 256 + 2048 B | 3,56x | 2,146 GiB | 100,0% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no se requiere GPU para las variantes ONNX; el paquete está orientado a CPU. El modelo base en PyTorch BF16 ocupa 2418,64 MB en disco y se ejecutó en una RTX 3060 Laptop GPU.
- GPU recomendadas: no disponible como recomendación del autor; la única GPU documentada en las mediciones es una NVIDIA GeForce RTX 3060 Laptop.
- Cabe en GPU de consumo: sí, el modelo base de 1B en BF16 (2418,64 MB) cabe en GPUs de consumo con al menos 4 GB de VRAM; las variantes ONNX están pensadas para CPU.
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider), `text-embeddings-inference` (según los tags), endpoints compatibles, y el script `bilge_onnx.py` incluido en el paquete; también hay scripts de conversión y Docker en el repositorio de GitHub del autor.
- Latencia y throughput: en CPU, ONNX INT8 codifica el conjunto de retrieval en 2,706 s frente a 4,567 s de ONNX FP32 (1,69x más rápido) y carga en 2,787 s frente a 11,164 s (4,0x más rápido). El tiempo de encode en CUDA con PyTorch BF16 fue de 0,195 s. No se reportan valores de throughput (tokens/s) ni latencias por petición individual.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos de embeddings alternativos (por ejemplo, familia E5, BGE o multilingual-e5). La única comparación documentada es interna, entre las tres variantes del propio paquete (PyTorch BF16, ONNX FP32 y ONNX INT8), cuyos datos figuran en la sección de benchmarks.

## Limitaciones y advertencias

- Cobertura lingüística limitada a turco e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- La cuantización INT8 introduce una pérdida de concordancia coseno de 0,981226 frente al modelo PyTorch BF16 original, con una caída del margen STS de 0,4854 a 0,4770 y del clustering interno de 0,6409 a 0,6277.
- Los benchmarks se realizaron sobre conjuntos pequeños (8 consultas / 20 documentos en el mini-retrieval), por lo que no son extrapolables a corpus de producción.
- La licencia `bilge-community-1.0` (TÜBİTAK Bilge Community License Agreement) es una licencia "other" con términos propios; es necesario revisar `bilge.gov.tr/license` antes de cualquier uso comercial.
- El paquete elimina `auto_map` del `config.json`, por lo que no es cargable directamente con `transformers` mediante código remoto; requiere el script `bilge_onnx.py` o `onnxruntime` directo.
- No se dispone de información sobre sesgos, riesgo de alucinación en tareas generativas (el modelo es de embeddings, no generativo) ni sobre la longitud máxima de contexto soportada.
- El repositorio tiene un uso muy bajo (28 descargas, 2 likes) y fue creado en diciembre de 2026, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/meminksr/Bilge-embedding-1B-ONNX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Repositorio GitHub (scripts, Docker, conversión): https://github.com/meminksr/bilge-embedding-1b-onnx
- Licencia: https://bilge.gov.tr/license
