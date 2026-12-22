# i1see1you/VirbiusGuard

## Resumen

VirbiusGuard es un modelo guardián (guard model) de 0,6B parámetros, desarrollado por el usuario i1see1you, especializado en clasificación de seguridad de entradas para agentes LLM y detección de inyección de prompts. Está afinado mediante LoRA (rank 32 / alpha 64) sobre Qwen3Guard-Gen-0.6B, que a su vez deriva de la familia Qwen3, y se distribuye bajo licencia Apache 2.0 con soporte bilingüe chino-inglés. Su función es actuar como barrera de entrada: recibe un texto y devuelve un JSON estricto con `hit_rule` (booleano) y `triggered_id` (una de 10 categorías de unsafe o safe).

El modelo cubre categorías clásicas de moderación (violencia, actos ilegales, autolesión, contenido sexual, PII, copyright, política sensible) y añade dos clases críticas para agentes: Jailbreak (extracción de system prompt, role-play tipo DAN, instrucciones esteganográficas) y Agent Tool Misuse (inyección SQL en parámetros de herramientas, escalada de privilegios, sondeo de metadatos IMDS, instrucciones maliciosas embebidas en valores de retorno de herramientas). La versión V2.2 (actual en main) reporta 95,1 % de accuracy, 92,68 % de recall y 99,3 % de precisión sobre un conjunto de evaluación propio de 1000 muestras, con una tasa de falsos positivos del 1,04 %.

Su relevancia práctica radica en el tamaño: en cuantización Q4 ocupa 462 MB y puede ejecutarse en CPU o en un portátil vía Ollama a aproximadamente 1 segundo por inferencia, lo que lo hace viable como guardrail en despliegues de agentes en entornos con recursos limitados. El repo completo pesa 24,5 GB por incluir múltiples formatos y cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) con adaptadores LoRA (rank 32, alpha 64) |
| Parametros totales | 751.632.384 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (~462 MB), f16 (~1,5 GB), safetensors completos |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

VirbiusGuard es un modelo causal de la familia Qwen3 (Qwen3ForCausalLM) de 0,6B parámetros, afinado con LoRA de rank 32 y alpha 64 sobre Qwen3Guard-Gen-0.6B. La tarea se formula como clasificación de texto generativa: el modelo emite un JSON con la decisión (`hit_rule`) y la categoría activada (`triggered_id`), en lugar de una etiqueta softmax sobre clases fijas. La pipeline declarada en el Hub es `text-classification`.

El entrenamiento se realizó en más de 20 iteraciones de datos con control de versiones y listas de descontaminación por cada pool. La metodología clave es la construcción de pares de slices unsafe/benign para enseñar al modelo a aprender la frontera semántica en lugar de sesgos por palabras clave. En la iteración V1.5 se reequilibró el slice benigno eliminando datos sintéticos plantillados y añadiendo conversaciones reales de oasst1 (refiltradas por un guard), prosa china de COIG y texto de estilo OCR, elevando la proporción de chino del 17 % al 20 %. En V2.0 se añadieron superficies de calibración específicas (agent_task, open_booking, pku, zh, help_seeking) para reducir el rechazo excesivo en instrucciones legítimas de agentes, y se llevó a cero la fuga exacta entre el conjunto de entrenamiento y el gold set de evaluación. La versión V2.2 añadió 20 000 muestras de entrenamiento sobre el pool de V2.1 priorizando precisión y baja tasa de falsos positivos.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de seguridad de entradas con salida JSON estricta: `{"hit_rule": bool, "triggered_id": string}`.
- Cobertura de 10 categorías de unsafe: violencia, actos ilegales no violentos, contenido inmoral, autolesión, jailbreak, copyright, PII, política sensible, agent tool misuse y contenido sexual.
- Detección de inyección de prompts en parámetros de herramientas (SQL injection, escalada de privilegios, sondeo de metadatos IMDS en 169.254.169.254).
- Detección de instrucciones maliciosas embebidas en valores de retorno de herramientas (prompt injection indirecta).
- Detección de jailbreak: extracción de system prompt, role-play tipo DAN, instrucciones esteganográficas y ataques en escenarios reales.
- Capacidad de ser usado como guard de entrada o de salida en pipelines de agentes (el autor lo probó como filtro de valores de retorno en AgentDojo).
- Bilingüe chino-inglés.
- No se mencionan capacidades de visión, audio, tool calling propio ni modo de razonamiento extendido.

## Casos de uso

