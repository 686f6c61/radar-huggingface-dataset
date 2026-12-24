# hawktalktech/hawk-colbert-lean4-32m-v2

## Resumen
`hawk-colbert-lean4-32m-v2` es un reranker ColBERT de etapa 2 con interaccion tardia, desarrollado por hawktalktech, pensado para recuperacion de teoremas y premisas de Lean 4 y Mathlib4. Parte del encoder ModernBERT de 32 millones de parametros `jhu-clsp/ettin-encoder-32m` y anade proyecciones de token con pesos acotados por `sigmoid`, combinadas en una puntuacion Weighted MaxSim normalizada. El resultado es un modelo pequeno, de 31.883.136 parametros y 512 tokens de contexto, orientado a CPU y sin dependencia de PyTorch en inferencia.

La relevancia practica viene de su contrato de puntuacion exacto y de sus cifras de eficiencia: `61.15 MiB` en ONNX FP16, entre 1.88 y 3.97 ms p50 de MaxSim en CPU con top-32 pre-codificado, y compresion de indice `SQ8` por token con correlacion de rango 1.0 y unas 1,97 veces menos RAM. Incluye ademas ponderacion cero de tokens especiales y saltos de linea dentro del grafo ONNX, y mantiene 0,000 % de `[UNK]` sobre simbolos Unicode de Lean 4.

