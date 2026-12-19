# batuhanozkose/cevher-nuve-v2

## Resumen

Cevher Nüve v2 (nombre interno `C6-MHA-r96`) es un modelo de embeddings de texto híbrido desarrollado por batuhanozkose, con 16,26 millones de parámetros, orientado a recuperación de información (retrieval), búsqueda en documentos largos, búsqueda de código, similitud semántica (STS) y clustering en turco e inglés, con soporte adicional para código. Se distribuye como un paquete unificado con pesos PyTorch (`model.safetensors`, 62,0 MB), ONNX sin dependencia de PyTorch (`onnx/model.onnx`, 62,2 MB) y OpenVINO INT8 (`openvino/int8/`, 16,3 MB), lo que permite despliegue en CPU con alto rendimiento.

Es la evolución de `batuhanozkose/cevher-nuve` (v1o, 15,2M parámetros, 256 dimensiones) y mejora el rendimiento en retrieval held-out, recuperación de contexto largo en una sola pasada (1024 tokens), dominios legal y de código, y robustez ante consultas turcas en móvil y en mayúsculas. Incorpora embeddings Matryoshka (reducción hasta 64 dimensiones), embeddings binarios de 1 bit para indexación comprimida y una cabeza léxica dispersa estilo BGE-M3 para búsqueda híbrida densa+léxica.

Su relevancia actual reside en ofrecer una alternativa compacta, de licencia Apache-2.0 y orientada a CPU, para pipelines de búsqueda y RAG en entornos con recursos limitados, con un rendimiento declarado por el autor de 0,9046 nDCG@10 en evaluación held-out de 18 dominios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 6 capas, 384 dimensiones, MHA completo (6/6 cabezas), QK-Norm, SwiGLU (ffn=1152), atención alterna local-global (W=256, global cada 3 capas, rope_theta=100.000), embeddings factorizados (r=96), pooling híbrido Mean+Attention y cabeza léxica dispersa estilo BGE-M3 |
| Parámetros totales | 16.263.938 (4,72M en embeddings + 11,54M en backbone) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento nativo en fase 3) |
| Tipos de cuantización | INT8 (OpenVINO), embeddings binarios de 1 bit, Matryoshka a 256/128/64 dimensiones |
| Idiomas soportados | Turco (tr), inglés (en) y código |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX, OpenVINO INT8 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder de 6 capas con 384 dimensiones de embedding y atención multi-cabeza completa (6 cabezas). Destacan el uso de QK-Norm para estabilidad, activación SwiGLU con dimensión de feed-forward de 1152, embeddings factorizados con rango 96 (4,72M parámetros en la tabla de embeddings y 11,54M en el backbone) y atención local-global alterna con ventana de 256 tokens y atención global cada tercera capa, con rope_theta de 100.000. El pooling es híbrido (media más atención) y se añade una cabeza léxica dispersa al estilo BGE-M3 para búsqueda híbrida densa y léxica.

El entrenamiento se basa en destilación de tres profesores de licencia abierta: `Qwen/Qwen3-Embedding-8B` (Apache-2.0, 2,47M textos), `ytu-ce-cosmos/turkish-e5-large` (MIT, 2,38M textos) y `BAAI/bge-m3` (MIT, 2,38M textos), junto con puntuación MarginMSE de `BAAI/bge-reranker-v2-m3` sobre 165.406 filas estratificadas en 18 dominios. La inicialización de tokens usa PCA de los tres profesores (6144d a 96d, varianza explicada 0,508, 48.902 de 49.156 tokens). El conjunto de datos contiene 1.124.138 filas en 18 dominios turcos, ingleses, de código, legales, tesis, médicos, financieros y de noticias. Se aplicó filtrado por consenso de márgenes que eliminó 111.316 falsos negativos (19,9% de 559.256 negativos) y minería de negativos duros en GPU con 2.248.443 negativos duros sobre 800.137 filas, más un 31,0% de robustez ante mayúsculas, diacríticos y consultas móviles en turco.

El entrenamiento se estructuró en tres fases: destilación Jasper/Whiten-MTD/KoLeo, contraste con GradCache más Score-KD de tres profesores, reranker, binario STE, léxico disperso y CoSENT STS, y finalmente contexto largo nativo de 1024 tokens. Se aplicó un checkpoint soup (soup_50_50) entre las fases 2 y 3.

## Capacidades

- Generación de embeddings de texto para similitud semántica (STS), clustering y clasificación.
- Recuperación de información (retrieval) en turco, inglés y código.
- Búsqueda en documentos largos de hasta 1024 tokens en una sola pasada.
- Embeddings Matryoshka reducibles a 256, 128 y 64 dimensiones con pérdida mínima de rendimiento.
- Embeddings binarios de 1 bit para indexación comprimida (32x) con re-scoring top-50.
- Búsqueda híbrida densa más léxica mediante cabeza dispersa estilo BGE-M3.
- Robustez ante consultas turcas en mayúsculas, sin diacríticos y con ruido de escritura móvil.
- No soporta tool calling, agentes ni generación de texto: es un modelo exclusivamente de embeddings.

## Casos de uso

