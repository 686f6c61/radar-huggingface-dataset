# BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1

## Resumen

Ling-3.3-flash-EXL3-2.5bpw-mul1 es una cuantización de 2,5 bits por peso (EXL3, codebook `mul1`) del modelo `inclusionAI/Ling-3.3-flash`, publicada por el usuario BobClawblaw. El modelo base es un híbrido de 550 000 millones de parámetros totales que combina atención KDA/MLA, el índice BailingCSAIndexer, una capa MoE de 512 expertos y una torre de visión Qwen3-MoE-ViT, orientado a tareas de imagen-texto y conversación con ventanas de contexto de hasta 1M tokens.

La particularidad de esta cuantización es que no lo es en su totalidad: los expertos enrutados de la capa MoE (546B parámetros, capas 4-71) se cuantizan a 2,5 bpw, mientras que el backbone denso (capas 0-3, proyecciones KDA/MLA/CSA, BailingCSAIndexer y expertos compartidos) se conserva en FP8 E4M3 oficial con bloque de 128, y embeddings, `lm_head` y la torre de visión permanecen en BF16 sin pérdida. El resultado es un único checkpoint de 178,12 GiB (142 shards safetensors) que sirve tanto para CUDA SM12.1 como para Metal de Apple Silicon.

Su relevancia práctica radica en que permite ejecutar un modelo de 550B con contexto de 1M en hardware de consumo extremo (un Apple M5 Ultra de 512 GB o dos DGX Spark de 128 GB con RoCE 200 GbE), con decodificación especulativa DSpark que alcanza 47 tok/s en Metal y 33 tok/s en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3_vl`: híbrido KDA + MLA + BailingCSAIndexer + MoE de 512 expertos + torre de visión Qwen3-MoE-ViT |
| Parametros totales | 550B (modelo base) |
| Parametros activos | No disponible (MoE con 512 expertos por capa en capas 4-71) |
| Longitud de contexto | 1 048 576 tokens configurados en Metal; 262 144 tokens en el despliegue CUDA probado |
| Tipos de cuantizacion | EXL3 2,5 bpw (`mul1`, K=2.5) para expertos enrutados; FP8 E4M3 bloque-128 para el backbone; BF16 sin pérdida para embeddings, `lm_head` y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (142 shards, 160 ficheros) |

## Arquitectura y entrenamiento

El modelo base `inclusionAI/Ling-3.3-flash` es un MoE de 550B parámetros totales con arquitectura `bailing_moe_v3_vl`, que integra atención KDA, MLA y BailingCSAIndexer junto con una capa de 512 expertos por capa. Incluye una torre de visión Qwen3-MoE-ViT para tareas imagen-texto y está diseñada para contexto de 1M de tokens. La licencia del modelo base y del checkpoint cuantizado es MIT.

Esta cuantización concreta, EXL3 2,5 bpw con codebook `mul1`, cuantiza los 546B de parámetros de expertos enrutados (capas 4-71) desde el FP8 sin pérdida oficial (revisión `dc830a57e4d0`) hasta 2,5 bpw. El resto de pesos se mantienen en su precisión original: FP8 E4M3 bloque-128 para el backbone denso y las proyecciones de atención, y BF16 para embeddings, `lm_head` y visión. La innovación del checkpoint es la portabilidad: Metal descompone en tiempo de carga el backbone FP8 bloque-128 a BF16 exacto (`TF_LING_BACKBONE=bf16`) mientras CUDA SM12.1 lo ejecuta nativamente, permitiendo un único artefacto para ambas plataformas. Se recomienda emparejar el checkpoint con el drafter BF16 oficial `inclusionAI/Ling-3.3-flash-dspark` (MIT) para decodificación especulativa.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas con ventana de contexto de 1M tokens.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de visión Qwen3-MoE-ViT de 1,77 GiB.
- Decodificación especulativa con DSpark: 3,09x de aceleración en Metal y 2,23x en CUDA respecto a decodificación plana.
- Modo de razonamiento opcional (logic gate On/Off): 10/10 con el gate activado y 0 fugas observadas en las pruebas publicadas.
- Soporte multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente, aunque se valida un recorrido agéntico multi-turno Hermes con 4/4 módulos aprobados.
- Capacidad agéntica multi-paso: PASS en la prueba Hermes Multi-Turn Agentic (905,3 tok/s en T1, 88,4 % de aciertos de caché, 0 repeticiones).
- Capacidad de detección EXACT en decodificación especulativa: 4/4 exactas en las pruebas publicadas.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto en Metal y 262K en el despliegue CUDA probado, el modelo mantiene conversaciones multi-turno largas sin pérdida de historial; el ahorro por cuantización permite además servirlo en hardware de 512 GB o en dos DGX Spark, abaratando el coste de inferencia comparado con FP8 completo.
- Generación de código en producción: en los resultados publicados alcanza 37,7 tok/s en código con CUDA y 53,4 tok/s en Metal; la arquitectura permite integrarlo en pipelines como generador principal con un drafter DSpark para completar autocompletado y revisiones.
- Análisis de documentos extensos con imagen y texto: la ventana de 1M tokens y la torre de visión Qwen3-MoE-ViT permiten procesar expedientes completos con diagramas, capturas o facturas escaneadas en una sola pasada, algo inviable con modelos de 32K-128K.
- Agentes multi-paso con herramientas: la prueba Hermes Multi-Turn Agentic superada con 4/4 módulos y 0 repeticiones, junto con 905,3 tok/s en turno 1 y 88,4 % de reutilización de caché, indica idoneidad para flujos agénticos con numerosas llamadas a herramientas.
- Investigación y evaluación comparativa en contexto largo: el checkpoint mantiene la réplica exacta del backbone FP8 y el drafter oficial, permitiendo comparar 1M de contexto cuantizado frente a FP8 sin pérdida en dos M5 Ultra 512 GB con RDMA TB5, que la model card ofrece como baseline.
- Razonamiento lógico con pasarela opcional: la logic gate obtiene 10/10 con el gate activado (0 fugas) en ambos hardwares y 9/10 sin él en Metal, por lo que puede usarse para tareas donde el coste de activar el modo de razonamiento extra debe controlarse por caso.
- Despliegue edge/on-premise en Apple Silicon: con 178,12 GiB y 26,1 segundos de carga en frío en un M5 Ultra 512 GB, el modelo cabe en un solo equipo de escritorio de gama alta, habilitando inferencia de un 550B MoE sin clúster GPU propietario.

## Benchmarks y rendimiento

Resultados publicados en la model card con el arnés `recipe-harness`, comparados frente al baseline FP8 + DSpark sobre 2x M5 Ultra 512 GB:

| Benchmark | 1x M5 Ultra 512 GB (Metal) | 2x DGX Spark 128 GB (CUDA RoCE) | Official FP8 + DSpark (2x M5 Ultra RDMA) |
|---|---|---|---|
| Decodificación especulativa DSpark | 47,0 tok/s (3,09x vs 15,2 plana) | 33,0 tok/s (2,23x vs 14,8 plana) | 35,1 tok/s (3,55x vs 9,9 plana) |
| Prefill en frío (4,1K / 16,4K / 32,8K) | 997,6 / 1 014,6 / 975,2 tok/s | 550,3 / 411,7 / 335,7 tok/s | 193,8 / 191,9 / 191,3 tok/s |
| Logic Gate (Off / On) | 9/10 (47,9 tok/s) / 10/10 (44,3 tok/s, 0 fugas) | 10/10 (38,4 tok/s) / 10/10 (30,0 tok/s, 0 fugas) | 10/10 / 10/10 (0 fugas) |
| MMLU-57 (Off) | 50/57 (87,7 %) @ 41,6 tok/s | 51/57 (89,5 %) @ 31,0 tok/s | 51/57 (89,5 %) |
| GSM8K-50 (Off) | 48/50 (96,0 %) @ 52,8 tok/s | 48/50 (96,0 %) @ 39,1 tok/s | 50/50 (100,0 %) |
| Visión Qwen3-MoE-ViT | 6/6 (100,0 %) a 33,0 tok/s en 8,8 s | 6/6 (100,0 %) a 26,7 tok/s en 10,0 s | 6/6 (100,0 %) a 20,9 tok/s |
| Hermes Multi-Turn Agentic | PASS (31,7 s), 4/4 módulos, 0 repeticiones | PASS (314,4 s) | no disponible |

No se han publicado resultados de benchmarks adicionales fuera de los anteriores en la información disponible.

## Requisitos de hardware

- VRAM/disco estimados: 178,12 GiB en disco (142 shards, 160 ficheros); 101,52 GiB por rango en el despliegue de 2x DGX Spark con 9,5 GiB y 13 GiB libres; 26,1 s de carga en frío en un M5 Ultra 512 GB.
- GPU recomendadas: Apple M5 Ultra 512 GB (Metal 4 NAX) o 2x NVIDIA DGX Spark 128 GB con enlace RoCE 200 GbE para el despliegue CUDA probado. Para contexto de 1M, la model card reporta el escenario de 2x M5 Ultra con RDMA TB5 como baseline FP8 oficial.
- Cabe en: un único M5 Ultra de 512 GB; no se reporta despliegue en GPU consumer convencional (RTX 4090, etc.).
- Opciones de despliegue: TensorFold (PRs #12052 para Metal y #12050 para CUDA), con recetas en GitHub (`cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra` y `cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks`). vLLM, llama.cpp y Ollama no aparecen en la información disponible.
- Latencia y throughput: 47,0 tok/s en decodificación especulativa en M5 Ultra, 33,0 tok/s en 2x DGX Spark; prefill en frío entre 975 y 1 015 tok/s en Metal y entre 335 y 550 tok/s en CUDA; la torre de visión añade 8,8 s en Metal y 10,0 s en CUDA para la prueba de 6 imágenes.
- Exactitud de la decodificación especulativa: 4/4 exactas, 3,39 tok/ronda y 48 % de aceptación en Metal; 4/4 exactas, 3,18 tok/ronda y 56 % de aceptación en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Quantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-EXL3-2.5bpw-mul1 (esta ficha) | 550B (base) | 1M en Metal; 262K en CUDA | EXL3 2,5 bpw + FP8 backbone + BF16 residual | MIT | Público en Hugging Face |
| inclusionAI/Ling-3.3-flash (FP8 oficial) | 550B | 1M | FP8 E4M3 bloque-128 | MIT | Público en Hugging Face |
| inclusionAI/Ling-3.3-flash-dspark (drafter BF16) | no disponible | no disponible | BF16 | MIT | Público en Hugging Face |
| BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw | 550B (base) | no disponible | FITQ 2,0, 2,5 bpw (`fq2p5`) | MIT | Público en Hugging Face |

La comparativa se limita a las variantes del propio Ling-3.3-flash porque la información disponible no menciona otros modelos comparables.

## Limitaciones y advertencias

- Riesgo de degradación de calidad por cuantización: MMLU-57 baja de 51/57 en el baseline FP8 a 50/57 en Metal, y GSM8K-50 pasa de 50/50 a 48/50 tanto en Metal como en CUDA; el autor no publica comparativa de otras tareas.
- Descarga muy pesada: 178,12 GiB en 160 ficheros, lo que exige almacenamiento rápido y una carga inicial de 26,1 s solo en un M5 Ultra.
- Requisitos de hardware muy específicos: las recetas validadas dependen de Metal 4 NAX en Apple M5 Ultra o de 2x DGX Spark con RoCE 200 GbE; no hay despliegue validado para GPU convencionales.
- Contexto reducido en CUDA: el despliegue CUDA probado se limita a 262 144 tokens frente a los 1 048 576 de Metal, por lo que el uso de 1M no está validado en DGX Spark.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del inglés sin pruebas adicionales.
- Uso comercial: la licencia MIT del checkpoint y del modelo base permite uso comercial, pero el autor no documenta si los codebooks EXL3 o el drafter imponen restricciones adicionales.
- Dependencia de TensorFold y de PRs abiertos: la ejecución depende de los pull requests #12050 y #12052 de TensorFold, con commits concretos; cualquier divergencia de versión puede cambiar el rendimiento o la compatibilidad.
- La decodificación especulativa consume memoria adicional del drafter DSpark, no incluida en el tamaño del checkpoint.
- No se han publicado datos sobre seguridad, sesgos ni robustez adversaria del modelo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter DSpark oficial: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Hermano FITQ 2.5 bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw
- Dossier M5 Ultra 512 GB: https://recipes.c21r.com/target/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/20261226-063631-logic/
- Logic Gate M5 Ultra: https://recipes.c21r.com/logic/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/
- Receta GitHub M5 Ultra: https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra
- PR TensorFold Metal #12052: https://github.com/ashhart/TensorFold/pull/12052
- Dossier 2x DGX Spark RoCE: https://recipes.c21r.com/target/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/20261226-082329-logic/
- Logic Gate 2x DGX Spark: https://recipes.c21r.com/logic/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/
- Receta GitHub 2x DGX Spark: https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks
- PR TensorFold CUDA #12050: https://github.com/ashhart/TensorFold/pull/12050
- Baseline FP8 oficial: https://recipes.c21r.com/target/ling-33-flash-fp8-2x-m5-ultra-rdma/
- Baseline FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/
- Dossier baseline FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/20261225-221526-logic/
- PR TensorFold baseline #11922: https://github.com/ashhart/TensorFold/pull/11922
