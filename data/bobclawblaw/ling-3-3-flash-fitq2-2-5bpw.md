# BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw

## Resumen

Ling-3.3-flash-FITQ2-2.5bpw es una cuantizacion a 2,5 bits por peso de Ling-3.3-flash, un modelo MoE multimodal de 550B parametros totales desarrollado por inclusionAI (familia Bailing) y publicado bajo licencia MIT. El checkpoint lo mantiene el usuario comunitario BobClawblaw y empaqueta los 546B parametros de expertos enrutados en formato FITQ 2.0 trellis (513 expertos por capa no disponibles, 512 en las capas 4 a 71), mientras conserva el backbone denso en FP8 E4M3 block-128 oficial y la torre de vision Qwen3-MoE-ViT en BF16 sin perdida.

El modelo base combina capas KDA, atencion MLA con BailingCSAIndexer, una arquitectura MoE de 512 expertos por capa, vision integrada (image-text-to-text) y una ventana de contexto de 1M tokens. La cuantizacion ocupa 178,01 GiB en disco (142 shards safetensors) y se distribuye como un unico checkpoint que sirve tanto para CUDA SM12.1 como para Apple Silicon (Metal 4 NAX), de modo que puede ejecutarse en 1x Apple M5 Ultra 512 GB o en 2x NVIDIA DGX Spark 128 GB.

Su relevancia ahora es practica: permite ejecutar un MoE de escala frontera en hardware de escritorio profesional o en nodos compactos de centro de datos, con decodificacion especulativa DSpark oficial y resultados de cualificacion verificados (MMLU-57 87,7%, GSM8K-50 98,0%, vision 6/6, logic gate 10/10 en 1x M5 Ultra).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: KDA + MLA + BailingCSAIndexer (BailingCSA) + 512 expertos por capa + torre de vision Qwen3-MoE-ViT |
| Parametros totales | 550B (modelo base); 59.878.644.592 en metadatos del Hub para este repo |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) en M5 Ultra; 262.144 tokens en 2x DGX Spark |
| Tipos de cuantizacion | FITQ 2.0 2.5 bpw trellis (`fq2p5`) en expertos enrutados; backbone FP8 E4M3 block-128; embeddings, `lm_head` y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (142 shards, 162 archivos, 178,01 GiB); codigo personalizado `bailing_moe_v3_vl` |

## Arquitectura y entrenamiento

Ling-3.3-flash es un modelo MoE multimodal con 550B parametros totales. Las capas 0 a 3 son densas y las capas 4 a 71 contienen 512 expertos enrutados cada una; sobre ese esqueleto se combinan capas KDA (atencion en espacio de estado) con proyecciones MLA y un indice BailingCSAIndexer, ademas de expertos compartidos. La rama de vision es una torre Qwen3-MoE-ViT que procesa texto e imagen en pipeline `image-text-to-text`.

