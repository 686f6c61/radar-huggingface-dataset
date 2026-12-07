# chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-G128-AutoRound es una cuantizacion INT4 calibrada del modelo multimodal Qwen4-35B-A3B, un transformer MoE (mixture of experts) desarrollado por Alibaba Qwen que procesa texto e imagenes (pipeline image-text-to-text). La cuantizacion la firma el usuario independiente chwar102145 mediante Intel AutoRound, con formato de empaquetado GPTQ y esquema W4A16 simetrico con grupo de 128. Solo se cuantizan los expertos enrutados del MoE a INT4; el resto de componentes (tabla de embeddings N-gram PLE, MTP, vision, atencion, routers y Gated Residual) permanece en BF16 sin tocar.

El modelo base declara 35B de parametros en su denominacion, pero la model card aclara que el total logico asciende a 56,82B: 35B del MoE, 20,48B de la tabla PLE (Per-Layer N-gram Embedding), 0,86B de MTP (multi-token prediction) y 0,45B de vision. El repositorio safetensors reporta 28.920.654.483 elementos almacenados porque el empaquetado int32 de GPTQ/AutoRound guarda 8 pesos INT4 por cada entero de 32 bits. El checkpoint ocupa 66 GB en disco.

Su relevancia practica reside en que permite servir un modelo multimodal MoE de gran tamano en GPUs de 32 GB, siempre que se use un motor con offloading de la tabla PLE a RAM de sistema o NVMe (vLLM o SGLang). Los pesos residentes en GPU suman 23,28 GiB, frente a los 61,44 GiB del checkpoint completo. La licencia es Apache 2.0 y el modelo esta pensado para despliegue en produccion con vLLM, SGLang y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion, MTP, vision y tabla PLE N-gram |
| Parametros totales | 56,82B logicos (35B MoE + 20,48B PLE + 0,86B MTP + 0,45B vision); 28.920.654.483 elementos almacenados en safetensors por el empaquetado int32 |
| Parametros activos | no disponible (el nombre indica A3B, 3B activos, pero la model card no lo detalla) |
| Longitud de contexto | no disponible (la model card menciona capacidad KV de 680K-900K en 32 GiB/card, no la ventana oficial) |
| Tipos de cuantizacion | INT4 W4A16 simetrico, grupo 128, AutoRound con packing GPTQ; PLE, MTP, vision, atencion, routers y Gated Residual en BF16 |
| Idiomas soportados | multilingue (sin listado de idiomas en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (auto_round / auto_gptq), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con tres componentes diferenciados: una torre de vision (0,45B en BF16), un cabezal MTP para decodificacion especulativa (0,86B en BF16) y una tabla PLE de embeddings N-gram por capa de 20,48B parametros (38,15 GiB en BF16). Esta tabla PLE no es una capa densa de matmul, sino una tabla de consulta pura, lo que permite a los motores de inferencia mantenerla en RAM de sistema o mapearla desde NVMe sin ocupar VRAM. La cuantizacion AutoRound solo convierte a INT4 los expertos enrutados del MoE (15,59 GiB en INT4), mientras que los pesos densos, de atencion y Gated Residual suman 5,26 GiB en BF16.

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base. La cuantizacion se valido contra el modelo BF16 sin cuantizar en la misma pila de servicio, con tres jueces LLM independientes en BF16 y adjudicacion ciega de cadenas crudas sobre 24.480 respuestas registradas (kappa de Cohen 0,931-0,947). La innovacion tecnica destacable es la preservacion del MTP en BF16 para no degradar la decodificacion especulativa, junto con el offloading selectivo de la tabla PLE.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas image-text-to-text, con torre de vision intacta en BF16.
- Razonamiento matematico: la model card reporta 98,20% en MATH-500 frente a 97,60% del BF16 base.
- Generacion de codigo: evaluado en MBPP+ sin errores de parser.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: etiquetado como multilingue; evaluado en Global-MMLU DE e IFEval con prompts no ingleses.
- Modo thinking: la model card menciona prompts con Thinking OFF, lo que implica soporte de modo de razonamiento con etiquetas think.
- Decodificacion especulativa: cabezal MTP en BF16 y soporte de drafter externo DFlash2.

## Casos de uso

- Servicio de inferencia multimodal en produccion: desplegar el modelo en vLLM (>= 0.35) o SGLang con offloading de la tabla PLE a RAM de sistema, lo que permite servir un MoE de 56,82B logicos en una GPU de 32 GB con 23,28 GiB de pesos residentes.
- Analisis de documentos con imagen y texto: la torre de vision en BF16 permite procesar capturas, diagramas o formularios junto a instrucciones textuales sin perdida de fidelidad visual por la cuantizacion.
- Razonamiento matematico de alta precision: el 98,20% en MATH-500 lo hace adecuado para tutoria automatica o validacion de calculos en pipelines educativos.
- Generacion de codigo en CI/CD: el rendimiento en MBPP+ sin errores de parser permite integrarlo en revisiones automatizadas de codigo, siempre que se validen las herramientas de ejecucion.
- Evaluacion multilingue: con soporte declarado multilingue y pruebas en Global-MMLU DE, sirve para tareas de comprension en aleman y otros idiomas, con cautela en prompts libres no ingleses.
- Despliegue en infraestructura Intel XPU: la model card documenta compatibilidad con Intel XPU en vLLM (con `--enforce-eager` y PRs especificos), util para entornos con aceleradores Intel.
- Prototipado en Transformers: con transformers >= 5.0, auto-round >= 0.18.0 y offload a CPU, permite experimentar en una sola GPU sin infraestructura multi-GPU.

## Benchmarks y rendimiento

| Benchmark | Este checkpoint (BF16-PLE) | BF16 base | Diferencia |
|---|---|---|---|
| Precision global (6.020 tareas) | 77,94% | 78,07% | -0,13 pp (p = 0,7624) |
| MATH-500 | 98,20% | 97,60% | +0,60 pp |
| TriviaQA | no disponible (delta -0,65 pp) | referencia | p = 0,275 (no significativo) |
| Global-MMLU DE | 0 errores de parser | no disponible | no disponible |
| MBPP+ | 0 errores de parser | no disponible | no disponible |

Throughput medido en la variante FP8PLE (no en este checkpoint): 883,8 tok/s end-to-end y 1.063,6 tok/s en pico con TP=4 y PLE en VRAM. Para este checkpoint BF16-PLE no se publican cifras de throughput en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 23,28 GiB de pesos residentes en GPU (15,59 GiB expertos INT4 + 5,26 GiB densos + 1,60 GiB MTP + 0,83 GiB vision); 22,45 GiB solo texto con MTP, 21,68 GiB sin MTP, 20,85 GiB solo texto sin MTP.
- La tabla PLE (38,15 GiB en BF16) debe residir en RAM de sistema o NVMe: se recomiendan >= 64 GB de RAM en TP=1/2 y >= 96 GB en TP=4, o mmap desde NVMe con 0 GiB de VRAM.
- GPU recomendadas: una sola GPU de 32 GB basta con offloading de PLE; en multi-GPU, TP=2/4 con >= 32 GiB por tarjeta. Cabe en consumer GPU de 32 GB (por ejemplo, RTX 5090) solo con offloading de PLE; no cabe en GPUs de 24 GB sin ese offloading.
- Opciones de despliegue: vLLM >= 0.35 (con PR Qwen4 #71659; en Intel XPU tambien PRs #61607 y #64925/#64926, auto-round-lib >= 0.17.0 y `--enforce-eager`), SGLang (PR #55220 y correccion del prefijo VL en `auto_round.py`), y Transformers >= 5.0 con auto-round >= 0.18.0, accelerate y PR #51715 para offload a CPU.
- Carga ingenua con `device_map="cuda:0"` en Transformers provoca OOM porque intenta meter los 61,44 GiB en VRAM.
- Latencia y throughput de este checkpoint: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PLE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (BF16-PLE) | 56,82B logicos | no disponible | INT4 W4A16 G128 + BF16 PLE | BF16, 38,15 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE | 56,82B logicos | no disponible | INT4 W4A16 G128 + FP8 PLE | FP8 E4M3, 19,07 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-W4A16-G128-AutoRound-INT4PLE-G32 | 56,82B logicos | no disponible | INT4 W4A16 G128 + INT4 PLE G32 | INT4 asim, 11,92 GiB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,82B logicos | no disponible | BF16 sin cuantizar | BF16 | Apache 2.0 | Hugging Face |

Las tres variantes comparten 23,28 GiB de pesos en GPU y difieren en el tamano y fidelidad de la tabla PLE: la version BF16 maximiza fidelidad y permite 680K-900K KV en 32 GiB/card; la FP8PLE reduce el checkpoint a 42,37 GiB y cabe en 32 GB de RAM en TP=1; la INT4PLE-G32 reduce a 35,21 GiB y es 3,20x mas pequena que la BF16. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card reporta sangrado de idioma/escritura extranjera del 0,23%-0,30% global, concentrado en los 31 prompts IFEval libres no ingleses con Thinking OFF; el fenomeno ya aparece en el BF16 base (13/31 frente a 14/31), por lo que no es atribuible a la cuantizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la validacion con jueces LLM mitiga pero no elimina el riesgo.
- La carga ingenua en una sola GPU con Transformers y `device_map="cuda:0"` produce OOM; es obligatorio usar offloading de PLE en vLLM o SGLang.
- Requiere versiones muy concretas de motores (vLLM >= 0.35 con PR, SGLang con PR #55220 y parche del prefijo VL); sin ellas el modelo no funciona correctamente.
- El offloading de PLE exige RAM de sistema abundante (>= 64 GB en TP=1/2, >= 96 GB en TP=4) o almacenamiento NVMe rapido; el rendimiento depende del ancho de banda de host.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo base.
- El modelo base Qwen4-35B-A3B no detalla en esta informacion sesgos conocidos, composicion del dataset ni contexto maximo oficial.
- La fecha de creacion del repositorio (2026-12-04) y las referencias a versiones futuras de motores implican que el ecosistema de soporte puede cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8PLE: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE
- Variante INT4PLE-G32: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-INT4PLE-G32
- Guia de benchmarks y estudio: https://xencorenexus.com/guides/qwen4-35b-a3b-int4-ple-g32-study-b70
