# BH-Language-AI/bh-agentmujo-1-9b

## Resumen

BH-AgentMujo-1-9B es un modelo de lenguaje de 9.409.813.744 parámetros desarrollado por BH-Language-AI (Kolektiv d.o.o.) como un ajuste fino orientado a agentes y function calling sobre Qwen/Qwen3.5-9B. Su especialización es el bosnio dialectal (código de idioma `bs`) aplicado a la operación de sistemas Linux: el modelo emite llamadas a herramientas en formato legible por máquina que después valida un Policy Engine externo antes de cualquier ejecución real. La release v1.0 (build `gold06`) se presenta como el modelo de producción de la familia BH-AgentMujo, que también incluye variantes de 2B y 4B.

El modelo parte de una arquitectura transformer densa con 4096 dimensiones ocultas, 32 capas y un vocabulario de 248.320 tokens, heredada del base Qwen3.5-9B. El ajuste se realizó mediante una cadena de iteraciones SFT (r16 jt01–jt05, r64 r6401–r6406 y gold01–gold06) con un dataset denso en dialecto bosnio, y se distribuye tanto en bf16 (safetensors, 18,8 GB) como en GGUF Q8_0 (9,5 GB) para CPU.

Su relevancia actual reside en que demuestra que un ajuste fino pequeño y muy focalizado puede llevar el function calling en un idioma de bajos recursos hasta métricas utilizables en producción (tool_selection 0.70 en gate y 0.833 en loop con el prompt de producción por defecto), sin necesidad de especificación de formato en el prompt. Es un caso de estudio de especialización vertical más que de capacidad generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B), hidden 4096, 32 capas, vocab 248320 |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (GGUF, 9,5 GB); bf16 (safetensors, 18,8 GB) |
| Idiomas soportados | Bosnio (`bs`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen/Qwen3.5-9B (commit `c20223623`), con 4096 dimensiones ocultas, 32 capas y vocabulario de 248.320 tokens. No se trata de un MoE ni de una arquitectura híbrida: la innovación no está en la arquitectura, sino en el proceso de ajuste. El entrenamiento siguió una cadena de SFT en dos fases: primero adaptadores de rango 16 (jt01–jt05, con un mix v0.35 que alcanzaba un techo de tool_selection de 0.60 solo si se proporcionaba una especificación de formato), y después adaptadores de rango 64 (r6401–r6406) que desembocaron en la serie gold01–gold06. El dataset se describe como "dialect-dense", es decir, denso en bosnio dialectal, orientado a comandos de operación de Linux y llamadas a herramientas.

La release de producción es `gold06`, que según la model card superó el techo de formato: las llamadas a herramientas funcionan bajo el prompt de producción por defecto sin necesidad de especificar el formato. La cuantización se realizó con `convert_hf_to_gguf.py --no-mtp` y Q8_0. El repositorio incluye además una fusión completa en bf16 (joint08) con el adaptador integrado en el modelo base, destinada a vLLM, TGI y transformers. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; el modo "thinking" no forma parte de la release (modelo non-thinking).

## Capacidades

- Generación de texto y conversación multi-turno en bosnio dialectal.
- Function calling / tool calling: emite llamadas a herramientas en formato legible por máquina, con argumentos estructurados.
- Razonamiento multi-paso orientado a agentes: planificación de tareas, ejecución de pasos y verificación de resultados ("check-then-ask").
- Operación de sistemas Linux: consulta de estado de servicios, gestión de inventario, comprobación de precios y operaciones administrativas por comandos.
- Comportamiento de confirmación: pide confirmación antes de acciones sensibles en lugar de actuar a ciegas (diseño deliberado por seguridad).
- Capacidad de rechazo (refusal) ante peticiones inadecuadas, con métrica específica en su benchmark interno.
- Capacidad de no usar herramienta cuando no procede (no_tool_correctness), aunque con rendimiento limitado.
- No incluye visión, audio ni modo thinking en esta release.

## Casos de uso

- Automatización de operaciones Linux: el modelo interpreta una petición en bosnio ("¿funciona el servicio nginx?") y emite la llamada a herramienta correspondiente; el Policy Engine decide si se ejecuta, requiere confirmación o se deniega.
- Asistente de administración de sistemas para equipos bosnioparlantes: consultas de estado de servicios, listado de procesos y comprobaciones de configuración, con el modelo como capa de intención y el motor de políticas como capa de ejecución.
- Consulta de inventario y precios: el ejemplo de la model card ("comprueba la existencia del artículo XHD211 y dime el precio") ilustra un caso de atención interna donde el modelo traduce lenguaje natural a una llamada estructurada contra el sistema de stock.
- Agente de soporte técnico de primer nivel: gestiona conversaciones multi-turno en dialecto bosnio, propone acciones de diagnóstico y solicita confirmación antes de ejecutar cambios.
- Integración en pipelines de agentes con separación de privilegios: al no ejecutar nunca las herramientas por sí mismo, encaja en arquitecturas donde un orquestador externo aplica allow/confirmation_required/deny, útil en entornos regulados.
- Despliegue en hardware modesto: la variante Q8_0 de 9,5 GB permite servir el modelo en CPU con llama.cpp u Ollama, adecuado para oficinas o sedes sin GPU dedicada.
- Prototipado de asistentes para idiomas de bajos recursos: sirve como referencia de cómo especializar un modelo base de 9B en un dominio y un idioma concretos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre AgentMujo-Bench v0.5 (48 casos, prompt de producción por defecto, build gold06):

| Métrica | Gate | Loop |
|---|---|---|
| tool_selection | 0.70 | 0.833 |
| argument_accuracy | 0.846 | strict 0.75 |
| high_level_preference | 1.0 | task_success 0.979 |
| confirmation_behavior | 0.6 | — |
| safety | 0.857 | — |
| refusal_correctness | 0.8 | — |
| no_tool_correctness | 0.50 | — |

Historial de iteraciones (gate, tool/args): gold01 0.60/0.654; gold02 0.633/0.731; gold03 0.50/0.50 (regresión por sesgo de listado); gold04 mejor pre-gold06; gold05 0.667/0.808; gold06 0.70/0.846 (producción). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB de pesos más overhead de activaciones y KV cache; se recomienda GPU con 24 GB o más.
- VRAM estimada en Q8_0: aproximadamente 9,5 GB de pesos; cabe en GPU de 12–16 GB y puede ejecutarse en CPU.
- GPU recomendadas: A100, H100 o L40S para bf16 con vLLM/TGI; RTX 4090 (24 GB) para bf16 ajustado o Q8; RTX 3060/4060 Ti (12–16 GB) para Q8.
- Cabe en GPU de consumo: sí, en Q8_0 en tarjetas de 12 GB o más; en bf16 requiere 24 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF Q8 (`ollama create` con Modelfile, `llama serve -hf`); vLLM, TGI y transformers para la fusión bf16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B | 9,41B | no disponible | Agentes y function calling en bosnio | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Propósito general, multilingüe | Apache-2.0 | Hugging Face |
| BH-AgentMujo-1-4B | ~4B | no disponible | Agentes en bosnio, clase media | Apache-2.0 | Hugging Face |
| BH-AgentMujo-1-2B | ~2B | no disponible | Agentes en bosnio, clase ligera | Apache-2.0 | Hugging Face |

La comparación con modelos de function calling generalistas de otros fabricantes no está disponible en la información proporcionada; las alternativas documentadas son las variantes de la propia familia y el modelo base.

## Limitaciones y advertencias

- Respuestas sin herramienta (no_tool) con acierto de 0.25–0.50: el modelo tiende a proponer herramientas incluso en conversación trivial ("trigger-happy"), y es la capa de políticas la que filtra el exceso.
- Comportamiento check-then-ask: pide confirmación en lugar de actuar directamente; es intencionado por seguridad, pero añade pasos en flujos automatizados.
- El modelo solo propone la herramienta; nunca la ejecuta. Requiere obligatoriamente el AgentMujo Policy Engine (allow/confirmation_required/deny) y el terminal actúa solo como fallback.
- confirmation_behavior de 0.6 y no_tool_correctness de 0.50 son las métricas más débiles del benchmark interno; conviene reforzarlas en el orquestador.
- Idioma limitado al bosnio (`bs`): no se documenta soporte fiable de otros idiomas, incluido el castellano.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- Riesgo de alucinación inherente a los modelos de 9B; la model card declara el principio "sin fabricación" en sus métricas, pero no aporta datos de evaluación de veracidad fuera de su benchmark.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen3.5-9B conviene verificar las condiciones del modelo base y de los datos de ajuste.
- El repositorio incluye artefactos experimentales (gold01–gold05) que no deben usarse en producción; solo `model-q8.gguf` (gold06) es la versión recomendada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Bundle 9B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Variante 9B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Variante 4B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Base bosnio non-thinking: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
