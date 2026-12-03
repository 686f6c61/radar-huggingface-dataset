# bjo4/Inkling-2-Mini-TW-OpenTWBench

## Resumen

Inkling-2-Mini-TW-OpenTWBench es un ajuste fino (fine-tuning) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario bjo4. Se trata de un modelo de arquitectura MoE (mixture of experts) con 26.388 millones de parametros totales y aproximadamente 3.400 millones de parametros activos por pasada, orientado especificamente a conocimiento en chino tradicional (Taiwan), derecho estatutario, razonamiento de examenes nacionales y formato de salida estricto mediante la etiqueta `\boxed{X}` para la suite de evaluacion Twinkle Eval.

El modelo resuelve el problema de la contaminacion de datos en benchmarks de evaluacion: el autor documenta una auditoria de "zero-contamination" con una lista de bloqueo de tres capas aplicada contra los 22.021 items de OpenTWBench/tw-exam-bench-sample y los 1.696 items de OpenTWBench/tw-formosa-bench, eliminando 96 candidatos contaminados antes del entrenamiento. El conjunto de datos SFT limpio final consta de 5.355 items provenientes exclusivamente de seis datasets publicos en chino tradicional.

Es relevante en el contexto actual de evaluacion de modelos para lenguas de bajos recursos y soberania linguistica, ya que ofrece pesos completos en BF16 (11 shards, 49,18 GB) listos para evaluacion directa con vLLM o Transformers, con licencia Apache 2.0 que permite uso comercial. El modelo esta disenado para emitir razonamiento conciso en chino tradicional seguido de la respuesta final en formato `\boxed{X}` sin truncamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (MoE con bucle en las 12 capas centrales, 3x) |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | 3,4B por pasada; 5,4B efectivos via bucle 3x en capas 12 centrales |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); QLoRA durante entrenamiento (r=16, alpha=32) |
| Idiomas soportados | zh (chino tradicional de Taiwan), en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, 49,18 GB) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, una arquitectura MoE denominada `inkling2_loop` con 26,4B parametros totales y 3,4B activos por pasada. La innovacion principal de esta arquitectura es un bucle de tres pasadas sobre las 12 capas centrales, lo que eleva los parametros activos efectivos a 5,4B. El ajuste fino se realizo mediante QLoRA con rango 16 y alpha 32 sobre todas las capas de atencion y MLP del modulo de lenguaje, con 405.110.784 parametros entrenables (1,51% del total de 26.791.523.328), posteriormente fusionados en BF16 completo.

El entrenamiento consistio en 160 pasos de optimizador con tamano de lote efectivo 8 (1.280 muestras vistas), tasa de aprendizaje coseno de 0,00015 y una perdida media de 0,4313 (descendiendo de 1,1811 a 0,3039). Se ejecuto en una unica NVIDIA A100-SXM4-80GB en 21,5 minutos. El pool SFT limpio de 5.355 items se construyo exclusivamente a partir de seis datasets publicos en chino tradicional: zake7749/kyara-lite-1M-DPO-TMMLUPLUS, ikala/tmmluplus (solo splits train/validation), MrFrogIsMe/tw-bar-exam, lianghsun/tw-bar-examination-2020-chat (solo split train), lianghsun/tw-processed-law-article y twinkle-ai/tw-reasoning-instruct-50k. La descontaminacion aplico tres capas de verificacion: huella SHA-256 oficial de OpenTWBench, coincidencia de prefijos CJK normalizados de 16 y 20 caracteres, y coincidencia exacta de tallo CJK normalizado.

## Capacidades

- Generacion de texto y razonamiento en chino tradicional (Taiwan) e ingles.
- Razonamiento de examenes nacionales y conocimiento de derecho estatutario de Taiwan.
- Salida en formato estricto `\boxed{X}` compatible con Twinkle Eval, con `reasoning_effort` por defecto en `'low'` en el chat_template.jinja para emitir razonamiento conciso sin truncamiento.
- Capacidad de razonamiento multi-paso en chino tradicional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision: el codigo de ejemplo usa AutoModelForImageTextToText, pero no se documentan capacidades multimodales en la model card.
- Capacidades multilingues limitadas a zh y en segun los tags del modelo.

## Casos de uso

