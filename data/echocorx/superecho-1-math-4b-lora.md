# echocorx/superecho-1-math-4b-lora

## Resumen

SuperEcho 1 · Math 4B es un adaptador LoRA de matematicas y razonamiento construido sobre Qwen/Qwen3.5-4B por el autor independiente echocorx. Se distribuye como adaptador companion de un modelo fusionado en bfloat16 publicado aparte, y su proposito es mejorar de forma sustancial la capacidad de resolucion de problemas matematicos de competicion mediante un ajuste fino supervisado sobre cadenas de razonamiento (CoT). El adaptador ocupa 129,9 MB en disco y anade 32.464.896 parametros entrenables (0,766% del backbone de texto), con rango r=16 y alpha=32.

La relevancia del modelo reside en el contraste que documenta frente a su base: en un holdout de competiciones posteriores a mayo de 2025 (N=82, presupuesto de 8.192 tokens, sin herramientas), Qwen3.5-4B oficial resuelve 0 de 82 problemas (todo truncado por agotar el limite de tokens), mientras que SuperEcho resuelve 17 de 82 (20,73%), con un 70,83% de acierto condicional entre las respuestas que llegan a emitir una respuesta final en caja. Es un resultado llamativo para un ajuste de solo 1.000 ejemplos y una epoca, y sugiere que el SFT sobre CoT bien filtrado puede desbloquear capacidad latente en modelos pequenos.

