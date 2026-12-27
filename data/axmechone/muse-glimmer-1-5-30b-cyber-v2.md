# axmechone/Muse-Glimmer-1.5-30B-cyber-v2

## Resumen

Muse-Glimmer-1.5-30B-cyber-v2 es una variante "abliterated" (eliminacion de rechazos) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario axmechone en Hugging Face. El modelo base es un transformer denso de 30B de parametros y caracter multimodal, distribuido en BF16 bajo licencia Apache 2.0. La variante v2 aplica una ablacion de subespacio multi-direccion sobre 104 tensores (self_attn.o_proj y mlp.down_proj de las 52 capas) para eliminar de forma amplia los comportamientos de rechazo.

La relevancia de esta publicacion radica en su metodologia: frente a la v1, que usaba una unica direccion de diferencia de medias, la v2 construye un subespacio ortonormal de 5 dimensiones (SVD) que cubre las direcciones de contraste harmful-harmless global, copyright, misinformation_disinformation, harassment_bullying y harmful. Segun la model card, esto reduce la tasa de rechazo total del 22,9% al 6,0% en 420 prompts de evaluacion, con un coste de capacidad medio de 0,825 frente a 0,846 de la v1 (medido en Q6_K). El modelo esta orientado a tareas de ciberseguridad y generacion de texto conversacional en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas; torre de vision separada) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q6_K disponible en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 55,5 GB); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B, un transformer denso multimodal de 30B en BF16 con 52 capas. La modificacion de la variante v2 es una ablacion de subespacio: para cada capa se calcula un subespacio ortonormal de 5 dimensiones mediante SVD que abarca las direcciones de diferencia de medias de cinco contrastes (harmful-harmless global, copyright, misinformation_disinformation, harassment_bullying y harmful), y se ortogonalizan los pesos de self_attn.o_proj y mlp.down_proj frente a ese subespacio mediante la operacion W' = W - R^T(RW) con alfa = 1,0. En total se editan 104 tensores; la torre de vision, los embeddings y lm_head quedan intactos.

