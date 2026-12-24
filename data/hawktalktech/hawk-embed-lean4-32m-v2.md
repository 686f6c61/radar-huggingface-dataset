# hawktalktech/hawk-embed-lean4-32m-v2

## Resumen

`hawk-embed-lean4-32m-v2` es un modelo de embeddings densos de 32 millones de parámetros desarrollado por hawktalktech, especializado en recuperación de premisas (retrieval) para demostraciones formales en Lean 4 y Mathlib4. Deriva de `jhu-clsp/ettin-encoder-32m` (arquitectura ModernBERT, 10 capas, `hidden_size=384`, vocabulario BPE de 50.368 tokens) y se distribuye con licencia Apache 2.0.

El modelo resuelve un problema concreto del ecosistema de demostración automática de teoremas: la búsqueda de premisas relevantes entre corpus de decenas de miles de declaraciones Mathlib, ejecutándose de forma nativa en CPU sin PyTorch mediante ONNX Runtime. Su innovación principal es una cobertura verificada de `0,000% [UNK]` sobre símbolos Unicode de Lean 4, algo crítico en este dominio, junto con soporte Matryoshka (384d/256d/128d) que permite recortar el índice en memoria.

Es relevante ahora por su despliegue ligero: 61,34 MiB en FP16 ONNX, formato híbrido (denso + BM25/RRF) y un reranker ColBERT complementario de la misma casa. La model card reporta mejoras de entre +68,9% y +120,6% en MRR@10 frente a la versión anterior `v1` en benchmarks internos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), idle MLM pre-entrenado por JHU CLSP (base model: jhu-clsp/ettin-encoder-32m) |
| Parámetros totales | 31.883.136 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`truncation.max_length=512`, `LongestFirst`, padding `BatchLongest`) |
| Tipos de cuantización | FP16 ONNX (weights cast a FP32 en cómputo); safetensors en precisión original; no se documentan GGUF ni INT8/INT4 |
| Idiomas soportados | inglés y código (Lean 4/Mathlib4) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (`model_dense_fp16.onnx`), con `tokenizer.json` |

## Arquitectura y entrenamiento

Encoder transformer ModernBERT de 10 capas, dimensión oculta 384 y vocabulario BPE de 50.368 tokens. El ajuste fino parte de `jhu-clsp/ettin-encoder-32m` (licencia MIT, con archivo NOTICE). El entrenamiento usa objetivos de embedding contrastivos: DAPS Multi-Positive Matryoshka InfoNCE para dimensiones 384/256/128 y una destilación KL desacoplada con doble profesor, desde `kaiyuy/leandojo-lean4-retriever-byt5-small` y `Qwen/Qwen3-Reranker-4B`, con márgenes de enmascaramiento de falsos negativos de 0.4 y 0.1.

El contrato de entrada es estricto: tanto consultas como premisas deben envolverse en un formato "Goal-First" separado por saltos de línea con cabeceras `[CONCLUSION]`, `[NAMESPACE]`, `[NAME]` y `[HYPOTHESES]`. Pasar texto crudo o en una sola línea provoca desajuste entre entrenamiento e inferencia y degrada la precisión. El tokenizador bloquea `truncation.max_length=512` y `padding.strategy="BatchLongest"` (pad_token `[PAD]`, id 50283). La cobertura de Unicode Lean 4 es completa: 0 `[UNK]` en 34 tokens de operadores probados, 0 en 26.432 tokens muestreados de Mathlib4 y 0 en 400.357 cadenas serializadas auditadas.

## Capacidades

