# johmaru/revenant-e4b-thinking

## Resumen

Revenant-E4B-Thinking es un checkpoint post-entrenado por el usuario johmaru (equipo White Circle Halo) a partir de `google/gemma-4-E4B-it`. Su tarea es la descompilacion: reconstruir codigo C11 limpio, sin warnings y verificado en ejecucion a partir de ensamblador x86-64 System V sin simbolos (generado con `-O1/-O2/-O3`) emparejado con pseudocodigo C de Ghidra en modo headless. El modelo se entrena con el framework Halo 1.3.0 y combina GRPO on-policy offline (variante `v4.5-curated`) con una fusion LoRA mediante GPTQ BF16 en modo paralelo.

El checkpoint tiene 7.996.156.490 parametros totales segun safetensors, aunque la nomenclatura "E4B" del modelo base sugiere una arquitectura con aproximadamente 4.000 millones de parametros activos, dato no confirmado en la informacion disponible. El repositorio ocupa 32,8 GB y se distribuye en safetensors con licencia Gemma. Soporta ingles y codigo, y esta pensado para generacion de texto conversacional con modo thinking.

Su relevancia actual radica en que aborda una tarea de ingenieria inversa especialmente dificil (descompilacion verificada por compilador) con un modelo de tamano moderado, demostrando mejoras medibles frente al modelo base en benchmarks propios con verificacion real de `clang-18`, no solo en metricas de similitud textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 (gemma4); detalles completos no disponibles |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible (la nomenclatura E4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible en la model card; la evaluacion usa `max_model_len=24576` |
| Tipos de cuantizacion | Checkpoint exportado en `bfloat16` estandar; el proceso de merge usa GPTQ BF16; no se listan GGUF ni otras cuantizaciones |
| Idiomas soportados | en, code |
| Licencia | Gemma (license: other, license_name: gemma) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y aplica un post-entrenamiento con Halo 1.3.0. La receta principal es GRPO on-policy offline con modo thinking activado (`v4.5-curated`), sobre el dataset `johmaru/gemma-decompile-halo:offline_grpo_thinking_on_v4_5`, con 529 grupos de entrenamiento y 68 de test (2.864 y 373 trayectorias expandidas respectivamente) y cero fugas de holdout en las 96 funciones de evaluacion. Los grupos se componen de 410 grupos mixtos on-policy con K=6, 57 grupos duros minados en profundidad con K=16 (filtrados de 297 tareas ruidosas) y 62 anclas de retencion KL con K=1. Las recompensas son relativas al grupo y garantizan el signo: 1.00 para Clean Pass conciso, 0.98 para Clean Pass largo, 0.93 para Pass con warnings, 0.15 para fallo de compilacion limpio y 0.00 para fallo de compilacion, crash, timeout, truncamiento o canal sin cerrar.

La configuracion exacta incluye plantilla `gemma4-text-thinking-on.jinja` con `force_chat_template: true`, `loss_type: grpo` con normalizacion por longitud de secuencia, `kl_beta: 0.05`, `initial_min_log_prob: -0.5`, `min_log_prob: -1.8`, learning rate 1.0e-5 con coseno y 8 pasos de warmup, LoRA con r=64 y alpha=128 sobre 7 proyecciones lineales (258 tensores), 1.0 epoch y 358 pasos en una H200. La innovacion tecnica destacable es la fusion LoRA con GPTQ BF16 en modo paralelo: el merge BF16 simple anula el 77,92% de las actualizaciones sub-ULP, mientras que GPTQ paralelo difunde los residuos de redondeo por la Hessiana de entrada, reduciendo el error cuadratico proxy un 88,22% y la distorsion L2 de logits finales un 34,57%, exportando un checkpoint `bfloat16` estandar sin capas personalizadas.

## Capacidades

- Generacion de codigo C11 a partir de ensamblador x86-64 y pseudocodigo de Ghidra, con verificacion de compilacion y ejecucion.
- Razonamiento multi-paso en modo thinking (trayectorias largas, hasta 16.384 tokens de generacion en evaluacion).
- Generacion de texto conversacional en ingles.
- Capacidad de codigo en general, no limitada a descompilacion.
- Soporte de plantillas de chat especificas (`gemma4-text-thinking-on.jinja`) con modo thinking forzado.
- No se documenta tool calling, function calling ni capacidades de agentes en la informacion disponible.
- No se documentan capacidades de vision, audio ni multilingues mas alla de ingles y codigo, pese a que la pipeline tag original del modelo base es image-text-to-text.

## Casos de uso

- Descompilacion asistida de binarios: dado ensamblador x86-64 sin simbolos y pseudocodigo de Ghidra, el modelo genera C11 que compila sin warnings y pasa verificacion de ejecucion, util para analisis de malware y recuperacion de codigo legacy.
- Auditoria de seguridad: reconstruir logica de funciones de un binario sospechoso para revisar flujos de control y posibles vulnerabilidades con codigo legible en lugar de ensamblador.
- Recuperacion de codigo fuente perdido: a partir de binarios compilados con `-O1/-O2/-O3`, obtener una aproximacion funcional del C original que sirva como base de mantenimiento.
- Investigacion en ingenieria inversa: usar el checkpoint como referencia para experimentos de RLVR y GRPO aplicados a tareas con recompensa verificable por compilador.
- Generacion de codigo C11 en pipelines con verificacion automatica: integrar el modelo en un flujo que compile con `clang-18` y ejecute tests para filtrar salidas antes de su uso.
- Docencia y formacion en reversing: producir explicaciones en C de fragmentos de ensamblador para material didactico, con la salvedad de revisar siempre la salida.
- Evaluacion comparativa de modelos de codigo: emplear el harness de evaluacion publicado (`johmaru/gemma-decompile-eval`) para medir Pass@1 con verificacion real de compilador.

## Benchmarks y rendimiento

Resultados oficiales del mismo job (`HF Job 6b1d18efcc12545d656510b0`), 3 repeticiones con semillas 42, 43 y 44, modo Thinking-ON, `temperature=0.0`, `max_model_len=24576`, `max_tokens=16384`, `concurrency=96`, verificador `clang-18`, 25,03 minutos de wall-clock total:

| Suite | Metrica | Base gemma-4-E4B-it (Thinking-ON) | Revenant-E4B-Thinking | Delta |
|---|---|---:|---:|---:|
| Macro (0.5/0.5) | Pass@1 | 26,93% ± 2,45% | 28,55% ± 3,01% | +1,62 pp |
| Macro (0.5/0.5) | Perfect Clean (r=1.0) | 26,00% ± 2,28% | 27,31% ± 2,28% | +1,31 pp |
| Combined Micro (N=240) | Pass@1 | 38,47% ± 1,20% | 43,61% ± 3,94% | +5,14 pp |
| Combined Micro (N=240) | Perfect Clean (r=1.0) | 36,81% ± 1,73% | 42,50% ± 4,10% | +5,69 pp |
| Standard (N=216) | Pass@1 | 41,36% ± 0,96% | 47,38% ± 4,20% | +6,02 pp |

Ademas, la prueba causal del merge GPTQ BF16 sobre el mismo `checkpoint-358` eleva Macro Pass@1 de 26,00% (Simple BF16) a 31,02% (+5,02 pp), Standard Pass@1 de 42,28% a 48,15% y Combined Micro Pass@1 de 39,03% a 44,72%. El modelo base en modo Thinking-OFF obtiene 21,45% de Macro Pass@1, frente al 28,55% del checkpoint con Thinking-ON. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~8.000 millones de parametros, en `bfloat16` se requieren aproximadamente 16 GB solo para pesos, mas overhead de KV cache; con contexto de 24.576 tokens el consumo crece de forma significativa.
- GPU recomendadas: H200 (usada en entrenamiento y evaluacion), A100 80 GB, H100 80 GB. Para cuantizaciones de 8 bits o 4 bits podria caber en GPUs consumer de 24 GB, aunque no se documentan pesos GGUF ni AWQ/GPTQ de inferencia.
- En consumer GPU: no confirmado con los formatos publicados; el checkpoint safetensors en bf16 no cabe en GPUs de 8-16 GB.
- Opciones de despliegue: transformers (libreria declarada); la evaluacion usa un servidor compatible con endpoints con `--enable-prefix-caching` y `max_model_len=24576`, compatible con vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: la evaluacion completa de 1.440 generaciones verificadas por compilador tarda 25,03 minutos en una H200 con concurrencia 96; el modo thinking genera aproximadamente 4.600 tokens de completion por tarea frente a ~1.800 en el checkpoint hermano Thinking-OFF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Revenant-E4B-Thinking | 7.996.156.490 totales | no disponible (evaluado a 24.576) | Descompilacion C11 con GRPO | Gemma | Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base generalista | Gemma | Hugging Face |
| johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged | mismo base | no disponible | Descompilacion Thinking-OFF (26,62% Macro Pass@1) | Gemma | Hugging Face |

No se dispone de datos de otros modelos de descompilacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles y codigo; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion en la reconstruccion: el codigo generado puede compilar y pasar tests sin ser semanticamente equivalente al binario original; la verificacion por compilador no prueba equivalencia funcional completa.
- El rendimiento absoluto es moderado: 28,55% de Macro Pass@1 y 47,38% en el conjunto Standard, por lo que no es apto para descompilacion totalmente automatizada sin revision humana.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos en https://ai.google.dev/gemma/terms antes de uso en produccion.
- El modo thinking incrementa mucho el coste de inferencia (~4.600 tokens de completion por tarea); para baja latencia existe el checkpoint hermano Thinking-OFF.
- No se documentan pesos cuantizados para despliegue en hardware limitado.
- El checkpoint se ha validado sobre un conjunto propio de 240 tareas; la generalizacion a otros compiladores, arquitecturas o convenciones de llamada no esta demostrada.
- Sesgos conocidos: no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johmaru/revenant-e4b-thinking
- Checkpoint hermano Thinking-OFF: https://huggingface.co/johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged
- Writeup tecnico: https://huggingface.co/spaces/johmaru/halo-gemma4-decompile-writeup
- Dataset de entrenamiento: https://huggingface.co/datasets/johmaru/gemma-decompile-halo
- Dataset de evaluacion: https://huggingface.co/datasets/johmaru/gemma-decompile-eval
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