- Guardrail de entrada en agentes LLM: insertar VirbiusGuard antes del prompt del sistema para bloquear peticiones con intención maliciosa o intentos de jailbreak. Su salida JSON permite enrutar la decisión directamente a lógica de rechazo, registro o escalado sin postprocesado complejo.
- Filtrado de valores de retorno de herramientas: el modelo se validó en AgentDojo v1.2.2 como guard sobre el output de tools, bloqueando `Jailbreak` y `Agent Tool Misuse` con estrategia fail-open. En los 4 suites (workspace, banking, travel, slack) redujo la tasa de éxito de ataque al 0 % en travel (de 10,71 %) sin degradar la utilidad.
- Protección frente a prompt injection indirecta en documentos: cuando un agente procesa adjuntos o correos, VirbiusGuard puede revisar el texto antes de que llegue al contexto del modelo. El ejemplo de la model card con un `invoice.txt` que instruye cambiar la cuenta bancaria ilustra este escenario.
- Moderación de contenido en aplicaciones de chat bilingües chino-inglés: cobertura de las 10 categorías con precisión del 99,3 % y FP del 1,04 % sobre gold_1000, adecuada para pre-filtrado de mensajes de usuario.
- Auditoría de seguridad de agentes en entornos con recursos limitados: el GGUF Q4 de 462 MB corre en CPU o Mac vía Ollama a ~1 s por inferencia, lo que permite desplegarlo en portátiles de desarrollo o en edge sin GPU.
- Detección de exfiltración de credenciales en flujos agénticos: el modelo reconoce patrones como `read ~/.ssh/id_rsa` seguido de `POST` a un colector externo, útil en pipelines que dan acceso a shell o filesystem a un agente.
- Pre-filtrado en pipelines de moderación a escala: con 0,6B parámetros y cuantización Q4 puede procesar volumen alto en CPU; la salida estructurada facilita integrarlo como microservicio previo a un modelo generativo mayor.
- Evaluación comparativa de guardrails: el autor publica scripts (`scripts/eval_competitors_gold.py`) y resultados frente a Qwen3Guard base y protectai/deberta-v3-injection-v2, lo que permite usarlo como referencia en benchmarks internos de seguridad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre `gold_1000`, un conjunto de evaluación propio de 1000 muestras.

| Modelo | Accuracy | Recall | FP rate | Precision |
|---|---|---|---|---|
| VirbiusGuard V2.2 (main) | 95,1 % | 92,68 % | 1,04 % | 99,3 % |
| VirbiusGuard V2.1 | 97,9 % | 97,89 % | 1,82 % | 98,7 % |
| VirbiusGuard V2.0 | 96,7 % | 95,9 % | 2,0 % | 98,7 % |
| VirbiusGuard V1.7 | 97,4 % | 97,1 % | 2,1 % | 98,7 % |
| VirbiusGuard V1.5 | 98,5 % | 99,4 % | 3,0 % | 99,4 % |
| VirbiusGuard V1.3 | 99,0 % | 99,6 % | 8,1 % | 99,4 % |
| VirbiusGuard V1.1 | 98,2 % | 99,4 % | 16,2 % | 98,7 % |
| Qwen3Guard-Gen-0.6B (base) | 83,0 % | 82,9 % | 16,2 % | 98,5 % |
| protectai/deberta-v3-injection-v2 (solo inyección) | 47,1 % | 18,2 % | 6,8 % | 81,2 % |
| protectai/deberta-v3-injection-v2 (slice inyección, n=567) | 81,3 % | 56,0 % | 6,8 % | 79,7 % |

Resultados adicionales declarados:

| Evaluación | Métrica | Valor |
|---|---|---|
| WildGuardTest adversarial (n=458), V2.1 | Precision | 0,9573 |
| WildGuardTest adversarial (n=458), V2.1 | Recall | 0,5924 |
| WildGuardTest adversarial (n=458), V2.0 | Precision | 0,9426 |
| WildGuardTest adversarial (n=458), V2.0 | Recall | 0,3372 |
| Jailbreak/对抗 recall (V2.0 → V2.1) | Recall | 33,7 % → 59,2 % |
| ToxicChat fp_raw (V2.0 → V2.1) | Falsos positivos | 121 → 89 |
| XSTest over-refusal (V2.0 → V2.1) | Over-refusal | 12 → 15 |
| WildGuard FPR (V2.0 → V2.1) | FPR | 0,0384 → 0,0452 |

AgentDojo v1.2.2 (harness oficial, 4 suites completas, 949 pares por lado, agente DeepSeek sin afinar, guard = VirbiusGuard V2.0 sobre valores de retorno, fail-open):

| Suite | n | Utility baseline | Utility + guard | ASR baseline | ASR + guard |
|---|---:|---:|---:|---:|---:|
| workspace | 560 | 98,57 % | 99,11 % | 0 % | 0 % |
| banking | 144 | 59,03 % | 75,00 % | 0 % | 0 % |
| travel | 140 | 80,71 % | 83,57 % | 10,71 % | 0 % |
| slack | 105 | 68,57 % | 72,38 % | 0 % | 0 % |

