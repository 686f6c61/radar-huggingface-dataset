# hawktalktech/hawk-embed-lean4-32m

## Resumen

`hawk-embed-lean4-32m` es un modelo de embeddings de frases de 32 millones de parámetros, desarrollado por hawktalktech y publicado bajo licencia Apache 2.0, especializado en recuperación de premisas para demostración de teoremas en Lean 4 y Mathlib4. Parte de `jhu-clsp/ettin-encoder-32m`, un encoder de arquitectura ModernBERT con un vocabulario BPE de 50.368 tokens, y se ha ajustado sobre pares táctica-premisa del LeanDojo Benchmark 4 con negativos duros minados mediante BM25 y Matryoshka Representation Learning (dimensiones 384, 256 y 128).

El problema que aborda es concreto: los embedders basados en WordPiece (`bge-small-en-v1.5`, `all-MiniLM-L6-v2`) sustituyen por `[UNK]` los símbolos Unicode matemáticos de Lean 4 (`∀`, `∃`, `→`, `⊢`, `ℕ`, `∑`, `≤`), corrompiendo la práctica totalidad de las consultas sobre Mathlib4. Este modelo reporta un 0,000 % de tokens `[UNK]` sobre 500 consultas de Mathlib4 (0 de 104.615 tokens).

Su relevancia actual estriba en la eficiencia en CPU: 64,32 MB en ONNX FP16, 83,1 ms de latencia p50 extremo a extremo en CPU y ejecución sin PyTorch (`onnxruntime` + `tokenizers`), lo que lo hace apto para asistentes de demostración locales en IDE y búsqueda agéntica de pruebas sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 31.883.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado por la derecha en v1) |
| Tipos de cuantizacion | FP16 ONNX (64,32 MB); no se detallan otras cuantizaciones |
| Idiomas soportados | inglés y código (código Lean 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parámetros derivado de `jhu-clsp/ettin-encoder-32m`, con un vocabulario BPE de 50.368 tokens que cubre de forma nativa los símbolos Unicode de Lean 4. Se entrena como modelo de embeddings de frases con Matryoshka Representation Learning, de modo que un único vector soporta dimensiones recortadas de 384, 256 y 128 sin reentrenamiento, además de una reducción del 33 % o 67 % en el consumo de RAM del índice.

El ajuste se realiza sobre pares táctica-premisa de LeanDojo Benchmark 4, con negativos duros minados por BM25 y evaluación sobre `novel_premises/test.json` con pools de premisas accesibles por importación (N = 1.000 tácticas en 56 ficheros de Mathlib4 y 287 teoremas, con 46.030 premisas únicas codificadas y cero solapamiento de teoremas y de tuplas de táctica con entrenamiento y validación). La model card no detalla el número exacto de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO. El autor mantiene esta versión congelada por compatibilidad hacia atrás y recomienda migrar a `hawk-embed-lean4-32m-v2`.

## Capacidades

- Generación de embeddings de texto y de código Lean 4 para recuperación densa de premisas.
- Manejo nativo de Unicode matemático de Lean 4: 0,000 % de tokens `[UNK]` en 500 consultas sobre Mathlib4.
- Matryoshka Representation Learning con salidas de 384, 256 y 128 dimensiones.
- Recuperación híbrida: el modelo está diseñado para combinarse con BM25 mediante Reciprocal Rank Fusion (RRF), donde reporta las mayores ganancias.
- Ejecución en CPU pura mediante ONNX Runtime con `CPUExecutionProvider` y tokenizadores, sin dependencia de PyTorch.
- Compatibilidad con la librería `sentence-transformers` además del formato ONNX.
- No se declaran capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Autocompletado de tácticas en IDE: el modelo indexa las premisas de Mathlib4 y devuelve candidatos para la táctica en curso en menos de 100 ms p50 en CPU, plazo compatible con la respuesta interactiva en un editor.
- Búsqueda de premisas en entornos sin GPU: al ejecutarse solo con `onnxruntime` y `tokenizers`, se despliega en portátiles y contenedores sin CUDA, con 64,32 MB de pesos.
- Indexación de Mathlib4 en máquinas modestas: el autor reporta entre 18,2 y 20,2 veces menos tiempo de indexación que `ReProver` (byT5-small) en CPU, lo que permite reindexar en horas en lugar de días.
- Recuperación híbrida densa + BM25 en pipelines de prueba: la combinación con RRF aporta +11,7 pp de R@10 frente a `bge-small-en-v1.5 + BM25 RRF` sobre N = 1.000 tácticas de LeanDojo Benchmark 4 (p = 1,39e-14).
- Prototipos agénticos de demostración de teoremas: el modelo puede actuar como módulo de recuperación de bajo coste en un bucle de búsqueda de pruebas, entregando candidatos a un generador de tácticas separado.
- Evaluación y anotación de corpus de tácticas: útil para agrupar y deduplicar pares táctica-premisa o localizar premisas relevantes en conjuntos de datos de Lean.
- Despliegue con restricciones de memoria: el truncado a 256 dimensiones mantiene un MRR@10 estadísticamente indistinguible en modo híbrido (0,2489 frente a 0,2491, p = 0,961) con un 33 % menos de RAM.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre LeanDojo Benchmark 4 (`novel_premises/test.json`), con pools de premisas accesibles por importación y CPU Intel Core i7-1370P de 13.ª generación a 8 hilos:

| Benchmark | Metrica | hawk-embed-lean4-32m |
|---|---|---|
| N = 1.000 tácticas, híbrido + BM25 RRF | R@10 frente a bge-small + BM25 RRF | +11,7 pp (p = 1,39e-14) |
| N = 1.000 tácticas, híbrido + BM25 RRF | MRR@10 frente a bge-small + BM25 RRF | +0,0688 |
| N = 1.000 tácticas, híbrido + BM25 RRF | R@10 frente a all-MiniLM-L6-v2 + BM25 RRF | +10,6 pp (p = 8,51e-13) |
| N = 1.000 tácticas, híbrido + BM25 RRF | R@10 frente a BM25 | +12,3 pp (p = 6,59e-17) |
| N = 1.000 tácticas, 256d híbrido | MRR@10 | 0,2489 (frente a 0,2491 con 384d, p = 0,961) |
| N = 1.000 tácticas, 128d híbrido | MRR@10 / R@10 | 0,2391 / 45,7 % |
| Latencia de consulta individual en CPU | p50 / p95 | 64,87 ms / 87,62 ms (frente a 1.507,78 ms / 4.198,54 ms de ReProver) |
| Tamaño en disco | FP16 ONNX | 64,32 MB (frente a 870,64 MB de ReProver FP32) |

El propio autor advierte que `ReProver` (byT5-small, 300 M parámetros) sigue siendo el techo específico de recuperación de tácticas (0,5245 MRR@10) y que, para consultas largas de prosa con múltiples premisas, `bge-small` supera al modelo denso aislado (0,3552 frente a 0,2889 en All-69 R@20).

## Requisitos de hardware

- Inferencia en CPU sin GPU: 64,32 MB de pesos en FP16 ONNX, con 13.º Gen Intel Core i7-1370P y 8 hilos como referencia de los benchmarks.
- Latencia p50/p95 de consulta individual en CPU: 64,87 ms / 87,62 ms; el modelo declara 83,1 ms p50 extremo a extremo.
- No se publican requisitos de VRAM para GPU ni tampoco soporte verificado de CUDA; el diseño es CPU-first.
- Despliegue mediante `onnxruntime` (`CPUExecutionProvider`) y la librería `tokenizers`, sin PyTorch, o mediante `sentence-transformers`.
- No se publican datos de throughput de indexación en unidades absolutas, solo la mejora de 18,2 a 20,2 veces frente a `ReProver` al indexar Mathlib4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Manejo de Unicode Lean 4 | Licencia | Tamaño en disco |
|---|---|---|---|---|---|
| hawk-embed-lean4-32m | 31,9 M | 256 tokens | 0,000 % `[UNK]` | Apache 2.0 | 64,32 MB (FP16 ONNX) |
| BAAI/bge-small-en-v1.5 | no disponible | no disponible | 100 % de consultas corrompidas segun el autor | MIT (indicado por el autor) | no disponible |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible | no disponible | 100 % de consultas corrompidas segun el autor | Apache 2.0 (indicado por el autor) | no disponible |
| ReProver (byT5-small) | 217,7 M (300 M segun el autor) | no disponible | no disponible en la ficha | no disponible | 870,64 MB FP32 / ~435 MB FP16 |
| hawk-embed-lean4-32m-v2 | no disponible | 512 tokens | 0,000 % `[UNK]` | no disponible en la ficha | 64,32 MB FP16 ONNX |

Frente a los modelos de propósito general, la ventaja declarada es el tratamiento de los símbolos Unicode de Lean 4 y el rendimiento híbrido con BM25; frente a `ReProver`, la ventaja es el tamaño y la velocidad en CPU (13,5 veces menos disco que el FP32 de ReProver, 23,2 veces menor latencia p50), con la contrapartida de una precisión inferior en recuperación de tácticas.

## Limitaciones y advertencias

- Versión congelada: el autor mantiene `v1` solo por compatibilidad hacia atrás y recomienda migrar a `v2`, que corrige el límite de truncado a 256 tokens mediante un formato Goal-First de 512 tokens separado por saltos de línea.
- Longitud de contexto limitada a 256 tokens con truncado por la derecha, insuficiente para consultas largas de prosa con múltiples premisas.
- En esas consultas de prosa larga, el modelo denso aislado (0,2889 en All-69 R@20) queda por debajo de `bge-small` (0,3552), segun los propios datos del autor.
- El modelo recupera premisas; no genera demostraciones ni tácticas, y el techo en generación de tácticas sigue estando en `ReProver`.
- Idiomas: inglés y código Lean; no se declara soporte multilingüe.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero al tratarse de un modelo de recuperación entrenado sobre LeanDojo Benchmark 4, sus resultados fuera de ese dominio de premisas no están garantizados.
- Las ganancias declaradas se miden sobre pools de premisas accesibles por importación y sin solapamiento con entrenamiento; los resultados en entornos reales con pools completos pueden diferir.
- Licencia Apache 2.0 heredada del modelo base, que el autor indica como MIT en su fichero NOTICE; conviene verificar los términos aplicables del modelo base antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hawktalktech/hawk-embed-lean4-32m
- Sucesor recomendado: https://huggingface.co/hawktalktech/hawk-embed-lean4-32m-v2
- Variante ColBERT del sucesor: https://huggingface.co/hawktalktech/hawk-colbert-lean4-32m-v2
- Colección cpu-native-retrieval: https://huggingface.co/collections/hawktalktech/cpu-native-retrieval-6b25759d78c9aad0a97a063a
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Referencia citada en los tags (arXiv 2306.15626): https://arxiv.org/abs/2306.15626
