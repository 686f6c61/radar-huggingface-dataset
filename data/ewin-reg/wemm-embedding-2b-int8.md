# ewin-reg/WeMM-Embedding-2B-INT8

## Resumen

WeMM-Embedding-2B-INT8 es una reconstrucción cuantizada en INT8 del modelo multimodal de embeddings WeMM-Embedding-2B, desarrollado originalmente por Tencent y adaptado por el usuario ewin-reg. El modelo resuelve el problema de generar representaciones vectoriales unificadas para texto, imagen y vídeo, lo que permite búsqueda cross-modal y recuperación de información en un único espacio de embeddings. Su relevancia actual radica en que es una de las pocas alternativas de embeddings multimodales de 2B parámetros con soporte nativo de Matryoshka (dimensiones de 64 a 2048), lo que facilita su integración en sistemas de recuperación con presupuestos variables de almacenamiento.

La arquitectura se basa en el backbone híbrido Qwen3.5, con 18 capas de atención lineal gated delta net y 6 capas de atención completa, más un vision transformer de 24 bloques. El checkpoint ocupa 1,94 GB en disco y está diseñado para ejecutarse con PyTorch estándar en CPU, CUDA y MPS sin necesidad de kernels adicionales, lo que lo convierte en una opción práctica para aplicaciones multiplataforma.

