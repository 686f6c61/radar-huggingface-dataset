# meminksr/Bilge-embedding-1B-ONNX

## Resumen

Bilge-embedding-1B-ONNX es una conversión a ONNX del modelo de embeddings `BILGEM-AI/Bilge-embedding-1B`, mantenida de forma independiente por el usuario `meminksr`. Se trata de un modelo bi-encoder de tipo Llama bidireccional con 1.000 millones de parámetros aproximados, diseñado para generar embeddings de frases y documentos orientados a recuperación de información (retrieval), similitud semántica y extracción de características. El paquete incluye variantes en FP32 e INT8 dinámico, además de cuantización calibrada de los propios vectores de embedding (INT8 a 4x y binaria a 32x de compresión).

La relevancia de esta conversión radica en que elimina la dependencia de PyTorch y de la librería `transformers` en producción: la inferencia se realiza únicamente con `onnxruntime`, `tokenizers` y `numpy`. Según la model card, la variante INT8 ocupa 2054,33 MB frente a los 4837,95 MB del ONNX FP32, es 1,69 veces más rápida en codificación sobre CPU y 4,0 veces más rápida en carga, manteniendo un 100 % de Top-1 en el mini-benchmark de retrieval turco y una similitud coseno de 0,981226 respecto al modelo original en BF16.

