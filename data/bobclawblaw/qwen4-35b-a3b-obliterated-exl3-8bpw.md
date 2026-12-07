# BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw es una cuantizacion EXL3 de 8 bits por peso (8.00 bpw, codebook `mul1`) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva del Qwen/Qwen4-35B-A3B de Alibaba. El autor de esta build es BobClawblaw, que la publica junto con su fork de TensorFold para Metal 4 NAX y una guia de servicio orientada a Apple Silicon. El modelo conserva la arquitectura MoE del original con 39.937.152.915 parametros totales y una ventana de contexto verificada de 65.536 tokens.

La particularidad de esta ficha es que no se trata de un modelo nuevo sino de una compresion agresiva con perdida controlada: los 30.720 matrices de expertos enrutados se codifican en EXL3 8.00 bpw (30,16 GiB), el backbone denso y la torre de vision se mantienen en BF16/F32 sin tocar (6,09 GiB) y la tabla PLE N-Gram se comprime a FP8 E4M3 (19,07 GiB), sumando 55,36 GiB en disco. El resultado es un checkpoint que segun el autor mantiene una divergencia KL de 0,0224 frente al BF16 de referencia, menos de la mitad del desplazamiento introducido por la propia abliteracion (0,0529).

Es relevante ahora porque demuestra que se puede servir un MoE de ~40B parametros con vision y tool calling en hardware Apple Silicon con memoria unificada, alcanzando 96,2 tok/s en modo thinking con decodificacion especulativa DFlash2 y 150,0 tok/s con el drafter activo. La licencia Apache 2.0 y el pipeline image-text-to-text lo sitúan como una opcion practica para prototipado local en equipos de desarrollo con M5 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con torre de vision de 27 capas, backbone denso BF16 y tabla PLE N-Gram |
| Parametros totales | 39.937.152.915 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 65.536 tokens (verificado en la eval del autor) |
| Tipos de cuantizacion | EXL3 8.00 bpw `mul1` (expertos enrutados), BF16/F32 (backbone y vision), FP8 E4M3 (tabla PLE N-Gram); existe checkpoint hermano de 4.00 bpw |
| Idiomas soportados | no disponible (la eval incluye texto multilingue pero no se enumeran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards `experts-L00..L39.safetensors`, `backbone-bf16.safetensors`, `ple-fp8-01..05.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo qwen4_moe con 40 capas y 256 expertos por capa (3 matrices por experto: gate, up y down), lo que da 30.720 matrices de expertos enrutados. El checkpoint aqui descrito no reentrena el modelo: aplica cuantizacion post-entrenamiento EXL3 con calibracion Hessiana de 65.536 tokens (128 x 512) recogidos capa por capa sobre las activaciones MoE del BF16 original, seguida de codificacion QTIP lattice con rotacion Hadamard, feedback de error LDLQ y Viterbi de trellis. El backbone denso, la torre de vision de 27 capas y las capas F32 se mantienen verbatim en BF16, mientras que la tabla PLE N-Gram de 128 shards se comprime a FP8 E4M3 con escala por tensor.

La innovacion tecnica destacable es el pipeline de cuantizacion nativo en Metal de TensorFold, que permite generar y servir el checkpoint en Apple Silicon con memoria unificada y KV cache BF16 sin perdida. El autor reporta SQNR de reconstruccion por capa de 41,89 dB de media en `gate_up_proj` (rango 41,13-42,87 dB) y 37,13 dB en `down_proj` (rango 36,38-37,42 dB). No se detalla en la informacion proporcionada el proceso de entrenamiento original de Qwen4-35B-A3B (tokens, composicion del dataset, RLHF/DPO) ni el metodo exacto de abliteracion aplicado por OBLITERATUS.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activable y desactivable mediante el chat template incluido.
- Generacion de codigo, verificado en la eval con dominio Code (PPL 2,4382 y 98,63% de top-1 match frente al BF16).
- Vision integrada (`--vision`), con torre de 27 capas preservada en BF16; el autor reporta 6/6 en pruebas de vision.
- Tool calling y function calling, con modos `auto`, `required`, nombrado, con thinking y en streaming (5/5 en las pruebas del autor).
- Salidas estructuradas mediante `xgrammar` (18/18, incluyendo rechazo de regex invalidas con codigo 400).
- Decodificacion especulativa con drafter DFlash2 block-8 (paridad greedy exacta 4/4, 1,51x de aceleracion global).
- Capacidades multilingues presentes en la eval (dominio Multilingual con PPL 6,5166), aunque no se enumeran idiomas concretos.
- Conversacional multi-turno con contexto de 65.536 tokens.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el checkpoint alcanza 172,4 tok/s en fase de codigo con decodificacion especulativa y 98,63% de top-1 match en el dominio Code, lo que lo hace viable para autocompletado y refactorizacion en un M5 Ultra sin GPU dedicada.
- Atencion al cliente automatizada: la ventana de 65.536 tokens y el soporte de tool calling permiten gestionar conversaciones multi-turno con historial largo e invocar APIs de CRM o ticketing desde el propio modelo.
- Procesamiento de documentos con vision: la torre de vision en BF16 permite extraer informacion de capturas, diagramas o formularios y combinarla con razonamiento textual en un mismo pipeline image-text-to-text.
- Generacion de codigo en produccion con salidas estructuradas: el soporte de `xgrammar` y tool calling encaja en pipelines de CI/CD donde se necesita JSON validado o llamadas a funciones con esquema estricto.
- Prototipado de agentes multi-paso: el modo thinking y la decodificacion especulativa permiten cadenas de razonamiento largas con latencia controlada (96,2 tok/s con thinking on en la puerta logica de 10 preguntas).
- Evaluacion de modelos abliterated en investigacion de seguridad: al estar disponible el BF16 de referencia y el checkpoint de 4 bpw, se pueden comparar shifts de abliteracion y de cuantizacion de forma aislada.
- Despliegue en estaciones de trabajo con memoria unificada: 55,36 GiB en disco y soporte Metal 4 NAX permiten servir el modelo en un solo equipo Apple sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones de fidelidad frente al BF16 de referencia y pruebas funcionales del autor, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K no aparecen en la informacion).

| Checkpoint | PPL global | Delta PPL | KL medio | KL mediana | KL p95 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| OBLITERATED BF16 (referencia) | 5,5513 | 0,0000 | 0,000000 | 0,000000 | 0,000000 | 100,00% | 100,00% |
| EXL3 8,00 bpw (este repo) | 5,5100 | -0,0413 | 0,022393 | 0,004910 | 0,099206 | 94,72% | 99,85% |
| EXL3 4,00 bpw (referencia) | 5,5918 | +0,0405 | 0,046543 | 0,009746 | 0,207061 | 91,88% | 99,56% |
| Base BF16 vs OBLITERATED BF16 | 5,5057 | -0,0456 | 0,052857 | 0,013082 | 0,245279 | 91,10% | 99,76% |

Desglose por dominio del 8,00 bpw frente al BF16:

| Dominio | PPL BF16 | PPL 8bpw | KL medio | KL mediana | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Code | 2,4406 | 2,4382 | 0,004924 | 0,000504 | 98,63% | 100,00% |
| Technical | 9,5661 | 9,5942 | 0,020570 | 0,013964 | 93,15% | 100,00% |
| Wikipedia | 6,1493 | 6,0465 | 0,025467 | 0,006303 | 94,91% | 99,41% |
| Multilingual | 6,6149 | 6,5166 | 0,038610 | 0,005499 | 92,17% | 100,00% |

Pruebas funcionales en Apple M5 Ultra (Metal 4 NAX, contexto 65.536, con `--vision`):

| Prueba | Resultado | Velocidad |
|---|---|---|
| Puerta logica 10 preguntas (thinking on) | 10/10 (100,0%), 0 fugas, 0 cortes | 96,2 tok/s |
| Puerta logica 10 preguntas (thinking off) | 9/10 (90,0%) | 85,7 tok/s |
| Salidas estructuradas (`xgrammar`) | 18/18 | no disponible |
| Tool calling | 5/5 | no disponible |
| Vision integrada | 6/6 (100,0%) | 61,4 tok/s |
| Decodificacion especulativa DFlash2 | 4/4 paridad greedy exacta, 1,51x | 150,0 vs 99,4 tok/s |

Desglose de especulativa por fase: prosa 100,6 tok/s, codigo 172,4 tok/s, estructurado 184,8 tok/s, listas 142,3 tok/s.

## Requisitos de hardware

- VRAM / memoria unificada: el checkpoint ocupa 55,36 GiB en disco (59,44 GB); en inferencia hay que sumar KV cache BF16 para el contexto usado, por lo que se recomienda al menos 64 GiB de memoria unificada para contexto largo.
- GPU recomendadas: el autor verifica en Apple M5 Ultra con Metal 4 NAX; no se documentan pruebas en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: no confirmado para GPUs discretas; el formato EXL3 y el stack TensorFold estan orientados a Apple Silicon. Existe un checkpoint hermano de 4,00 bpw para equipos con menos memoria.
- Opciones de despliegue: TensorFold nativo Metal 4 NAX (fork `feat/qwen4-metal4-unified`), con soporte de `--vision`, `xgrammar` y drafter DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion.
- Latencia y throughput: 96,2 tok/s con thinking on, 85,7 tok/s con thinking off, 61,4 tok/s con vision, y hasta 184,8 tok/s en fase estructurada con decodificacion especulativa; 150,0 tok/s global con drafter frente a 99,4 tok/s sin el.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw (este) | 39,94B | 65.536 | EXL3 8 bpw + BF16 + FP8 | apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw | no disponible | no disponible | EXL3 4 bpw | apache-2.0 | Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | ~40B | no disponible | BF16 | apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~40B | no disponible | BF16 | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks academicos comparables con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado o atenuado el rechazo del modelo original, por lo que puede generar contenido que el base rechazaria. Requiere moderacion externa en produccion.
- La cuantizacion introduce un shift adicional medible (KL 0,0224 frente al BF16), con top-1 match del 94,72% global y caida mas acusada en dominios technical y multilingual (93,15% y 92,17%).
- El checkpoint de 4,00 bpw tiene mayor divergencia (KL 0,0465) y menor top-1 (91,88%); no debe tratarse como equivalente funcional.
- La tabla PLE N-Gram se comprime a FP8, lo que puede afectar a tareas que dependan fuertemente de ese componente; no se detalla su impacto por separado.
- No se enumeran idiomas soportados oficialmente; la evaluacion multilingue es limitada (512 tokens) y no cubre todas las lenguas del base.
- Riesgo de alucinacion inherente al modelo base y potencialmente incrementado por la abliteracion; no hay evaluaciones de factualidad en la informacion.
- El stack de servicio depende de un fork especifico de TensorFold y de Metal 4 NAX; no hay soporte documentado para CUDA, ROCm ni backends alternativos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados del autor.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw
- Modelo base abliterated: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano 4,00 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw
- Fork TensorFold (rama `feat/qwen4-metal4-unified`): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Guia de receta y servicio Apple Silicon: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-8bpw-metal
- Receipts `recipe-harness` (run logico): https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-8bpw-m5/20261207-091909-logic/
- Puerta logica de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-obliterated-exl3-8bpw-m5/
- Ledger de estadisticas: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-obliterated-exl3-8bpw-m5.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