El modelo es de tipo texto unicamente, entrenado en ingles, con licencia Apache 2.0 y una innovacion de empaquetado destacable: no usa PEFT, sino un formato LoRA propio en PyTorch puro con un cargador incluido (`superecho_lora.py`) que permite cargar fusionado o adjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), 32 capas fisicas; adaptador LoRA sobre capas lineales |
| Parametros totales | 32.464.896 parametros del adaptador (0,766% del backbone de texto); pesos base de Qwen3.5-4B no incluidos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (evaluado con presupuesto de generacion de 8.192 tokens) |
| Tipos de cuantizacion | no disponible (adaptador en fp32; modelo fusionado publicado en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lora_adapter.safetensors`) + `lora_config.json` + `candidate_meta.json`; formato LoRA propio en PyTorch puro, no PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer decoder-only con 32 capas fisicas y backbone de texto `Qwen3_5ForCausalLM` (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a). El LoRA usa r=16, alpha=32 y dropout=0,05, con 496 tensores en fp32. El entrenamiento es un SFT convencional de una sola pasada (32 capas ejecutadas una vez por token), durante 1 epoca y 63 pasos, sobre 1.000 soluciones matematicas CoT (3.861.447 tokens) del split `cot` de nvidia/OpenMathReasoning, excluyendo TIR (tool-integrated reasoning).

Todos los ejemplos pasaron un filtrado automatizado: respuesta final extraible y verificada, cierre con etiquetas think y `\boxed{}`, longitud menor o igual a 8.192 tokens y descontaminacion en tres capas. La auditoria manual de calidad se hizo por muestreo estratificado (n=28 de un pool curado de 4K): 25/28 trazas limpias de principio a fin, 2/28 con deslices menores no fatales y 1/28 con un salto oculto en el resumen visible. El autor documenta ademas un experimento controlado de recurrencia con pesos compartidos en el rango de capas [12, 16) (36 ejecuciones sobre 32 capas almacenadas) que no forma parte de los pesos publicados y se conserva como ablacion negativa de investigacion.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso con modo thinking activado mediante la plantilla Jinja2 oficial de Qwen3.5 (`enable_thinking=True`).
- Resolucion de problemas de competicion con formato de respuesta final en `\boxed{}` y cierre explicito de etiquetas think.
- Razonamiento de cadena larga: genera hasta 8.192 tokens de traza antes de responder.
- Capacidad de completar problemas que el modelo base deja truncados, segun los resultados del holdout.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (las evaluaciones son explicitamente tool-free).
- Soporte de agentes y razonamiento multi-paso: no documentado como capacidad especifica.
- Capacidades multilingues: solo ingles declarado.
- Vision y audio: no disponibles.

## Casos de uso

- Evaluacion de modelos pequenos en matematicas de competicion: sirve como referencia de cuanto puede ganar un modelo de 4B con un SFT de 1.000 ejemplos CoT, util para investigadores que estudian eficiencia de datos frente a escalado de parametros.
- Generacion de soluciones paso a paso para plataformas educativas: el modelo produce trazas CoT con respuesta final en caja, un formato directamente parseable para corregir ejercicios automaticamente en ingles.
- Benchmarking de tecnicas de adaptacion: al publicarse junto al modelo fusionado bit-identico y al cargador propio, permite reproducir exactamente el pipeline de fusion y comparar contra PEFT en condiciones controladas.
- Filtrado y curacion de datasets de razonamiento: el autor documenta el proceso de filtrado automatizado y auditoria por muestreo, reutilizable como receta para preparar datos CoT de OpenMathReasoning.
- Investigacion sobre truncamiento y presupuesto de tokens: los resultados muestran que el modelo base agota los 8.192 tokens en el 100% de los casos del holdout, lo que convierte a este adaptador en un caso de estudio sobre como el SFT reduce la longitud de las trazas (602.873 frente a 671.744 tokens totales).
- Despliegue ligero en GPU de consumo: un adaptador de 129,9 MB sobre una base de 4B permite experimentar con razonamiento matematico en hardware modesto, fusionando el adaptador antes de servir con transformers.
- Pruebas de regresion de pipelines de evaluacion: el protocolo congelado (`eval_protocol_v1_1_calib.json`), la semilla fija (20261201) y las seis clases de resultado permiten montar evaluaciones reproducibles de matematicas en CI.

## Benchmarks y rendimiento

Evaluacion con el adaptador congelado fusionado en bfloat16, presupuesto de 8.192 tokens, pass@1 sin herramientas, una respuesta por problema, semilla 20261201, sobre holdout independiente de competiciones posteriores a mayo de 2025 (MathArena aime_2026, cmimc_2025 y apex_2025; N=82). Solo se califica la ultima caja balanceada estrictamente posterior al cierre de las etiquetas think.

| Metrica | Qwen/Qwen3.5-4B oficial | SuperEcho 1 Math 4B LoRA | Delta |
|---|---:|---:|---:|
| Resueltos (correct) | 0/82 (0,00%) | 17/82 (20,73%) | +17 (+20,73 pp) |
| Intervalo Wilson 95% | [0,00%, 4,48%] | [13,37%, 30,72%] | — |
| Precision condicional (con caja) | 0/0 (n/a) | 17/24 (70,83%) | — |
| Truncados (limite 8.192) | 82 (100,00%) | 58 (70,73%) | -24 (-29,27 pp) |
| Repeticion / sin respuesta / error de formato | 0 / 0 / 0 | 0 / 0 / 0 | 0 |
| Error matematico | 0 | 7 | +7 |
| Tokens de completion (total / media) | 671.744 / 8.192,0 | 602.873 / 7.352,1 | -68.871 (-10,3%) |
| Tiempo de generacion GPU activo (L4, B=12) | 4.440,6 s (74,0 min) | 4.441,6 s (74,0 min) | +1,0 s |
| Tiempo de sesion (L4, B=12) | 4.627,1 s (77,1 min) | 4.660,8 s (77,7 min) | +33,7 s |
| Unidades de computo de Colab | 3,64 | 3,63 | 7,27 total |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K. Las comparaciones con presupuestos de 16K y 32K quedan abiertas para futuras evaluaciones.

## Requisitos de hardware

- El adaptador en si ocupa 129,9 MB; el consumo real lo determina el modelo base Qwen3.5-4B en bfloat16 (aproximadamente 8 GB de pesos, estimacion a partir del numero de parametros; no confirmado en la informacion proporcionada).
- GPU utilizada en la evaluacion oficial: NVIDIA L4 con bfloat16, batch B=12, transformers 5.23.0, torch 2.14.1+cu130 y fla 0.6.0.
- Cabe en GPU de consumo con suficiente VRAM para una base de 4B en bfloat16 o cuantizada; no se detallan modelos concretos de consumer en la informacion disponible.
- Opciones de despliegue: el autor recomienda el modelo fusionado `echocorx/superecho-1-math-4b` para carga estandar con `AutoModelForCausalLM.from_pretrained`; el adaptador requiere el cargador incluido `superecho_lora.py` (`load_superecho_lora`, con `merge=True` por defecto o `merge=False`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la evaluacion, el modelo base tardo 4.440,6 s y el adaptador 4.441,6 s de generacion GPU activa para 82 problemas con B=12 (unas 54 s por problema en L4); el coste de computo fue practicamente identico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en holdout (N=82) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperEcho 1 Math 4B LoRA | 32,5M en adaptador sobre base 4B | no disponible | 17/82 (20,73%) | Apache 2.0 | Hugging Face (adaptador y fusionado) |
| Qwen/Qwen3.5-4B | 4B (base) | no disponible | 0/82 (0,00%) | no disponible en la informacion | Hugging Face |
| Alternativas de matematicas de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es contra el modelo base, con paridad total de hardware y software. No se han publicado comparaciones con otros adaptadores o modelos matematicos de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- Entrenado solo con matematicas CoT de OpenMathReasoning; puede degradar capacidades generales del modelo base no relacionadas con matematicas.
- Riesgo de alucinacion en la traza de razonamiento: la auditoria manual detecto 1/28 casos con un salto oculto en el resumen visible y 2/28 con deslices menores.
- El 70,73% de las respuestas del holdout siguen truncandose al agotar los 8.192 tokens, y hay 7 errores matematicos frente a 0 del base (que no llego a responder).
- El adaptador no es PEFT: requiere el cargador propio `superecho_lora.py`; un `from_pretrained` estandar no lo carga sin fusion previa.
- El experimento de recurrencia [12, 16) no esta incluido en los pesos publicados; no debe esperarse ese comportamiento.
- Las evaluaciones son tool-free y con una sola respuesta por problema; el rendimiento con calculadora, Python o motores simbolicos no esta medido.
- El holdout usa datasets con licencia CC-BY-NC-SA-4.0 solo para evaluacion; el uso comercial del modelo esta amparado por Apache 2.0, pero conviene revisar la licencia de los datos de entrenamiento (OpenMathReasoning) antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados por parte de terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/echocorx/superecho-1-math-4b-lora
- Modelo fusionado recomendado: https://huggingface.co/echocorx/superecho-1-math-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/OpenMathReasoning
