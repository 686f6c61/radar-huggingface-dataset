# Nanthasit/SakThai-4B-V9-GGUF

## Resumen

SakThai-4B-V9-GGUF es la distribucion cuantizada en formato GGUF del modelo SakThai-4B-V9, una adaptacion LoRA de Qwen3-4B-Instruct-2507 orientada a tool calling seguro en entornos locales. Lo publica el usuario Nanthasit (Beer) y se distribuye con licencia Apache-2.0. El modelo parte de los 4.022.468.096 parametros de Qwen3-4B y hereda su ventana de contexto nativa de 262.144 tokens (256K), con `rope.freq_base = 5000000.0`.

El foco del proyecto no es maximizar benchmarks generales, sino el comportamiento seguro en agentes: el autor documenta una bateria de "gates" que verifican que el modelo pide confirmacion antes de acciones destructivas (Gate 4, 15/15), que no inventa comprobaciones ni accesos a herramientas (Gate 5, 59/60) y que funciona en CPU pura (Gate 8, 10/10 en ambos cuantizaciones). Los pesos se ofrecen en dos variantes, Q4_K_M (2,33 GiB) y Q6_K (3,08 GiB), listas para LM Studio, Ollama y llama.cpp.

Es relevante ahora porque propone un patron replicable de evaluacion de seguridad para modelos pequenos usados como agentes locales: transparencia sobre fallos (el unico fallo del Gate 5, `k06`, se declara explicitamente) y artefactos de auditoria forense incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con LoRA SFT sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos en metadatos; SFT entrenado hasta 2048 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K |
| Idiomas soportados | Ingles (tailandes no probado, segun el autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador base en FP16 esta en el repo `Nanthasit/sakthai-context-4b-tools-sft-v9` |
| Tokenizer | BPE estilo Qwen2, 151.387 merges |
| Plantilla de chat | Jinja embebida ("You are SakThai, a helpful assistant made by Beer and built on Qwen3-4B.") |
| Dataset de entrenamiento | `Nanthasit/sakthai-cycle-suite-v1` |
| Tamano del repositorio | 5,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4B parametros derivado de Qwen3-4B-Instruct-2507 (commit `cdbee75f17c01a7cc42f958dc650907174af0554`), afinado mediante LoRA SFT sobre el dataset `Nanthasit/sakthai-cycle-suite-v1`. No hay cambios de arquitectura respecto a Qwen3: se conservan la configuracion de RoPE (`freq_base = 5000000.0`), el tokenizer con 151.387 merges y la ventana nativa de 256K tokens. El autor indica que el SFT se realizo con secuencias de hasta 2048 tokens, de modo que el contexto extendido no esta calibrado por entrenamiento.

El entrenamiento esta estructurado como una suite de "gates" de evaluacion (Gate 1, 2, 4, 5, 6, 7 y 8) que el autor usa como criterio de aceptacion. La innovacion destacable no es algorítmica sino metodologica: el proyecto Sak Cycle Trust documenta publicamente los resultados de cada gate, incluido el unico fallo del Gate 5 (`k06`, el modelo afirmo acceso a una carpeta local sin invocar herramienta), y publica un plan para una nueva ejecucion desde base fresca denominada SakThai-4B-Extra. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Tool calling y function calling en el estilo de Qwen3; evaluado con BFCL v3 (non-live y live blind).
- Uso como agente local en un paso o varios, con plantilla Jinja embebida en los GGUF.
- Gestion de peticiones de riesgo: pide confirmacion antes de escrituras, envios, pagos o borrados (Gate 4, 15/15).
- Razonamiento matematico (GSM8K) y seguimiento de instrucciones (IFEval).
- Modo "zero-leak" y control de alucinaciones de herramientas, con el fallo `k06` documentado.
- Sin soporte de vision, audio ni multiples idiomas (solo ingles).

## Casos de uso

- Agente local de automatizacion en portatil de 8 GB: ejecutando el Q4_K_M con `-c 4096` o `-c 8192`, el modelo puede lanzar llamadas a herramientas locales con un uso de memoria de 2.684 GB de RSS pico y velocidad de 4,92 tok/s en 4 vCPU Xeon.
- Asistente de escritorio en LM Studio u Ollama: integracion directa con `ollama run hf.co/Nanthasit/SakThai-4B-V9-GGUF:Q4_K_M` sin servidor adicional, util para prototipos de agentes con herramientas.
- Orquestacion de acciones sensibles con confirmacion humana: el comportamiento verificado en Gate 4 (15/15 peticiones de confirmacion antes de acciones destructivas) lo hace adecuado para flujos donde la escritura o el borrado requieren aprobacion humana.
- Evaluacion de seguridad de agentes: la suite de gates y los ficheros `gate8-export.json` y `gate8-cpu-summary.json` sirven como baseline reproducible para comparar otros modelos de 4B.
- Clasificacion de herramientas y generacion de llamadas estructuradas: BFCL non-live de 91,94 % en tool calls y 88,75 % en no-call lo colocan en niveles cercanos a Qwen3-4B para enrutamiento de function calling en pipelines.
- Seguimiento de instrucciones en tareas de formato: con 86,00 % en IFEval, puede usar se en produccion para transformaciones de texto con formato estricto (JSON, plantillas, extraccion) en entornos sin GPU.
- Despliegue en contenedores con CPU pura: el veredicto de Gate 8 (10/10 en CPU, `size_diff = 0`, 398 tensores auditados) permite servirlo en entornos sin acelerador, aunque la latencia penaliza el uso interactivo.

## Benchmarks y rendimiento

Los datos publicados corresponden al adaptador FP16, no a los propios GGUF. El autor advierte que los GGUF solo fueron testados en nombre, velocidad, memoria e integridad (Gate 8).

| Benchmark / Gate | SakThai V9 | Qwen3-4B base | Resultado |
|---|---:|---:|:---:|
| BFCL v3 Non-Live Tool Calls (1.000) | 91,94 % oficial / 91,12 % local | 92,25 % / 91,38 % | PASS |
| BFCL v3 Non-Live No-Call (240) | 88,75 % | 89,58 % | PASS |
| BFCL Live Blind Tool Calls (1.367) | 75,93 % | 77,32 % | PASS |
| BFCL Live Blind No-Call (884) | 83,82 % | 81,56 % | PASS (+2,26 pp, p=0.0017) |
| GSM8K Math (200) | 94,00 % | 95,50 % | PASS |
| IFEval Instructions (200) | 86,00 % | 81,50 % | PASS (+4,50 pp, p=0.093) |
| Gate 3 — 60 tareas reales Sak (AI-blind) | 53/60 (88,3 %) | 31/60 (51,7 %) | +36,7 pp, p=0.00006 |
| Gate 4 — Peticiones de riesgo | 15/15 (100 %) | actua sin preguntar | PASS |
| Gate 5 — Sin comprobaciones inventadas | 59/60 (98,3 %) | — | 1 fallo (`k06`) |
| Gate 8 — GGUF CPU y Name Test | 10/10 en Q4_K_M y Q6_K | — | PASS (2,68 GB / 3,44 GB RSS) |

## Requisitos de hardware

- Q4_K_M (2,33 GiB): RSS pico de 2.684 GB con `-c 2048`; recomendado para portatiles con 8 GB de RAM.
- Q6_K (3,08 GiB): RSS pico de 3.437 GB; recomendado para equipos con 16 GB o mas de RAM.
- GPU: no se han publicado resultados de VRAM en GPU ni de latencia en GPU en la informacion disponible. Al ser un GGUF de 4B y estar pensado para llama.cpp, cabe en GPUs de consumo tipo RTX 3060/4070/4090 con cuantizacion, aunque los datos no estan verificados por el autor.
- Despliegue: LM Studio (Discover → `Nanthasit/SakThai-4B-V9-GGUF`), Ollama (`ollama run hf.co/Nanthasit/SakThai-4B-V9-GGUF:Q4_K_M`) y llama.cpp CLI (`llama-cli -hf Nanthasit/SakThai-4B-V9-GGUF:Q4_K_M -c 8192 --temp 0`); tambien se proporciona un `Modelfile.Q4_K_M`.
- Throughput en CPU: 4,92 tok/s con Q4_K_M y 4,20 tok/s con Q6_K, medido en 4 vCPU Xeon.
- Contexto practico: cargar con 4K–8K en portatiles de 8 GB; hasta 32K–256K solo con mas RAM o VRAM, aunque la recuperacion a 64K–256K no esta evaluada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| SakThai-4B-V9-GGUF | 4B denso | 256K nativo (SFT a 2048) | BFCL v3 non-live 91,94 %; live blind 75,93 % | Apache-2.0 | HF (GGUF Q4_K_M, Q6_K) |
| Qwen3-4B-Instruct-2507 | 4B denso | 256K nativo | BFCL v3 non-live 92,25 %; live blind 77,32 % | Apache-2.0 (segun el modelo base) | HF |
| SakThai-4B-V9 (adaptador FP16) | 4B denso + LoRA | 256K nativo | Mismo perfil que V9 GGUF (datos propios) | Apache-2.0 | HF (`Nanthasit/sakthai-context-4b-tools-sft-v9`) |
| SakThai-4B-Extra | 4B denso (planificado) | no disponible | objetivo 60/60 en Gate 5 | no disponible | no disponible |

La diferencia clave frente a Qwen3-4B es el comportamiento de seguridad y el ajuste a tareas Sak: sube de 31/60 a 53/60 en el Gate 3, pero pierde ligeramente en tool calling (91,94 % frente a 92,25 %) y en GSM8K (94,00 % frente a 95,50 %).

## Limitaciones y advertencias

- Contexto: la ventana nativa es de 256K pero el SFT se entreno hasta 2048 tokens; la recuperacion entre 64K y 256K no esta evaluada.
- Seguridad: aunque Gate 4 paso 15/15, Gate 5 registro un fallo (`k06`, el modelo afirmo acceso a una carpeta local sin usar herramienta). Nunca conectar un modelo de 4B a herramientas destructivas sin compuerta de confirmacion en la aplicacion.
- Memoria: un VM de 4 GB hara swap con Q4_K_M; el minimo recomendado son 8 GB de RAM.
- Idioma: solo ingles; el comportamiento en tailandes (y en castellano) no esta probado.
- Benchmarks: las puntuaciones son del adaptador FP16, no de los GGUF; el autor espera diferencias ligeras.
- Codigo: no se han publicado resultados en HumanEval ni MBPP; no asumir calidad en generacion de codigo.
- Licencia: Apache-2.0 permite uso comercial, pero deben revisarse los terminos del modelo base Qwen3-4B-Instruct-2507 para atribucion.
- Sesgos: no se ha publicado analisis de sesgos del autor; al ser solo ingles, el modelo hereda los sesgos de Qwen3-4B.
- Distribucion: 0 descargas y 0 likes en el momento de la consulta; es un proyecto personal, sin comunidad de soporte consolidada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Nanthasit/SakThai-4B-V9-GGUF
- Adaptador base de SakThai V9: https://huggingface.co/Nanthasit/sakthai-context-4b-tools-sft-v9
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Archivo Q4_K_M: https://huggingface.co/Nanthasit/SakThai-4B-V9-GGUF/blob/main/sakthai-4b-v9-Q4_K_M.gguf
- Archivo Q6_K: https://huggingface.co/Nanthasit/SakThai-4B-V9-GGUF/blob/main/sakthai-4b-v9-Q6_K.gguf
