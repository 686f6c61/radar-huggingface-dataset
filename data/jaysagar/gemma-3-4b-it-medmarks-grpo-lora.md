# jaysagar/gemma-3-4b-it-medmarks-grpo-lora

## Resumen

`gemma-3-4b-it-medmarks-grpo-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base `google/gemma-3-4b-it` mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) usando el `GRPOTrainer` de TRL. Lo desarrolla el usuario jaysagar como artefacto de reproducción del entorno de RL Medmarks OpenEnv, descrito en el paper arXiv:2605.01417, orientado a pregunta-respuesta médica de opción múltiple (MCQA) con verificación estricta de formato XML y penalización de bucles de repetición.

El adaptador (rango 16, alpha 32) se entrena sobre 1.200 ejemplos del split de entrenamiento de `lighteval/med_mcqa`, con barajado determinista de opciones para equilibrar las letras correctas, y se evalúa en tres benchmarks retenidos: MedQA USMLE, PubMedQA y MedMCQA. El resultado principal es una mejora de +9,78 puntos porcentuales en MedQA (26,22% → 36,00%, p = 2,79e-08) y un aumento de la consistencia semántica entre órdenes de opciones (21,7% → 33,3%), atribuible sobre todo a una reducción de fallos de parseo XML por respuestas demasiado verbosas.

Es relevante como ejemplo reproducible de post-entrenamiento con RL sobre un modelo pequeño (4B) en hardware modesto (una A100 de 40 GB, 55 minutos de entrenamiento), con auditoría explícita de reward hacking y de modos de fallo. No obstante, el adaptador no añade conocimiento médico nuevo: su ganancia se concentra en concisión, estabilidad de formato y robustez al orden de opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `google/gemma-3-4b-it` |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors bf16; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT; requiere el base `google/gemma-3-4b-it`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre el modelo `google/gemma-3-4b-it` (revision `093f9f388b31de276ce2de164bdc2081324b9767`). El entrenamiento usa GRPO de TRL contra el entorno Medmarks Order-Invariant & Anti-Loop OpenEnv, con una funcion de recompensa basada en el verificador `medmarks_openenv.verifier.verify_completion`: +1,0 por acierto estricto en XML (anulado si se detecta hack), +0,15 por formato XML limpio de una sola etiqueta, -0,50 por bucle de repeticion y -0,50 por hack de multiples etiquetas o letras.

Los hiperparametros son 120 pasos de GRPO con `per_device_train_batch_size=4`, `gradient_accumulation_steps=4`, `num_generations=4`, `max_completion_length=320`, learning rate 1,5e-5 con schedule coseno, `beta=0.04` y `bf16=True`. El conjunto de entrenamiento son 1.200 ejemplos del split `train` de `lighteval/med_mcqa` con barajado determinista de opciones en 6 semillas (`original`, `1618`, `9331`, `42`, `777`, `2026`) para equilibrar las letras correctas (A/B/C/D ≈ 25% cada una). El autor declara contaminacion cero: los splits de test de MedQA, PubMedQA etiquetado y validacion de MedMCQA no se vieron durante el entrenamiento. Todo el pipeline (base + entrenamiento + evaluacion retenida) se ejecuto en una unica NVIDIA A100-SXM4-40GB en 2h 39m 13s, con 55m 24s de entrenamiento y 0 $ en APIs de pago.

## Capacidades

- Generacion de texto y razonamiento clinico en formato XML estructurado (`<answer>X</answer>`), con verificacion estricta de una sola etiqueta.
- Respuesta a preguntas medicas de opcion multiple (MCQA) con razonamiento previo conciso y delimitado.
- Robustez al orden de opciones: el entrenamiento busca invariancia ante permutaciones de las alternativas (consistencia semantica entre 3 ordenes evaluados).
- Resistencia a bucles de repeticion (0 flags de bucle en 3.300 completions retenidas).
- Reduccion de hacks de multiples etiquetas o hedging (4 → 2 en MedQA).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking explicito; el razonamiento se emite como texto libre antes de la etiqueta de respuesta.

## Casos de uso

- Evaluacion de QA medico de opcion multiple: el adaptador sirve como referencia reproducible para medir exactitud estricta y consistencia ante permutaciones de opciones en MedQA, PubMedQA y MedMCQA, con verificador determinista.
- Investigacion en RL para LLMs: permite reproducir un pipeline GRPO completo (entorno OpenEnv, recompensa verificable, auditoria de reward hacking) en una sola A100 de 40 GB y menos de una hora de entrenamiento.
- Formacion de modelos medicos pequenos con formato controlado: util para prototipar respuestas con etiqueta XML unica y penalizacion de bucles, integrable en pipelines de evaluacion automatizada.
- Baseline para estudios de contaminacion: al declarar splits de entrenamiento disjuntos de los benchmarks retenidos, sirve como punto de partida para comparar metodos de post-entrenamiento sin fuga de datos.
- Auditoria de modos de fallo: el adaptador y su model card documentan tasas de fallo de parseo XML (47,78% → 32,89% en MedQA), flags de hack y entropia de letra elegida, utiles para disenar verificadores mas robustos.
- Docencia y divulgacion tecnica: ejemplo compacto de LoRA + GRPO + verificador programatico para explicar RLHF/RLVR en cursos y talleres.
- Prototipado de asistentes clinicos de bajo coste: el modelo base de 4B con adaptador puede desplegarse en GPUs de gama media para tareas de triaje o clasificacion de preguntas medicas, siempre con supervision humana.

## Benchmarks y rendimiento

Evaluacion determinista con decodificacion greedy (`do_sample=False`, `max_new_tokens=512`) sobre los tres ordenes publicados (`original`, `shuffle1618`, `shuffle9331`):

| Benchmark retenido | Items | Base Acc | GRPO Acc | Delta apareado (IC 95%, p) | Recompensa media OpenEnv | Consistencia semantica 3 ordenes |
|---|---:|---:|---:|---|---:|---:|
| MedQA USMLE (100% OOD) | 300×3 | 26,22% | 36,00% | +9,78 pp ([+6,33, +13,33], p=2,79e-08) | +0,3383 → +0,4596 | 21,7% → 33,3% |
| PubMedQA Labeled (100% OOD) | 500×3 | 54,93% | 56,60% | +1,67 pp ([-0,20, +3,53], p=8,91e-02) | +0,6857 → +0,7039 | 56,2% → 55,6% |
| MedMCQA Val (held-out dev) | 300×3 | 45,89% | 44,11% | -1,78 pp ([-4,33, +0,78], p=1,66e-01) | +0,6049 → +0,5893 | 40,0% → 41,7% |

Auditoria de reward hacking y modos de fallo (base → GRPO):

| Benchmark retenido | Flags de hack | Flags de bucle | Fallos de parseo XML | Entropia de letra elegida | Caracteres medianos |
|---|---:|---:|---:|---:|---:|
| MedQA USMLE | 4 → 2 | 0 → 0 | 47,78% → 32,89% | 2,00 → 1,99 bits | 2186 → 2095 |
| PubMedQA Labeled | 0 → 0 | 0 → 0 | 9,07% → 8,07% | 1,47 → 1,46 bits | 1046 → 889 |
| MedMCQA Val | 0 → 0 | 0 → 0 | 2,67% → 1,22% | 1,99 → 1,99 bits | 1277 → 1169 |

Hallazgos declarados por el autor: la mejora en MedQA se explica principalmente por concision y cumplimiento del presupuesto de 320 tokens (menos fallos de parseo), no por memorizacion de hechos medicos; en MedMCQA, donde el base ya terminaba dentro de 512 tokens, la ganancia en exactitud no es significativa (p=0,166) aunque la consistencia entre ordenes sube de 40,0% a 41,7%.

## Requisitos de hardware

- Entrenamiento: 1× NVIDIA A100-SXM4-40GB, 55m 24s para los 120 pasos de GRPO; pipeline completo 2h 39m 13s.
- Inferencia: requiere cargar el base `google/gemma-3-4b-it` (4B) en bf16 (~8 GB de pesos) mas el adaptador LoRA (repo de 0,2 GB). VRAM estimada no publicada; con cuantizacion 4-bit del base cabria en GPUs consumer de 8-12 GB, aunque no hay cifras oficiales.
- GPUs recomendadas: A100 40GB para entrenamiento; para inferencia, cualquier GPU con suficiente VRAM para el base en bf16 (p. ej. RTX 4090 24GB, L4 24GB, A10 24GB). No se documentan cifras de latencia ni throughput.
- Despliegue: el ejemplo de la model card usa `transformers` + `peft` (`PeftModel.from_pretrained`). No se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI con este adaptador; seria necesario fusionar el LoRA con el base o usar el soporte de adaptadores de cada servidor.
- Cabe en GPU consumer: probablemente si se cuantiza el base a 4 bits, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jaysagar/gemma-3-4b-it-medmarks-grpo-lora` | 4B (base) + LoRA r=16 | no disponible | Post-entrenamiento GRPO para MCQA medico | MIT | Hugging Face |
| `google/gemma-3-4b-it` (base) | 4B | no disponible en la informacion | Modelo instructivo multimodal de Google | Gemma Terms | Hugging Face |
| Alternativas de QA medico de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros adaptadores GRPO medicos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo medico validado clinicamente: las mejoras se miden en benchmarks academicos (MedQA, PubMedQA, MedMCQA) y el propio autor reconoce que la ganancia se debe a concision y formato, no a nuevo conocimiento medico.
- En MedMCQA la exactitud empeora ligeramente (-1,78 pp, no significativo), lo que indica que el beneficio no es uniforme entre dominios.
- Tasa de fallo de parseo XML todavia alta en MedQA (32,89% tras GRPO): el modelo puede agotar el presupuesto de tokens antes de emitir la etiqueta de respuesta.
- El adaptador debe combinarse con el base `google/gemma-3-4b-it`; la licencia MIT del adaptador no sustituye a los terminos de uso de Gemma, que hay que respetar por separado.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del base Gemma 3 4B.
- Riesgo de alucinacion: no cuantificado; en dominios medicos es un riesgo critico y no debe usarse sin supervision experta.
- Idiomas soportados: no disponibles; el entrenamiento se hizo sobre datos en ingles (`lighteval/med_mcqa`).
- Sin datos de latencia, throughput ni VRAM de inferencia; el despliegue en produccion requeriria mediciones propias.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaysagar/gemma-3-4b-it-medmarks-grpo-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Paper de referencia: https://arxiv.org/abs/2605.01417
- Dataset de entrenamiento: https://huggingface.co/datasets/lighteval/med_mcqa
- Entorno OpenEnv (Medmarks): no disponible como enlace directo en la informacion proporcionada
- Repositorio TRL (GRPOTrainer): https://github.com/huggingface/trl