La cuantizacion FITQ 2.0 (2,5 bits por peso, trellis) se aplica solo a los expertos enrutados, partiendo del FP8 sin perdida oficial (`dc830a57e4d0`), y se firma criptograficamente con `fitq_manifest.json`. El resto del modelo (backbone denso, proyecciones de atencion, indice CSA y expertos compartidos) se preserva en FP8 E4M3 block-128; en Metal (`TF_LING_BACKBONE=bf16`) se deconvierte a BF16 exacto en carga. La decodificacion especulativa se apoya en el drafter DSpark oficial en BF16 (`inclusionAI/Ling-3.3-flash-dspark`, MIT), que reporta 3,4-3,5x de aceleracion con 47-56% de aceptacion. No se dispone de datos publicos sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento activable ("thinking") que en los informes de cualificacion aparece como Logic Gate Off/On.
- Codigo: generacion y estructuracion con rendimiento especifico reportado (57,2 tok/s en tareas de codigo con DSpark en M5 Ultra).
- Matematicas: GSM8K-50 con 98,0% de acierto en M5 Ultra y 100,0% en la linea base FP8.
- Vision (image-text-to-text): torre Qwen3-MoE-ViT con 6/6 en la prueba de vision incorporada.
- Decodificacion especulativa con DSpark (drafter oficial BF16), con aceptacion del 48% en M5 Ultra y 56% en DGX Spark.
- Contexto de hasta 1.048.576 tokens en Apple Silicon y 262.144 en 2x DGX Spark.
- Soporte multi-turno agentico segun la prueba "Hermes Multi-Turn Agentic" (PASS en M5 Ultra, 4/4 modulos, 0 repeticiones).
- Formato universal CUDA + Metal desde un unico checkpoint; compatibilidad declarada con computo CUDA SM12.1 y Metal 4 NAX.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens en M5 Ultra, lo que permite incluir historial completo, politicas y conocimiento estructurado sin truncado.
- Analisis de documentos largos y codigo: con 262K-1M tokens de contexto, es adecuado para revisiones de repositorios completos, auditoria de contratos o analisis de expedientes extensos mediante prefill batcheado (740 tok/s en M5 Ultra a 4,1K de entrada).
- Agente autonomo de multiples pasos: combina razonamiento con modo thinking, decodificacion especulativa DSpark (48,6 tok/s en M5 Ultra) y soporte multi-turno, adecuado para pipelines con 4-8 llamadas encadenadas.
- Analisis de imagenes con vision: al integrar Qwen3-MoE-ViT y 1,77 GiB de memoria de vision, sirve para inspeccion documental, capturas de pantalla con OCR semantico o revision de diagramas.
- Generacion de codigo asistida con aceleracion especulativa: en el perfil de codigo reporta 57,2 tok/s en M5 Ultra y 35,2 tok/s en 2x DGX Spark, suficiente para IDE con autocompletado local sin salida a nube.
- Evaluacion experimental en laboratorio: la linea base oficial FP8 + DSpark en 2x M5 Ultra RDMA (1M de contexto) sirve como referencia de calidad para comparar cuantizaciones a 2,5 bpw frente a 4 bits o 8 bits.
- Despliegue descentralizado en nodos compactos: 2x DGX Spark 128 GB con RoCE consume 101,33 GiB por rank, dejando 10 y 13 GiB libres, adecuado para entornos sin clústeres grandes (GB10, 200 GbE RoCE).

## Benchmarks y rendimiento

Resultados procedentes de los informes de cualificacion `recipe-harness` publicados en la model card (MMLU-57, GSM8K-50, Logic Gate y pruebas de vision), comparando el checkpoint cuantizado a 2,5 bpw con la linea base FP8 + DSpark:

| Metrica | 1x Apple M5 Ultra 512 GB (Metal 4 NAX) | 2x NVIDIA DGX Spark 128 GB (CUDA SM12.1 RoCE) | FP8 + DSpark oficial (2x M5 Ultra RDMA) |
|---|---|---|---|
| Memoria y contexto | 178,01 GiB en disco, carga en 46,6 s, 1.048.576 tokens | 101,33 GiB/rank, 262.144 tokens | 2x 512 GB TB5 RDMA, 1.048.576 tokens |
| Decodificacion especulativa | 48,6 tok/s (3,47x vs 14,0 plana) | 30,6 tok/s (2,22x vs 13,8 plana) | 35,1 tok/s (3,55x vs 9,9 plana) |
| Prefill frio | 739,9 / 742,9 / 722,2 tok/s @ 4,1K/16,4K/32,8K | 178,6 / 149,2 / 157,2 tok/s | 193,8 / 191,9 / 191,3 tok/s |
| Logic Gate (Off / On) | 10/10 (47,5 tok/s) / 10/10 (41,8 tok/s, 0 fugas) | 10/10 (29,5 tok/s) / 10/10 (25,7 tok/s, 0 fugas) | 10/10 / 10/10 |
| MMLU-57 | 50/57 (87,7%) | 50/57 (87,7%) | 51/57 (89,5%) |
| GSM8K-50 | 49/50 (98,0%) | 48/50 (96,0%) | 50/50 (100,0%) |
| Vision (Qwen3-MoE-ViT) | 6/6 (100%) @ 35,5 tok/s | 6/6 (100%) @ 21,0 tok/s | 6/6 (100%) |

Punto de referencia adicional: el perfil de codigo reporta 57,2 tok/s en M5 Ultra y 35,2 tok/s en DGX Spark; el agente multi-turno Hermes pasa en M5 Ultra con 4/4 modulos.

## Requisitos de hardware

