# Axyndra-Research/Axyndra-4B-R1-CatRLVR

## Resumen

Axyndra-4B-R1-CatRLVR es un ajuste fino de razonamiento de Qwen/Qwen3-4B publicado por Axyndra-Research, orientado a matematicas, codigo y razonamiento conversacional en un presupuesto de computo de consumo. El modelo combina dos tecnicas: Catalyzed Finetuning (arXiv:2612.34081), que introduce una fase de catalisis sobre FineWeb-Edu y una fase SFT con trazas concisas estilo R1 y posterior sustrato exacto sobre el modelo base, seguida de 120 actualizaciones de RLVR con DAPO/GRPO y presupuesto de pensamiento adaptativo.

El peso completo es de 4.022.468.096 parametros en BF16, con safetensors standalone y cero envoltorios LoRA, lo que permite usarlo directamente en transformers, vLLM y SGLang. La ficha tecnica se centra en el uso con hardware de consumo (el propio autor reporta entrenamiento con una RTX 3090 y un pico de 10,61 GiB). Su relevancia actual radica en que un modelo de 4B duplica el rendimiento de su base en MATH-500 a 4096 tokens (77,4 % frente a 55,2 %) e iguala en AMC 2023 a 8192 tokens (85,0 %) a modelos de referencia de mayor tamano como Qwen3-14B.

El repositorio se publica bajo licencia Apache 2.0, con idioma declarado ingles, creado el 24 de diciembre de 2026 y con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (modelo base Qwen/Qwen3-4B) con ajuste fino por RLVR |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion; evaluado con presupuestos de 4096 y 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, standalone, sin LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y se construye en dos etapas segun la model card. La primera es Catalyzed Finetuning (PB-E007-CATALYZED-4B, arXiv:2612.34081), dividida en tres fases: una fase A con 100 pasos de catalisis sobre FineWeb-Edu (r=64, alpha=128, lr=3e-5, cat_dw=3.026); una fase B de 300 pasos de SFT con 4.800 trazas concisas estilo R1 (r=32, alpha=64, lr=1.5e-5, beta_anchor=0.0, task_dw=2.379); y una fase C de resta exacta y transplante sobre el Qwen3-4B original (lambda=1.0, sin Anchor-KL).

La segunda etapa aplica 120 de 120 actualizaciones de Adaptative-Budget Thinking DAPO/GRPO RLVR, con 343 intentos y una tasa activa del 34,99 %. El entrenamiento se ejecuto en una Spark RTX 3090 con un pico de 10,61 GiB, mean_k3_kl=0.000278 y una retencion conversacional en NLL que mejora de forma monotona (2.374, 2.372, 2.368 y 2.358, con mean_kl=0.000596). Los datasets listados son nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts y HuggingFaceFW/fineweb-edu. La model card menciona etiquetas think para delimitar el razonamiento.

## Capacidades

- Razonamiento matematico avanzado: resolucion de problemas de MATH-500, AIME y AMC con modo de pensamiento y presupuesto variable de tokens.
- Razonamiento olimpico con presupuestos de 4096 y 8192 tokens.
- Generacion de codigo en modo sin pensamiento (nothink) con buenos resultados en GSM8K, MBPP y HumanEval segun la model card.
- Conversacion multi-turno con retencion verificada mediante NLL en datos held-out de chat.
- Control de budget de pensamiento: el modelo puede operar con presupuesto corto (2048) o amplio (8192) adaptativamente.
- Soporte de razonamiento con trazas concisas estilo R1.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Tutoria de matematicas a nivel de bachillerato y olimpiada: con presupuesto de 8192 tokens alcanza 85,0 % en AMC 2023 y 46,7 % en AIME 2024, adecuado para generar soluciones paso a paso verificables.
- Generacion de ejercicios de matematicas con trazas de solucion: las 4.800 trazas R1 de SFT permiten usar el modelo para sintetizar problemas resueltos en estilo R1 con explicaciones concisas.
- Asistente de resolucion de problemas en entornos educativos con GPU RTX 3090 o inferior: el modelo cabe en BF16 en una GPU de 24 GB y se entreno con picos de 10,61 GiB, lo que facilita despliegues locales.
- Generacion de codigo en modo rapido sin reflexion: con nothink_512 obtiene 85,7 % en HumanEval y 76,0 % en MBPP, util para autocompletado o generacion rapida de funciones.
- Evaluacion comparativa de tecnicas RLVR: al estar construido con Catalyzed Finetuning y DAPO/GRPO reproducibles y con ledger publico, es un sustrato para replicar experimentos de razonamiento con RL.
- Chat conversacional generalista en ingles: la retencion de chat (NLL 2.374 a 2.358) sugiere que el RLVR no degrado la conversacion, lo que permite uso como asistente general en ingles.
- Investigacion sobre presupuestos de pensamiento adaptativos: el modelo permite medir rendimiento frente a longitud de generacion (por ejemplo 2194 tokens frente a 2724 tokens por respuesta a 4096/8192) para estudiar trade-offs de latencia y precision.

## Benchmarks y rendimiento

Datos declarados por el autor, con vLLM v0.27.1, decodificacion greedy y evaluacion estricta tras las etiquetas think:

| Modelo | Budget | MATH-500 | Tok / resp. | AIME 2025 | AIME 2024 | AMC 2023 | Olimpiada /100 | WT2 PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B | 4096 | 276 (55,2 %) | 3102 / 209 | 0 (0,0 %) | 0 (0,0 %) | 13 (32,5 %) | 13 | 25,53 |
| Axyndra-4B-R1-CatRLVR | 4096 | 387 (77,4 %) | 2194 / 86 | 5 (16,7 %) | 8 (26,7 %) | 23 (57,5 %) | 36 | 22,98 |
| Base Qwen3-14B (ref.) | 4096 | 298 (59,6 %) | 3016 / 188 | 0 (0,0 %) | 1 (3,3 %) | 14 (35,0 %) | 15 | 15,70 |
| Base Qwen3-4B | 8192 | 395 (79,0 %) | 4156 / 83 | 5 (16,7 %) | 7 (23,3 %) | 25 (62,5 %) | 37 | 25,53 |
| Axyndra-4B-R1-CatRLVR | 8192 | 425 (85,0 %) | 2724 / 42 | 10 (33,3 %) | 14 (46,7 %) | 34 (85,0 %) | 58 | 22,98 |
| Base Qwen3-14B (ref.) | 8192 | 412 (82,4 %) | 3940 / 66 | 7 (23,3 %) | 11 (36,7 %) | 25 (62,5 %) | 43 | 15,70 |

Dev retention y tight-budget check segun la model card:

| Modo | MATH | AIME24 | AMC23 | GSM8K | MBPP | HumanEval |
|---|---:|---:|---:|---:|---:|---:|
| nothink_512 | 9/30 | 0/30 | 5/40 | 48/50 (96 %) | 19/25 (76 %) | 30/35 (85,7 %) |
| think_2048 | 13/30 | no disponible | 9/40 | 49/50 (98 %, 759t) | 20/25 (80 %) | 25/35 (71,4 %) |

Otros datos del model-index: MATH-500 a 8192 tokens con 85,0 % de accuracy, MATH-500 a 4096 tokens con 77,4 %, AIME 2024 a 4096 tokens con 26,7 %, AIME 2024 a 8192 tokens con 46,7 %, AMC 2023 a 8192 tokens con 85,0 % y perplejidad de 22,98 en WikiText-2 a 4096 tokens. Ninguno de los resultados esta verificado de forma independiente (verified=false).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,1 GB de pesos mas KV cache; el repo ocupa 8,1 GB en disco.
- GPU recomendadas: RTX 3090 (24 GB) o superior, A100, H100; el propio autor entreno con una RTX 3090 y un pico de 10,61 GiB.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas en BF16; con cuantizacion a 8 bits o 4 bits (no publicada por el autor) cabria en GPUs de 8 a 12 GB, aunque no hay pesos cuantizados oficiales.
- Opciones de despliegue: transformers, vLLM (v0.27.1 probado por el autor), SGLang, text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles de forma directa; los benchmarks reportan una media de 2194 tokens por respuesta a 4096 y 2724 a 8192, lo que da una idea del coste de generacion por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (8192) | AMC 2023 (8192) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Axyndra-4B-R1-CatRLVR | 4,02B | no disponible | 85,0 % | 85,0 % | Apache 2.0 | Hugging Face |
| Base Qwen3-4B | ~4B | no disponible | 79,0 % (4096) | 62,5 % | Apache 2.0 | Hugging Face |
| Base Qwen3-14B | ~14B | no disponible | 82,4 % | 62,5 % | Apache 2.0 | Hugging Face |

La comparativa muestra que el modelo de 4B supera a su base en todas las tareas evaluadas y supera a Qwen3-14B en MATH-500 y AMC 2023 bajo el mismo presupuesto de 8192 tokens, con menor perplejidad que Qwen3-4B base (22,98 frente a 25,53). No se dispone de comparativas con otros modelos de razonamiento de 4B.

## Limitaciones y advertencias

- Sesgos: no hay informacion publicada sobre sesgos del modelo; al derivar de Qwen3-4B hereda los sesgos del modelo base y del dataset FineWeb-Edu.
- Riesgo de alucinacion: presente en tareas sin verificacion; los benchmarks son de opcion multiple o respuesta exacta y no garantizan correccion en contexto abierto.
- Limitaciones de contexto e idioma: solo ingles declarado; no se especifica la longitud maxima de contexto nativa, y las evaluaciones se limitaron a 4096 y 8192 tokens.
- Licencia: Apache 2.0 permite uso comercial, pero no se han publicado condiciones adicionales ni verificaciones independientes de los resultados.
- Caveat de produccion: todos los benchmarks estan declarados por el autor con verified=false y con evaluacion greedy y estricta tras las etiquetas think; pueden no reproducirse con configuraciones distintas de muestreo.
- El checkpoint se creo y actualizo el 24 de diciembre de 2026, con 0 descargas y 0 likes: no existe validacion de la comunidad todavia.
- El modelo requiere modo de pensamiento o trazas para las tareas matematicas de mayor dificultad; en modo nothink el rendimiento en AIME y AMC baja drasticamente (0/30 y 5/40 respectivamente).

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-CatRLVR
- Perfil Axyndra-Research: https://huggingface.co/Axyndra-Research
- Paper #8 (Zenodo): https://doi.org/10.5281/zenodo.25585237
- Codigo y ledger Path B: https://github.com/Axyndra-Research/axyndra-path-b
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset nvidia/OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset open-r1/Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
