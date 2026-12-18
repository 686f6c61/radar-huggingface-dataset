# hawktalktech/hawk-embed-lean4-32m

## Resumen

`hawk-embed-lean4-32m` es un modelo de embeddings de 31,9 millones de parametros desarrollado por hawktalktech, especializado en recuperacion de premisas (retrieval) para demostracion de teoremas en Lean 4 y Mathlib4. Parte del encoder `jhu-clsp/ettin-encoder-32m` (arquitectura ModernBERT con vocabulario BPE de 50.368 tokens) y se ha afinado sobre pares tactica-premisa de LeanDojo Benchmark 4 con negativos duros minados por BM25 y Matryoshka Representation Learning.

El problema que resuelve es concreto: los embedders basados en WordPiece (como `bge-small-en-v1.5` o `all-MiniLM-L6-v2`) sustituyen por `[UNK]` los simbolos matematicos Unicode de Lean 4 (`∀`, `∃`, `→`, `⊢`, `ℕ`, `ℝ`, `∑`, `≤`, `≠`, etc.), corrompiendo el 100% de las consultas de tacticas de Mathlib4. Este modelo reporta un 0,000% de `[UNK]` sobre 104.615 tokens evaluados en 500 consultas. Ademas, ofrece un ONNX FP16 de 64,32 MB que corre en CPU sin PyTorch, con latencia p50 de 83,1 ms por consulta.

