# Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16

## Resumen

Qwen4-35B-A3B-loop-MiMiMo-BF16 es un derivado experimental de `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) de la familia Qwen4, publicado por el usuario Jakevin. La modificacion consiste en convertir parte de las capas en un bloque "looped" o repetido, siguiendo la idea MiMiMo (arXiv:2612.13385): el modelo reutiliza en una segunda pasada los expertos enrutados (congelados) mientras dispone de copias propias en BF16 del router, el experto compartido, las proyecciones de atencion y GatedDeltaNet, las conexiones residuales y las normalizaciones, ademas de una compuerta de salida adaptativa por token y flujo (`AdaptiveExitGate`).

Es relevante porque propone una forma de aumentar la profundidad efectiva de un MoE sin duplicar los expertos, con un coste de parametros extra relativamente bajo (entre 356,6 y 978,1 millones) y mejoras medibles en benchmarks controlados con el mismo backbone: hasta +5,25 puntos porcentuales en MC-400, +10,50 pp en MMLU-STEM-200 y una reduccion de perplejidad de 7,0813 a 6,3957 en Option B. El repo publica dos configuraciones (Option B de 8 capas y Option C de 22 capas) y un modelo fusionado por defecto con 2,7 GB en total.

El modelo esta pensado para desarrolladores e investigadores que quieran evaluar extensiones de inferencia que aumentan la profundidad sin retocar los pesos de los expertos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas looped y expert-tied (bloque repetido que reutiliza los expertos enrutados congelados del modelo base; componentes propios: router, experto compartido, atencion/GatedDeltaNet, gated residual y RMSNorms; compuerta adaptativa `AdaptiveExitGate`) |
| Parametros totales | Modelo base `Qwen4-35B-A3B` (35B segun el identificador; no se detalla el desglose exacto); capas looped adicionales: +356,6 M (Option B, L16..23, 8 capas) o +978,1 M (Option C, L2..23, 22 capas) |
| Parametros activos | 3B (segun el identificador `A3B`; dato no confirmado explicitamente en la card) |
| Longitud de contexto | No disponible (no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | BF16 (modelo fusionado y sidecars en BF16); referencia al base en FP8 (dequantizado exacto a BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`sidecar/mimimo_optB_best_bf16.safetensors`, 713,2 MB; `sidecar/mimimo_optC_best_bf16.safetensors`, 1.956,2 MB; modelo fusionado por defecto en la raiz del repo, 2,7 GB totales) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B-FP8` como backbone MoE con enrutamiento por expertos. La modificacion clave es un bloque "looped" inspirado en MiMiMo (arXiv:2612.13385): en la segunda pasada solo se comparten los expertos enrutados congelados (`experts.*`), mientras que el router (`gate.weight`), el experto compartido y su gate, las proyecciones y parametros de estado de atencion y GatedDeltaNet (`conv1d`, `dt_bias`, `A_log`, `norm`), las conexiones residuales GatedResidual de Hyper-Connection y todas las RMSNorms tienen copias completas en BF16 entrenadas para esa segunda pasada. Se anade ademas una compuerta `AdaptiveExitGate` ligera, que decide la salida final combinando dos pasadas mediante la formula `s0 + g * (sr - s0)` con adaptacion por token y por flujo.

El entrenamiento se documenta en regimen de 80 pasos para cada configuracion comparada sobre el mismo backbone `Qwen/Qwen4-35B-A3B-FP8`, con evaluacion controlada frente al modelo original (`Stock T=1`). Los evaluacion usan el mismo prompt, plantilla de chat con `enable_thinking=False` y una prueba MMLU-STEM-200 con prompt sin cabecera de asignatura (`Question: ...`). Los pesos de los expertos y los shards PLE en esta release BF16 son realizaciones exactas en BF16 del FP8 original. No se detalla en la informacion proporcionada la composicion exacta del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con dos pasadas de computo (ppass-1 stock + pass-2 looped) y salida adaptativa por token.
- Aumento de la profundidad efectiva mediante capas looped sin duplicar los expertos enrutados.
- Mantenimiento de las capacidades del backbone Qwen4-35B-A3B (codigo, matematicas y conocimiento general), aunque no se detallan en la card.
- Compatibilidad con el lenguaje de plantilla del modelo base y con `enable_thinking=False` para modo sin razonamiento explicito.
- Despliegue en dos variantes: Option B (8 capas looped, menor coste) y Option C (22 capas, mayor calidad pero 2,74x mas params extra y ~1,6x mas lenta que B).
- Soporte de tool calling, agentes y multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues, vision y audio: no disponibles.

## Casos de uso

- Evaluacion research de arquitecturas looped: comparar recomputacion de capas (Option B vs Option C) frente al modelo stock con los mismos prompts y plantilla, usando los scripts de benchmark controlados.
- Mejora de razonamiento STEM en produccion con presupuesto ajustado: usar Option B, que sube MMLU-STEM-200 de 61,00% a 70,50% con +356,6 M de parametros y un coste de ejecucion ~1,6x menor que Option C.
- Inferencia con memoria limitada en GPU: el bloque looped reutiliza expertos congelados, de modo que solo hay que cargar ~713 MB adicionales en BF16 para Option B, lo que facilita desplegar el modelo en GPUs con VRAM justa para un ~35B MoE BF16.
- Tareas de opcion multiple y clasificacion con logits: MC-400 sube de 78,75% a 83,25% (Option B) y 84,00% (Option C), adecuado para evaluacion automatica de QA y tests de conocimiento.
- Investigacion de cuantizacion y dequantizacion exacta: usar los shards BF16 exactos derivados del FP8 original como referencia controlada para medir deriva numerica de cuantizaciones posteriores a INT8/INT4.
- Prototipado de inferencia adaptativa por token: la compuerta `AdaptiveExitGate` permite estudiar el coste de computo variable por token comparando pases cuando la salida ya es satisfactoria.
- Fine-tuning de componentes no-experto: al congelar los expertos y reentrenar solo router, experto compartido, proyecciones y normas, se puede adaptar el bloque looped a un dominio nuevo sin tocar los pesos base.

