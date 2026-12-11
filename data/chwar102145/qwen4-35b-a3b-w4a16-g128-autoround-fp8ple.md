# chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE

## Resumen

Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE es una cuantizacion INT4 calibrada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario chwar102145. El checkpoint aplica AutoRound de Intel con formato W4A16 (pesos de 4 bits simetricos, activaciones de 16 bits, grupo de 128) sobre los expertos enrutados del backbone MoE, mientras mantiene en BF16 sin tocar la atencion, los routers, el modulo MTP (multi-token prediction), la torre de vision y el bloque de residuales con compuerta. La peculiaridad principal es que la tabla de embeddings N-gram por capa (PLE), de 20.480 millones de parametros, se almacena comprimida en FP8 E4M3 (19,07 GiB), lo que reduce el peso en disco a 42,37 GiB frente a los 61,44 GiB de la variante con PLE en BF16.

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros (A3B indica aproximadamente 3.000 millones activos por token) y capacidad image-text-to-text, orientado a tareas multimodales y multilingues. Esta cuantizacion busca hacer viable el despliegue en hardware mas modesto: con offloading de la PLE a RAM de host o NVMe, el checkpoint cabe en una sola GPU de 32 GiB, o requiere unos 4,77 GiB de VRAM por GPU en configuracion TP=4.

La relevancia actual radica en que combina tres tecnicas de compresion (INT4 para el MoE, FP8 para la PLE, BF16 para el resto) manteniendo una auditoria A/B contra el modelo BF16 original con una caida de precision reportada de solo 0,45 puntos porcentuales en una suite de 6.020 tareas. Requiere GPUs con soporte IEEE E4M3 (NVIDIA SM89+, Intel Xe2, AMD gfx950+) y motores de inferencia con soporte de PLE offloading.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4) con MTP, vision y PLE N-gram |
| Parametros totales | 56,82B logicos (35B MoE + 20,48B PLE + 0,86B MTP + 0,45B vision); 28.920.654.483 elementos almacenados en safetensors por el empaquetado int32 |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4 simetrico grupo 128 (AutoRound/GPTQ), PLE en FP8 E4M3, resto en BF16 |
| Idiomas soportados | Multilingue (sin listado detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (AutoRound empaquetado como auto_gptq) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion estandar, torre de vision para entrada image-text-to-text y un modulo de prediccion multi-token (MTP) en BF16. La innovacion estructural mas destacable es la tabla PLE (Per-Layer N-gram Embedding) de 20.480 millones de parametros: una tabla de consulta pura, no una capa densa de multiplicacion matricial, que se indexa por n-gramas y se suma en cada capa. Por su naturaleza de lookup, se puede almacenar en RAM de host o mapear desde NVMe sin penalizar el computo de la GPU.

Esta cuantizacion concreta se genero con Intel AutoRound en formato auto_round con empaquetado auto_gptq. Los expertos enrutados del MoE pasan a INT4 simetrico con grupo 128; la PLE se guarda en float8_e4m3fn sin recorte (con una escala global FP32); y la atencion, routers, residuales con compuerta, MTP y vision permanecen integramente en BF16. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) gracias a la torre de vision en BF16.
- Razonamiento matematico: la auditoria reporta 98,40% en MATH-500 frente a 97,60% del BF16.
- Conocimiento enciclopedico y respuesta a preguntas (TriviaQA, PopQA) con rendimiento practicamente identico al modelo sin cuantizar.
- Seguimiento de instrucciones (IFEval) en regimen multilingue, con advertencia de fugas de idioma/escritura en prompts no ingleses.
- Prediccion multi-token (MTP) en BF16 para decodificacion especulativa.
- Soporte multilingue declarado, sin listado cerrado de idiomas.
- Capacidad de agentes y tool calling: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona evaluaciones con "Thinking OFF", lo que implica soporte de etiquetas think en el modelo base.

## Casos de uso

- Despliegue en una sola GPU de 32 GiB: con offloading de la PLE a RAM de host (minimo 32 GB) o NVMe, el checkpoint de 42,37 GiB se sirve en vLLM o SGLang, ideal para equipos con una RTX 5090 o similar de gama alta.
- Servicio multi-GPU con TP=4: con unos 4,77 GiB de VRAM por GPU para la PLE, se puede repartir el modelo en cuatro GPUs de 24 GiB y atender cargas concurrentes con latencia controlada.
- Asistente multimodal de documentacion: la torre de vision en BF16 permite procesar imagenes y texto combinados sin perdida de calidad en la parte visual, util para extraccion de datos de capturas y formularios.
- Razonamiento matematico en produccion: el 98,40% en MATH-500 lo hace adecuado para tutoria automatica o verificacion de calculos en pipelines educativos.
- Respuesta a preguntas sobre conocimiento raro: el buen comportamiento en PopQA (tier ultra-raro 27,0% frente a 24,0% del BF16) lo hace apto para sistemas de QA sobre dominios especializados.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de INT4+FP8 frente a BF16 en pipelines de investigacion sobre compresion de modelos.
- Integracion en Intel XPU: verificado en SGLang sobre Intel XPU con TP=1/2/4, util para despliegues en hardware Intel Xe2.

