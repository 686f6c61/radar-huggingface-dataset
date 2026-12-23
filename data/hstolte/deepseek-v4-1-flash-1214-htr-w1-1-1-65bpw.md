# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw es una cuantizacion de precision mixta muy agresiva (1,6450 bits por peso de media en la parte MoE enrutada) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario hstolte. Se trata de una variante de la familia de releases HTR-W1.1, un esquema de cuantizacion modular con trellis fraccional de cuarto de bit (`generator="rdna24"`) orientado a hardware AMD RDNA 4 / Strix Halo (gfx1151). El problema que resuelve es hacer viable la ejecucion de un modelo MoE de gran tamano en memoria unificada de consumo: el repo ocupa 276,0 GB, con la parte MoE enrutada estimada en 104,42 GiB.

La diferencia respecto a la release base de 1,55 bpw esta en la asignacion de bits por capa: 14 capas "Fisher-hot" (L01, L23, L27 y L29-L39) se recodifican con un plan `w2` separado, mientras que las otras 26 capas son identicas byte a byte a la release de 1,55 bpw. El backbone denso, el borrador MTP, las tablas Engram `lm4` y los tensores sin cuantizar (normas, routers, escalas) se mantienen sin cambios.

Es relevante porque documenta una metodologia reproducible de evaluacion de calidad (divergencia KL en float64 contra el profesor FP8/FP4 sobre 196.540 tokens en seis dominios) y porque demuestra que se puede reducir el coste de memoria de un MoE grande con una perdida medible y acotada (KL medio 0,1823 en la vista estandar de 6 dominios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con backbone denso, expertos compartidos, atencion y modulo Engram SSD; incluye borrador MTP DSpark-5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-W1.1 con trellis fraccional de cuarto de bit; precision mixta: K1.00-K3.00 en capas MoE enrutadas, K4/K5 en backbone y expertos compartidos, K2.00 en el borrador, 4 bits en tablas Engram `lm4`, BF16/FP32 en normas, routers y escalas; media 1,6450 bpw en MoE enrutado (`w13` 1,5539, `w2` 1,8273) |
| Idiomas soportados | no disponible (la evaluacion incluye un dominio multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (fragmentado en shards; `manifest.json` con SHA-256 y tamanos) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con backbone denso, expertos compartidos y un modulo de atencion con proyecciones separadas (`attn.wq_a`, `attn.wq_b`, `attn.wkv`, `attn.wo_a`, `attn.wo_b`). Esta release no reentrena nada: es una cuantizacion post-entrenamiento del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha es el esquema HTR-W1.1: cuantizacion por bloques con un generador trellis de cuarto de bit que permite asignar niveles K fraccionarios (K1.00, K1.25, K1.50, K1.75, K2.00, K2.50, K3.00) de forma independiente a las matrices `w13` (gate y up) y `w2` (down) de cada capa MoE. Las 14 capas con mayor sensibilidad segun la metrica Fisher reciben un plan `w2` mas generoso (media K2.37 frente a K1.59 en `w13`), mientras que el resto conserva exactamente la asignacion de la release de 1,55 bpw. Se preservan los ficheros `hessians_dense/` y `routing_stats.safetensors` para permitir intercambios sin recalibracion. El borrador de decodificacion especulativa consta de 3 capas MTP DSpark-5 a K2.00, y el modulo Engram SSD usa tablas de n-gramas `lm4` de 4 bits en L1 y L14 (unos 55,3 GB cada una).

## Capacidades

- Generacion de texto en seis dominios evaluados: codigo, factual, razonamiento, documentos largos (8k), multilingue y agentico.
- Razonamiento de multiples pasos y tareas agenticas, segun el dominio "Agentic 4k" de la evaluacion.
- Generacion y comprension de codigo (dominio "Code 4k" con KL medio 0,0510 y Top-1 del 96,23 %).
- Procesamiento de documentos largos, con ventanas de evaluacion de 8k tokens.
- Decodificacion especulativa mediante borrador MTP DSpark-5 integrado.
- Memoria externa de n-gramas mediante Engram SSD `lm4`.
- Soporte multilingue (dominio evaluado, aunque el listado de idiomas no esta disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en Strix Halo / gfx1151: el esquema esta disenado explicitamente para memoria unificada de APUs AMD RDNA 4, de modo que un MoE de este tamano pueda ejecutarse en un equipo de consumo con 128 GB de memoria compartida en lugar de requerir un nodo multi-GPU.
- Autocompletado y asistencia de codigo en IDE: el dominio de codigo es el de menor degradacion (KL medio 0,0510, Top-1 96,23 %), por lo que la cuantizacion a 1,65 bpw es adecuada para sugerencias de codigo donde se tolera una pequena perdida de fidelidad frente al profesor.
- Razonamiento y matematicas en pipelines por lotes: el dominio de razonamiento mantiene KL 0,0261 y Top-1 95,22 %, lo que permite usar el modelo en tareas de resolucion de problemas sin necesidad de la precision completa.
- Analisis de documentos largos: con ventanas de 8k tokens evaluadas (KL 0,0933, Top-1 88,46 %), sirve para resumen, extraccion de entidades y preguntas sobre contratos o informes.
- Flujos agenticos con multiples llamadas a herramientas: el dominio agentico es el mas degradado (KL 0,3191, Top-1 82,87 %), por lo que conviene reservarlo para tareas donde el coste de un error sea bajo o exista verificacion posterior.
- Investigacion sobre cuantizacion extrema: el repo incluye `alloc_plan.json`, `kld4_report.json`, `manifest.json` y los histogramas de niveles K, lo que lo convierte en una referencia reproducible para estudiar el compromiso entre bits por peso y divergencia KL en MoE.
- Comparacion de familias de cuantizacion: al compartir harness y conjunto de evaluacion con las releases de 1,55 bpw y 3,125 bpw, permite elegir el punto de operacion segun el presupuesto de memoria disponible.

## Benchmarks y rendimiento

Evaluacion teacher-forced con divergencia KL en float64 sobre vocabulario completo (129.280 tokens) contra el profesor FP8/FP4, conjunto `eval_6domain_disjoint.npz` (196.608 tokens, 68 pasadas, incluyendo consultas Engram `lm4` en vivo). Vista estandar, todas las posiciones puntuadas (196.540 tokens):

| Dominio | Tokens | KL medio | KL p95 | Top-1 % | Top-5 % | PPL profesor → estudiante |
|---|---:|---:|---:|---:|---:|---:|
| Agentic 4k | 32.760 | 0,3191 | 1,6760 | 82,87 | 95,24 | 8,101 → 8,500 |
| Code 4k | 32.760 | 0,0510 | 0,2426 | 96,23 | 99,71 | 1,359 → 1,405 |
| Factual 2k | 32.752 | 0,2002 | 0,9223 | 84,79 | 98,20 | 3,716 → 4,307 |
| Reasoning 2k | 32.752 | 0,0261 | 0,1025 | 95,22 | 99,88 | 2,133 → 2,139 |
| Long-doc 8k | 32.764 | 0,0933 | 0,4235 | 88,46 | 98,42 | 3,022 → 3,223 |
| Multilingual 2k | 32.752 | 0,4041 | 1,4765 | 72,87 | 94,29 | 10,103 → 13,503 |
| 5-domain standard | 163.780 | 0,1549 | 0,7594 | 87,51 | 98,10 | 3,187 → 3,549 |
| 6-domain overall | 196.540 | 0,1823 | 0,8892 | 86,74 | 97,62 | 3,723 → 4,106 |

Vista libre de solapamiento (182.043 tokens):

| Dominio | Tokens | KL medio | KL p95 | Top-1 % | Top-5 % | PPL profesor → estudiante |
|---|---:|---:|---:|---:|---:|---:|
| Agentic 4k | 22.537 | 0,3646 | 1,9426 | 81,66 | 94,68 | 8,970 → 9,762 |
| Code 4k | 30.117 | 0,0535 | 0,2618 | 96,00 | 99,70 | 1,379 → 1,430 |
| Factual 2k | 32.145 | 0,2009 | 0,9298 | 84,79 | 98,18 | 3,697 → 4,292 |
| Reasoning 2k | 32.651 | 0,0254 | 0,1002 | 95,26 | 99,90 | 2,094 → 2,097 |
| Long-doc 8k | 32.078 | 0,0941 | 0,4273 | 88,36 | 98,39 | 3,030 → 3,234 |
| Multilingual 2k | 32.515 | 0,4048 | 1,4765 | 72,79 | 94,27 | 10,218 → 13,665 |
| 5-domain standard | 159.506 | 0,1572 | 0,7698 | 87,32 | 98,06 | 3,229 → 3,603 |
| 6-domain overall | 182.043 | 0,1829 | 0,8837 | 86,62 | 97,64 | 3,664 → 4,076 |

Comparacion dentro de la familia de releases (mismo conjunto, profesor y harness):

| Variante | bpw MoE enrutado | KL 6 dominios (estandar / libre solapamiento) | Top-1 % | Top-5 % |
|---|---:|---:|---:|---:|
| 1.55 bpw (base) | 1,55 | 0,2036 / 0,2055 | 86,02 | 97,33 |
| 1.65 bpw (este repo) | 1,6450 | 0,1823 / 0,1829 | 86,74 | 97,62 |
| K3Plus 3.125 bpw | 3,1250 | 0,0738 / 0,0695 | 92,47 | 99,20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 276,0 GB en disco; la parte MoE enrutada se estima en 104,42 GiB segun `alloc_plan.json`.
- Memoria para inferencia: no se indica una cifra de VRAM concreta; el diseno apunta a memoria unificada de APUs AMD RDNA 4 (Strix Halo, gfx1151), con un presupuesto de al menos el tamano del repo mas la cache KV y el espacio de trabajo.
- GPU recomendadas: no disponible; el generador de trellis es `rdna24`, lo que sugiere aceleracion especifica en RDNA 4 y no garantiza kernels optimos en NVIDIA.
- Cabe en GPU de consumo: no disponible de forma explicita; el objetivo declarado es hardware Strix Halo, no tarjetas discretas consumer.
- Opciones de despliegue: no disponible; no se citan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada, y el formato safetensors fragmentado con cuantizacion trellis propia implica necesidad de runtime compatible con HTR-W1.1.
- Latencia y throughput: no disponible.
- Componentes adicionales a presupuestar: las tablas Engram SSD `lm4` de L1 y L14 ocupan unos 55,3 GB cada una, y los ficheros `hessians_dense/` y `routing_stats.safetensors` se conservan en el repo para intercambios sin recalibracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw (este repo) | no disponible | no disponible | KL 6 dominios 0,1823; Top-1 86,74 % | MIT | Hugging Face, 61 descargas, 1 like |
| DeepSeek-V4.1-Flash-1214-HTR-1.55BPW | no disponible | no disponible | KL 6 dominios 0,2036; Top-1 86,02 % | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-HTR-3.125BPW | no disponible | no disponible | KL 6 dominios 0,0738; Top-1 92,47 % | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (profesor FP8/FP4) | no disponible | no disponible | referencia (KL 0 por definicion) | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 1,6450 bpw degrada de forma desigual: el dominio multilingue es el peor (KL medio 0,4041, Top-1 72,87 %, PPL de 10,103 a 13,503) y el agentico tambien sufre (KL 0,3191, Top-1 82,87 %). No es recomendable para produccion multilingue exigente sin validacion propia.
- La evaluacion es teacher-forced sobre un conjunto fijo de 196.608 tokens; no sustituye a benchmarks de tarea ni a evaluaciones humanas.
- El esquema HTR-W1.1 con trellis fraccional y `generator="rdna24"` es propietario del autor y no estandar; la portabilidad a otros backends de inferencia no esta documentada.
- El repo conserva artefactos auxiliares (`hessians_dense/`, `routing_stats.safetensors`, `alloc_plan.json`, `kld4_report.json`, `manifest.json`) que incrementan el espacio en disco mas alla de los pesos.
- La licencia MIT se aplica a esta cuantizacion; la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- Riesgo de alucinacion: no hay datos especificos; el aumento de perplejidad en factual (3,716 → 4,307) y multilingue sugiere mayor probabilidad de errores factuales que en el profesor.
- El numero de descargas (61) y likes (1) indica una validacion comunitaria muy limitada.
- No se dispone de informacion sobre sesgos, longitud de contexto real, idiomas soportados ni parametros totales/activos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1-1.65bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release 1.55 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
- Release K3Plus 3.125 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW
- Informe KL completo: `kld4_report.json` (en el repositorio)
- Plan de asignacion de bits: `alloc_plan.json` (en el repositorio)
- Manifiesto de shards: `manifest.json` (en el repositorio)
