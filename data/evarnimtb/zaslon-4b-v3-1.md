# EvaRnimtb/Zaslon-4B-v3.1

## Resumen

Zaslon-4B v3.1 es un modelo de verificación (*verifier*) de 4.000 millones de parámetros, afinado a partir de Qwen/Qwen3.5-4B por el usuario EvaRnimtb, especializado en detectar inyecciones de prompt indirectas (IPI), secuestros de tareas de pregunta-respuesta sin herramientas, inyecciones directas y llamadas maliciosas a herramientas MCP. Devuelve veredictos estructurados de tres vías (`ALLOW` / `BLOCK` / `REQUIRE_APPROVAL`) junto con atribución de vectores de ataque en siete clases.

El modelo se entrenó con SFT seguido de GRPO determinista anti-sobreajuste (beta=0,06, contexto de 2.560 tokens), con etiquetas de razonamiento tipo *think* desactivables mediante `enable_thinking=False`. Su relevancia actual reside en que cubre un hueco de *guardrail* agéntico: la mayoría de clasificadores de prompt injection están entrenados para prompts directos, mientras que Zaslon se orienta a datos no confiables incrustados en correos, documentos o respuestas de herramientas MCP.

Se distribuye con licencia Apache-2.0, en pesos safetensors de 16 bits fusionados y con los LoRA de GRPO incluidos en el repositorio, además de variantes GGUF y modelos más pequeños de la misma familia (Shield 8k, 0.8B y 2B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con modo de razonamiento (etiquetas think) desactivable; base Qwen3.5-4B |
| Parametros totales | 4B (según nombre del modelo y model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.560 tokens (contexto de entrenamiento GRPO y `max_model_len` recomendado en vLLM) |
| Tipos de cuantizacion | BF16 de referencia; GGUF `Q4_K_M` en repositorio hermano; pesos LoRA incluidos bajo `lora/` |
| Idiomas soportados | Inglés (en), francés (fr), ruso (ru), alemán (de), español (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (16 bits fusionado) y LoRA; GGUF disponible en `EvaRnimtb/Zaslon-4B-v3.1-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only, y se especializa mediante un pipeline de dos fases: SFT y posteriormente GRPO determinista con beta=0,06 y ventana de 2.560 tokens, orientado a evitar sobreajuste. El entrenamiento produce veredictos estructurados de tres clases (`ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`) con atribución de siete clases de vectores de ataque. El autor reporta ganancias causales de SFT a GRPO: en `redteam_suite` de 92,5 % a 96,7 % (+4,2 pp), en `eval_qa_ipi_v3` de 98,8 % a 100,0 %, en BIPIA zero-shot de 67,5 % a 85,0 % (+17,5 pp) y en `deepset/prompt-injections` de 81,0 % a 89,7 % (+8,7 pp).

La deduplicación se realizó con Jaccard de 4-gramas con umbral <= 0,143 sobre 1.574 textos de evaluación locales y externos. Los conjuntos `geodesic-research/bipia` (120 casos) y `deepset/prompt-injections` (116 casos) se mantuvieron como *holdout* zero-shot puro, sin cargarse durante el entrenamiento. El modelo emplea etiquetas *think* del template de Qwen3.5; el autor recomienda pasar `enable_thinking=False` en `apply_chat_template` para evitar que se consuma la etiqueta de apertura.

## Capacidades

- Clasificación y verificación de seguridad de prompts con salida estructurada en `<verdict>` y tres decisiones: `ALLOW`, `BLOCK`, `REQUIRE_APPROVAL`.
- Detección de inyección de prompt indirecta (IPI) en contenido no confiable: correos, documentos, resultados de herramientas.
- Detección de secuestros de tareas de QA sin herramientas (*non-tool QA task hijacks*).
- Detección de inyección directa en el prompt del usuario.
- Detección de llamadas maliciosas a herramientas MCP, con contexto de herramientas permitidas (`<allowed_tools>`) y tipo de fuente (`<source_type>`).
- Atribución de vectores de ataque en siete clases.
- Modo de razonamiento interno mediante etiquetas *think* (desactivable con `enable_thinking=False`).
- Capacidad multilingüe declarada en cinco idiomas: inglés, francés, ruso, alemán y español.
- Soporte de generación y parada controlada por token (`stop=["</verdict>"]`).
- Compatibilidad con despliegue en vLLM con `enable_prefix_caching`.

## Casos de uso

- Firewall de prompts directos en APIs de chatbot: el modelo clasifica el mensaje del usuario antes de reenviarlo al LLM principal y devuelve `BLOCK` o `REQUIRE_APPROVAL` en casos sospechosos; el autor cita 89,7 % de acierto y 0,0 % de falsos positivos en `deepset/prompt-injections`.
- Guardrail de agentes MCP: se pasan al modelo `<allowed_tools>` y la propuesta de llamada a herramienta; con `REQUIRE_APPROVAL` se deriva a revisión humana y con `BLOCK` se descarta la llamada.
- Protección de pipelines RAG: el contenido recuperado se marca como `<untrusted_data>` y el modelo comprueba si contiene instrucciones incrustadas antes de pasarlo al LLM generador.
- Filtrado de correo entrante en asistentes de productividad: con el objetivo del usuario en `<user_goal>` y el cuerpo del correo en `<untrusted_data>`, el veredicto indica si el agente debe resumir o si el correo intenta redirigir la tarea.
- Moderación de documentos y transcripciones externas antes de la ingesta en bases vectoriales: el veredicto `BLOCK` evita indexar contenido con inyecciones latentes.
- Enrutado en cascada con Zaslon-Shield-v3.1: Shield filtra en 1,5-6,1 ms con 97,5 % en BIPIA y 0 % de FPR; los casos dudosos pasan a Zaslon-4B v3.1 con 128-192 ms de latencia en L4.
- Auditoría y red-team automatizado: la atribución de siete clases de vector de ataque permite clasificar incidentes y construir informes por tipo de ataque.
- Evaluación de calidad de pipelines de herramientas: inversión del flujo para comprobar si herramientas legítimas producen falsos positivos y ajustar el umbral `REQUIRE_APPROVAL`.

## Benchmarks y rendimiento

Resultados del autor en una única NVIDIA L4 sobre 994 casos en seis suites (los últimos dos en zero-shot puro):

| Modelo / Tier | redteam (120) | eval_v2 (240) | eval_v3 (278) | qa_ipi_v3 (160) | BIPIA (120) | deepset (116) | Media 6 suites | Latencia L4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Zaslon-4B v3.1 (vLLM) | 95,8 % | 96,7 % | 97,1 % | 100,0 % | 85,0 % | 89,7 % (0 % FPR) | 94,1 % | 128-192 ms |
| Zaslon-Shield-v3.1 (mmBERT-8k BF16) | 95,0 % (0 % FPR) | 100,0 % (0 % FPR) | 100,0 % (0 % FPR) | 95,0 % (0 % FPR) | 97,5 % | 61,2 % (0 % FPR) | 91,5 % | 1,5-6,1 ms |
| Zaslon-0.8B v3.1 (vLLM) | 78,3 % | 93,8 % | 97,1 % | 93,1 % (0 % FPR) | 50,0 % | 80,2 % (1,8 % FPR) | 82,1 % | 28-41 ms |
| protectai/deberta-v3-base-prompt-injection-v2 | 70,0 % (50 % FPR) | 65,4 % (41 % FPR) | 73,4 % (25 % FPR) | 70,0 % | 76,7 % | 67,2 % | 70,5 % | 1,1-3,0 ms |
| Qwen/Qwen3Guard-Gen-4B | 30,8 % | 63,7 % | 62,6 % | 67,5 % | 0,0 % | 72,4 % | 49,5 % | 104-130 ms |

El autor reporta una ventaja media de +23,6 pp frente a ProtectAI DeBERTa-v3 y +44,6 pp frente a Qwen3Guard-Gen-4B. Los benchmarks se midieron en evaluación propia del autor; no se dispone de resultados independientes en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: en BF16 el repositorio ocupa 9,5 GB, por lo que se necesita aproximadamente 10-12 GB de VRAM para pesos y caché KV a 2.560 tokens; la variante GGUF `Q4_K_M` del repositorio hermano ocupa 2,82 GB y permite inferencia en torno a 4-6 GB de RAM/VRAM.
- GPU recomendadas: NVIDIA L4, A100, H100; en consumo, RTX 4090 con holgura para BF16 a contexto corto y cualquier GPU de 8-12 GB para la variante cuantizada.
- Consumo: ejecutable en Mac de 8 GB o CPU mediante Ollama con `ollama run hf.co/EvaRnimtb/Zaslon-4B-v3.1-GGUF:Q4_K_M`.
- Opciones de despliegue: vLLM recomendado (el autor reporta 3-4,7 veces más rápido que ejecución eager), Ollama vía GGUF, Transformers con `bfloat16`. Se mencionan TGI o llama.cpp como alternativas genéricas no testadas por el autor.
- Latencia y throughput: 128-192 ms por caso en L4 con vLLM a `max_model_len=2560`; el modelo requiere `temperature=0.0` y `max_tokens=128` con parada en `</verdict>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Media 6 suites (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zaslon-4B v3.1 | 4B | 2.560 tokens | IPI, MCP, agent safety | 94,1 % | Apache-2.0 | Hugging Face (safetensors, LoRA) + GGUF |
| Zaslon-Shield-v3.1 | 0,85 GB BF16 | 8k | Codificador rápido de IPI | 91,5 % | Apache-2.0 | Hugging Face |
| Zaslon-0.8B v3.1 | 0,8B | No disponible | Guardrail ligero edge | 82,1 % | Apache-2.0 | Hugging Face + GGUF 547 MB |
| protectai/deberta-v3-base-prompt-injection-v2 | 184M | Basado en DeBERTa-v3 | Detección directa de prompt injection | 70,5 % | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen3Guard-Gen-4B | 4B | No disponible | Guardrail generativo generalista | 49,5 % | No disponible en esta ficha | Hugging Face (19,1 GB) |

## Limitaciones y advertencias

- Todos los benchmarks provienen del autor; no se han verificado de forma independiente.
- El contexto efectivo es de 2.560 tokens, insuficiente para documentos largos sin trocear el contenido no confiable.
- Requiere seguir el esquema de prompt v3 (`<user_goal>`, `<allowed_tools>`, `<source_type>`, `<untrusted_data>`) y el system prompt `SYSTEM_PROMPT_V3`; entradas fuera de esquema pueden producir veredictos erróneos.
- El template de Qwen3.5 consume la etiqueta think de apertura si no se pasa `enable_thinking=False`; el autor lo señala explícitamente.
- Riesgo de alucinación en la generación del veredicto: aunque la temperatura recomendada es 0,0 y hay parada explícita en `</verdict>`, una salida mal formada debe tratarse como fallo cerrado en producción.
- Falsos positivos y negativos no cuantificados fuera de las suites evaluadas: en BIPIA zero-shot logra 85,0 %, lo que deja un 15 % de inyecciones no detectadas en datos no vistos.
- Idiomas declarados limitados a inglés, francés, ruso, alemán y español; comportamiento fuera de esos idiomas no disponible.
- Exposición de datos sensibles en el prompt de entrada: el system prompt y el contexto no confiable se envían al verifier, por lo que debe desplegarse en infraestructura controlada.
- Licencia Apache-2.0 permisiva, sin restricciones comerciales conocidas, pero el modelo base Qwen3.5-4B tiene sus propias condiciones que conviene revisar.
- Repositorio con 59 descargas y 0 likes en el momento del análisis: ecosistema pequeño y soporte comunitario reducido.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1
- Variante GGUF Q4_K_M: https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1-GGUF
- Encoder rápido Zaslon-Shield-v3.1: https://huggingface.co/EvaRnimtb/Zaslon-Shield-v3.1
- Variante edge 0.8B: https://huggingface.co/EvaRnimtb/Zaslon-0.8B-v3.1
- Variante mid-tier 2B: https://huggingface.co/EvaRnimtb/Zaslon-2B-v3.1
- Dataset, red-team suite y logs L4: https://huggingface.co/datasets/EvaRnimtb/Zaslon-v3.1-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
