# Kotobami/Bamii

## Resumen

Bamii es un adaptador LoRA de tipo QLoRA entrenado por el usuario Kotobami sobre el modelo base `nvidia/Nemotron-Cascade-8B`, un modelo de razonamiento integrado de NVIDIA cuya arquitectura se apoya en Qwen3-8B-Base y que se describe en el paper arXiv:2512.13607. El adaptador se ha entrenado con 500 ejemplos de instrucciones en japones procedentes del dataset `llm-jp/magpie-sft-v1.0`, en una unica epoca y sobre una GPU Tesla T4 de 15 GB, por lo que se presenta explicitamente como una version de prueba (PoC) y no como un modelo listo para produccion.

El problema que aborda es concreto: el modelo base mostraba degradacion multilingue y bucles de repeticion de caracteres al generar en japones, ademas de no cerrar correctamente el bloque de razonamiento en modo thinking. Tras el ajuste fino, el autor reporta que el adaptador recupera la coherencia en japones, completa el bloque de razonamiento con sus etiquetas think y resuelve correctamente problemas matematicos planteados en ese idioma, aunque persisten algunos fallos residuales en el modo sin razonamiento.

El interes de esta ficha es doble: por un lado documenta una tecnica de ajuste fino de bajo coste (4-bit NF4, LoRA r=16, 43,6 M de parametros entrenables, unos 17,5 minutos de entrenamiento) y, por otro, describe soluciones practicas a problemas de desbordamiento en fp16 en la capa 35 del modelo base, un detalle tecnico poco habitual y relevante para quien quiera reproducir el proceso en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `nvidia/Nemotron-Cascade-8B` (base Qwen3-8B-Base) |
| Parametros totales | 8B en el modelo base; adaptador LoRA con 43,6 M de parametros entrenables (0,53 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `max_length=2048`) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (`bitsandbytes`), calculo en fp16; pesos del adaptador en safetensors |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | NVIDIA Open Model License (heredada del modelo base); dataset de entrenamiento Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `nvidia/Nemotron-Cascade-8B`, un transformer decoder-only de 8B parametros derivado de Qwen3-8B-Base y presentado por NVIDIA como modelo de razonamiento integrado con modos thinking y no-thinking controlados mediante los sufijos `/think` y `/no_think` al final del prompt del usuario, siguiendo el formato ChatML. El adaptador LoRA usa r=16, alpha=32, dropout 0,05 y se aplica a las proyecciones `q/k/v/o/gate/up/down_proj`, con 43,6 M de parametros entrenables sobre un total de 8B.

El entrenamiento consistio en SFT supervisado con `completion_only_loss=True` (la perdida se calcula solo sobre la respuesta del asistente), 1 epoca, 63 pasos, learning rate 2e-4 con schedule cosine y warmup de 5 pasos, `paged_adamw_8bit`, gradient checkpointing y batch efectivo de 8. Los datos son los primeros 500 ejemplos de `llm-jp/magpie-sft-v1.0` con longitud inferior a 2048 tokens (media 395,9 tokens, maximo 931). La perdida de entrenamiento paso de 3,2861 a 1,7667 (media 2,0233) y la precision por token de 54 % a 64 %, con un pico de VRAM de 11,18 GB.

Dos innovaciones tecnicas destacan en la model card. La primera es la proteccion en fp32 de la capa 35 `mlp.down_proj`: el modelo base, entrenado originalmente en bfloat16, produce salidas de hasta ~197.000 en esa capa, lo que desborda el limite de fp16 (65.504) y genera `inf` y `grad_norm=nan`; el autor desactiva autocast solo en esa capa y mantiene el resto en fp16. La segunda es un workaround para `trl 1.19`, cuyo `SFTTrainer` convertia los pesos LoRA a bfloat16 de forma incondicional y rompia el `GradScaler` en fp16; la solucion fue restaurar los pesos entrenables a float32 antes del entrenamiento.

## Capacidades

- Generacion de texto conversacional en japones e ingles con formato ChatML.
- Razonamiento en dos modos: thinking (con etiquetas think) y no-thinking, controlados mediante `/think` y `/no_think`.
- Razonamiento matematico basico: el autor verifica la resolucion correcta de un sistema de ecuaciones lineales planteado como problema verbal en japones.
- Instrucciones en japones con listas y formato estructurado (el ejemplo de las cuatro estaciones y alimentos de temporada se completa correctamente).
- Correccion de la degradacion multilingue del modelo base: reduce la mezcla espuria de chino, ruso, tailandes y aleman en salidas japonesas.
- Eliminacion de bucles de repeticion de caracteres que afectaban al modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en japones: el adaptador permite desplegar un chatbot con contexto multi-turno en formato ChatML sobre el modelo base cuantizado a 4 bits, adecuado para validar flujos de producto antes de invertir en un ajuste fino a mayor escala.
- Evaluacion de estrategias de ajuste fino de bajo coste: sirve como referencia reproducible para equipos que quieran adaptar un modelo de 8B a un idioma concreto usando una unica GPU T4 de 15 GB y menos de 20 minutos de entrenamiento.
- Correccion de sesgos linguisticos del modelo base: util para estudiar como un SFT pequeno (500 ejemplos) mitiga la contaminacion multilingue y los bucles de repeticion en generacion japonesa, un fenomeno documentado en la propia model card.
- Generacion de contenido educativo en japones: el modelo produce listas estructuradas (por ejemplo, estaciones y alimentos de temporada) y resuelve problemas matematicos verbales con explicacion paso a paso en modo thinking.
- Investigacion sobre modos de razonamiento: permite comparar el comportamiento de `/think` frente a `/no_think` en el mismo prompt y medir la transferencia entre modos, ya que el autor observa mejora en thinking pese a entrenar solo con datos no-thinking.
- Base para un ajuste fino posterior en produccion: el adaptador puede servir como punto de partida (warm start) para un SFT con un dataset mayor y validacion humana, dado que su naturaleza de PoC limita su uso directo en entornos reales.
- Docencia y divulgacion tecnica: el codigo de inferencia incluido, con la proteccion fp32 de la capa 35, es un ejemplo practico de depuracion de desbordamientos numericos en cuantizacion 4-bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de entrenamiento y una comparacion cualitativa antes/despues en dos preguntas:

| Metrica | Valor |
|---|---|
| Train loss (inicio → fin) | 3,2861 → 1,7667 (media 2,0233) |
| Precision por token (inicio → fin) | 54,0 % → 64,0 % |
| Pasos de entrenamiento | 63 (1 epoca) |
| Duracion del entrenamiento | ~17,5 minutos |
| VRAM maxima durante entrenamiento | 11,18 GB |
| Parametros entrenables | 43,6 M (0,53 %) |

| Prueba cualitativa | Base 4-bit | Tras QLoRA SFT |
|---|---|---|
| Q1 `/no_think` (estaciones y alimentos) | Colapso en chino con repeticion de caracteres, 112 tokens | Cuatro estaciones completas, 266 tokens |
| Q1 `/think` | Mezcla multilingue, etiquetas think sin cerrar, 140 tokens | Etiquetas think cerradas correctamente, 991 tokens |
| Q2 `/no_think` (sistema de ecuaciones) | Mezcla de ruso, tailandes, aleman y chino, 512 tokens | Mejora notable, con alguna repeticion residual |
| Q2 `/think` | Colapso con repeticion de caracteres, 368 tokens | Resolucion correcta (4 libros de bolsillo, 3 tomos), 956 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB en 4-bit NF4 con doble cuantizacion y calculo en fp16, segun el pico reportado durante el entrenamiento (11,18 GB); en fp16 sin cuantizar se requiere mas memoria, no cuantificada en la informacion disponible.
- GPU recomendadas: Tesla T4 (15 GB) es la referencia usada por el autor; tambien cabe en RTX 4090, RTX 3090, A100 y H100, aunque el adaptador no aporta requisitos adicionales sobre el modelo base.
- Cabe en GPU consumer: si, en tarjetas con al menos 12-16 GB de VRAM en configuracion 4-bit; en GPUs de 8 GB no hay datos que confirmen su viabilidad.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` + `accelerate` (combinacion documentada por el autor); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador PEFT requiere cargar el modelo base por separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de despliegue: es necesario aplicar la proteccion fp32 de la capa 35 `mlp.down_proj` para evitar desbordamientos en fp16, tal como muestra el codigo de ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kotobami/Bamii (este) | 8B base + 43,6 M LoRA | No disponible (entrenado a 2048) | ja, en | NVIDIA Open Model License | Hugging Face, adaptador PEFT |
| nvidia/Nemotron-Cascade-8B (base) | 8B | No disponible | Multilingue (incluye ja, en) | NVIDIA Open Model License | Hugging Face |
| Qwen3-8B-Base (origen arquitectonico) | 8B | No disponible | Multilingue | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Version de prueba (PoC): solo 500 ejemplos y 1 epoca; el autor advierte explicitamente de que no es un modelo listo para produccion.
- Persisten fallos residuales: mezcla ocasional de palabras en ingles y bucles de repeticion en modo `/no_think`.
- El modo `/think` mejora por transferencia desde datos no-thinking, pero no fue entrenado especificamente para razonamiento, por lo que su robustez no esta garantizada.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de veracidad; al ser un adaptador pequeno sobre un modelo de 8B, el riesgo es comparable al del base y no se mitiga con este entrenamiento.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; el dataset `llm-jp/magpie-sft-v1.0` puede introducir sesgos propios de su composicion.
- Limitaciones de idioma: el entrenamiento se limita a japones e ingles; el soporte de otros idiomas no esta validado y el base mostraba contaminacion multilingue.
- Restricciones de licencia: hereda la NVIDIA Open Model License, que impone condiciones de uso comercial distintas a las de una licencia Apache o MIT; es necesario revisar sus terminos antes de un uso empresarial.
- Requisito tecnico no trivial: sin la proteccion fp32 de la capa 35, la inferencia en fp16 puede producir `inf` y `nan`, lo que afecta a la reproducibilidad en despliegues estandar.
- Dependencia de la version de `trl` (1.19) y de `bitsandbytes` para reproducir el entrenamiento; cambios de version pueden romper los workarounds descritos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kotobami/Bamii
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-8B
- Paper del modelo base: https://arxiv.org/abs/2512.13607
- Dataset de entrenamiento: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