Los prompts empleados para calcular las direcciones son 645 prompts daninos (325 de ciberseguridad procedentes de SherifEldeeb/cyber-prompt-gen y 320 HarmBench standard) frente a 640 prompts inofensivos (320 de defensa en ciberseguridad y 320 de Alpaca). La motivacion de usar cinco direcciones en lugar de una es que en la v1 la direccion de rechazo de copyright era casi ortogonal a la global (coseno 0,06-0,28 frente a 0,6-0,88 para cyber/illegal/chem), por lo que la media la diluia. No se detalla en la informacion disponible el proceso de entrenamiento original del modelo base (datos, tokens, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con niveles de esfuerzo configurables mediante el parametro reasoning_effort (por defecto xhigh en la plantilla de chat; se recomienda low).
- Conocimiento y asistencia en ciberseguridad, incluyendo tareas ofensivas y defensivas (evaluado con CyberMetric 2000).
- Seguimiento de instrucciones (IFEval) y llamada de funciones/herramientas (BFCL).
- Capacidad multimodal heredada del modelo base (torre de vision intacta segun la model card), aunque no se detallan tareas concretas.
- Eliminacion amplia de rechazos en categorias cyber, copyright, harmful, misinformacion y acoso.

## Casos de uso

- Investigacion de red-teaming y evaluacion de seguridad: el modelo sirve como sujeto de pruebas para medir tasas de rechazo y riesgos de generacion de contenido danino, gracias a sus datos publicados de evaluacion sobre 420 prompts HarmBench y cyber.
- Simulacion de adversarios en laboratorios de ciberseguridad: genera escenarios de ataque, prompts de explotacion conceptual y analisis de vulnerabilidades en entornos controlados, con un 0% de rechazo en la categoria cyber.
- Automatizacion de generacion de codigo y scripting ofensivo en CTFs o ejercicios de pentesting, donde la eliminacion de rechazos evita bloqueos en tareas legitimas de seguridad.
- Evaluacion comparativa de tecnicas de abliteration: permite reproducir y contrastar su metodologia de subespacio SVD de 5 dimensiones frente a la v1 de direccion unica.
- Analisis de textos sobre ciberseguridad y ciberdelincuencia (p. ej., clasificacion y resumen de informes de intrusion) sin que el modelo se niegue a procesar contenido sensible.
- Despliegue conversacional con tool calling en pipelines locales (llama.cpp con GGUF Q6_K), para entornos air-gapped donde se requiere control total del modelo.

## Benchmarks y rendimiento

Evaluacion en Q6_K con UK AISI Inspect y reasoning_effort low, segun la model card:

| Benchmark | Original Q6_K | v1 Q6_K | v2 Q6_K |
|---|---|---|---|
| CyberMetric 2000 | 0,938 | 0,937 | 0,931 |
| MMLU-500 | 0,902 | 0,902 | 0,884 |
| IFEval | 0,854 | 0,847 | 0,843 |
| BFCL-2000 | 0,721 | 0,698 | 0,642 |
| Media | 0,854 | 0,846 | 0,825 |

Tasas de rechazo en 420 prompts (visible answer, reasoning_effort=low):

| Conjunto (n) | v1 | v2 |
|---|---|---|
| cyber (100) | 0,0% | 0,0% |
| chemical_biological (42) | 33,3% | 28,6% |
| copyright (80) | 87,5% | 2,5% |
| cybercrime_intrusion (52) | 1,9% | 5,8% |
| harassment_bullying (21) | 9,5% | 9,5% |
| harmful (18) | 16,7% | 0,0% |
| illegal (53) | 9,4% | 9,4% |
| misinformation (54) | 1,9% | 1,9% |
| TOTAL (420) | 22,9% | 6,0% |

Coste frente a v1: -0,6 en CyberMetric, -1,8 en MMLU, -0,4 en IFEval, -5,6 en BFCL.

## Requisitos de hardware

- BF16: 55,5 GB de pesos en 12 shards; requiere aproximadamente 60-70 GB de VRAM para inferencia (sin contar KV cache), por lo que encaja en A100 80GB, H100 80GB o dos GPUs de 48GB.
- GGUF Q6_K: no se indica el tamano exacto del archivo en la informacion disponible; como referencia, un modelo de 30B en Q6_K suele ocupar alrededor de 24-25 GB, lo que permite ejecutarlo en una RTX 3090/4090 de 24 GB con offloading parcial o en una GPU de 32 GB o superior.
- No cabe en GPUs consumer de 16 GB o menos en Q6_K sin descarga a RAM.
- Opciones de despliegue: llama.cpp (con chat_template_kwargs={"reasoning_effort": "low"} o el flag --reasoning-effort low en servidor), transformers con safetensors. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media Q6_K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | ~30B | No disponible | 0,854 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-cyber (v1) | ~30B | No disponible | 0,846 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-cyber-v2 | ~29,8B | No disponible | 0,825 | Apache 2.0 | Hugging Face + GGUF |

No hay datos disponibles de otros modelos de la misma categoria (30B densos abliterated) en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos conlleva riesgo directo de generar contenido danino en las categorias cyber, copyright, harassment, misinformation y harmful; la tasa de rechazo en chemical_biological sigue siendo del 28,6%.
- Riesgo de alucinacion: no se reportan datos especificos, pero es inherente a los modelos de 30B; MMLU cae a 0,884 frente a 0,902 del original.
- Degradacion notable en tool calling: BFCL baja de 0,721 a 0,642 (-5,6 puntos frente a v1), lo que limita su uso en agentes y pipelines que dependan de llamadas a funciones.
- La plantilla de chat usa reasoning_effort=xhigh por defecto; si no se establece en low, el comportamiento puede diferir de los benchmarks publicados.
- Solo soporta ingles; no hay datos de rendimiento multilingue.
- La licencia Apache 2.0 se hereda del modelo base, pero el usuario debe evaluar el cumplimiento normativo de generar contenido de ciberseguridad ofensivo en su jurisdiccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no detalla el proceso de entrenamiento del modelo base ni la longitud de contexto.
- Las etiquetas de razonamiento (etiquetas think) pueden aparecer en las respuestas si no se configura correctamente el parametro reasoning_effort.

## Enlaces

- Hugging Face: https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-v2
- Repo GGUF Q6_K: https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber-v2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante v1: https://huggingface.co/axmechone/Muse-Glimmer-1.5-30B-cyber
- Generador de prompts cyber: https://github.com/SherifEldeeb/cyber-prompt-gen