El modelo está orientado principalmente al turco, con soporte declarado también para inglés, y se distribuye bajo la licencia comunitaria `bilge-community-1.0` de TÜBİTAK BİLGEM. No es una versión oficial del organismo: la propia model card aclara que se trata de un derivado comunitario no afiliado ni respaldado por TÜBİTAK BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama bidireccional (bidirectional Llama backbone) con mean pooling y normalización L2 embebidos en el grafo ONNX |
| Parametros totales | Aproximadamente 1B (según el nombre del modelo base; el dato exacto no está desglosado en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX FP32, ONNX INT8 dinámico (QUInt8 en capas MatMul y Gemm); cuantización calibrada de embeddings a INT8 (4x) y binaria bit-packed (32x); opción de búsqueda en dos etapas binaria + INT8 |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | `bilge-community-1.0` (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | ONNX (`onnx/model.onnx` en FP32 y `onnx/model_int8.onnx` en INT8); calibración en `calibration/int8_ranges.npy` |
| Dimension de embedding | 2048 (deducido de la forma `(2, 2048)` de los rangos de calibración) |
| Tamano del repositorio | 7,2 GB |
| Libreria | onnx |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Llama con atención bidireccional, lo que permite que cada token atienda a todos los demás sin máscara causal, algo habitual en modelos de embeddings y distinto de los Llama generativos. Sobre la salida del backbone se aplica mean pooling y posteriormente normalización L2; en esta conversión ONNX ambas operaciones están integradas directamente en el grafo, de modo que la salida del modelo ya es un vector normalizado listo para similitud coseno. El modelo original se distribuye en BF16 y la conversión FP32 muestra una similitud coseno de 0,999960 frente a él.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos no aparecen en la información proporcionada. La innovación técnica destacable de este paquete es la cuantización calibrada de los embeddings: se calculó un conjunto de rangos `(2, 2048)` sobre 167 ejemplos turcos de múltiples dominios, lo que permite reducir el almacenamiento en bases de datos vectoriales entre 4x y 32x con pérdidas mínimas de rendimiento. También se corrigió el `config.json` añadiendo `"pad_token_id": 2` y eliminando la referencia a `modeling_llama_bidirect.py` en `auto_map`, que no existe en el paquete ONNX.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica, búsqueda y recuperación de información.
- Extracción de características (feature extraction) a partir de texto en turco e inglés.
- Retrieval denso: el modelo produce vectores normalizados de 2048 dimensiones aptos para búsqueda por similitud coseno.
- Soporte de embeddings cuantizados: INT8 calibrado (4x de compresión) y binario bit-packed (32x de compresión), con búsqueda en dos etapas opcional.
- Ejecución sin PyTorch ni `transformers`: solo requiere `onnxruntime`, `tokenizers` y `numpy`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face (tag `endpoints_compatible`).
- No dispone de capacidades generativas, de razonamiento multi-paso, de tool calling ni de visión: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en corpus turcos: el modelo genera embeddings normalizados de 2048 dimensiones que pueden indexarse en bases vectoriales como FAISS, Qdrant o Milvus para recuperar documentos relevantes ante consultas en lenguaje natural, con la ventaja de que la variante INT8 reduce el espacio en disco a 2054 MB.
- Sistemas de preguntas y respuestas sobre documentación (RAG): se usa como componente de recuperación en pipelines de RAG en turco, codificando tanto las consultas como los fragmentos de documentos y seleccionando los más similares antes de pasarlos a un modelo generativo.
- Deduplicación y agrupamiento de documentos: los embeddings permiten detectar textos casi duplicados o agrupar noticias, incidencias o tickets por similitud semántica, usando las métricas de clustering reportadas en la model card.
- Clasificación de textos por similitud: comparando el embedding de un texto con embeddings de prototipos por clase se puede construir un clasificador de bajo coste sin entrenamiento adicional, útil para categorizar reclamaciones o correos.
- Despliegue en entornos sin GPU: al funcionar únicamente con `onnxruntime` sobre CPU y ofrecer una variante INT8 con carga 4 veces más rápida, es adecuado para servicios en contenedores ligeros o servidores sin aceleración hardware.
- Búsqueda a gran escala con memoria limitada: la cuantización binaria de 256 bytes por vector permite indexar un millón de vectores en aproximadamente 238 MiB, lo que habilita recuperación aproximada en entornos con restricciones de RAM y un refinamiento posterior con INT8 o FP32.
- Filtrado previo en pipelines de moderación o recomendación: el modelo puede puntuar la afinidad entre una consulta y un catálogo de contenidos en turco para ordenar resultados antes de un ranking más costoso.

## Benchmarks y rendimiento

Los datos provienen de la model card y se midieron en un entorno Windows local: PyTorch BF16 sobre una NVIDIA GeForce RTX 3060 Laptop GPU, y ONNX FP32 e INT8 sobre CPUExecutionProvider. El conjunto de evaluación incluye ejemplos del README, un mini-benchmark de retrieval turco con 8 consultas y 20 documentos de cinco dominios (salud, derecho, finanzas, tecnología y deporte), además de pares de STS, clasificación y clustering.

### Comparativa de tiempos de ejecución

| Versión | Tamano en disco | Tiempo de carga | Tiempo de encode (retrieval) | Similitud coseno con PyTorch | Mini-retrieval Top-1 |
|---|---:|---:|---:|---:|---:|
| PyTorch BF16 (CUDA) | 2418,64 MB | 1,666 s | 0,195 s | 1,000000 | 100,0 % |
| ONNX FP32 (CPU) | 4837,95 MB | 11,164 s | 4,567 s | 0,999960 | 100,0 % |
| ONNX INT8 (CPU) | 2054,33 MB | 2,787 s (4,0x más rápido) | 2,706 s (1,69x más rápido) | 0,981226 | 100,0 % |

### Métricas por tarea

| Versión | STS positivo medio | STS negativo medio | Margen STS | Clasificación (intra / inter) | Clustering (intra / inter) |
|---|---:|---:|---:|---:|---:|
| PyTorch BF16 (CUDA) | 0,7794 | 0,2940 | 0,4854 | 0,7517 / 0,4227 | 0,6409 / 0,4778 |
| ONNX FP32 (CPU) | 0,7816 | 0,2956 | 0,4860 | 0,7529 / 0,4228 | 0,6412 / 0,4777 |
| ONNX INT8 (CPU) | 0,7790 | 0,3020 | 0,4770 | 0,7458 / 0,4274 | 0,6277 / 0,4763 |

### Cuantización de los vectores de embedding

| Precisión | Tamano por vector | Compresión | Memoria para 1M vectores | Mini-retrieval Top-1 | Pearson (vs FP32) | Spearman (vs FP32) |
|---|---:|---:|---:|---:|---:|---:|
| `float32` | 8192 B | 1x | 7,629 GiB | 100,0 % | 1,00000 | 1,00000 |
| `int8` (calibrado) | 2048 B | 4x | 1,907 GiB | 100,0 % | 0,98744 | 0,94323 |
| `ubinary` (bit-packed) | 256 B | 32x | 0,238 GiB (~244 MiB) | 100,0 % | 0,98292 | 0,92482 |
| `ubinary` + `int8` (dos etapas) | 256 + 2048 B | 3,56x | 2,146 GiB | 100,0 % | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo ONNX FP32 ocupa 4837,95 MB en disco y el INT8 2054,33 MB, por lo que la memoria en RAM/VRAM será del orden de esas cifras más el overhead de activaciones.
- GPU recomendadas: la model card solo reporta mediciones con una NVIDIA GeForce RTX 3060 Laptop GPU para la versión PyTorch BF16; no se indican recomendaciones para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, la variante BF16 de PyTorch (2418,64 MB) se ejecutó en una RTX 3060 Laptop, por lo que cabe en tarjetas de gama media con al menos 4 GB de VRAM; la variante ONNX INT8 está pensada para CPU.
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider), `tokenizers` y `numpy` como dependencias mínimas; compatible con Text Embeddings Inference y endpoints de Hugging Face según los tags del repositorio.
- Latencia y throughput estimados: en CPU, el encode de retrieval tarda 2,706 s con ONNX INT8 frente a 4,567 s con ONNX FP32; en CUDA con PyTorch BF16 tarda 0,195 s. El tiempo de carga es de 2,787 s (INT8) frente a 11,164 s (FP32) y 1,666 s (PyTorch BF16). No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos alternativos en la información disponible, por lo que la comparación cuantitativa con otros modelos de embeddings de tamano similar no está disponible. A modo de referencia estructural, el propio repositorio permite comparar internamente sus variantes:

| Variante | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-embedding-1B (original) | PyTorch BF16 | 2418,64 MB | `bilge-community-1.0` | Hugging Face (BILGEM-AI) |
| Bilge-embedding-1B-ONNX FP32 | ONNX | 4837,95 MB | `bilge-community-1.0` | Hugging Face (meminksr) |
| Bilge-embedding-1B-ONNX INT8 | ONNX | 2054,33 MB | `bilge-community-1.0` | Hugging Face (meminksr) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado principalmente en turco, su comportamiento en otros idiomas puede degradarse.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios fuera de la distribución de entrenamiento; las métricas reportadas se basan en un conjunto de evaluación pequeno (8 consultas, 20 documentos).
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está especificada; el soporte multilingüe se limita a turco e inglés según los tags.
- Restricciones de licencia: la licencia `bilge-community-1.0` es una licencia comunitaria de TÜBİTAK BİLGEM con condiciones propias; es necesario revisar el texto completo en `bilge.gov.tr/license` antes de cualquier uso comercial. El repositorio no es una versión oficial ni está respaldado por TÜBİTAK BİLGEM.
- Caveats para producción: el paquete es un derivado comunitario con solo 49 descargas y 2 likes en el momento de la consulta, por lo que su validación externa es limitada. La cuantización INT8 reduce la similitud coseno con el original a 0,981226 y el margen STS de 0,4854 a 0,4770, lo que puede afectar a tareas sensibles a pequenas diferencias de similitud. La búsqueda binaria de dos etapas no reporta métricas de correlación Pearson y Spearman.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meminksr/Bilge-embedding-1B-ONNX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