- Generación de embeddings densos para retrieval de premisas en Lean 4 y Mathlib4 (no es un modelo generativo: no produce texto ni código).
- Representaciones Matryoshka truncables a 384, 256 y 128 dimensiones sin reentrenamiento.
- Inferencia nativa en CPU mediante ONNX Runtime sin dependencia de PyTorch (`ZERO_TORCH_OK=True` verificado).
- Compatibilidad con `sentence-transformers` y con pipeline ONNX puro.
- Soporte de recuperación híbrida: combinación documentada con BM25 y Reciprocal Rank Fusion (RRF).
- Integración con reranker de segunda etapa (`hawk-colbert-lean4-32m-v2`, estilo ColBERT, top-k, con parámetros z75, z50, z25).
- Sin capacidades de tool calling, agentes, visión ni audio documentadas.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda de premisas en demostradores Lean 4: dado un objetivo, recuperar top-k declaraciones Mathlib relevantes; su ventana de 512 tokens y su formato Goal-First están optimizados exactamente para esta tarea.
- Autocompletado en entornos IDE para Lean: encajando el modelo en CPU, puede servir embeddings de bajo consumo como complemento a LSP para sugerir lemas durante la escritura de una prueba.
- Sistemas de RAG sobre documentación de matemáticas formales: indexar el corpus Mathlib con vectores de 128d (recorte Matryoshka del 66,7% en RAM) y hacer búsqueda semántica híbrida con BM25.
- Pipeline de entrenamiento de tácticas: integrar como etapa de recuperación en el bucle de un prover automático (por ejemplo, RéProver) para reducir el espacio de búsqueda antes de la estrategia.
- Aplicaciones offline en máquinas sin GPU: al ejecutarse en ONNX Runtime CPU (61,34 MiB FP16), es desplegable en portátiles, contenedores sin acelerador o entornos de CI con recursos limitados.
- Búsqueda en repositorios de código Lean: su tag `code` permite indexar ficheros `.lean` reales, buscando declaraciones por firma, nan space o nombre de teorema.
- Análisis de dependencias en bibliotecas Mathlib: precomputar un índice de embeddings para explorar qué lemas son semánticamente cercanos a uno dado, útil en auditorías de cambios.
- Como base para fine-tuning adicional en ámbitos Lean específicos: al ser un encoder pequeño y Apache 2.0, se puede reentrenar con datos propios de una biblioteca formal privada.

## Benchmarks y rendimiento

Resultados de la suite interna de 5 benchmarks, ejecutada en CPU x86_64 de 6 hilos (`onnxruntime` `CPUExecutionProvider`, 1.000 remuestreos bootstrap, tests de McNemar para recall binario).

| Benchmark | Configuración | MRR@10 | R@1 | R@10 | nDCG@10 |
|---|---|---|---|---|---|
| LeanExplore Bench (N=600, M=9.037) | 384d denso | 0.6826 [0.6528, 0.7112] | 0.5600 | 0.9167 | 0.6929 |
| LeanExplore Bench | 384d + ColBERT v2 (z75, t32) | 0.7138 [0.6850, 0.7423] | — | — | — |
| LeanExplore Bench | bge-small@512 (referencia) | 0.6524 | — | — | — |
| MathlibQR (N=810, M=15.000) | 384d denso | 0.3236 [0.2948, 0.3509] | 0.2346 | 0.5259 | 0.3719 |
| MathlibQR | 384d + BM25 z15 | 0.3336 | — | 0.5370 | 0.3820 |
| MathlibQR | 384d + ColBERT (z50, t32) | 0.3340 [0.3049, 0.3630] | — | — | — |
| eval_sub1000 (N=1.000, 46.027 premisas) | 384d denso | 0.3137 [0.2908, 0.3380] | 0.2060 | 0.5630 | 0.7150 (R@32) |
| eval_sub1000 | 128d MRL | 0.3095 | — | — | 0.6860 (R@32) |
| eval_sub1000 | 384d + BM25 RRF (1:1) | — | — | — | 0.7410 (R@32) |
| ReProver eval_sub100 (M=2.500) | 384d denso | 0.2872 | — | 0.5400 | — |
| ReProver eval_sub100 | 384d + ColBERT (z75, t32) | 0.3031 | — | 0.5600 | — |
| ReProver eval_sub100 | ReProver ByT5-small 300M (techo) | 0.5245 | — | 0.7900 | — |
| MathlibMPR All-69 (M=15.000) | 256d + BM25 RRF | — | — | — | 0.3387 (R@20) |
| MathlibMPR Prop-50 | 256d + BM25 RRF | — | — | — | 0.3374 (R@20) |

Según la model card, `128d MRL` standalone retiene el 98,7% del MRR@10 de `384d` con `-66,7%` de RAM del índice (0.3095 frente a 0.3137). En `eval_sub1000`, la mejora sobre `bge-small@512` (0.1954) es de +0,1183 MRR@10 (p=0.001) y sobre BM25 (0.2037) de +0,1100 (p=0.001). En MathlibQR, la mejora sobre `bge-small@512` (0.2964) es de +0,0271 (p=0.037).

