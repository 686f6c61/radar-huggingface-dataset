# hawktalktech/hawk-embed-lean4-32m

## Resumen

`hawk-embed-lean4-32m` es un modelo de embeddings de frases de 31,9 millones de parametros, desarrollado por hawktalktech y afinado a partir de `jhu-clsp/ettin-encoder-32m` (arquitectura ModernBERT con vocabulario BPE de 50.368 tokens). Su proposito es la recuperacion de premisas (premise retrieval) en demostracion automatica de teoremas con Lean 4 y Mathlib4, un nicho donde los embedders genericos basados en WordPiece destruyen los simbolos Unicode matematicos (`∀`, `∃`, `→`, `ℕ`, `ℝ`, `∑`) al convertirlos en tokens `[UNK]`.

El modelo resuelve dos problemas concretos: la corrupcion de tokens Unicode de Lean 4 (0,000 % de `[UNK]` frente al 100 % de consultas corruptas en `bge-small-en-v1.5` y `all-MiniLM-L6-v2`) y el coste de inferencia en CPU. Empaquetado como ONNX FP16 de 64,32 MB, funciona sin PyTorch (solo `onnxruntime` + `tokenizers`) con 83,1 ms de latencia p50 en CPU, lo que lo hace viable para busqueda de pruebas en IDE y agentes locales.

Se distribuye con embeddings Matryoshka de 384, 256 y 128 dimensiones, licencia Apache 2.0 y soporte dual: `SentenceTransformers` y ONNX Runtime. Es relevante ahora porque permite indexar Mathlib4 completo en portatil en horas en lugar de dias, sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/ettin-encoder-32m`) |
| Parametros totales | 31.883.136 (~31,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (ONNX de 64,32 MB); no se detallan otras |
| Idiomas soportados | Ingles (`en`) y codigo (`code`), con cobertura de Unicode matematico de Lean 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimension de embedding | 384d / 256d / 128d (Matryoshka) |
| Vocabulario | 50.368 tokens (BPE) |
| Tamano del repo | 0,2 GB |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 M de parametros heredado de `jhu-clsp/ettin-encoder-32m` (licencia MIT segun el fichero `NOTICE` del repo), con un vocabulario BPE de 50.368 tokens que evita la tokenizacion WordPiece y preserva los simbolos Unicode de Lean 4. Se afino sobre pares tactica-premisa de LeanDojo Benchmark 4, con negativos duros minados mediante BM25, y se entreno con Matryoshka Representation Learning para producir embeddings truncables a 384, 256 y 128 dimensiones sin reentrenar.

La innovacion principal es la combinacion de un tokenizador BPE compatible con Unicode matematico, un tamano muy reducido (32 M) y un pipeline de inferencia sin PyTorch. El modelo esta pensado para funcionar en modo hibrido con BM25 mediante Reciprocal Rank Fusion (RRF, k=60), donde el embedding aporta recuperacion semantica y BM25 cubre coincidencia lexica de identificadores de lemas. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplico RLHF o DPO (no aplica a un modelo de embeddings).

## Capacidades

- Generacion de embeddings de texto y codigo para recuperacion semantica (retrieval).
- Recuperacion de premisas para Lean 4 / Mathlib4 con 0,000 % de tokens `[UNK]` en 500 consultas de tacticas (0 de 104.615 tokens).
- Embeddings Matryoshka truncables a 384d, 256d y 128d para ajustar precision frente a uso de RAM del indice.
- Funcionamiento en modo hibrido con BM25 mediante RRF.
- Inferencia en CPU sin PyTorch (ONNX Runtime + tokenizers).
- Compatibilidad con `SentenceTransformers`.
- Soporte de ingles y codigo; no se declaran capacidades multilingues adicionales.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por si mismo.

## Casos de uso

- Busqueda de premisas en IDE de Lean 4: el modelo indexa Mathlib4 y devuelve las premisas mas relevantes para una tactica dada en 83,1 ms p50 en CPU, permitiendo autocompletado local sin GPU.
- Agentes de demostracion automatica de teoremas: integrado como retriever en un pipeline de prueba (por ejemplo, estilo ReProver) para seleccionar premisas candidatas antes de invocar un modelo generador de tacticas.
- Indexacion de Mathlib4 en portatil: con 64,32 MB en disco y 18,2x-20,2x mas rapido que ReProver, permite construir el indice completo en horas en una maquina de desarrollo.
- Servicio de recuperacion hibrida en produccion: combinado con BM25 (RRF, k=60) alcanza 47,4 % R@10 y 0,2491 MRR@10 en el cohorte de evaluacion, adecuado para APIs de busqueda de lemas.
- Reduccion de memoria en indices grandes: usar 256d reduce un 33 % la RAM del indice con precision hibrida estadisticamente indistinguible (0,2489 vs 0,2491 MRR@10, p = 0,961); 128d reduce un 67 % con 0,2391 MRR@10.
- Busqueda de codigo y documentacion tecnica en ingles: al soportar el tag `code`, puede usarse para recuperacion sobre repositorios y documentacion de Lean 4.
- Entornos sin PyTorch: despliegue en contenedores minimos con solo `onnxruntime` y `tokenizers`, util en CI/CD o sistemas embebidos.

## Benchmarks y rendimiento

Evaluacion sobre LeanDojo Benchmark 4 (`novel_premises/test.json`), N = 1.000 tacticas, pools de premisas por imports accesibles (media 27.894 premisas, 46.030 unicas), sin solapamiento con train/val. Hardware: Intel Core i7-1370P, 8 hilos, ONNX Runtime CPU.

| Sistema (N = 1.000, hibrido + BM25 RRF) | R@1 | R@5 | R@10 | R@20 | R@32 | MRR@10 |
|---|---|---|---|---|---|---|
| hawk-embed-lean4-32m (384d) + BM25 RRF | 0,1530 | 0,3810 | 0,4740 | 0,5630 | 0,6420 | 0,2491 |
| hawk-embed-lean4-32m (256d) + BM25 RRF | 0,1500 | 0,3780 | 0,4710 | 0,5660 | 0,6410 | 0,2489 |
| hawk-embed-lean4-32m (128d) + BM25 RRF | 0,1460 | 0,3640 | 0,4570 | 0,5380 | 0,6090 | 0,2391 |
| BM25 (Okapi code-aware) | 0,1250 | 0,2860 | 0,3510 | 0,4600 | 0,5140 | 0,1926 |
| all-MiniLM-L6-v2 + BM25 RRF | 0,1200 | 0,2830 | 0,3680 | 0,4680 | 0,5320 | 0,1923 |
| bge-small-en-v1.5 + BM25 RRF | 0,1090 | 0,2650 | 0,3570 | 0,4510 | 0,5200 | 0,1803 |

Diferencias significativas (McNemar, dos colas): frente a `bge-small-en-v1.5 + BM25`, +11,7 pp R@10 (p = 1,39e-14) y +0,0688 MRR@10; frente a `all-MiniLM-L6-v2 + BM25`, +10,6 pp R@10 (p = 8,51e-13); frente a BM25 solo, +12,3 pp R@10 (p = 6,59e-17).

Rendimiento en CPU frente a ReProver (`byt5-small`, 217,7 M): 64,32 MB FP16 ONNX frente a 870,64 MB FP32 (13,5x menor en disco; ~6,8x menor a FP16 equivalente), latencia p50 de 64,87 ms frente a 1.507,78 ms (23,2x) y p95 de 87,62 ms frente a 4.198,54 ms (47,9x), e indexacion de Mathlib4 18,2x-20,2x mas rapida.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU.
- Huella en disco: 64,32 MB en FP16 ONNX; repo de 0,2 GB.
- GPU recomendadas: no aplica; funciona en cualquier CPU x86 con 8 hilos (evaluado en Intel Core i7-1370P).
- Cabe en consumer GPU y en CPU de portatil sin problema.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`, sin PyTorch) y `SentenceTransformers`.
- Latencia: 83,1 ms end-to-end p50 en CPU; 64,87 ms p50 / 87,62 ms p95 por consulta individual segun la evaluacion.
- Throughput: no disponible de forma explicita; la indexacion de Mathlib4 es 18,2x-20,2x mas rapida que ReProver.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@10 (hibrido) | Licencia | Formato |
|---|---|---|---|---|---|
| hawk-embed-lean4-32m | 31,9 M | No disponible | 0,4740 | Apache 2.0 | safetensors, ONNX |
| bge-small-en-v1.5 | No disponible en la info | No disponible | 0,3570 | No disponible en la info | No disponible en la info |
| all-MiniLM-L6-v2 | No disponible en la info | No disponible | 0,3680 | No disponible en la info | No disponible en la info |
| ReProver (byt5-small) | 217,7 M | No disponible | No comparable (generativo) | No disponible en la info | PyTorch |