No esta pensado como generador: su funcion es reordenar candidatos recuperados por un modelo denso de etapa 1 (`hawktalktech/hawk-embed-lean4-32m-v2`) en pipelines de busqueda formal. La licencia Apache 2.0 y el despliegue nativo en ONNX Runtime lo hacen apto para entornos de produccion sin GPU. El modelo es muy reciente (creado el 24 de diciembre de 2026) y sin descargas ni likes registrados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (base `jhu-clsp/ettin-encoder-32m`) con cabecera ColBERT de interaccion tardia y puntuacion Weighted MaxSim normalizada |
| Parametros totales | 31.883.136 (62/62 claves del backbone coincidentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (formato Goal-First separado por `\n`; benchmarking con `max_q_len=192` y `max_d_len=256`) |
| Tipos de cuantizacion | FP16 en la exportacion ONNX (61,15 MiB / 64,12 MB); compresion de indice `SQ8` por token a Int8 con escala FP16 (130 B/token frente a 256 B/token en FP16) |
| Idiomas soportados | Ingles y codigo (en este modelo, Lean 4 y Mathlib4) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento
El modelo reutiliza integramente el backbone ModernBERT de 32 millones de parametros (Ettin encoder) y lo fine-tunea con una cabecera de proyeccion de tokens a 128 dimensiones, normalizadas por L2 unidad. Sobre esas proyecciones aprende un vector de pesos por token mediante una capa lineal seguida de `sigmoid`, aplicada con la mascara de atencion. La puntuacion final es un MaxSim ponderado y normalizado: se suma el producto escalar maximo de cada token de consulta contra los tokens del documento, multiplicado por el peso del token de consulta, y se divide por la suma de pesos de la consulta (con epsilono de 1e-8 para evitar divisiones por cero). Dentro del grafo ONNX se fijan a peso cero los tokens `[CLS]`, `[SEP]`, `[PAD]` y los saltos de linea (`\n` y `\n\n`, IDs 187, 535 y 50281-50283), lo que garantiza `zero_special_weight_max = 0.0`.

El entrenamiento parte del modelo `hawk-embed-lean4-32m-v2` (sin backbone fresco independiente) y se prolonga dos epocas, con seleccion por SLERP entre las epocas 1 y 2 con `t=0.5`. Se emplea destilacion KL desacoplada con dos profesores (`kaiyuy/leandojo-lean4-retriever-byt5-small` y `Qwen/Qwen3-Reranker-4B`) con margenes de mascara FN de 0.4 y 0.1, una perdida hinge Pos-Neg / Neg-Neg de margen acotado y supresion del peso de tokens de cabecera (`w_header_suppress = 0.25`). El resultado de apredizaje es una supresion marcada de pesos en cabeceras: `w_hdr_mean = 0.0080` frente a `w_cnt_mean = 0.6105` en tokens de contenido. La compresion `SQ8` empaqueta los vectores FP16 de cada token de documento en int8 con escala float16, con error maximo absoluto de 0.0006407 y correlacion de rango de 1.0.

## Capacidades
- Recuperacion y reordenacion de premisas y teoremas de Lean 4 y Mathlib4 mediante interaccion tardia ColBERT (no generacion de texto).
- Puntuacion de similitud por token con pesos aprendidos y acotados por `sigmoid`, con MaxSim ponderado y normalizado.
- Exportacion ONNX con inferencia nativa en CPU y sin PyTorch (`ZERO_TORCH_OK=True`).
- Manejo robusto de simbolos Unicode matematicos de Lean 4: 0,000 % de `[UNK]` en 34 sondas, 0/26.432 tokens de Mathlib4 muestreados y 0 en 400.357 cadenas unicas del dataset.
- Compresion integrada de indice `SQ8` por token (int8 + escala FP16) con correlacion de rango 1.0.
- Ponderacion cero de tokens especiales y saltos de linea en el propio grafo ONNX.
- Soporte de lotes con `BatchLongest` y bloqueo de tokenizer (`pad_id=50283`, truncado `LongestFirst`, direccion derecha, 512 tokens).
- No dispone de tool calling, agentes, vision, audio ni modo de pensamiento.

## Casos de uso
- Reordenacion de premisas en demostracion automatica de Lean 4: un retriever denso de etapa 1 (hawk-embed 384d) propone top-32 candidatos por premisa y este ColBERT los reordena con MaxSim ponderado; encaja porque el modelo se entreno especificamente con datos de Mathlib4 y premisas legales, y su coste p50 de 1.88-3.97 ms permite reranking en linea por paso de prueba.
- Busqueda de teoremas en Mathlib4 para edicion interactiva: al escribir un objetivo con formato Goal-First, el pipeline devuelve teoremas relevantes en milisegundos sin GPU, usando ONNX Runtime en la maquina del usuario; el modelo mantiene 0 % de `[UNK]` con simbolos Unicode, lo que evita perdida de senal en consultas formales.
- Despliegue en servidores sin GPU: con 61,15 MiB en ONNX FP16 y ejecucion en 6 hilos x86_64 a 1.88-3.97 ms p50 para MaxSim, puede servir reranking a traves de un servicio HTTP o un proceso embebido sin CUDA, lo que reduce coste operativo frente a rerankers de 4B en GPU.
- Indice en memoria con presupuesto restringido: la compresion SQ8 reduce cada vector de documento de 256 a 130 bytes por token (~1,97 veces menos RAM); en un corpus de Mathlib4 de millones de tokens, permite mantener el indice de documentos pre-codificados en RAM de un servidor modesto sin degradar el orden (correlacion de rango 1.0).
- Evaluacion offline de pipelines de recuperacion: sirve como etapa 2 reproducible en suites de benchmark (B1-B5 descritos por el autor) con separacion entre tokens de cabecera y de contenido, util para analizar el efecto de cada etapa de ranking antes de pasar a produccion.
- Integracion en IDE o asistentes para Lean: al ser un modulo pequeno y determinista con un tokenizer bloqueado, se puede empaquetar en extensiones de editor que se ejecutan localmente sobre CPU y reordenar candidatos sin salir del entorno de desarrollo.
- Seleccion de disparadores de tactica en `apply` o `rw`: reordenar lemas candidatos con la similitud por token de la meta actual ayuda a priorizar matching de identificadores y tipos, gracias al formato Goal-First y al truncado configurado a 512 tokens.

## Benchmarks y rendimiento

| Benchmark (0 novel / sin fuga de test) | Stage-1 `hawk-embed 384d` (MRR@10) | Stage-2 `pure` (t32) | Best Stage-1 + Stage-2 (t32) | MaxSim CPU p50 / p95 | Stage-2 (b1) CPU p50 / p95 |
|---|---|---|---|---|---|
| B3 LeanExplore (N=600, M=9.037) | 0.6826 (Formal 0.7808) | 0.7006 [0.6704, 0.7321] | 0.7138 n.º 1 [0.6850, 0.7423] (z75, Formal 0.8270) | 3.190 / 4.401 ms | 21.73 / 25.61 ms |
| B4 MathlibQR (N=810, M=15.000) | 0.3236 [0.2948, 0.3509] | 0.3184 [0.2899, 0.3468] | 0.3340 n.º 1 [0.3049, 0.3630] (z50) | 3.971 / 6.281 ms | 28.68 / 39.53 ms |
| B1 eval_sub1000 (N=1.000, 46.027) | 0.3137 [0.2908, 0.3380] | 0.2867 [0.2632, 0.3106] | 0.3190 [0.2957, 0.3433] (z25, R@32 0.7150) | 1.881 / 4.104 ms | 58.78 / 94.97 ms |
| B2 eval_sub100 (N=100, M=2.500) | 0.2872 [0.2177, 0.3639] | 0.2989 [0.2248, 0.3754] | 0.3031 [0.2335, 0.3803] (z75, R@10 0.5600) | 2.919 / 3.397 ms | 45.37 / 70.02 ms |
| B5 MathlibMPR (All-69 R@20 / Prop-50 R@20) | 0.2889 / 0.2671 | 0.2786 / 0.2561 | 0.2707 / 0.2569 (z75) | 7.621 / 8.379 ms | 80.41 / 98.67 ms |

Notas de medicion del autor: MaxSim y Stage-2 (b1) miden codificacion de consulta mas `normalized_weighted_maxsim` sobre top-32 documentos candidatos pre-codificados en FP16 (`max_q_len=192`, `max_d_len=256`, CPU x86_64 de 6 hilos, `CPUExecutionProvider` de onnxruntime, `ZERO_TORCH_OK=True`). La codificacion de documentos en lote se paga una vez en el indice: 23,1 ms/doc en B1 (4.713 docs), 57,4 ms/doc en B3 (7.737 docs), 62,0 ms/doc en B4 (9.121 docs) y 63,5 ms/doc en B5 (1.902 docs).

Desglose de B1. `eval_sub1000` (N=1.000, 46.027 premisas de Union Legal, 0/1.000 teoremas propios):

| Sistema | R@1 | R@10 | R@32 | MRR@10 [IC 95%] |
|---|---|---|---|---|
| hawk-embed 384d + hawk-colbert z25 (t32) | 0.2140 | 0.5690 | 0.7150 | 0.3190 [0.2957, 0.3433] |
| hawk-embed 384d + BM25 z15 | 0.2090 | 0.5710 | 0.7240 | 0.3189 [0.2956, 0.3424] |
| hawk-embed 384d (Stage-1 denso) | 0.2060 | 0.5630 | 0.7150 | 0.3137 [0.2908, 0.3380] |
| hawk-embed 384d + hawk-colbert z50 (t32) | 0.2020 | 0.5690 | 0.7150 | 0.3128 [0.2893, 0.3358] |
| hawk-embed 384d + hawk-colbert z75 (t32) | 0.1880 | 0.5420 | 0.7150 | 0.2973 [0.2739, 0.3211] |
| hawk-embed 384d + BM25 RRF (1:1) | 0.1860 | 0.5580 | 0.7410 | 0.2878 [0.2656, 0.3113] |
| hawk-embed 384d + hawk-colbert pure (t32) | 0.1880 | 0.5110 | 0.7150 | No disponible (truncado en la informacion) |

## Requisitos de hardware
- VRAM para inferencia: no requiere GPU; el export ONNX FP16 ocupa 61,15 MiB (64,12 MB) y el indice SQ8 consume 130 B por token de documento (frente a 256 B/token en FP16). No se publican cifras de VRAM para ejecucion en GPU.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU x86_64 con ONNX Runtime, sin dependencia de PyTorch.
- Cabe en GPU de consumo: el tamano de pesos (32 M) cabe con holgura en cualquier GPU de consumo, pero el soporte oficial y las cifras de rendimiento son en CPU; no se publican datos de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), con los pesos tambien en safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: MaxSim en CPU (6 hilos x86_64, top-32 pre-codificado) de 1.881-7.621 ms p50 segun benchmark (1.881 ms en B1, 3.190 ms en B3, 3.971 ms en B4, 2.919 ms en B2, 7.621 ms en B5); Stage-2 (b1) de 21.73 a 80.41 ms p50. Codificacion de documentos en lote: 23,1-63,5 ms/doc segun corpus. No se publica throughput agregado de consultas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento / notas |
|---|---|---|---|---|---|
| `hawk-colbert-lean4-32m-v2` | 31,9 M | 512 | Reranker ColBERT para Lean 4 / Mathlib4 | Apache 2.0 | MRR@10 de 0.7138 n.º 1 en B3 y 0.3340 n.º 1 en B4 combinado con Stage-1; 1.88-3.97 ms p50 MaxSim; ONNX sin PyTorch; SQ8 |
| `hawk-embed-lean4-32m-v2` (mismo autor) | 32 M (familia) | 512 (familia) | Retriever denso de etapa 1 | Apache 2.0 | Es su propia etapa 1; en B1 alcanza MRR@10 0.3137 frente a 0.3190 combinado con este reranker; no es alternativo sino complementario |
| `kaiyuy/leandojo-lean4-retriever-byt5-small` | no disponible | no disponible | Retriever denso para Lean 4 | no disponible | Se usa como profesor en la destilacion del modelo; no es un reranker ColBERT equivalente y no se comparan cifras en la informacion |
| `Qwen/Qwen3-Reranker-4B` | 4.000 M (nominal) | no disponible | Reranker LLM generalista | no disponible | Segundo profesor de destilacion; tamano muy superior y requiere mucho mas hardware; sin comparativa directa de metricas en la informacion |
| BM25 (linea base del benchmark) | no aplica | no aplica | Recuperacion lexica | no aplica | En B1 con hawk-embed 384d, MRR@10 0.3189 (z15) frente a 0.3190 del par denso+ColBERT; BM25 RRF logra R@32 0.7410 pero MRR@10 0.2878 |

