# chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE

## Resumen

Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE es una cuantizacion INT4 calibrada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario chwar102145. Se trata de un checkpoint W4A16 (pesos de 4 bits simetricos con grupo de 128, activaciones en BF16) generado con Intel AutoRound y empaquetado en formato GPTQ, pensado para reducir el peso en VRAM de un modelo MoE de gran tamano sin degradar de forma significativa la calidad respecto al base en BF16.

La particularidad de este checkpoint es la gestion de la tabla Per-Layer N-gram Embedding (PLE) de 20.480 millones de parametros, que se almacena en FP8 E4M3 compacto (19,07 GiB) en lugar de BF16. Esto reduce el repo de 61,44 GiB a 42,37 GiB y permite, con tecnicas de offloading de PLE a RAM de host o NVMe en vLLM y SGLang, ejecutar el modelo en una sola GPU de 32 GiB. Los expertos enrutados del MoE se cuantizan a INT4, mientras que atencion, routers, MTP y vision permanecen en BF16 sin cuantizar.

El modelo resuelve el problema de desplegar un MoE multimodal de ~56,8B parametros logicos (35B MoE + 20,48B PLE + 0,86B MTP + 0,45B vision) en hardware de gama alta consumer o en aceleradores Intel XPU, con verificación A/B contra el base BF16 y una penalizacion de precision reportada de -0,45 pp en una suite de 6.020 tareas. Es relevante para quienes necesitan inferencia multimodal con contexto largo y tool calling en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion densa, MTP y vision encoder; tabla PLE de n-gramas por capa |
| Parametros totales | 56,82B logicos (35B MoE + 20,48B PLE + 0,86B MTP + 0,45B vision); el badge del Hub muestra 28.920.654.483 por el empaquetado int32 de GPTQ |
| Parametros activos | no disponible (modelo MoE; el nombre A3B sugiere ~3B activos, sin cifra oficial en la informacion) |
| Longitud de contexto | no disponible (la model card menciona ventanas KV de 680K-900K en 32 GiB/card, sin cifra oficial de contexto) |
| Tipos de cuantizacion | INT4 W4A16 simetrico, grupo 128 (AutoRound/GPTQ); PLE en FP8 E4M3; MTP, vision, atencion, routers y Gated Residual en BF16 |
| Idiomas soportados | multilingue (sin listado detallado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado GPTQ/AutoRound int32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora una tabla Per-Layer N-gram Embedding (PLE) de 20,48B parametros, un modulo de Multi-Token Prediction (MTP) de 0,86B y un encoder de vision de 0,45B. La PLE es una tabla de lookup pura, no una capa de matmul densa, lo que permite tecnicas de offloading a RAM de host o mmap desde NVMe sin cargar sus 19,07 GiB en VRAM.

Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento con Intel AutoRound (format="auto_round", packing_format="auto_round:auto_gptq"). Los expertos enrutados del MoE pasan a INT4 simetrico con grupo 128; la PLE se convierte a FP8 E4M3 (requiere GPUs IEEE E4M3: NVIDIA SM89+, Intel Xe2 o AMD gfx950+); y el resto de componentes (atencion, routers, Gated Residual, MTP y vision) se mantienen en BF16. La validacion se hizo con evaluacion A/B 1:1 en el mismo motor (SGLang + DFlash2, 4-Canary) y comprobaciones Fast-Gate nativas de SGLang, con triple juez LLM de precision completa (kappa de Cohen 0,931-0,947) sobre 24.480 respuestas registradas.

## Capacidades

- Generacion de texto y razonamiento multilingue.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de vision en BF16.
- Generacion de codigo y matematicas (evaluado en MATH-500 y MBPP+ en la model card).
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) en BF16.
- Soporte de tool calling y function calling (heredado del base Qwen4; no detallado en la model card).
- Razonamiento multi-paso y uso en agentes (no detallado explicitamente en la informacion).
- Modo thinking configurable (la model card menciona prompts IFEval con "Thinking OFF").
- Compatibilidad de despliegue con vLLM (>= 0.35 / nightly) y SGLang, incluido Intel XPU.

## Casos de uso

- Despliegue en GPU consumer de 32 GiB: gracias al offloading de la PLE a RAM de host o NVMe, los 23,28 GiB de pesos residentes en GPU caben en una RTX 5090 o similar, permitiendo servir un MoE multimodal de ~56,8B en hardware de una sola tarjeta.
- Atencion al cliente multimodal: el modelo acepta imagen y texto, por lo que puede gestionar conversaciones multi-turno con capturas de pantalla o documentos escaneados, manteniendo contexto largo mediante las ventanas KV de 680K-900K tokens reportadas en 32 GiB/card.
- Generacion de codigo en produccion: con soporte de tool calling y evaluacion en MBPP+, puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests, desplegado en vLLM con decodificacion especulativa MTP para reducir latencia.
- Razonamiento matematico asistido: el checkpoint reporta 98,40% en MATH-500 (frente a 97,60% del base BF16), adecuado para tutores automaticos o verificacion de calculos en entornos educativos.
- Procesamiento de documentos multilingues: su naturaleza multilingue y su contexto largo permiten extraccion de informacion, resumen y clasificacion de documentos en varios idiomas en un solo paso.
- Inferencia en Intel XPU: verificado en SGLang sobre Intel XPU con TP=1/2/4 y en vLLM con los PRs correspondientes, util para entornos con aceleradores Intel Xe2 donde no hay GPUs NVIDIA disponibles.
- Servicio de agentes con planificacion: el MTP en BF16 y el soporte de vLLM/SGLang permiten construir agentes multi-paso con decodificacion especulativa, reduciendo el coste por token en cargas de trabajo agenticas.