- Evaluacion de benchmarks de Taiwan: el modelo esta disenado para ejecutarse directamente sobre OpenTWBench/tw-formosa-bench y OpenTWBench/tw-exam-bench-sample con el prompt de sistema exacto de Twinkle Eval, emitiendo respuestas en `\boxed{X}` con una tasa de parseo del 96,25% en la evaluacion combinada.
- Investigacion sobre contaminacion de datos: sirve como referencia metodologica para estudios que requieren modelos entrenados con auditoria de descontaminacion documentada de tres capas, util para replicar protocolos de evaluacion limpia.
- Razonamiento sobre derecho de Taiwan: el ajuste sobre tw-processed-law-article y datasets de examenes de abogacia lo hace adecuado para tareas de consulta y razonamiento sobre articulado legal estatutario en chino tradicional.
- Generacion de respuestas para examenes nacionales: con 70,0% de precision estricta en 40 asignaturas de examenes nacionales, puede emplearse como baseline en sistemas de tutoria o generacion de material de estudio.
- Inferencia en produccion con vLLM: los pesos completos en BF16 (49,18 GB) permiten despliegue directo con vLLM o Transformers para servicios de generacion de texto en chino tradicional con baja latencia gracias a los 3,4B parametros activos por pasada.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato safetensors estandar, puede servir como punto de partida para ajustes adicionales en dominios especificos de Taiwan sin restricciones comerciales.
- Evaluacion comparativa de modelos MoE: util para estudiar el comportamiento de arquitecturas con bucle de capas en tareas de razonamiento linguistico de bajos recursos.

## Benchmarks y rendimiento

Resultados autoevaluados en pesos completos BF16 con Twinkle Eval (decodificacion greedy, prompt de sistema exacto):

| Eje OpenTWBench | Alcance de muestra | Precision estricta `\boxed{X}` | Tasa de parseo | Precision indulgente | Fuga a simplificado |
|---|---|---|---|---|---|
| OpenTWBench/tw-formosa-bench | 65 estratificados (5 x 13 categorias) | 52,31% (34/65) | 100,0% | 52,31% | 0,1282% |
| OpenTWBench/tw-exam-bench-sample | 40 asignaturas de examenes nacionales | 70,0% (28/40) | 92,5% | 72,5% | 0,0% |
| Media de dos ejes | 105 items en ambos ejes | 61,16% | 96,25% | no disponible | no disponible |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 49,18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para comodidad.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada en el entrenamiento), H100, o configuraciones multi-GPU.
- Cabe en consumer GPU: no en BF16 completo; seria necesario cuantizar a 4-bit o 8-bit (no se documentan pesos GGUF preexistentes en el repo).
- Opciones de despliegue: vLLM, Transformers (>= 5.24.0) con AutoModelForImageTextToText, TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Entrenamiento: se completo en una unica A100-SXM4-80GB en 21,5 minutos con QLoRA.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bjo4/Inkling-2-Mini-TW-OpenTWBench | 26,4B | 3,4B (5,4B efectivos) | no disponible | apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | 3,4B | no disponible | no disponible | Hugging Face |
| bjo4/Inkling-2-Mini-TW-Sovereign (LoRA + RAG) | 26,4B | 3,4B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal entre el modelo base y esta version es el ajuste fino para chino tradicional de Taiwan y el formato de salida Twinkle Eval; la variante Sovereign emplea LoRA y RAG en lugar de pesos fusionados completos.

## Limitaciones y advertencias

- Los benchmarks presentados son autoevaluados por el autor, no verificados de forma independiente; deben interpretarse con cautela.
- La evaluacion se realizo sobre muestras pequenas (65 y 40 items), lo que limita la significacion estadistica de los resultados.
- El modelo esta orientado casi exclusivamente a chino tradicional (Taiwan) e ingles; su rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en conocimiento legal y de examenes: no se documentan mecanismos de mitigacion mas alla del ajuste SFT.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Aunque la licencia es Apache 2.0, el modelo base thinkingmachines/Inkling-2-Mini tiene condiciones propias no detalladas; conviene verificar la compatibilidad antes de uso comercial.
- El uso de AutoModelForImageTextToText sugiere posible soporte multimodal no documentado; no asumir capacidades de vision sin verificacion.
- La tasa de parseo del 92,5% en examenes nacionales implica que un 7,5% de respuestas no siguen el formato `\boxed{X}`, lo que requiere manejo de errores en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bjo4/Inkling-2-Mini-TW-OpenTWBench
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante LoRA y RAG: https://huggingface.co/bjo4/Inkling-2-Mini-TW-Sovereign
- Articulo de investigacion: https://www.kuroshimae.cc/research/inkling-2-mini-tw-finetune
- Paper academico (PDF): https://www.kuroshimae.cc/papers/inkling-2-mini-tw-sovereign.pdf