La ventaja de `hawk-embed-lean4-32m` es especifica de dominio: frente a los embedders genericos gana 10-12 pp de R@10 en recuperacion de premisas Lean 4, y frente a ReProver reduce el tamano y la latencia en un orden de magnitud. Fuera del dominio Lean, no hay datos comparativos publicados.

## Limitaciones y advertencias

- Modelo de dominio especifico: entrenado para Lean 4 / Mathlib4; su rendimiento fuera de ese dominio no esta evaluado.
- Solo ingles y codigo; no se declara soporte multilingue.
- Longitud de contexto no disponible; consultas muy largas pueden truncarse.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero si puede recuperar premisas irrelevantes; se recomienda el modo hibrido con BM25.
- La licencia Apache 2.0 permite uso comercial; el modelo base es MIT, pero conviene revisar el fichero `NOTICE` del repo.
- El modelo base `ettin-encoder-32m` es de terceros (jhu-clsp); las condiciones de atribucion deben respetarse.
- Los resultados de benchmarks provienen del propio autor y no se han replicado de forma independiente en la informacion disponible.
- El cohorte de evaluacion (N = 1.000) es un subconjunto; el manifiesto y el script de reproduccion se incluyen en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hawktalktech/hawk-embed-lean4-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Paper de ModernBERT (referencia de arquitectura): https://arxiv.org/abs/2306.15626 (segun tag `arxiv:2306.15626`)
- Fichero de manifiesto del cohorte: `eval_sub1000_cohort_ids.json` (en el repo)
- Script de evaluacion: `eval_leandojo_sub1000.py` (en el repo)
- Fichero de atribucion: `NOTICE` (en el repo)