Advertencia explícita de la model card: en `MathlibMPR`, el modelo denso standalone (`0.2889`) y el reranking ColBERT top-32 (`0.2786`) quedan por detrás de `bge-small` (`0.3552`) en consultas de prosa larga con múltiples premisas.

## Requisitos de hardware

- VRAM estimada: no aplica en despliegue CPU; en FP16 ONNX ocupa 61,34 MiB (64,32 MB), holgadamente por debajo de cualquier GPU consumer.
- GPUs recomendadas: cualquiera; el modelo está diseñado para CPU. Verificado en x86_64 de 6 hilos.
- Cabe en tarjetas consumer: sí, cualquier GPU con más de 128 MB de memoria. También en Raspberry Pi y similares por tamaño.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`, sin PyTorch), `sentence-transformers`, y cualquier runtime compatible con safetensors. No consta soporte documentado de vLLM, TGI, llama.cpp ni Ollama (el formato GGUF no se publica).
- Latencia y throughput: no se reportan números de latencia/throughput explícitos; los benchmarks se ejecutaron con `threads=6` y `ZERO_TORCH_OK=True`, pero la model card no incluye tiempos por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MRR@10 (eval_sub1000) | Dimensiones | Licencia | Uso |
|---|---|---|---|---|---|---|
| hawk-embed-lean4-32m-v2 | 31,9 M | 512 | 0.3137 | 384 / 256 / 128 (MRL) | Apache 2.0 | CPU, ONNX |
| bge-small@512 | no disponible en la información | 512 | 0.1954 | no disponible | no disponible | referencia en benchmarks |
| hawk-embed-lean4-32m v1 | ~32 M | ~512 | 0.1857 | no disponible | Apache 2.0 | versión previa |
| RéProver ByT5-small (dedicado a tácticas) | 300 M | no disponible | 0.5245 (ReProver eval_sub100) | no disponible | no disponible | referencia para tarea ReProver |

Nota: los números de `bge-small@512` y RéProver ByT5-small son los reportados en la model card como líneas base comparativas; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings. No puede escribir demostraciones ni razonar.
- Sensibilidad extrema al formato de entrada: consultas o premisas sin envolver en el formato Goal-First separado por `\n` degradan la precisión.
- Truncado a 512 tokens con `LongestFirst`: las declaraciones Mathlib más largas pierden contexto final.
- Cobertura lingüística limitada a inglés y código Lean: sin capacidades multilingües ni de texto general.
- En `MathlibMPR` (consultas de prosa larga con varias premisas) rinde peor que `bge-small`, incluso con reranking.
- En `ReProver eval_sub100` el techo sigue siendo un ByT5-small específico de táctica (0.5245 frente a 0.3031), por lo que no sustituye retrieveres especializados en ese subdominio.
- El modelo es muy reciente (creado y actualizado el 2026-12-24) y no tiene descargas ni likes: sin validación externa de la comunidad.
- El pipeline declarado en el Hub es "no disponible", aunque la librería es `sentence-transformers`.
- No hay cuantizaciones GGUF/INT4 publicadas; opciones de despliegue fuera de ONNX/safetensors limitadas.
- Licencia Apache 2.0 permite uso comercial; el modelo base es MIT (ver NOTICE del repositorio).
- Riesgo de alucinación: n/a en sentido generativo; el riesgo real es el sesgo del corpus Mathlib (dominio matemático puro, sin otro tipo de contenido).

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/hawktalktech/hawk-embed-lean4-32m-v2
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Reranker de segunda etapa: https://huggingface.co/hawktalktech/hawk-colbert-lean4-32m-v2
- Colección `cpu-native-retrieval`: https://huggingface.co/collections/hawktalktech/cpu-native-retrieval-6b25759d78c9aad0a97a063a
- Techo comparativo (Retriever RéProver ByT5): https://huggingface.co/kaiyuy/leandojo-lean4-retriever-byt5-small
- Profesor de reranking: https://huggingface.co/Qwen/Qwen3-Reranker-4B