Es relevante ahora porque habilita busqueda de premisas local y solo-CPU en IDEs de Lean 4 y agentes de demostracion, un nicho donde las alternativas byte-level como ReProver (`byt5-small`, 217,7 M de parametros) tardan entre 1,5 y 4,2 segundos por consulta en CPU de portatil y requieren unas 19-21 horas para indexar Mathlib4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), derivado de `jhu-clsp/ettin-encoder-32m`; vocabulario BPE de 50.368 tokens |
| Parametros totales | 31.883.136 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (ONNX, 64,32 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) y codigo (`code`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (FP16) |
| Dimension de embedding | Matryoshka: 384d (por defecto), 256d y 128d |
| Libreria | sentence-transformers |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 M de parametros con tokenizador BPE de 50.368 tokens, lo que evita la perdida de simbolos Unicode que sufren los tokenizadores WordPiece al procesar notacion matematica de Lean 4. Se ha afinado desde `jhu-clsp/ettin-encoder-32m` sobre pares de tactica y premisa del benchmark LeanDojo 4, con negativos duros minados mediante BM25.

El entrenamiento incorpora Matryoshka Representation Learning, que permite truncar el embedding de 384 dimensiones a 256 o 128 sin reentrenar. Segun la model card, el truncado a 256d reduce el uso de RAM del indice un 33% con una precision practicamente identica en modo hibrido (MRR@10 de 0,2489 frente a 0,2491; p = 0,961). No se documentan detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo de embeddings, lo esperable es entrenamiento contrastivo supervisado, pero este dato no aparece en la informacion disponible.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (retrieval), orientada a consultas de tacticas y premisas de Lean 4 / Mathlib4.
- Tokenizacion sin perdida de simbolos matematicos Unicode: 0,000% de `[UNK]` sobre 104.615 tokens en 500 consultas de Mathlib4.
- Embeddings Matryoshka de 384d, 256d y 128d, truncables sin reentrenar.
- Compatibilidad con fusion hibrida con BM25 mediante Reciprocal Rank Fusion (RRF, k=60); el modelo esta disenado para usarse junto a BM25.
- Inferencia en CPU sin dependencia de PyTorch: `onnxruntime` y `tokenizers` como unicas dependencias en la ruta ONNX.
- Integracion con la libreria `sentence-transformers`.
- Soporte de ingles y codigo (notacion Lean 4).
- No dispone de tool calling, modo thinking, vision, audio ni capacidades de generacion de texto: es exclusivamente un encoder de embeddings.

## Casos de uso

- Busqueda de premisas en IDE de Lean 4: el modelo indexa las premisas de Mathlib4 y, dada una tactica, devuelve las premisas mas relevantes en milisegundos, permitiendo autocompletado y sugerencias locales sin conexion en un portatil con CPU.
- Agentes de demostracion automatica de teoremas: integrado como recuperador en un pipeline de prueba (por ejemplo, al estilo ReProver), alimenta al modelo de generacion con premisas candidatas; su latencia de 64,87 ms p50 y 87,62 ms p95 por consulta en CPU lo hace viable en bucles de busqueda con muchas iteraciones.
- Indexacion completa de Mathlib4 en maquinas modestas: con 46.030 premisas unicas codificadas en la evaluacion y un coste de indexacion 18,2-20,2 veces menor que ReProver, permite construir indices locales en CPU en lugar de depender de GPU.
- Servidores de recuperacion con restricciones de memoria: el truncado Matryoshka a 256d reduce un 33% la RAM del indice con precision equivalente (MRR@10 de 0,2489 frente a 0,2491), adecuado para desplegar en contenedores de memoria limitada.
- Recuperacion hibrida en pipelines de CI para proyectos Lean: combinado con BM25 via RRF, sirve para validar que las tacticas de un commit recuperan sus premisas esperadas, detectando regresiones en librerias de teoremas.
- Sistemas de documentacion y exploracion de Mathlib4: permite buscar teoremas y lemas por descripcion en lenguaje natural o por fragmento de tactica, con despliegue sin GPU y sin dependencias pesadas de PyTorch.
- Evaluacion comparativa de recuperadores en investigacion: al ser un modelo de 32 M con licencia Apache 2.0 y formatos abiertos, sirve como linea base reproducible en CPU para experimentos de retrieval en demostracion de teoremas.

## Benchmarks y rendimiento

Evaluacion sobre LeanDojo Benchmark 4 (`novel_premises/test.json`), N = 1.000 tacticas con pools de premisas accesibles por imports (46.030 premisas unicas, sin solapamiento de teoremas ni de tuplas de tactica con train/val). Hardware: Intel Core i7-1370P (8 hilos), `onnxruntime` CPUExecutionProvider, sin PyTorch. Fusion hibrida con BM25 RRF (k=60):

| Sistema | R@1 | R@5 | R@10 | R@20 | R@32 | MRR@10 |
|---|---|---|---|---|---|---|
| `hawk-embed-lean4-32m` (384d) + BM25 RRF | 0,1530 | 0,3810 | 0,4740 | 0,5630 | 0,6420 | 0,2491 |
| `hawk-embed-lean4-32m` (256d MRL) + BM25 RRF | 0,1500 | 0,3780 | 0,4710 | 0,5660 | 0,6410 | 0,2489 |
| BM25 (Okapi adaptado a codigo) | 0,1250 | 0,2860 | 0,3510 | 0,4600 | 0,5140 | 0,1926 |
| `all-MiniLM-L6-v2` + BM25 RRF | 0,1200 | 0,2830 | 0,3680 | 0,4680 | 0,5320 | 0,1923 |
| `bge-small-en-v1.5` + BM25 RRF | 0,1090 | 0,2650 | 0,3570 | 0,4510 | 0,5200 | 0,1803 |

Solo denso (sin fusion BM25):

| Sistema | R@1 | R@5 | R@10 | R@20 | R@32 | MRR@10 |
|---|---|---|---|---|---|---|
| `hawk-embed-lean4-32m` (384d) | 0,1100 | 0,2830 | 0,3660 | 0,4470 | 0,5100 | 0,1818 |
| `all-MiniLM-L6-v2` | 0,1140 | 0,2550 | 0,3410 | 0,4210 | 0,4820 | 0,1756 |
| `hawk-embed-lean4-32m` (256d MRL) | 0,0980 | 0,2670 | 0,3690 | no disponible | no disponible | no disponible |

Significacion estadistica (McNemar bilateral exacto, N = 1.000):

- Frente a `bge-small-en-v1.5 + BM25`: R@10 +11,7 pp (p = 1,39e-14), R@32 +12,2 pp (p = 1,31e-18), MRR@10 +0,0688.
- Frente a BM25 solo: R@10 +12,3 pp (p = 6,59e-17), R@32 +12,8 pp (p = 1,84e-22), MRR@10 +0,0564.
- Frente a `all-MiniLM-L6-v2 + BM25`: R@10 +10,6 pp (p = 8,51e-13), MRR@10 +0,0567.
- 256d frente a 384d en modo hibrido: diferencia de MRR@10 de -0,0001 (p = 0,961), empate estadistico.

Rendimiento en CPU (segun la model card): latencia p50 de 64,87 ms y p95 de 87,62 ms por consulta (83,1 ms end-to-end p50), frente a 1.507,78 ms p50 y 4.198,54 ms p95 de ReProver. Indexacion de Mathlib4 entre 18,2 y 20,2 veces mas rapida que ReProver. Tamano en disco: 64,32 MB FP16 ONNX frente a 870,64 MB FP32 PyTorch de ReProver (13,5 veces menor).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para inferencia en CPU con `onnxruntime`.
- Huella en disco: 64,32 MB en ONNX FP16; repositorio completo de 0,2 GB (incluye safetensors).
- CPU: funciona en CPU de portatil; las cifras publicadas se obtuvieron con un Intel Core i7-1370P de 13a generacion y 8 hilos.
- GPU: no se documentan requisitos ni recomendaciones de GPU; cualquier GPU compatible con ONNX Runtime o PyTorch podria ejecutarlo, pero no hay datos de rendimiento en GPU.
- Despliegue: `onnxruntime` + `tokenizers` (sin PyTorch) o `sentence-transformers`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas de generacion, no aplicables a un encoder de embeddings).
- Latencia: 64,87 ms p50 y 87,62 ms p95 por consulta en CPU; 83,1 ms end-to-end p50.
- Throughput: no se publica una cifra de embeddings por segundo; la model card indica una indexacion de Mathlib4 entre 18,2 y 20,2 veces mas rapida que ReProver.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Licencia | Formato | Rendimiento (R@10 hibrido con BM25) |
|---|---|---|---|---|---|---|
| `hawk-embed-lean4-32m` | 31,9 M | 384d / 256d / 128d (MRL) | No disponible | Apache 2.0 | safetensors, ONNX | 0,4740 |
| `bge-small-en-v1.5` | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | No disponible | 0,3570 |
| `all-MiniLM-L6-v2` | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | No disponible | 0,3680 |
| ReProver (`byt5-small`) | 217,7 M | No disponible | No disponible | No disponible en la informacion | PyTorch FP32 | No evaluado en la misma tabla; 13,5x mayor en disco y 23,2x mas lento p50 en CPU |