- Motor de búsqueda semántica en turco e inglés: el modelo indexa documentos y consultas en el mismo espacio vectorial de 384 dimensiones, con nDCG@10 de 0,8640 en Pusula MS MARCO-TR limpio y 0,8140 con ruido móvil, adecuado para buscadores corporativos bilingües.
- Búsqueda de código en repositorios: al estar entrenado con dominios de código y soportar 1024 tokens, permite recuperar fragmentos de código relevantes a partir de descripciones en lenguaje natural o consultas en turco o inglés.
- RAG sobre documentos largos: con contexto nativo de 1024 tokens y nDCG@10 de 0,8234 en recuperación single-pass de documentos de 1000 caracteres o más, es apto para indexar contratos, informes o tesis sin troceado agresivo.
- Indexación a gran escala en CPU: la variante OpenVINO INT8 ocupa 16,3 MB y los embeddings binarios de 1 bit comprimen el índice 32x con nDCG@10 de 0,9053 tras re-scoring top-50, lo que permite desplegar búsqueda vectorial en servidores sin GPU.
- Búsqueda híbrida densa más léxica: la cabeza dispersa estilo BGE-M3 permite combinar coincidencia de términos exactos con similitud semántica, útil en dominios legales y médicos donde los términos precisos importan.
- Clustering y deduplicación de corpus turcos: los embeddings Matryoshka a 64 dimensiones (nDCG@10 de 0,8794) reducen el coste de almacenamiento y distancia para agrupar noticias, tesis o registros financieros.
- Filtrado de consultas móviles en turco: la robustez ante mayúsculas turcas (İ/I) y ausencia de diacríticos (nDCG@10 de 0,8137 y 0,8140) lo hace adecuado para buscadores con usuarios que escriben desde el móvil.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Condición | v1o (15,2M, 256d) | v2 (384d) | Delta |
|---|---|---:|---:|---:|
| Held-Out Overall | 18 dominios, nDCG@10 | 0,8830 | 0,9046 | +2,16 pt |
| Held-Out Recall@1 | 18 dominios, R@1 | 0,8514 | 0,8791 | +2,77 pt |
| Held-Out Matryoshka 256d | nDCG@10 | 0,8830 | 0,9041 | +2,11 pt |
| Held-Out Matryoshka 128d / 64d | nDCG@10 | — | 0,8991 / 0,8794 | — |
| 1-Bit Binary (384b) | nDCG@10 | — | 0,8887 | — |
| 1-Bit Binary + Top-50 Rescore | nDCG@10 | — | 0,9053 | — |
| Minimal-Edit Twin Accuracy | Negación / número / entidad | — | 0,6733 | — |
| Long-Context 1024t Single-Pass | Docs >= 1000 chars, nDCG@10 | 0,6989 | 0,8234 | +12,45 pt |
| Pusula MS MARCO-TR (Clean) | nDCG@10 | 0,8490 | 0,8640 | +1,50 pt |
| Pusula MS MARCO-TR (Mobile) | nDCG@10 | 0,7723 | 0,8140 | +4,17 pt |
| Pusula MS MARCO-TR (Uppercase) | nDCG@10 | 0,7178 | 0,8137 | +9,59 pt |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es exclusivamente de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (~62 MB de pesos), ~16,3 MB en OpenVINO INT8; el modelo está diseñado para ejecución en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo con holgura, y en servidores A100/H100 el cuello de botella será el throughput de batch, no la memoria.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime, OpenVINO (INT8), y compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el diseño CPU-first y la variante INT8 de 16,3 MB sugieren throughput alto en CPU, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Cevher Nüve v2 | 16,26M | 1024 tokens | tr, en, código | Apache-2.0 | CPU-first, Matryoshka, binario 1-bit, híbrido denso+léxico |
| Cevher Nüve v1o | 15,2M | no disponible | tr, en, código | Apache-2.0 | Predecesor, 256d; v2 mejora +2,16 pt en held-out |
| BAAI/bge-m3 | no disponible en la información | no disponible | multilingüe | MIT | Profesor usado en destilación; cabeza léxica inspirada en él |
| Qwen/Qwen3-Embedding-8B | 8B | no disponible | multilingüe | Apache-2.0 | Profesor usado en destilación; mucho mayor y no CPU-first |
| ytu-ce-cosmos/turkish-e5-large | no disponible en la información | no disponible | tr, en | MIT | Profesor usado en destilación, especializado en turco |

No se dispone de datos comparativos de parámetros, contexto y benchmarks de los modelos profesores en la información proporcionada, por lo que la comparativa se limita a los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento se apoya en destilación de tres profesores y datos de 18 dominios, lo que puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir recuperaciones erróneas; la precisión en ediciones mínimas (negación, número, entidad) es de 0,6733 en Minimal-Edit Twin Accuracy, lo que indica sensibilidad limitada a cambios sutiles.
- Limitaciones de contexto o idioma: contexto máximo de 1024 tokens; solo turco, inglés y código; no cubre otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; los modelos profesores tienen licencias MIT y Apache-2.0, compatibles.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados (`verified: false`); el modelo tiene 0 descargas y 1 like en el Hub, por lo que la validación comunitaria es mínima; no es un modelo generativo y no debe usarse para tareas de generación o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/batuhanozkose/cevher-nuve-v2
- Modelo base: https://huggingface.co/batuhanozkose/cevher-nuve
- Profesor Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Profesor turkish-e5-large: https://huggingface.co/ytu-ce-cosmos/turkish-e5-large
- Profesor BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Reranker BAAI/bge-reranker-v2-m3: https://huggingface.co/BAAI/bge-reranker-v2-m3