- Disco: 178,01 GiB para el checkpoint completo (142 shards safetensors, 162 archivos).
- 1x Apple M5 Ultra 512 GB (Metal 4 NAX): ejecucion completa a 1M de contexto; carga en frio 46,6 s; prefill ~740 tok/s. Memoria suficiente para 1,77 GiB de vision y DSpark.
- 2x NVIDIA DGX Spark 128 GB (CUDA SM12.1, RoCE 200 GbE): 101,33 GiB por rank, con 10 y 13 GiB libres; contexto configurado en 262.144 tokens.
- Linea base oficial FP8 + DSpark: 2x Apple M5 Ultra 512 GB con interconexion TB5 RDMA, para 1M de contexto sin cuantizar experto.
- Consumer GPU: no disponible segun la informacion; el tamano del checkpoint (178 GiB) y los 550B parametros exceden la memoria de GPUs de consumo actuales.
- Motores de despliegue documentados: TensorFold con soporte CUDA (PR #12050) y Metal (PR #12052). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Throughput de referencia: decodificacion especulativa 48,6 tok/s (M5 Ultra) y 30,6 tok/s (2x DGX Spark); sin especulacion, 14,0 y 13,8 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-FITQ2-2.5bpw (este repo) | 550B MoE | 1M (M5) / 256K (DGX Spark) | MMLU-57 87,7%; GSM8K-50 98,0%; 48,6 tok/s DSpark | MIT | 178 GiB safetensors |
| `inclusionAI/Ling-3.3-flash` (linea base FP8) | 550B MoE | 1M | MMLU-57 89,5%; GSM8K-50 100,0%; 35,1 tok/s DSpark | MIT | FP8 oficial |
| `inclusionAI/Ling-3.3-flash-dspark` (drafter) | no disponible | no disponible | 3,47-3,55x de aceleracion especulativa | MIT | BF16 oficial |
| `BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1` (formato hermano) | 550B MoE | no disponible | no disponible | MIT | kit de la misma cuantizacion a 2,5 bpw en EXL3 |

Otros modelos comparables de la misma familia o tamano no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: frente a la linea base FP8, el checkpoint cae de 51/57 a 50/57 en MMLU-57 y de 50/50 a 49/50 en GSM8K-50 en M5 Ultra; en DGX Spark la caida es mayor (48/50 en GSM8K).
- La decodificacion especulativa depende del drafter DSpark oficial en BF16, que anade memoria y requiere el motor TensorFold; sin el, el throughput cae a 14,0 tok/s (M5 Ultra) o 13,8 tok/s (DGX Spark).
- Las pruebas publicadas son de tamano reducido (MMLU-57, GSM8K-50, logic gate de 10 preguntas, vision 6/6); no constituyen una evaluacion exhaustiva.
- Idiomas soportados no indicados; la model card no enumera coberturas ni calidades por idioma.
- Requisitos de software altamente especificos: requiere `bailing_moe_v3_vl` con `custom_code` y las versiones pinneadas de TensorFold (PR #12050 CUDA y PR #12052 Metal), lo que reduce la portabilidad.
- Restriccion de contexto en CUDA: con 2x DGX Spark el contexto operativo verificado es 262.144 tokens, no 1M; para 1M en CUDA no se documentan resultados.
- Licencia MIT del modelo y del drafter, sin restricciones conocidas de uso comercial; aun asi, el codigo del motor TensorFold tiene su propia licencia que debe revisarse por separado.
- Riesgo de alucinacion inherente a un modelo de este tamano a 2,5 bpw; no se documentan mitigaciones especificas.
- El repositorio no tiene descargas ni likes registrados y fue creado el 26 de diciembre de 2026; el autor es comunitario, no el desarrollador del modelo base, por lo que las validaciones son de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter oficial: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Sibling EXL3 2.5 bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1
- Dossier M5 Ultra: https://recipes.c21r.com/target/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/20261226-111450-logic/
- Dossier DGX Spark: https://recipes.c21r.com/target/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/20261226-115909-logic/
- Logic Gate M5 Ultra: https://recipes.c21r.com/logic/ling-33-flash-fitq2-2p5bpw-dspark-m5-ultra-512/
- Logic Gate DGX Spark: https://recipes.c21r.com/logic/ling-33-flash-fitq2-2p5bpw-dspark-2x-dgx-spark-roce/
- Receta GitHub M5 Ultra: https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-m5-ultra
- Receta GitHub DGX Spark: https://github.com/cantkow/ling-33-flash-fitq2-2p5bpw-2x-dgx-sparks
- TensorFold PR Metal: https://github.com/ashhart/TensorFold/pull/12052
- TensorFold PR CUDA: https://github.com/ashhart/TensorFold/pull/12050
- TensorFold PR FP8: https://github.com/ashhart/TensorFold/pull/11922
- Informe FP8 oficial: https://recipes.c21r.com/target/ling-33-flash-fp8-2x-m5-ultra-rdma/
- Informe FP8 + DSpark oficial: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/
- Dossier FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/20261225-221526-logic/