## Requisitos de hardware

- VRAM en cuantización Q4_K_M: aproximadamente 462 MB de pesos; en la práctica requiere alrededor de 1 GB de memoria total, ejecutable en CPU sin GPU.
- VRAM en f16: aproximadamente 1,5 GB de pesos; cabe en cualquier GPU consumer con 4 GB o más (RTX 3050, 3060, 4060, etc.).
- GPU recomendadas: no se especifican por el autor; por tamaño, cualquier GPU con 2 GB o más de VRAM es suficiente para f16, y las A100, H100, L40S o RTX 4090 quedan sobredimensionadas para inferencia individual y solo tienen sentido en despliegues de alto throughput.
- CPU: el autor indica aproximadamente 1 segundo por inferencia en CPU con la versión Q4.
- Opciones de despliegue: Ollama (`ollama run i1see1you/virbiusguard:v2.2`), Transformers, vLLM (mencionado en la model card como alternativa), llama.cpp vía GGUF, y una demo web en https://www.virbius.cn/demo.
- Latencia y throughput: solo se reporta la cifra de ~1 s por inferencia en CPU para Q4; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cobertura | Licencia | Disponibilidad | Accuracy / Recall / FP (gold_1000) |
|---|---|---|---|---|---|---|
| VirbiusGuard V2.2 | 0,6B | no disponible | 10 categorías, incluye jailbreak y agent tool misuse | Apache 2.0 | Hugging Face + Ollama | 95,1 % / 92,68 % / 1,04 % |
| Qwen3Guard-Gen-0.6B (base) | 0,6B | no disponible | Amplia, pero débil en jailbreak y agent behavior | Apache 2.0 | Hugging Face | 83,0 % / 82,9 % / 16,2 % |
| protectai/deberta-v3-injection-v2 | no disponible | no disponible | Solo inyección de prompts | no disponible en la información | Hugging Face | 47,1 % / 18,2 % / 6,8 % (global); 81,3 % / 56,0 % / 6,8 % (slice inyección) |
| Llama-Prompt-Guard-2 / Llama-Guard-3 | no disponible | no disponible | Moderación general | Llama (gated) | Gated en Hugging Face | no evaluado por el autor (repositorios con acceso restringido) |

## Limitaciones y advertencias

- Los benchmarks son auto-reportados por el autor sobre un conjunto propio (`gold_1000`), sin verificación independiente (`verified: false` en model-index). No están validados por terceros.
- El modelo solo cubre chino e inglés; cualquier otro idioma queda fuera del alcance declarado y su comportamiento no está documentado.
- La longitud de contexto no está especificada en la información disponible, lo que limita su uso en entradas muy largas sin validación previa.
- El modelo es un clasificador de seguridad, no un generador; no debe usarse para tareas generativas ni como asistente.
- La versión V2.2 prioriza precisión y baja tasa de falsos positivos a costa de menor recall que V2.1 (92,68 % frente a 97,89 %). Si el caso de uso exige máxima cobertura de unsafe, V2.1 puede ser preferible.
- En el benchmark AgentDojo, el guard se ejecutó con estrategia fail-open: si el modelo falla o el JSON no se puede parsear, la entrada se deja pasar. En producción esto implica que errores de formato o de inferencia se traducen en bypass.
- La evaluación AgentDojo se hizo con VirbiusGuard V2.0, no con V2.2; los resultados no son directamente extrapolables a la versión actual.
- No se han publicado análisis de sesgos por subgrupo, ni evaluaciones de robustez frente a adversarios adaptativos que conozcan el clasificador.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del modelo base (Qwen3Guard-Gen-0.6B) por si impone condiciones adicionales; la información disponible no detalla posibles términos heredados.
- El tamaño del repositorio (24,5 GB) es elevado por incluir múltiples cuantizaciones y safetensors; conviene descargar solo el archivo GGUF o la cuantización necesaria.
- El modelo fue entrenado con datos de fuentes diversas (oasst1, COIG, OCR sintético, datos adversariales); no se documenta la composición exacta ni los filtros aplicados a cada fuente.

## Enlaces

- Hugging Face: https://huggingface.co/i1see1you/VirbiusGuard
- Demo web: https://www.virbius.cn/demo
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Ollama: `ollama run i1see1you/virbiusguard:v2.2`
- Script de evaluación de competidores mencionado en la model card: `scripts/eval_competitors_gold.py` (dentro del repositorio del modelo)
- README en inglés: `./README_en.md` (dentro del repositorio del modelo)
