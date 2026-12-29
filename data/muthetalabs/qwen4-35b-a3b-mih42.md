# MuThetaLabs/Qwen4-35B-A3B-Mih42

## Resumen

Qwen4-35B-A3B-Mih42 es un recorte cuantizado del modelo multimodal Qwen4-35B-A3B de Qwen, publicado por MuThetaLabs el 23 de diciembre de 2026. Se trata de un modelo de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, del que se ha conservado intacta la torre de vision en BF16 nativo (`visual.*`), embeddings, proyecciones de atencion y del backbone linear-recurrent, routers, normas y expertos compartidos.

El aporte del autor es el formato de cuantizacion propietario `MIH1` (`TQT-c2`), un esquema trellis zero-LUT con solver Damped-TAP, disenado para comprimir los expertos enrutados y servir contextos de 64K a 4M tokens en GPUs de consumo de 8 a 24 GB y en Apple Silicon de 16 GB sin swap del sistema operativo. Se publican cuatro niveles de calidad (`kv=4` a `kv=8`) que van de 7,97 GiB a 15,47 GiB de pesos.

La relevancia inmediata radica en que permite ejecutar un MoE multimodal de 35B en hardware de consumo con soporte de razonamiento extendido (modo thinking), decodificacion especulativa externa mediante `DFlash2` y un runtime propio (`Haro Engine`) con kernels CUDA para `sm_75`, `sm_86`, `sm_89` y `sm_120` y kernels Metal para Apple. La licencia Apache-2.0 facilita su integracion comercial, aunque el modelo base declarado no esta verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con backbone linear-recurrent y torre de vision nativa BF16 |
| Parametros totales | 35B (segundo `Qwen4-35B-A3B`) |
| Parametros activos | 3B (segundo `Qwen4-35B-A3B`) |
| Longitud de contexto | 64K a 4M tokens segun tier y runtime (RULER-13 evaluado hasta 256K) |
| Tipos de cuantizacion | `MIH1` (`TQT-c2`), cuatro tiers: `kv=4` (2,125 bpw), `kv=5` (2,625 bpw), `kv=6` (2,833 bpw), `kv=8`; BF16 nativo en `visual.*` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mih` (formato propietario `MIH1`), empaquetado en repositorio de 71,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer MoE con 35B totales y 3B activos por token que incorpora conexiones linear-recurrent en el spine y una torre de vision nativa. MuThetaLabs no reentrena el modelo: cuantiza unicamente los expertos enrutados en formato `MIH1` y deja sin tocar embeddings, atencion, proyecciones recurrentes, routers, normas, expertos compartidos y vision BF16, para limitar la degradacion. La cuantizacion usa el solver Damped-TAP, inspirado en el math de Fisher-probe y Kronecker LDLQ de FITQ 2.0 (Apache-2.0, Morrowmake), pero con formato trellis zero-LUT original. El codec se acompania de 146 gates publicos en Lean 4.36.0 y 7.611 teoremas demostrados, lo que da una garantia formal parcial sobre las operaciones.

En el plano de inferencia, el runtime `Haro Engine` v1.1.0 anade tres innovaciones: Split-MoE host-RAM mirror para repartir expertos entre host y GPU en GPUs de 8 a 16 GB, Two-Tier Splat-KV para comprimir la KV cache (500,8 MiB a 64K frente a 9.216 MiB en BF16, 18,40 veces menos), y decodificacion especulativa con drafter externo `DFlash2`. Las evaluaciones publicadas usan decodificacion greedy (`temperature = 0`, `seed = 0`), modo thinking activo, `max_tokens = 131.072` y topes de potencia de hardware. No consta informacion detallada sobre el dataset de entrenamiento original del modelo base (numero de tokens, composicion, RLHF/DPO), que corresponde a Qwen.

## Capacidades

- Generacion de texto razonada con modo thinking activo y ventana efectiva de 64K a 4M tokens segun tier.
- Razonamiento cientifico avanzado (GPQA Diamond) y resolución de problemas matematicos de competicion (AIME 2024+2025, MATH-500).
- Generacion de codigo y evaluación en tareas de programacion ejercitable (LiveCodeBench-v6, subconjunto Hard).
- Vision nativa en BF16: comprensión de imagenes y documentos con MMMU (632/900) y OCRBench v1 (872/1.000).
- Recuperacion en contexto largo validada con RULER-13 en 64K, 128K y 256K (89,81% / 90,00% / 95,00% en tier Pro).
- Decodificacion especulativa via drafter externo `DFlash2`, no es capacidad del modelo en si, sino del runtime.
- Soporte de tool calling/function calling: no se documenta de forma especifica en la model card; corresponde al modelo base y no hay datos explicitos publicados.
- Soporte de agentes multi-paso: inferido por el modo thinking y el contexto largo, sin evaluacion publicada especifica.
- Capacidades multilingues: no disponible (campo de idiomas vacio en el repo).
- Capacidades de audio: no disponibles.

## Casos de uso

- Razonamiento cientifico y biomedico en estaciones de trabajo con una sola RTX 4090: el tier Pro-24GB entrega 168/198 en GPQA Diamond con 80 W y 143,6 tok/s, lo que permite desplegar benchmarks tipo examen de posgrado en local sin depender de API.
- Comprension documental y OCR a escala: la torre de vision BF16 nativa con OCRBench 872/1.000 y MMMU 70,2% encaja en pipelines de digitalizacion de facturas, informes tecnicos y tablas escaneadas en GPUs de 24 GB.
- Asistente de programacion en IDE local: LiveCodeBench-v6 68,00% (Hard 41/80) en tier Pro permite autocompletado, explicacion y refactor en un entorno sin fuga de codigo a la nube.
- Analisis de repositorios completos o corpus legales largos: los 64K-256K tokens evaluados en RULER-13 con Two-Tier Splat-KV (500,8 MiB para 64K) hacen viable indexar contratos largos o monorepos en 24 GB de VRAM.
- Despliegue en Mac Mini M4 de 16 GB: el tier Lite-8GB corre al 100% en VRAM con 0 swaps a 40+ tok/s segun el autor, util para demos internas y prototipado en portatiles Apple.
- Generacion matematica asistida y tutoria: MATH-500 489/500 en tier Pro y AIME 52/60 en Ultra permiten entrenamiento interactivo y resolucion paso a paso con thinking activado.
- Evaluacion de cuantizacion y research de formatos: los cuatro tiers permiten medir el efecto de `kv=4..8` sobre GPQA y AIME con la misma base, algo interesante para lab de compresion.
- Atendimiento offline en GPUs de 8-12 GB: con Split-MoE host-RAM mirror el tier Lite cabe en GPUs consumer antiguas y reduce el coste de inferencia en edge.

## Benchmarks y rendimiento

| Tier | QuantMark (`70/70`) | GPQA Diamond (`198`) | AIME 2024+2025 (`60`) | LiveCodeBench-v6 (`175`) |
|---|---|---|---|---|
| Ultra-24GB (`kv=8`, 15,47 GiB) | 96,34% (KL 0,0373) | 169/198 (85,35%) @ 269,9 tok/s | 52/60 (86,67%) @ 353,6 tok/s | Running |
| Pro-24GB (`kv=6`, 11,72 GiB) | 93,51% (KL 0,0672) | 168/198 (84,85%) @ 330,1 tok/s | 54/60 (90,0%) | 119/175 (68,00%) |
| Balanced-16GB (`kv=5`, 9,84 GiB) | 87,26% (KL 0,1363) | 162/198 (81,82%) @ 154,9 tok/s | 51/60 (85,0%) | Queued |
| Lite-8GB (`kv=4`, 7,97 GiB) | 79,85% (KL 0,2250) | Running | 46/60 (76,67%) @ 185,9 tok/s | Queued |

Notas adicionales publicadas por el autor:
- Pro-24GB: RULER-13 64K 89,81%, 128K 90,00%, 256K 95,00% (RTX 3090, 250 W). MMMU 632/900 (70,2%), OCRBench v1 872/1.000, MATH-500 489/500 (97,80%). Comparativa con FITQ 2.0: 92,24% a 13,34 GiB.
- Balanced-16GB detalle por asignatura: Physics 79/86, Chem 71/93, Bio 12/19.
- Eficiencia de tokens: Balanced consume 5.057.489 tokens en GPQA; Pro 3.995.076 (-21,0%); Ultra 2.745.952 (-45,7%).
- Splat-KV vs BF16 baseline (`Qwen3-8B`, RTX PRO 6000 96 GB): 96,15% a 500,8 MiB GPU KV frente a 93,85% a 9.216 MiB.

## Requisitos de hardware

- VRAM estimada de pesos: 7,97 GiB (Lite), 9,84 GiB (Balanced), 11,72 GiB (Pro), 15,47 GiB (Ultra). Hay que sumar KV cache, activaciones y drafter `DFlash2`.
- GPU recomendadas por tier: Ultra en RTX 3090/4090/5090 (24 GB+); Pro en RTX 4090/3090 (24 GB) o configuracion Split-MoE 8-16 GB; Balanced en GPUs de 16 GB; Lite en 8-12 GB y Apple Silicon M4 16 GB.
- Cabe en GPU de consumo: si, en toda la gama RTX 3090/4090/5090 para Ultra y Pro, y en 12-16 GB para Balanced y Lite.
- Opciones de despliegue: `Haro Engine` v1.1.0 (CUDA `sm_75/sm_86/sm_89/sm_120`, Metal y CPU). No se documentan exportaciones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: entre 40 y 360 tok/s segun tier y potencia. Ejemplos: Ultra 269,9 tok/s en GPQA con RTX 3090 a 250 W; Pro 330,1-362,8 tok/s en 3090 a 250 W y 143,6-155,0 tok/s en 4090 a 80 W; Lite 185,9 tok/s en AIME con 4090 a 80 W y 40+ tok/s en Mac Mini M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 35B (3B activos) | no disponible en la info | baseline del que derivan los tiers Mih | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Mih42 Pro | 35B (3B activos) | 64K-4M | GPQA 84,85%, AIME 90,0%, LCB-v6 68,0% | Apache-2.0 | Hugging Face (MuThetaLabs) |
| FITQ 2.0 (cuantizacion comparable) | 35B (3B activos) | no disponible | QuantMark 92,24% a 13,34 GiB | Apache-2.0 | repo de Morrowmake |
| Qwen3-8B (usado como baseline KV) | 8B denso | 64K | RULER 64K 93,85% (baseline del autor) | Apache-2.0 | Hugging Face (Qwen) |

La comparativa con modelos densos comparables de 8-32B cuantizados (Llama, Qwen) no se puede hacer con rigor porque el autor no publica resultados cruzados contra ellos. Solo se dispone de los propios benchmarks y de las referencias a FITQ 2.0 y Qwen3-8B como baseline de KV cache.

## Limitaciones y advertencias

- La cuantizacion degrada de forma no trivial segun tier: Lite cae de 96,34% a 79,85% en QuantMark, lo que en GPQA supone perder entre 7 y 7 puntos porcentuales respecto a Ultra.
- Modelo muy reciente (creado el 23 de diciembre de 2026) con 0 descargas y 0 likes en Hugging Face en la fecha de publicacion; sin validacion externa de terceros.
- La comparativa de "zero LUT" y los teoremas Lean 4.36.0 son afirmaciones del autor; no se han reproducido de forma independiente.
- Dependencia fuerte de un runtime propietario (`Haro Engine`): sin exportacion documentada a GGUF, vLLM, TGI ni Ollama, el coste de integracion es alto.
- El formato `.mih` es propietario y puede no ser compatible con ecosistemas habituales (llama.cpp, transformers estandar); requiere castellado de herramientas.
- La decodificacion especulativa con `DFlash2` exige pesos adicionales del drafter que no forman parte del repo de 71,5 GB y no estan cuantificados en VRAM.
- Los campos de idiomas soportados estan vacios en la model card; no se puede asumir soporte multilingue en castellano sin evaluacion propia.
- Los datos de entrenamiento del modelo base (datos, RLHF/DPO, sesgos) no se detallan en la informacion disponible; los sesgos del base se heredan y la cuantizacion puede amplificarlos.
- Licencia Apache-2.0 declarada por el autor; el cumplimiento de la licencia del modelo base en los pesos derivados no se verifica de forma independiente.
- El tier Ultra no tiene aun LiveCodeBench-v6 publicado, y los tiers Balanced y Lite tienen LiveCodeBench en cola: los resultados son parciales.
- `MIH1` no esta documentado en la model card mas alla del tag; el nivel de detalle tecnico del formato es bajo y puede dificultar la reproduccion.
- Las mediciones son greedy (`temperature=0`, `seed=0`): en uso real con temperatura y muestreo, el rendimiento y la calidad pueden diferir.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MuThetaLabs/Qwen4-35B-A3B-Mih42
- Repositorio de runtime `Haro`: https://github.com/MuThetaLabs/haro/tree/v1.1.0
- Repositorio de codec `MiH`: https://github.com/MuThetaLabs/mih/tree/v1.1.0
- Documentacion y explorer: https://muthetalabs.github.io/haro/
- Papers: https://github.com/MuThetaLabs/papers
- Receipts de evaluacion: https://huggingface.co/datasets/MuThetaLabs/open-eval-receipts
- Calculadora de capacidad: https://huggingface.co/spaces/MuThetaLabs/haro-capacity-calculator
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