El modelo deriva del checkpoint FP8 de WeMM-Embedding-2B-Quantized mediante una recuantización mecánica de 139 tensores FP8 a int8 asimétrico, sin reentrenamiento ni destilación. Esta conversión preserva la fidelidad respecto al modelo base con una similitud coseno media de 0,993, lo que lo hace adecuado para producción cuando se necesita compatibilidad con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 con 18 capas de atención lineal gated delta net, 6 capas de atención completa y vision transformer de 24 bloques |
| Parametros totales | 1.845.274.304 (1,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 asimétrico (escala y punto cero por cada 64 pesos) para 139 tensores; int4 empaquetado en uint8 (grupo 16) para 146 tensores; BF16 y F32 para normas, conv1d y escalas |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 (la model card declara `license: other` con `license_name: apache-2.0`) |
| Formato de pesos | Safetensors (1041 tensores, index total_size de 1.937.521.288 bytes) |

## Arquitectura y entrenamiento

El modelo emplea un backbone híbrido Qwen3.5 que combina 18 capas de atención lineal basada en gated delta net con 6 capas de atención completa. Esta mezcla busca reducir el coste computacional en secuencias largas manteniendo la capacidad de modelado global. Incluye un vision transformer de 24 bloques para procesar imágenes, con proyecciones de atención y MLP cuantizadas en int4. La tabla de vocabulario tiene 248.078 entradas por 2048 dimensiones, con embeddings de entrada y salida atados (tie_word_embeddings: true), lo que explica la ausencia de lm_head.weight en el checkpoint.

El entrenamiento original corresponde a WeMM-Embedding-2B de Tencent, del que no se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La versión INT8 es una recuantización mecánica del checkpoint FP8: los 139 tensores que el FP8 almacenaba con una escala escalar o por fila se recuantizan con una escala y un punto cero por cada 64 pesos de entrada. Los 146 tensores int4 se copian byte a byte del checkpoint FP8, con desempaquetado que lee columnas pares del nibble bajo y columnas impares del nibble alto. Las normas, conv1d y escalas permanecen en BF16 y F32 (234 tensores F32 idénticos al origen). La innovación principal es la asimetría de la cuantización: el punto cero incorpora el desplazamiento de -128, de modo que el mínimo del bloque se mapea a -128 en lugar de desperdiciar medio codebook, con fallback a rejilla simétrica cuando todos los valores del bloque son idénticos.

## Capacidades

- Generación de embeddings de texto con soporte nativo de Matryoshka (MRL) desde 64 hasta 2048 dimensiones, lo que permite truncar la representación según el presupuesto de almacenamiento.
- Embeddings de imagen mediante el vision transformer de 24 bloques, con proyecciones cuantizadas en int4.
- Embeddings de vídeo (según los tags de la model card: `video-embedding`).
- Recuperación cross-modal: texto a imagen, imagen a texto y texto a vídeo dentro de un espacio vectorial compartido.
- Feature extraction para pipelines de búsqueda semántica y sistemas RAG.
- Capacidades multilingües en inglés, chino y otros idiomas (tag `multilingual`).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido; es un modelo de embeddings, no generativo.
- Ejecución en CPU, CUDA y MPS con PyTorch estándar, sin shims de kernels FP8.

## Casos de uso

- Búsqueda semántica multiplataforma: una aplicación de escritorio para Windows y macOS puede usar el mismo checkpoint en ambas plataformas, ya que el int8 se ejecuta con `index_select` y casts ordinarios en CPU, CUDA y MPS, evitando el shim FP8 que no funciona en Apple Silicon.
- Recuperación aumentada por generación (RAG) con presupuesto variable: gracias a MRL, el sistema puede indexar con 256 dimensiones para búsqueda rápida y recalcular a 2048 dimensiones para el re-ranking final, reduciendo el coste de almacenamiento en el índice vectorial.
- Búsqueda visual en catálogos de producto: el vision transformer genera embeddings de imagen que se comparan contra consultas de texto en el mismo espacio, permitiendo búsqueda por descripción textual sobre inventarios de imágenes.
- Moderación de contenido multimodal: comparar embeddings de imágenes y texto entrante contra un conjunto de referencia de contenido no deseado para detectar similitud semántica antes de la revisión humana.
- Indexación de archivos multimedia personales: un asistente local que indexe fotos y vídeos con embeddings de 64 dimensiones para búsqueda por lenguaje natural en dispositivos con recursos limitados, aprovechando la ejecución en CPU.
- Deduplicación semántica de datasets: calcular embeddings de 2048 dimensiones sobre grandes corpus de texto e imagen para agrupar documentos o medios casi idénticos antes del entrenamiento de otros modelos.
- Sistemas de recomendación cross-modal: usar la similitud entre embeddings de texto (descripciones) e imagen (miniaturas) para sugerir contenido relacionado sin necesidad de metadatos estructurados.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de fidelidad del autor, no benchmarks estándar de recuperación (MMLU, HumanEval, etc.). El protocolo es de 24 consultas de texto, ejecución en CPU, sin plantilla de prompt, comparando los embeddings generados por cada modelo mediante similitud coseno.

| Comparación | Similitud coseno media | Mínimo | Máximo |
|---|---:|---:|---:|
| FP8 vs INT8 | 0,999798 | 0,999723 | 0,999848 |
| Base BF16 vs FP8 | 0,993103 | 0,987118 | 0,995475 |
| Base BF16 vs INT8 | 0,992999 | 0,987443 | 0,995423 |

El modelo INT8 queda 0,0001 por detrás del FP8 en fidelidad respecto al base, una diferencia despreciable en la práctica. No se han publicado resultados de benchmarks de recuperación (MTEB, MMEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,94 GB en disco; en memoria, los pesos descomprimidos y las activaciones en ancho completo requieren aproximadamente 3-4 GB en BF16, dependiendo de la longitud de secuencia y del lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequeños; A100, H100 o RTX 4090 para throughput alto con lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y tarjetas con 6 GB o más para inferencia por lotes pequeños.
- Apple Silicon: compatible con MPS sin shims, lo que es el motivo principal de esta build.
- Opciones de despliegue: PyTorch estándar (CPU, CUDA, MPS); sentence-transformers para la interfaz de embeddings; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica ejecución en CPU para el protocolo de fidelidad, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---:|---|---|---|---|
| WeMM-Embedding-2B-INT8 | 1,85B | No disponible | Texto, imagen, vídeo | Apache 2.0 | Safetensors int8/int4 mixto |
| WeMM-Embedding-2B (Tencent) | 2B (aprox.) | No disponible | Texto, imagen, vídeo | No disponible en la información | No disponible |
| WeMM-Embedding-2B-Quantized (FP8) | 2B (aprox.) | No disponible | Texto, imagen, vídeo | No disponible en la información | Safetensors FP8 |

No se dispone de datos de benchmarks de recuperación para comparar el rendimiento frente a alternativas como CLIP, SigLIP o modelos de embeddings de texto puro (E5, BGE-M3), por lo que la comparativa se limita a parámetros, modalidades y licencia. La ventaja diferencial de esta build es la portabilidad entre CUDA, MPS y CPU con un único fichero.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo entrenado con datos web multilingües, es probable que herede sesgos de género, cultura y idioma, pero no se aportan análisis específicos.
- Riesgo de alucinación: bajo en el sentido generativo, ya que el modelo produce embeddings y no texto; sin embargo, la similitud coseno puede producir falsos positivos en recuperación cuando los textos comparten vocabulario pero no significado.
- Limitaciones de contexto: la longitud máxima de contexto no se especifica en la model card, lo que impide planificar el truncado de documentos largos con precisión.
- Idiomas: el soporte declarado se centra en inglés y chino; el rendimiento en castellano no está verificado y podría ser inferior.
- Licencia: la model card declara `license: other` con `license_name: apache-2.0`, una combinación ambigua; conviene verificar los términos con el autor antes de uso comercial. El modelo base de Tencent puede tener condiciones adicionales no reflejadas aquí.
- El checkpoint no incluye `lm_head.weight` por diseño (embeddings atados); bajo `device_map="auto"` el dump de dispositivos muestra `lm_head` en meta, lo que puede confundir en auditorías pero no afecta al forward.
- La cuantización int4 de las proyecciones MLP y del vision transformer se copia del checkpoint FP8 sin validación independiente en esta build; la fidelidad medida solo cubre texto, no imagen ni vídeo.
- El protocolo de fidelidad usa 24 consultas, una muestra pequeña que no cubre la distribución completa de casos de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ewin-reg/WeMM-Embedding-2B-INT8
- Modelo base cuantizado (FP8): https://huggingface.co/ewin-reg/WeMM-Embedding-2B-Quantized
- Modelo original de Tencent: https://huggingface.co/tencent/WeMM-Embedding-2B
- Paper SLQ (arXiv 2605.02404): https://arxiv.org/abs/2605.02404
- Paper NVFP4 (arXiv 2609.04098): https://arxiv.org/abs/2609.04098