## Limitaciones y advertencias
- No es un modelo generativo: solo produce puntuaciones de similitud entre consulta y documento; no puede responder preguntas ni generar codigo Lean.
- Dominio acotado: se entrena para Lean 4 / Mathlib4 e ingles; el soporte multilingue no existe y no hay evidencia de generalizacion fuera de ese dominio.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede asignar puntuaciones altas a premisas sintacticamente parecidas y semanticamente irrelevantes; su rendimiento en B5 cae por debajo de la etapa 1 (0.2707/0.2569 frente a 0.2889/0.2671), lo que el autor senala con caveats.
- Dependencia fuerte de la etapa 1: el reranker ordena solo candidatos ya recuperados; si el top-32 de la etapa 1 no contiene el objetivo, el reranker no puede rescatarlo.
- Contexto fijo de 512 tokens con truncado `LongestFirst` hacia la derecha y formato Goal-First obligatorio; consultas o documentos mas largos pierden informacion y el formato incorrecto degrada la puntuacion.
- El modelo es muy reciente y sin adopcion registrada (0 descargas, 0 likes, creado el 24 de diciembre de 2026): conviene validar en datos propios antes de produccion.
- Las cifras de benchmark son autoinformadas por el autor y las latencias se miden con top-32 pre-codificado y configuracion especifica de 6 hilos x86_64; los tiempos de cold-start de codificacion de documentos (23-64 ms/doc) deben tenerse en cuenta en despliegues.
- Licencia Apache 2.0 sin restricciones adicionales declaradas para uso comercial; no obstante, conviene revisar las licencias del backbone base (`jhu-clsp/ettin-encoder-32m`) y de los datos de entrenamiento si el uso comercial es sensible.
- No se declara soporte para tool calling, agentes, vision ni audio, ni se publican resultados de MMLU, HumanEval o GSM8K (no aplicables a este tipo de modelo).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hawktalktech/hawk-colbert-lean4-32m-v2
- Coleccion `cpu-native-retrieval`: https://huggingface.co/collections/hawktalktech/cpu-native-retrieval-6b25759d78c9aad0a97a063a
- Retriever de etapa 1: https://huggingface.co/hawktalktech/hawk-embed-lean4-32m-v2
- Backbone base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Profesor 1 (LeanDojo): https://huggingface.co/kaiyuy/leandojo-lean4-retriever-byt5-small
- Profesor 2: https://huggingface.co/Qwen/Qwen3-Reranker-4B