## Benchmarks y rendimiento

Resultados publicados por el autor con el mismo backbone `Qwen/Qwen4-35B-A3B-FP8`, 80 pasos y evalucion controlada:

| Modelo | Params extra | val_mix rel_score | WT-2 20c PPL | MMLU-STEM-200 | ARC-C-200 | MC-400 |
|---|---:|---:|---:|---:|---:|---:|
| Stock T=1 | 0 | 1,00000 | 7,0813 | 61,00% (122/200) | 96,50% (193/200) | 78,75% (315/400) |
| Option B (L16..23, 8L) | +356,6 M | 0,76738 | 6,3957 (p=1,12e-9) | 70,50% (141/200, +9,50 pp, p=0,0013) | 96,00% (192/200) | 83,25% (333/400, +4,50 pp, p=0,0039) |
| Option C (L2..23, 22L) | +978,1 M | 0,75642 | 6,5634 (p=2,97e-9) | 71,50% (143/200, +10,50 pp, p=0,00019) | 96,50% (193/200) | 84,00% (336/400, +5,25 pp, p=0,00051) |

Notas del autor: en la comparacion pareada B vs C, Option B gana en WT-2 de forma significativa (p=4,30e-7); las diferencias en MMLU (p=0,80) y ARC-C (p=1,00) no son significativas. Option B es 2,74x mas pequeno y aproximadamente 1,6x mas rapido que Option C. La ganancia principal se concentra en MMLU-STEM-200 y MC-400; en ARC-C no hay mejora apreciable (96,00% y 96,50% frente a 96,50%).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es un MoE de ~35B en BF16 (~70 GB de pesos en el peor caso) y los sidecars anaden 713,2 MB (Option B) o 1.956,2 MB (Option C).
- GPU recomendadas: no indicadas por el autor. Dado el tamano del backbone (~35B, 3B activos), serian necesarias GPUs de centro de datos como A100 80 GB, H100 80 GB o varias L40S/A6000; el modelo no cabe en una RTX 4090 de 24 GB sin cuantizacion adicional.
- Guia de consumer GPU: no disponible; con cuantizacion a 4 bits el backbone ~35B MoE queda en torno a 18-20 GB (estimacion), por lo que podria caber en RTX 3090/4090 de 24 GB solo si se aplica cuantizacion y se anaden los sidecars.
- Opciones de despliegue: no documentadas por el autor; el uso de safetensors BF16 es compatible con soluciones tipo vLLM/TGI si el backbone soporta la arquitectura looped, y con llama.cpp/Ollama solo tras conversion a GGUF. La compuerta adaptativa y el bloque looped pueden requerir codigo de inferencia especifico no incluido en la card.
- Latencia y throughput: no disponibles mas alla de la afirmacion de que Option B es ~1,6x mas rapida que Option C.

## Comparativa con modelos similares

| Modelo | Tipo | Params extra | Contexto | Rendimiento controlado | Licencia |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B stock (T=1) | MoE base | 0 | no disponible | MMLU-STEM 61,00%; MC-400 78,75% | Apache-2.0 (base) |
| Qwen4-35B-A3B-loop-MiMiMo Option B | MoE looped | +356,6 M | no disponible | MMLU-STEM 70,50%; MC-400 83,25% | Apache-2.0 |
| Qwen4-35B-A3B-loop-MiMiMo Option C | MoE looped | +978,1 M | no disponible | MMLU-STEM 71,50%; MC-400 84,00% | Apache-2.0 |

Las comparaciones con otras alternativas de la misma categoria (por ejemplo, otros MoE looped o modelos densos de 30B-40B) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Guia de entrenamiento corta: las evaluaciones se hicieron con 80 pasos por configuracion; no hay evidencia de estabilidad tras ajustes mas largos o en dominios distintos de los tests.
- Datos de evalucion limitados: MMLU-STEM-200, ARC-C-200 y MC-400 son subconjuntos pequenos; las diferencias en MMLU entre Option B y C no son significativas (p=0,80) y en ARC-C el modelo no mejora al stock.
- Idiomas, contexto y capacidades de tool calling/agentes no documentados en la card; no asumir su disponibilidad sin validar con el backbone.
- Riesgo de alucinacion: no documentado explicitamente; se hereda del modelo base y no hay informes especificos del autor.
- Sesgos: no documentados.
- Licencia Apache-2.0: permite uso comercial siempre que se conserve el aviso de licencia y la atribucion; el modelo base es de Alibaba/Qwen y su cumplimiento debe respetarse tambien.
- Requiere codigo de inferencia para el bloque looped y la compuerta `AdaptiveExitGate`; la card no incluye scripts de ejecucion, por lo que la integracion en produccion exige implementar la logica de dos pases y no un despliegue estandar de transformers.
- El repo pesa 2,7 GB frente a los pesos BF16 completos del backbone, por lo que no es un checkpoint autonomo completo: se apoya en el base `Qwen/Qwen4-35B-A3B-FP8` para cargar el resto.
- Relevancia y popularidad: 0 descargas y 0 likes en el momento de la consulta; conviene tratar los resultados como preliminares.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper MiMiMo: arXiv:2612.13385 (https://arxiv.org/abs/2612.13385)
- Repositorio adicional, demo o blog: no disponible en la informacion proporcionada.
