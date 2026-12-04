# Damaon/embeddinggemma-2-edge-onnx-int8

## Resumen

EmbeddingGemma-2 Edge ONNX INT8 es una optimización del modelo de embeddings `google/embeddinggemma-2` de Google DeepMind, publicada por el usuario Damaon. Se distribuye como un conjunto de grafos ONNX cuantizados a INT8 que cubren tres modalidades en un único espacio vectorial Matryoshka de 768 dimensiones (768/512/256/128): texto y código, imágenes y audio hablado. Su objetivo es hacer viable la inferencia en CPU de un modelo de embeddings multimodal sin dependencias de PyTorch ni Transformers en tiempo de ejecución.

La propuesta diferencial es la combinación de cuantización INT8 selectiva con preservación del vocabulario completo (262.144 tokens, sin poda) y una poda estructural de capas en las torres de visión y audio con reparación analítica de los huecos. El autor reporta una caída de calidad inferior al 3,0 % en todas las modalidades respecto a la línea base en BF16, con una reducción de huella en disco de 1.530 MB a 672,6 MB y un arranque en frío de 0,30 s frente a 11,85 s.

El modelo resulta relevante para despliegues de búsqueda semántica y recuperación multimodal en entornos sin GPU, como contenedores Docker, ARM64, portátiles o dispositivos de borde, donde el coste de arrancar un stack de PyTorch es prohibitivo. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Per-Layer Embeddings (PLE); tres torres (texto, visión, audio) sobre backbone compartido; grafos ONNX optimizados |
| Parametros totales | no disponible (pesos cuantizados: backbone 175,7 MB, visión 127,0 MB, audio 236,9 MB, tabla de embeddings 128,5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (por fila simétrica en embeddings; selectiva outlier-aware en MatMul, con 10 de 194 nodos en FP32) |
| Idiomas soportados | multilingüe (262.144 tokens, más de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (backbone_int8.onnx, vision_int8.onnx, audio_int8.onnx), tablas .npy INT8, tokenizer.model SentencePiece |
| Dimensiones de embedding | 768D con truncamiento Matryoshka a 512/256/128 |
| Tamaño del repo | 0,7 GB |
| Runtime | onnxruntime, sentencepiece, numpy, pillow (sin PyTorch) |

## Arquitectura y entrenamiento

El modelo base es un transformer con Per-Layer Embeddings (PLE) que produce representaciones conjuntas para texto, imagen y audio en un espacio Matryoshka de 768 dimensiones. Esta versión no reentrena el modelo: aplica optimizaciones a nivel de grafo y cuantización post-entrenamiento. Las fusiones incluyen `qkv_proj` (tres `DynamicQuantizeLinear` en uno por capa) y `gate_up_proj` (dos GEMM en uno más ancho), y se sustituyen 1.842 operaciones trascendentes `torch.pow` en RMSNorm y GeGLU tanh por multiplicaciones y `rsqrt`.

La cuantización es selectiva: el perfilado de activaciones reveló picos en GeGLU de 112× a 312× relación máximo/RMS entrando en `mlp.down_proj` en las capas L5, L6 y L18–L23, por lo que se mantienen 10 de 194 nodos MatMul del backbone en FP32, lo que reduce el error coseno de 0,9824 a 0,9935. La torre de visión pasa de 16 a 12 capas (elimina [1, 2, 4, 6]) y la de audio de 12 a 10 (elimina [1, 2]), con puentes `ResidualRidgeSeamLayer` de forma cerrada que reparan los huecos sin retropropagación; el backbone de texto conserva las 24 capas. Se aplica además recorte dinámico de parches de visión (de 630 a 486–576) con un ahorro del 15–26 % de FLOPs de atención. No se documentan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de embeddings de texto y código en 768D con truncamiento Matryoshka a 512, 256 y 128 dimensiones.
- Embeddings de imagen para búsqueda visual y extracción de características.
- Embeddings de audio hablado para recuperación de voz multilingüe.
- Espacio vectorial unificado entre modalidades, lo que permite búsqueda cruzada texto-imagen-audio.
- Similitud semántica de frases y recuperación de documentos.
- Tokenización SentencePiece nativa con identificadores idénticos en más de 100 idiomas.
- Carga perezosa de torres: solo el backbone se carga al inicio, visión y audio bajo demanda y con posibilidad de descarga para liberar RAM.
- Índice multimodal SQLite con esquema de 1 bit a INT8 (91,6 MB por millón de ficheros a 768D; 30,5 MB a 256D).
- Pools de sesiones ONNX paralelas (`media_workers=4`) sin GIL para procesamiento de medios.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica en CPU sin GPU: el modelo arranca en 0,30 s y procesa 40,5–95,9 consultas por segundo en un Apple M1, lo que permite desplegar un motor de búsqueda vectorial en contenedores sin acelerador.
- Recuperación aumentada (RAG) en entornos de borde: con 308,7 MB en disco para la torre de texto y 402 MB de RSS pico, se puede incrustar en servicios ligeros que indexan documentación interna y responden a consultas con contexto truncado a 256D.
- Búsqueda visual de productos: la torre de visión (127 MB, carga perezosa) genera embeddings de imagen a 3,91 imágenes por segundo en CPU, suficiente para indexar catálogos y hacer coincidencia texto-imagen.
- Indexación de archivos multimedia locales: el runtime incluye un índice SQLite de 1 bit a INT8 que ocupa 91,6 MB por millón de ficheros a 768D, adecuado para herramientas de escritorio que buscan en discos personales por contenido textual, visual o de audio.
- Recuperación de audio hablado multilingüe: la torre de audio procesa 5,75 audios por segundo en CPU, útil para transcripción indexada o búsqueda por voz en archivos de reuniones.
- Deduplicación y agrupación de documentos: la similitud de frases con truncamiento a 128D permite clustering rápido con bajo coste de memoria en pipelines de limpieza de datos.
- Filtrado de contenido en servidores sin GPU: la velocidad de 33,6 consultas por segundo en lote de 1 permite clasificar semánticamente flujos de texto en tiempo casi real sobre x86 o ARM64.

## Benchmarks y rendimiento

Los datos proceden de mediciones del autor en un Apple M1 de 8 núcleos y 16 GB de memoria unificada, comparando con PyTorch MPS BF16.

| Metrica | PyTorch MPS BF16 | ONNX INT8 (este modelo) |
|---|---|---|
| Dependencias en runtime | torch, transformers, accelerate | onnxruntime, sentencepiece, numpy, pillow |
| Arranque en frío (primer embedding de texto) | 11,85 s | 0,30 s (39,2× más rápido) |
| Arranque en frío (tres torres) | 11,85 s | 1,12 s (10,6× más rápido) |
| Huella en disco (tres torres / solo texto) | 1.530 MB | 672,6 MB / 308,7 MB |
| RSS pico (texto / tres torres) | ~3.400 MB | 402 MB / 926 MB |
| Throughput consultas de texto | 16,3 q/s (bs=1) | 40,5 q/s (SciFact) / 95,9 q/s (NFCorpus); 33,6 q/s en bs=1 |
| Throughput documentos de texto | 7,8 doc/s (256 tok, bs=32) | 13,3 doc/s (128 tok) / 5,0–5,2 doc/s (256 tok) |
| Throughput imágenes | 0,66 img/s (280 tok) | 3,91 img/s (5,9×) |
| Throughput audio | — | 5,75 audios/s (1,42×) |
| Error coseno de cuantización | referencia | 0,9935 |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, MTEB u otros) en la información disponible; el autor solo reporta la cota de caída inferior al 3,0 % y las métricas de tiempo y memoria anteriores.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU. En GPU se podría ejecutar vía ONNX Runtime con proveedores CUDA o ROCm, pero no se documentan cifras.
- RAM: 402 MB de RSS pico para texto; 926 MB con las tres torres cargadas.
- Disco: 672,6 MB para las tres torres; 308,7 MB si solo se usa texto.
- CPU: cualquier x86 o ARM64 con ONNX Runtime; el autor valida en Apple M1 de 8 núcleos.
- GPU recomendadas: no disponibles; el modelo no requiere GPU y no se han publicado mediciones en A100, H100 o RTX 4090.
- Cabe en cualquier ordenador de consumo; no necesita GPU dedicada.
- Despliegue: onnxruntime con el runtime `eg2_edge` incluido en el repositorio; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque de 0,30 s; 40,5–95,9 consultas de texto por segundo; 13,3 documentos de 128 tokens por segundo; 3,91 imágenes por segundo; 5,75 audios por segundo (mediciones en M1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Runtime | Licencia |
|---|---|---|---|---|---|
| Damaon/embeddinggemma-2-edge-onnx-int8 | no disponible (672,6 MB en disco) | no disponible | Texto, imagen, audio | ONNX Runtime CPU | Apache 2.0 |
| google/embeddinggemma-2 (base) | no disponible (1.530 MB en BF16) | no disponible | Texto, imagen, audio | PyTorch (MPS/CUDA/ROCm) | Apache 2.0 |
| Modelos de embeddings de texto tipo sentence-transformers | no disponible | no disponible | Solo texto | PyTorch / ONNX | variable |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el autor solo ofrece la comparación directa contra el modelo base en BF16.

## Limitaciones y advertencias

- La cota de calidad del 3,0 % es una afirmación del autor; no se han publicado evaluaciones independientes en MTEB ni en otros conjuntos estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- El autor es un particular (Damaon), no Google DeepMind; la reproducibilidad de las optimizaciones depende del runtime `eg2_edge` incluido.
- La poda de capas en visión y audio se repara con puentes analíticos; aunque el autor reporta coseno de 0,996–1,000, no hay verificación externa de la degradación en dominios distintos a los medidos.
- No se documenta la longitud de contexto soportada, lo que impide planificar el truncamiento de documentos largos.
- Es un modelo de embeddings, no generativo: no hace tool calling, agentes ni razonamiento multi-paso.
- Riesgo de sesgo y alucinación heredado del modelo base; no se documentan evaluaciones de sesgo en esta versión.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/embeddinggemma-2` antes de producción.
- Las cifras de rendimiento están medidas en un único hardware (Apple M1); el rendimiento en x86, ARM64 de servidor o contenedores Docker puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/Damaon/embeddinggemma-2-edge-onnx-int8
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Paper referenciado en los tags: arxiv:2610.37364 (no verificado en la información disponible)
