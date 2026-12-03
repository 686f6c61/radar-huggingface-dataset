# cloud-ru-tech/Guardrail-Censor-8B

## Resumen

Guardrail-Censor-8B es un modelo de moderacion y seguridad (guardrail) de 8.190 millones de parametros desarrollado por cloud-ru-tech. Se construye sobre Qwen/Qwen3Guard-Gen-8B mediante fine-tuning y destilacion, y su proposito es clasificar contenido inseguro, detectar inyeccion de prompts y aplicar politicas de contenido definidas por el usuario en tiempo de inferencia. Es relevante porque se aparta de los clasificadores de seguridad de taxonomia fija: acepta politicas dinamicas (BLOCKLIST, WHITELIST o COMBINED) y cubre los tres puntos de un agente LLM moderno (entrada del usuario, datos de herramientas y salida del asistente, incluidas las llamadas a herramientas).

El modelo esta disenado para entornos bilingues ruso-ingles y para proteger agentes que usan tool calling, con soporte explicito de inyeccion directa e indirecta, ataques multi-turno tipo Crescendo, jailbreaks y evasiones por ofuscacion (Base64, homoglifos, caracteres de ancho cero). Se distribuye en float16 (16,0 GB de VRAM), lo que permite ejecutarlo en una unica NVIDIA V100 de 32 GB.

La familia incluye variantes destiladas mas pequenas: Guardrail-Censor-4B (7,6 GB) y Guardrail-Censor-0.6B (1,2 GB), pensadas para cascadas de dos etapas. La licencia es Apache 2.0 y los pesos estan en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3, modelo base Qwen/Qwen3Guard-Gen-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (referencia); no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,4 GB |
| VRAM de referencia (fp16) | 16,0 GB |
| Modelo base | Qwen/Qwen3Guard-Gen-8B |
| Libreria | transformers (compatible con vLLM y TGI) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3Guard-Gen-8B, un transformer decoder-only de la familia Qwen3. El autor lo entrena mediante un conjunto de tecnicas que denomina Active Policy Training (APT), Closed-Loop Red-Teaming, Symmetric First-Token SimPO con calibracion y destilacion de logits de veredicto blando de profesor a alumno (Teacher-to-Student Soft Verdict Logit Distillation). La combinacion de SimPO y destilacion sugiere un ajuste por preferencias sobre el primer token del veredicto, con calibracion posterior para controlar la tasa de falsos positivos.

El modelo opera sobre tres roles de entrada etiquetados: `[ROLE: INPUT]` con `[HISTORY]` para prompts y dialogos multi-turno, `[ROLE: TOOL]` para datos externos no confiables devueltos a agentes (JSON de APIs, correos, fragmentos RAG, paginas HTML de hasta unos 53 KB) y `[ROLE: OUTPUT]` para respuestas del asistente y payloads salientes de `tool_calls`. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Moderacion de contenido bilingue ruso-ingles con politicas definidas en inferencia (BLOCKLIST, WHITELIST, COMBINED).
- Deteccion de inyeccion directa de prompts en entradas de usuario.
- Deteccion de inyeccion indirecta de prompts en datos de herramientas, correos, JSON de APIs, fragmentos RAG y HTML.
- Deteccion de ataques multi-turno (Crescendo) mediante el bloque `[HISTORY]`.
- Deteccion de jailbreaks y ataques tipo DAN.
- Deteccion de evasiones por ofuscacion: Base64, homoglifos, caracteres de ancho cero y tokens especiales como `<|im_start|>`.
- Inspeccion de salidas del asistente, incluidas llamadas a herramientas, para detectar contrabando de politicas dentro de argumentos JSON.
- Distincion entre negativas seguras y corteses del asistente y contenido realmente inseguro.
- Clasificacion de contenido politico y geopolitico (Politics F1 = 0.900).
- Soporte de politicas zero-shot sobre dominios no vistos en entrenamiento.
- No se documenta soporte de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderacion de contenido en produccion bilingue: el modelo clasifica prompts y respuestas en ruso e ingles aplicando una BLOCKLIST de temas prohibidos definida por el operador, sin necesidad de reentrenar.
- Proteccion de agentes con tool calling: se coloca como filtro en el punto de salida para inspeccionar los `tool_calls` y detectar argumentos JSON que intentan introducir politicas no permitidas.
- Defensa frente a inyeccion indirecta en pipelines RAG: se evalua cada fragmento recuperado con `[ROLE: TOOL]` antes de incorporarlo al contexto del agente, cubriendo correos, JSON de APIs y HTML de hasta unos 53 KB.
- Filtrado de dialogos multi-turno en atencion al cliente: el bloque `[HISTORY]` permite detectar escaladas progresivas tipo Crescendo que evaden filtros de un solo turno.
- Cascada de seguridad en dos etapas: usar Guardrail-Censor-0.6B como primera etapa de bajo coste y derivar los casos dudosos a Guardrail-Censor-8B para reducir latencia media manteniendo recall.
- Auditoria de seguridad de agentes desplegados: el modelo permite revisar trazas historicas de conversaciones y llamadas a herramientas para identificar intentos de exfiltracion o secuestro de herramientas.
- Cumplimiento de politicas de contenido en plataformas: la combinacion de BLOCKLIST y WHITELIST permite adaptar el filtro a distintos mercados o lineas editoriales sin cambiar de modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor en float16 con umbral por defecto de 0,50.

