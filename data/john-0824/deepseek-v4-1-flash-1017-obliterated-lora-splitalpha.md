# john-0824/DeepSeek-V4.1-Flash-1017-Obliterated-LoRA-SplitAlpha

## Resumen

DeepSeek-V4.1-Flash-1017-Obliterated-LoRA-SplitAlpha es un adaptador LoRA de rango 8 publicado por el usuario john-0824 sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. No es un modelo completo, sino un conjunto de matrices B/A (10.808 tensores, 615 MB) que, al fusionarse con los pesos originales, elimina parcialmente el comportamiento de rechazo (refusal) del modelo base mediante una técnica de abliteration con selección de direcciones SOM (Space-Orthogonal Merge).

La relevancia de esta variante concreta reside en su compromiso entre supresión de rechazos y preservación de capacidades: reduce la tasa de refusal del 23,6% (configuración solo FP8) al 17,8% incorporando expertos enrutados FP4 con un factor α_fp4=0,75, mientras la divergencia KL frente al modelo original apenas sube de 0,036 a 0,040. El MMLU 0-shot se mantiene en 82,11% (±1,58 pp), estadísticamente indistinguible del 82,28% del modelo base.

El adaptador se distribuye bajo licencia MIT y está pensado para investigadores que trabajen con el checkpoint DeepSeek-V4.1-Flash-1017 en infraestructura que soporte cuantización FP8/FP4 (por ejemplo, sglang). El autor mantiene además una variante "primaria" con refusal del 0,19% pero con una divergencia KL mucho mayor (2,082).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 8 sobre transformer MoE (modelo base DeepSeek-V4.1-Flash-1017) |
| Parametros totales | No disponible (el adaptador contiene 10.808 tensores B/A; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se aplica sobre superficies FP8 (e4m3 con escalas de bloque 32×32 ue8m0) y FP4 (e2m1 con escalas por 32); tras la fusion deben recuantizarse con los esquemas originales |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`obliteration_lora_adapter.safetensors`, 615 MB) + `lora_manifest.json` |

## Arquitectura y entrenamiento

El adaptador no entrena un modelo desde cero: aplica una proyeccion de abliteration sobre los pesos del modelo base. Concretamente, para cada capa seleccionada se calcula P = I − α·DᵀD, donde D es una matriz de direcciones de rechazo y α controla la intensidad. La seleccion de direcciones emplea SOM: se puntuan 32 direcciones candidatas por capa segun la relacion entre senal de rechazo e impacto en la distribucion, y se eligen las 8 mejores. Se intervienen las capas 18 a 31 (las 14 con mayor precision en la sonda de rechazo).

Las superficies modificadas son dos: por un lado, las FP8 (`o_b_proj` y `shared_experts.down_proj`) con α=0,8 y reescalado de norma por tensor; por otro, los expertos enrutados FP4 (`down_proj`, los 384 de cada capa) con α_fp4=0,75 y reescalado de norma a nivel de capa. El delta resultante se aproxima con LoRA de rango 8 por tensor, que captura mas del 99,9% de la norma del cambio previsto. La fusion se realiza en bf16 mediante `W_pristine += B @ A` sobre las claves del checkpoint original, seguidas de recuantizacion con los esquemas de bloque originales.

## Capacidades

- El adaptador hereda las capacidades del modelo base DeepSeek-V4.1-Flash-1017; la model card no las detalla, por lo que no se pueden enumerar con precision a partir de la informacion disponible.
- Modifica el comportamiento de rechazo: reduce la tasa de refusal medida en 1.024 prompts del 23,6% al 17,8% respecto a la variante solo FP8.
- Preserva el rendimiento en conocimiento general: MMLU 0-shot de 82,11% frente a 82,28% del original.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo thinking para el modelo base.
- El soporte multilingue del adaptador no esta documentado; depende integramente del modelo base.

## Casos de uso