La ventaja diferencial del modelo frente a `bge-small-en-v1.5` y `all-MiniLM-L6-v2` no es solo de precision (entre +10,6 y +11,7 pp de R@10 en modo hibrido), sino de tokenizacion: los dos primeros corrompen el 100% de las consultas de Mathlib4 con `[UNK]`, mientras que este reporta un 0,000%. Frente a ReProver, la ventaja es de eficiencia en CPU (13,5 veces menos disco, 23,2 veces menor latencia p50, sin dependencia de PyTorch).

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta afinado para recuperacion de premisas de Lean 4 / Mathlib4; su rendimiento fuera de ese dominio (texto general, otros lenguajes de programacion, otros asistentes de pruebas) no esta documentado y no deberia asumirse.
- Solo denso es debil: sin fusion BM25, el modelo obtiene R@1 de 0,1100, por debajo de `all-MiniLM-L6-v2` (0,1140); su ventaja aparece principalmente en modo hibrido con RRF. No usarlo como recuperador denso aislado si la precision en el top-1 es critica.
- Idiomas: solo ingles y codigo; no hay soporte multilingue documentado.
- Longitud de contexto: no disponible en la informacion proporcionada; conviene verificar la longitud maxima de secuencia del encoder base antes de indexar premisas largas.
- Alucinacion: al ser un modelo de embeddings no genera texto, por lo que no alucina; el riesgo se traslada al sistema que consuma las premisas recuperadas.
- Sesgos: no se documentan analisis de sesgos; el entrenamiento se limita a pares de LeanDojo 4 y Mathlib4, por lo que el modelo hereda la distribucion de esa libreria.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; sin restricciones adicionales conocidas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (18 de diciembre de 2026); no hay evidencia de adopcion ni de mantenimiento continuado.
- Las cifras de rendimiento provienen de la propia model card y no de una evaluacion independiente; conviene reproducirlas en el entorno de despliegue concreto.

## Enlaces

- Hugging Face: https://huggingface.co/hawktalktech/hawk-embed-lean4-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- No se han encontrado en la informacion proporcionada otros enlaces (paper, blog, repositorio de codigo o demo) distintos de los anteriores.