## Benchmarks y rendimiento

La model card reporta una evaluacion A/B contra el base BF16 sobre una suite de 6.020 tareas (24.480 respuestas con triple juez LLM):

| Benchmark / metrica | Este checkpoint (FP8-PLE) | Base BF16 | Diferencia |
|---|---|---|---|
| Precision global (6.020 tareas) | 77,62% | 78,07% | -0,45 pp (p = 0,2680) |
| MATH-500 | 98,40% | 97,60% | +0,80 pp |
| TriviaQA (penalizacion nominal) | sin penalizacion significativa | — | p = 0,1127 (ns) |
| Bleed de idioma/escritura extranjera | 0,23%-0,30% | presente en base (13/31 vs 16/31) | p = 0,581 (ns) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar frente a modelos de la competencia.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,28 GiB de pesos residentes en GPU (15,59 GiB expertos INT4 + 5,26 GiB denso/atencion + 1,60 GiB MTP BF16 + 0,83 GiB vision BF16); 22,45 GiB solo texto con MTP; 21,68 GiB sin MTP; 20,85 GiB solo texto sin MTP en vLLM.
- PLE: 19,07 GiB en FP8 E4M3 en RAM de host o NVMe; requiere >= 32 GB de RAM en TP=1 y >= 48-64 GB en TP=2/4 (recomendado 64 GB en TP=1/2 y 96 GB en TP=4 o con offload a NVMe).
- GPU recomendadas: NVIDIA SM89+ (RTX 4090, RTX 5090, L40S, H100, A100 no cumple E4M3 nativo), Intel Xe2, AMD gfx950+ (MI300X gfx942 debe usar la variante BF16-PLE).
- Cabe en consumer GPU: si, en una GPU de 32 GiB (RTX 5090) con offloading de PLE; el drafter externo DFlash2 anade pesos y requiere 32 GiB en TP=1.
- Opciones de despliegue: vLLM (>= 0.35 / nightly con PR Qwen4 #71659 + loader FP8-PLE; Intel XPU requiere PRs #61607, #64925/#64926 y auto-round-lib>=0.17.0 con --enforce-eager) y SGLang (verificado en Intel XPU TP=1/2/4; requiere PR #55220). Para transformers usar la variante BF16-PLE.
- Latencia y throughput: no disponible en cifras concretas; la model card remite a benchmarks completos y telemetria energetica en el enlace de xencorenexus.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-FP8PLE (este) | 56,82B logicos (35B MoE + 20,48B PLE) | no disponible | INT4 W4A16 + PLE FP8 | apache-2.0 | Hugging Face, vLLM, SGLang |
| Qwen4-35B-A3B-W4A16-AutoRound (BF16-PLE) | 56,82B logicos | no disponible | INT4 W4A16 + PLE BF16 | apache-2.0 | Hugging Face, transformers, vLLM |
| Qwen4-35B-A3B (base) | 56,82B logicos | no disponible | BF16 | apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento frente a modelos de otros proveedores de la misma categoria.

## Limitaciones y advertencias

- Requiere GPUs con soporte IEEE E4M3 (NVIDIA SM89+, Intel Xe2, AMD gfx950+); AMD MI300X (gfx942) debe usar la variante BF16-PLE.
- La carga ingenua sin offloading de PLE intenta meter los 42,37 GiB en VRAM y provoca OOM; es imprescindible configurar el offloading en vLLM o SGLang.
- Dependencia de versiones concretas de motores y PRs no fusionados (SGLang #55220, vLLM #71659, #61607, #64925/#64926), lo que complica el despliegue en produccion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado tasas especificas en la informacion.
- Sesgos conocidos: no documentados en la model card; heredados del base Qwen4.
- Bleed de idioma/escritura extranjera del 0,23%-0,30%, concentrado en prompts IFEval no ingleses con thinking desactivado; tambien presente en el base BF16.
- Penalizacion de precision de -0,45 pp frente al base BF16 en la suite agregada; aceptable pero no despreciable en tareas sensibles.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B.
- El badge de parametros del Hub (28.920.654.483) no refleja los parametros logicos por el empaquetado int32 de GPTQ; no usar ese dato para estimaciones de capacidad.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE
- Variante BF16-PLE: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Estudio de benchmarks y telemetria: https://xencorenexus.com/guides/qwen4-35b-a3b-int4-ple-g32-study-b70