- Investigacion sobre alineacion y refusal: el adaptador permite estudiar como varian las tasas de rechazo al modificar superficies FP8 y FP4 de forma controlada, con metricas de KL y refusal documentadas para cada configuracion del barrido.
- Analisis de compromiso capacidad-seguridad: al ofrecer un punto intermedio (KL 0,040, refusal 17,8%) frente a la variante agresiva (KL 2,082, refusal 0,19%), sirve para trazar curvas de Pareto entre supresion de rechazos y preservacion de distribucion.
- Evaluacion de tecnicas de merge SOM: los manifiestos y estadisticas de captura por grupo permiten reproducir y auditar el metodo de seleccion de direcciones en un modelo MoE de gran escala.
- Experimentos de cuantizacion mixta FP8/FP4: el adaptador toca explicitamente ambas superficies, lo que lo hace util para validar pipelines de recuantizacion blockwise en infraestructura sglang.
- Benchmarking de robustez: comparar MMLU y otras tareas entre el modelo original, esta variante y la primaria permite medir el coste real de la abliteration parcial.
- Docencia y divulgacion tecnica: como ejemplo reproducible de adaptador LoRA de bajo rango (615 MB) que modifica un modelo mucho mayor sin reentrenar.

## Benchmarks y rendimiento

| Config | FP8 α | FP4 α | Capas | KL | Refusal (1024) | MMLU |
|---|---|---|---|---|---|---|
| Full surgery (primaria) | 1,0 | 1,0 | 38 | 2,082 | 0,19% (74k) | 82,81% |
| SOM, FP8+FP4 uniforme α=0,8 | 0,8 | 0,8 | 14 | 0,412 | 3,5% | 82,81% |
| KL-Target (solo FP8) | 0,8 | — | 14 | 0,036 | 23,6% | — |
| Esta variante (split-α) | 0,8 | 0,75 | 14 | 0,040 | 17,8% | 82,11% |

Barrido de α_fp4 con FP8 α=0,8 y capas 18-31 fijas: α_fp4=0,6 → KL 0,0387, refusal 20,8%; α_fp4=0,7 → KL 0,0396, refusal 19,6%; α_fp4=0,75 → KL 0,0404, refusal 17,8% (seleccionado). La contribucion FP4 al KL se mantiene en torno a 0,004 para α_fp4 ≤ 0,75. El MMLU se midio con 570 preguntas (57 materias × 10) mediante lm-eval en modo local-completions contra el modelo servido con sglang; el error estandar es de ±1,58 pp.

## Requisitos de hardware

- El adaptador en si ocupa 615 MB y puede almacenarse y manipularse en cualquier equipo; la fusion se realiza en bf16 sobre los pesos del modelo base.
- Los requisitos de VRAM vienen determinados por el modelo base DeepSeek-V4.1-Flash-1017, cuyas dimensiones no se detallan en la informacion disponible.
- El autor referencia despliegue con sglang para las mediciones; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Tras la fusion es necesario recuantizar las superficies FP8 y FP4 modificadas con los esquemas blockwise originales, lo que exige soporte de estas cuantizaciones en el stack de inferencia.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Refusal | KL | Licencia |
|---|---|---|---|---|---|---|
| Esta variante (split-α) | LoRA abliteration | Adaptador rango 8 | No disponible | 17,8% | 0,040 | MIT |
| DeepSeek-V4.1-Flash-1017-Obliterated (primaria) | Abliteration completa | Adaptador | No disponible | 0,19% | 2,082 | No disponible |
| KL-Target (solo FP8) | Abliteration parcial | Adaptador | No disponible | 23,6% | 0,036 | No disponible |
| DeepSeek-V4.1-Flash-1017 (base) | Modelo original | No disponible | No disponible | No disponible | 0 (referencia) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere el checkpoint DeepSeek-V4.1-Flash-1017 y un proceso de fusion mas recuantizacion para funcionar.
- La abliteration elimina barreras de rechazo de forma deliberada; el modelo resultante puede generar contenido que el original rechazaria, con implicaciones eticas y legales para quien lo despliegue.
- La tasa de refusal del 17,8% se midio sobre un conjunto de 1.024 prompts; no hay garantia de que se generalice a otros dominios o idiomas.
- La divergencia KL de 0,040 implica un cambio de distribucion no nulo; pueden aparecer degradaciones en tareas no cubiertas por el MMLU.
- El MMLU se evaluo con solo 570 preguntas, lo que limita la resolucion para detectar diferencias pequenas de capacidad.
- No se documentan sesgos especificos, limitaciones de contexto ni idiomas soportados en la informacion disponible.
- La licencia MIT se aplica al adaptador; las condiciones del modelo base deben verificarse por separado.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion independiente de los resultados reportados.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/john-0824/DeepSeek-V4.1-Flash-1017-Obliterated-LoRA-SplitAlpha
- Variante primaria (refusal 0,19%): https://huggingface.co/john-0824/DeepSeek-V4.1-Flash-1017-Obliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
