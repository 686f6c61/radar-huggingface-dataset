# kindlingai/inkling-2-mini-exlr8-bit225

## Resumen

Inkling-2-Mini exlr8 2.25-bit (`bit225`) es una cuantización extrema de 2,25 bits por peso del modelo `thinkingmachines/Inkling-2-Mini`, publicada por `kindlingai` dentro del ecosistema exlr8 v2. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de tipo *looped*: 24 capas físicas expandidas a 48 capas virtuales, con 128 expertos enrutados por capa. Esta variante comprime los pesos de los expertos enrutados a un promedio de 2,25 bpw mediante un codebook `pmcgx` con trellis redondeado a FP8 E4M3, mientras mantiene los pesos no-expertos en BF16.

La relevancia de esta release es que demuestra que una cuantización de 2,25 bpw puede mantener una calidad casi indistinguible del modelo BF16 de referencia (ΔPPL de +0,0013 y KL medio de 0,0312), lo que permite servir un MoE multimodal en hardware de consumo o en una única caja compacta. El paquete incluye un *drafter* especulativo DFlash de 279 MB y cabeceras MTP, orientado a despliegue con las herramientas `gr8` y `Tessera` sobre NVIDIA DGX Spark (GB10, 128 GB) o una RTX 5090 de 32 GB.

El modelo procesa entradas de imagen y texto (`image-text-to-text`) y está pensado para cargas conversacionales, razonamiento y agentes con contexto largo. La licencia es Apache 2.0, lo que facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE *looped* (`Inkling2LoopForConditionalGeneration`), 24 capas fisicas / 48 virtuales |
| Parametros totales | 1.927.460.352 |
| Parametros activos | no disponible (128 expertos enrutados por capa; numero de expertos activos por token no especificado) |
| Longitud de contexto | no disponible en la informacion (la evaluacion cubre hasta 128K y *needle recall* a 240K) |
| Tipos de cuantizacion | exlr8 v2 `bit225` (2,25 bpw promedio, codebook `pmcgx`, trellis redondeado a E4M3); pesos no-expertos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato exlr8 v2 con manifiestos JSON e indices pre-cortados para TP=1..4) |

## Arquitectura y entrenamiento

El modelo base sigue una topologia *looped*: una seccion `prelude` (capas L0-L5), un `loop_core` (L6-L17) que se ejecuta tres veces, y una `coda` (L18-L23), lo que da 48 capas virtuales efectivas a partir de 24 fisicas. Cada capa contiene 128 expertos enrutados. La cuantizacion asigna anchos mixtos por experto: 2.304 expertos en K2 y 768 en K3, con un reparto de 2,2865 bpw en el loop core y 2,2135 bpw en las capas externas, manteniendo anchura uniforme por experto (`kmix == 0` para TP=1..4). Los pesos no-expertos, las cabeceras MTP y el *drafter* especulativo DFlash (279 MB) se conservan en BF16 o sin cuantizar.