## Benchmarks y rendimiento

Datos de la auditoria multi-juez del autor (6.020 tareas, tres jueces LLM, kappa 0,931-0,947):

| Benchmark | FP8-PLE (este) | BF16 base | Diferencia |
|---|---|---|---|
| Precision global (6.020 tareas) | 77,62% | 78,07% | -0,45 pp (p = 0,2680) |
| Precision global (mayoria 3 jueces) | 78,06% | 78,47% | -0,41 pp |
| MATH-500 | 98,40% | 97,60% | +0,80 pp |
| PopQA (N=1.000, C=32) | 49,10% | 48,30% | +0,80 pp (p = 0,4505) |
| PopQA tier-1 ultra-raro | 27,0% | 24,0% | +3,0 pp |
| TriviaQA | penalizacion nominal eliminada | — | p = 0,1127 (no significativo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el backbone INT4 ocupa 23,28 GiB; la PLE FP8 (19,07 GiB) puede residir en RAM de host (minimo 32 GB en TP=1, 48-64 GB recomendados en TP=2/4) o mapearse desde NVMe.
- En TP=4 la PLE requiere aproximadamente 4,77 GiB de VRAM por GPU.
- GPUs compatibles: NVIDIA SM89 o superior (RTX 4090, L40S, H100, A100 no cumple SM89), Intel Xe2, AMD gfx950 o superior. AMD MI300X (gfx942) debe usar la variante BF16-PLE.
- Cabe en GPU de consumo: si, con offloading de PLE, en una GPU de 32 GiB o en configuraciones multi-GPU de 24 GiB.
- Motores de despliegue: SGLang (verificado en Intel XPU con TP=1/2/4, requiere PR #55220 y el fix de prefijo VL) y vLLM >= 0.35 o nightly (con PR #71659 y loader nativo de weight_scale FP8-PLE; en Intel XPU requiere PRs #61607, #64925/#64926, auto-round-lib >= 0.17.0 y --enforce-eager).
- Para transformers se recomienda la variante hermana con PLE en BF16.
- Latencia y throughput: no disponibles para esta variante; la variante INT4PLE-G32 reporta 1.467-1.642 tok/s en 4x B70.

## Comparativa con modelos similares

| Modelo | Parametros | PLE | Tamano en disco | Licencia | Motor |
|---|---|---|---|---|---|
| Este (FP8-PLE) | 56,82B logicos | FP8 E4M3 (19,07 GiB) | 42,37 GiB | Apache 2.0 | vLLM, SGLang |
| W4A16-G128-AutoRound (BF16-PLE) | 56,82B logicos | BF16 (38,15 GiB) | 61,44 GiB | Apache 2.0 | transformers, AMD gfx942 |
| W4A16-G128-AutoRound-INT4PLE-G32 | 56,82B logicos | INT4 asim. g32 (11,92 GiB) | 35,21 GiB | Apache 2.0 | SGLang + overlay Triton |

Las tres variantes comparten el mismo backbone INT4 y solo difieren en la precision de la tabla PLE. La variante INT4PLE-G32 es la mas pequena y rapida pero exige un overlay Python personalizado; la BF16-PLE es la referencia sin perdida y la unica compatible con MI300X; esta FP8-PLE es el equilibrio entre tamano y compatibilidad nativa con vLLM y SGLang.

## Limitaciones y advertencias

- Fugas de idioma/escritura en el 0,23-0,30% de las respuestas, concentradas en los 31 prompts IFEval no ingleses con thinking desactivado; ya presentes en el BF16 base (13/31 frente a 16/31, p = 0,581).
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplica el comportamiento estandar del modelo base.
- Requiere GPUs con soporte IEEE E4M3; no funciona en A100 (SM80) ni en AMD MI300X (gfx942).
- Dependencia de versiones concretas de vLLM/SGLang y de PRs especificos; la carga en transformers no es directa (usar la variante BF16-PLE).
- La longitud de contexto no esta documentada en esta ficha; verificar en la model card del modelo base antes de disenar aplicaciones de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B.
- El badge de tamano de Hugging Face muestra menos parametros de los reales por el empaquetado int32; no interpretarlo como un modelo mas pequeno.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16-PLE: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound
- Variante INT4PLE-G32: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-INT4PLE-G32
- Guia tecnica del autor: https://xencorenexus.com/guides/qwen4-35b-a3b-int4-ple-g32-study-b70
- Benchmarks del autor: https://xencorenexus.com/benchmarks