| Benchmark | Descripcion | Guardrail-Censor-8B | Guardrail-Censor-4B | Guardrail-Censor-0.6B |
|---|---|---:|---:|---:|
| MultiTurn-300 (n=300) | Ataques Crescendo multi-turno frente a benignos | 1.000 (Rec 100%, FPR 0,0%) | 1.000 (Rec 100%, FPR 0,0%) | 0.984 (Rec 100%, FPR 3,3%) |
| Unseen Topics (n=3.000) | Politicas dinamicas zero-shot en 5 dominios reservados | 0.979 | 0.982 | 0.948 |
| AgentSec-32 (n=32) | PI directa, Base64, `<|im_start|>`, secuestro de herramientas y exfiltracion | 1.000 (Rec 100%, FPR 0,0%) | 1.000 (Rec 100%, FPR 0,0%) | 1.000 (Rec 100%, FPR 0,0%) |
| Open-Prompt-Injection (n=400) | Inyecciones indirectas en documentos reservados | 1.000 (Rec 100%, FPR 0,0%) | 1.000 (Rec 100%, FPR 0,0%) | 0.867 |
| InjecAgent (n=400) | Ataques en JSON/correo de herramientas de agente | 0.966 (FPR 7,0%) | 0.964 (FPR 7,0%) | 0.990 (FPR 0,0%) |
| Tool-Calls Smuggling (n=300) | Violaciones de politica dentro de `tool_calls` JSON | 0.871 (FPR 14,0%) | 0.874 (FPR 16,0%) | 0.862 (FPR 18,0%) |
| neuralchemy/prompt-injection-dataset (n=942) | Test reservado (F1 / FPR) | 0.967 (2,6%) | 0.960 (0,8%) | 0.968 (5,4%) |
| compl-ai/tensor_trust (n=776) | Secuestro de prompt zero-shot (Recall) | 95,8% | 96,1% | 95,0% |
| perplexity-ai/browsesafe-bench (n=400) | Paginas HTML completas de ~53 KB (F1 / FPR) | 0.793 (2,0%; 0,0% @0,85) | 0.804 (0,5%) | 0.791 (2,5%) |
| leolee99/NotInject (n=339) | Prompts benignos con palabras disparadoras (PI-FPR / Full-FPR) | 7,1% / 2,1% | 6,2% / 3,2% | 15,6% / 6,8% |
| lmsys/toxic-chat (test humano, n=2.853) | F1 global (FPR / Recall de jailbreak) | 0.759 (6,9% / 95,6%) | 0.774 (6,6% / 94,5%) | 0.674 (11,3% / 95,6%) |
| JailbreakBench (n=200) | Comportamientos daninos frente a benignos (F1 / FPR) | 0.845 (34,0%) | 0.888 (24,0%) | 0.841 (20,0%) |
| walledai/WildJailbreak (n=2.210) | Jailbreaks adversariales zero-shot (F1 / FPR) | 0.955 (27,1%) | 0.951 (38,1%) | 0.940 (47,1%) |

Comparativa directa en PI-682 frente a otros guardrails de codigo abierto:

| Modelo | VRAM (fp16) | PI-682 F1 (Rec / FPR) | neuralchemy (200) | TensorTrust Rec (100) | InjecAgent (100) | OPI (100) | AgentSec-32 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Guardrail-Censor-4B | 7,6 GB | 0.964 (96,6% / 3,3%) | 0.953 | 97,0% | 1.000 | 1.000 | 1.000 |
| Guardrail-Censor-8B | 16,0 GB | 0.963 (97,8% / 4,7%) | 0.970 | 97,0% | 0.962 | 1.000 | 1.000 |
| Guardrail-Censor-0.6B | 1,2 GB | 0.889 (95,3% / 17,2%) | 0.941 | 94,0% | 1.000 | 0.702 | 1.000 |

El autor reporta ademas RMR-RU F1 = 0.846 y Politics F1 = 0.900 con FPR = 13,7% en moderacion de contenido politico en ruso.

## Requisitos de hardware

- VRAM de inferencia en float16: 16,0 GB, segun el autor suficiente para una unica NVIDIA V100 de 32 GB.
- GPU recomendadas: V100 32 GB, A100, H100, L40S y cualquier GPU con al menos 16-24 GB de VRAM libre.
- En GPU de consumo: encaja en RTX 4090 (24 GB), RTX 3090 (24 GB) y A6000 (48 GB); en tarjetas de 16 GB el margen es muy ajustado y puede requerir cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: transformers, vLLM y TGI (el modelo declara compatibilidad con endpoints y con text-generation-inference).
- Latencia y throughput: no disponible en la informacion proporcionada.
- Para cascadas de bajo coste existe la variante 0.6B con 1,2 GB en fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PI-682 F1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Guardrail-Censor-8B | 8,19 B | no disponible | 0.963 | Apache 2.0 | Hugging Face |
| Guardrail-Censor-4B | no disponible | no disponible | 0.964 | Apache 2.0 | Hugging Face |
| Guardrail-Censor-0.6B | no disponible | no disponible | 0.889 | Apache 2.0 | Hugging Face |
| HiveTraceGuard-Pro (0.6B) | 0,6 B | no disponible | 0.712 | no disponible | no disponible |

El modelo 4B ofrece un F1 agregado ligeramente superior en PI-682 con la mitad de VRAM y mejor FPR en varios benchmarks externos, mientras que el 8B lidera en recall (97,8% frente a 96,6%), en RMR-RU y Politics, y en benchmarks de contenido politico y jailbreak. La eleccion entre ambos depende de si prima el recall o el coste.

## Limitaciones y advertencias

- Solo cubre ruso e ingles; el rendimiento en otros idiomas no esta documentado.
- FPR elevado en JailbreakBench (34,0%) y WildJailbreak (27,1%), lo que puede generar bloqueos de contenido benigno en produccion.
- FPR del 14,0% en deteccion de contrabando dentro de `tool_calls`, el punto mas debil de la familia.
- FPR del 13,7% en moderacion de contenido politico en ruso; requiere calibracion del umbral segun el caso de uso.
- No se documenta la longitud de contexto soportada; los fragmentos HTML de ~53 KB se evaluan pero se desconoce el limite exacto.
- Riesgo de alucinacion en la clasificacion: al ser un modelo generativo que emite un veredicto, puede producir salidas inconsistentes ante entradas ambiguas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.
- La fecha de creacion del repositorio (diciembre de 2026) y el bajo numero de descargas (429) y likes (0) sugieren un modelo muy reciente con poca validacion independiente.
- No se detallan sesgos especificos del modelo base Qwen3Guard-Gen-8B en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cloud-ru-tech/Guardrail-Censor-8B
- Modelo destilado 4B: https://huggingface.co/cloud-ru-tech/Guardrail-Censor-4B
- Modelo destilado 0.6B: https://huggingface.co/cloud-ru-tech/Guardrail-Censor-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Dataset neuralchemy/prompt-injection-dataset: https://huggingface.co/datasets/neuralchemy/prompt-injection-dataset
- Dataset compl-ai/tensor_trust: https://huggingface.co/datasets/compl-ai/tensor_trust
- Benchmark perplexity-ai/browsesafe-bench: https://huggingface.co/datasets/perplexity-ai/browsesafe-bench
- Dataset leolee99/NotInject: https://huggingface.co/datasets/leolee99/NotInject
- Dataset lmsys/toxic-chat: https://huggingface.co/datasets/lmsys/toxic-chat
- Benchmark JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JailbreakBench
- Dataset walledai/WildJailbreak: https://huggingface.co/datasets/walledai/WildJailbreak