No se detallan en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO). La innovacion tecnica destacable de esta release es el esquema de cuantizacion exlr8 v2 con codebook `pmcgx` y redondeo obligatorio a FP8 E4M3 antes de aplicar las escalas laterales, junto con la decodificacion especulativa DFlash integrada y la compatibilidad con tensor-parallel hasta TP=4. La integridad se verifica mediante `SHA256SUMS` con 248.832 checksums `xxhash64`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning_effort`).
- Procesamiento de imagen y texto (`image-text-to-text`), segun el pipeline declarado.
- Codigo: evaluado en LiveCodeBench v6 (niveles Hard y Medium).
- Matematicas: evaluado en AIME 2024/2025 y MATH-500 nivel 5.
- Tool calling / function calling: evaluado en BFCL v4 Multi-Turn Strict.
- Razonamiento agentico y multi-turno.
- Contexto largo: evaluado en tareas multi-hop de 32K a 128K y *needle recall* hasta 240K.
- Decodificacion especulativa mediante *drafter* DFlash y cabeceras MTP.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Razonamiento cientifico asistido: el modelo obtiene un 62,63% en GPQA-Diamond, por lo que es adecuado para responder preguntas de nivel posgrado en dominios como fisica, quimica o biologia dentro de un asistente de investigacion.
- Resolucion de problemas matematicos avanzados: con un 79,90% en el conjunto Hard Math (AIME + MATH-500 L5), sirve para tutoria o generacion de soluciones paso a paso en entornos educativos.
- Agentes con tool calling multi-turno: soporta BFCL v4 Multi-Turn Strict y puede integrarse en pipelines donde el modelo encadena llamadas a funciones y APIs externas.
- Generacion y revision de codigo: evaluado en LiveCodeBench v6, encaja en asistentes de IDE o revisiones automatizadas de PRs, aunque conviene validar su tasa de acierto (32,58%) antes de usarlo en produccion critica.
- Analisis de documentos largos con imagen y texto: al procesar entradas multimodales y mantener recall a 128K-240K, es util para resumir informes extensos, contratos o articulos con figuras.
- Despliegue en hardware de consumo o compacto: con ~13,4 GB de huella activa en dispositivo, cabe en una RTX 5090 de 32 GB o en una DGX Spark de 128 GB, lo que permite servir un MoE multimodal en una sola maquina.
- Atencion al cliente automatizada: su capacidad conversacional y de contexto largo permite gestionar dialogos multi-turno con historial extenso, aunque el rendimiento en BFCL estricto (25,83%) sugiere limitaciones en flujos de herramientas complejos.

## Benchmarks y rendimiento

Calidad de cuantizacion frente al modelo BF16 de referencia (PPL 5,3840), medida sobre 40 secuencias de 2.048 tokens:

| Variante | bpw | KL medio | KL mediana | KL p90 | KL p99 | Top-1 agreement | PPL (ΔPPL) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline `bit225` | 2,25 | 0,044714 | 0,012671 | 0,092730 | 0,463470 | 92,34% | 5,4908 (+0,1068) |
| **`bit225` (esta release)** | **2,25** | **0,031172** | **0,008419** | **0,062350** | **0,334464** | **93,65%** | **5,3853 (+0,0013)** |
| `bit325` | 3,25 | 0,015397 | 0,003005 | 0,024360 | 0,155000 | 96,03% | 5,3979 (+0,0139) |
| `k4` | 4,00 | 0,010460 | 0,001632 | 0,013690 | 0,093090 | 96,91% | 5,3787 (-0,0053) |

Evaluacion de capacidades en 5 pilares (692 items, greedy, seed=42, `reasoning_effort="medium"`):

| Pilar | Items | Baseline `bit225` | **`bit225` (esta release)** | `bit325` | `k4` |
|---|---:|---:|---:|---:|---:|
| GPQA-Diamond | 198 | 59,60% | **62,63%** | 65,15% | 63,64% |
| Hard Math (AIME 24/25 + MATH-500 L5) | 194 | 79,38% | **79,90%** | 81,44% | 80,41% |
| BFCL v4 Multi-Turn (Strict) | 120 | 25,00% | **25,83%** | 22,50% | 27,50% |
| LiveCodeBench v6 (Hard + Medium) | 132 | 32,58% | **32,58%** | 29,55% | 36,36% |
| Long-Context Multi-Hop (32K-128K) | 48 | 100,00% | **100,00%** | 100,00% | 100,00% |
| Micro accuracy (692 items) | 692 | 56,79% | **57,95%** | 57,95% | 59,39% |
| Macro accuracy (5 pilares) | 692 | 59,31% | **60,19%** | 59,73% | 61,58% |

Rendimiento de servicio medido con `gr8` en 1x DGX Spark (GB10, 128 GB), KV cache FP8 y drafter DFlash (`--mtp 7`):

| Metrica | Valor |
|---|---|
| Single-stream geomean (73 prompts) | 86,73 tok/s (codigo 111,96 · estructurado 95,54 · agentico 90,53 · prosa 78,38) |
| Decode en contexto largo | 79,25 tok/s a 32K · 63,05 tok/s a 128K |
| Prefill en frio | 3.864 tok/s a 8K · 3.992 tok/s a 32K · 3.213 tok/s a 128K |
| Multi-stream thinking (C=1 / 8 / 24) | 86,1 / 281,3 / 383,8 tok/s agregados, 0 fallos |
| Needle recall | PASS a 128K y 240K |

## Requisitos de hardware

- Huella activa en dispositivo: aproximadamente 13,4 GB para los expertos enrutados cuantizados, mas los pesos no-expertos en BF16 y el *drafter* de 279 MB. El repositorio completo ocupa 23,4 GB.
- GPU recomendadas segun el autor: NVIDIA DGX Spark (GB10, 128 GB) en configuracion de una sola caja y RTX 5090 (32 GB) en una sola GPU.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB segun la model card. Para GPUs con menos VRAM no hay datos de viabilidad en la informacion proporcionada.
- Opciones de despliegue: `gr8` (servidor del autor) y `Tessera`, con soporte de tensor-parallel TP=1..4 mediante indices pre-cortados. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es `trellis`.
- Latencia y throughput: ver tabla de benchmarks. Single-stream geomean de 86,73 tok/s y agregado de 383,8 tok/s con 24 flujos concurrentes en DGX Spark.
- Requisito de cargador: es obligatorio redondear cada valor del codebook trellis a FP8 E4M3 (round to nearest even, saturating) antes de aplicar las escalas laterales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| **Inkling-2-Mini exlr8 `bit225` (esta release)** | 1.927.460.352 | no disponible (evaluado hasta 240K) | Apache 2.0 | exlr8 v2 safetensors, `gr8`/`Tessera` | 2,25 bpw, PPL 5,3853, micro 57,95% |
| Inkling-2-Mini `bit325` | mismo base | no disponible | Apache 2.0 | exlr8 v2 | 3,25 bpw, PPL 5,3979, micro 57,95% |
| Inkling-2-Mini `k4` | mismo base | no disponible | Apache 2.0 | exlr8 v2 | 4,00 bpw, PPL 5,3787, micro 59,39% |
| thinkingmachines/Inkling-2-Mini (BF16) | mismo base | no disponible | no disponible en la informacion | safetensors BF16 | Referencia de calidad, PPL 5,3840 |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 2,25 bpw introduce una perdida medible de calidad: top-1 agreement del 93,65% frente al BF16, con cola p99 de KL de 0,334464.
- El rendimiento en tool calling multi-turno estricto es bajo (25,83% en BFCL v4), por lo que no es recomendable para flujos agenticos complejos sin validacion adicional.
- LiveCodeBench v6 se queda en 32,58%, insuficiente para generacion de codigo en produccion sin supervision.
- Requiere un cargador compatible con exlr8 v2 y el redondeo E4M3 del codebook; cargadores estandar de safetensors no pueden interpretar los pesos de los expertos directamente.
- El despliegue esta orientado a `gr8` y `Tessera`; no hay soporte documentado para vLLM, llama.cpp u otros runtimes populares.
- No se especifican sesgos conocidos, idiomas soportados ni limitaciones de contexto oficiales en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan datos especificos de mitigacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla en la informacion proporcionada.
- El modelo tiene 0 likes y 5.004 descargas en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/inkling-2-mini-exlr8-bit225
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Especificacion del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Servidor gr8: https://github.com/kindlingai/gr8
- Runtime Tessera: https://github.com/kindlingai/tessera
