# AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA es un adaptador LoRA v5 desarrollado por AtomicChat sobre el modelo base meta-models/Muse-Glimmer-1.5-30B (27,85B parámetros) mediante PEFT. Su objetivo es especializar al modelo base para su uso con el agente Hermes Agent (NousResearch): ediciones de código focalizadas, recuperación tras tests fallidos y finalización controlada una vez verificada la corrección. El adaptador se publica en dos formatos: un adapter LoRA en safetensors y GGUF (58,8 MB) para usar sobre el modelo base, y un GGUF standalone de 9,21 GB que ya incorpora el adaptador a escala 0,625.

La relevancia actual radica en la integración con tool calling y agentes autónomos de programación: el autor reporta una reducción del 19,49% en tokens de salida del servidor y una caída de timeouts del 11 al 4 (63,6% menos) en una submuestra de 12 issues de SWE-bench Verified (24 intentos por configuración sobre una H100), aunque el número de parches que pasan los tests es ligeramente inferior al del base (15/24 frente a 16/24).

La licencia es Apache 2.0 y el modelo solo declara soporte de inglés y ruso. El repositorio ocupa 9,5 GB y registra 38.417 descargas y 30 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base tipo transformer (detalle de arquitectura interna no disponible); adaptación mediante LoRA (PEFT) |
| Parámetros totales | 27,85B (GGUF standalone) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF IQ2_XXS_S (standalone y base); adaptador LoRA en safetensors; adaptador LoRA en GGUF |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors + adapter_config.json), GGUF (LoRA adapter 58,8 MB y standalone 9,21 GB) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (revisión 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa) |
| Librería | PEFT |
| Tamaño del repositorio | 9,5 GB |
| Dataset de entrenamiento declarado | google-research-datasets/mbpp |
| Etiqueta canal | text-generation (conversational) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo aplicado sobre el modelo base Muse-Glimmer-1.5-30B, una arquitectura transformer de 27,85B parámetros (no se detalla en la información disponible la composición de capas, número de cabezas ni si incorpora mecanismos MoE, SSM o híbridos). El adaptador se entrenó mediante PEFT y se distribuye en dos variantes: un LoRA safetensors para aplicar sobre el base en BF16, y un GGUF standalone de 9,21 GB que incluye el adaptador a escala 0,625 sobre una cuantización IQ2_XXS_S, con kernel/backend compatible con llama.cpp.

En cuanto a datos de entrenamiento, la model card declara únicamente el dataset google-research-datasets/mbpp como fuente de datos de código, sin detallar el número de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO. La especialización se orienta a agentes de edición de código: el adaptador v5 está diseñado para "realizar ediciones de código focalizadas, recuperarse de tests fallidos y finalizar una vez verificada la corrección" dentro de Hermes Agent. El autor también destaca el uso de "gateway cancellation" (política externa que cancela peticiones activas cuando el agente sale o expira) como parte del rendimiento observado, no como una innovación del adaptador en sí.

## Capacidades

- Generación de texto y conversación multi-turno (tag conversational).
- Tool calling / function calling orientado a agentes de código.
- Edición de código focalizada y recuperación ante tests fallidos (especialidad del adaptador v5 en Hermes Agent).
- Integración con Hermes Agent de NousResearch mediante endpoint OpenAI-compatible.
- Soporte multilingüe limitado a inglés y ruso.
- Razonamiento multi-paso dentro del bucle del agente (planificación de parches, ejecución, verificación).
- Compatibilidad con llama.cpp y con el servidor local de Atomic Chat (API en http://127.0.0.1:1337/v1).
- Capacidades de visión, audio o thinking mode: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de correcciones de código (issue resolution): el adaptador se diseñó para resolver issues reales en proyectos Python; se usaría con Hermes Agent apuntando a un endpoint OpenAI-compatible para generar y verificar parches sobre una copia desechable del repositorio.
- Actualización de tests en CI/CD: el modelo puede ejecutar tests, leer fallos y reintentar ediciones hasta pasar el suite; la reducción reportada del 19,49% en tokens de salida y de timeouts (11 a 4) lo hace adecuado para pipelines donde el coste por intento importa.
- Asistente de programación en local: con el GGUF standalone de 9,21 GB (IQ2_XXS_S) se puede desplegar en una única GPU consumidora mediante llama.cpp o Atomic Chat, sin necesidad de gestionar el modelo base por separado.
- Integración sobre modelo base existente: si ya se dispone del base BF16, aplicar el LoRA de 58,8 MB (escala 0,625) evita redistribuir el modelo completo y permite intercambiar adaptadores de distintas tareas.
- Agente de mantenimiento de repositorios: combinando tool calling con herramientas de fichero y terminal, el modelo puede explorar el checkout, aplicar cambios pequeños y cerrar la tarea con un estado verificado.
- Evaluación reproducible de adaptadores: el propio harness de evaluación (evaluation/harness/README.md) y el script recompute.py permiten validar resultados del adaptador en CPU, útil para equipos que quieran replicar el benchmark SWE-bench antes de producción.
- Chat técnico en inglés y ruso: al estar entrenado con datos de código y adaptado a conversación, es adecuado para asistencia en desarrollo en ambos idiomas (siempre que la tarea sea de código).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una submuestra de 12 issues de SWE-bench Verified (6 proyectos Python, 2 semillas por issue, 24 intentos por configuración, ejecutado en una H100). Los datos provienen de la model card y miden el efecto combinado del standalone GGUF v5 y la política gateway cancellation, no solo del adaptador.

| Métrica | Base (cancellation off) | Standalone v5 (cancellation on) |
|---|---:|---:|
| Parches que pasan los tests | 16/24 (66,7%) | 15/24 (62,5%) |
| Parches con finalización normal | 13/24 | 14/24 |
| Timeouts | 11 | 4 (63,6% menos) |
| Tokens de salida del servidor | Referencia | 19,49% menos |
| Issues distintos resueltos al menos una vez | 9 | 8 |

El autor advierte que se trata de una submuestra pequeña y reutilizada de SWE-bench Verified, con 24 intentos por configuración, y que la reducción de tokens y timeouts incluye la contribución del gateway cancellation, no únicamente del adaptador. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- GGUF standalone (9,21 GB, IQ2_XXS_S, 27,85B parámetros): pensado para 1 GPU H100 según la evaluación del autor; cabe en GPU consumidoras de 12–16 GB VRAM con llama.cpp (Q2_XXS requiere aproximadamente 9–10 GB en memoria más overhead del contexto). No se aporta medición exacta de VRAM; cualquier cifra concreta debe validarse en el propio entorno.
- Modelo base BF16 (Muse-Glimmer-1.5-30B): requiere aproximadamente 56 GB de VRAM en BF16 (estimación de 2 bytes por parámetro para 27,85B); necesita A100 80GB, H100 80GB o varias GPU. El adaptador LoRA safetensors añade 58,8 MB.
- Adaptador LoRA en GGUF (58,8 MB): se carga sobre el base GGUF de 7,95 GB (IQ2_XXS_S); el autor lo documenta como opción para quien ya dispone del base en llama.cpp.
- Despliegue: llama.cpp (formato GGUF), Atomic Chat con su servidor local compatible OpenAI en el puerto 1337, endpoints compatibles con PEFT para el adaptador safetensors. No se menciona vLLM, Ollama ni TGI en la información disponible.
- Hardware de evaluación: una H100 por configuración, según la model card.
- Latencia y throughput: no disponibles; solo se reporta la reducción relativa de tokens de salida (19,49%) y el descenso de timeouts (11 a 4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA (v5, este) | 27,85B (GGUF standalone) | No disponible | Apache 2.0 | HF (adapter LoRA + GGUF standalone) | 15/24 parches válidos en SWE-bench Verified (subset 12 issues) |
| Muse-Glimmer-1.5-30B (base) | 27,85B | No disponible | No disponible en esta ficha | HF (meta-models) | 16/24 parches válidos, 11 timeouts en la misma evaluación |
| Modelos de 27–30B orientados a código (p. ej. Qwen3.8-27B GGUF, del mismo autor) | ~27B | No disponible | No disponible | HF (AtomicChat) | No disponible en la información proporcionada |

La comparación directa disponible se limita al propio modelo base en el subset de SWE-bench Verified: el adaptador reduce tokens y timeouts a cambio de un parche válido menos, siempre bajo la política de gateway cancellation. No hay datos publicados para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- La evaluación se realizó sobre una submuestra pequeña y reutilizada de SWE-bench Verified (12 issues, 24 intentos), y los resultados mezclan el efecto del adaptador con la política de gateway cancellation; no son extrapolables a producción sin validación propia.
- La reducción de tokens y timeouts viene acompañada de una disminución del número de parches que pasan los tests (15 frente a 16) y de issues resueltas (8 frente a 9) en la comparación publicada.
- Cargar el GGUF standalone no activa la cancelación de gateway: es necesaria la política de servidor/agente correspondiente; sin ella no se reproduces las cifras de la model card.
- Idiomas soportados únicamente inglés y ruso; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinación en ediciones de código no cuantificado; el autor recomienda usar herramientas (ficheros, terminal) solo en un checkout desechable.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se documentan restrictivas adicionales sobre el adaptador; conviene revisar también la licencia del modelo base (no disponible en esta ficha).
- No se describen sesgos específicos del adaptador; el modelo base hereda el sesgo de sus datos de entrenamiento (no detallados).
- No hay información sobre longitud de contexto máxima, latencia, throughput ni requisitos de cuantización fuera de IQ2_XXS_S; no debe asumirse capacidad de contextos largos sin verificar en la configuración de llama.cpp.
- El adaptador solo fue validado en Hermes Agent y en un servidor OpenAI-compatible; usarlo con otros frameworks de función llamada puede requerir formatear prompts específicamente.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA
- Repositorio del agente Hermes Agent de NousResearch: https://github.com/NousResearch/hermes-agent
- Adaptador PEFT: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA/blob/main/adapter_model.safetensors
- Configuración PEFT: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA/blob/main/adapter_config.json
- GGUF standalone (9,21 GB): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA/resolve/main/Muse-Glimmer-1.5-30B-GSQ-RCO-Hermes-v5-s0625-IQ2_XXS_S.gguf
- GGUF adapter (58,8 MB): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA/resolve/main/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA.gguf
- GGUF base (7,95 GB): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF/blob/3ec0864baaf8e239f13e7801732d3edd099e5726/Muse-Glimmer-1.5-30B-GSQ-RCO-7950M-IQ2_XXS_S.gguf
- Modelo base Muse-Glimmer-1.5-30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Harness de evaluación del adaptador: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA/blob/main/evaluation/harness/README.md
- Script de recomputo en CPU: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA/blob/main/evaluation/recompute.py
- Sesiones de evaluación: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA/blob/main/evaluation/sessions.csv
- Checksums SHA-256: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Hermes-Agent-LoRA/blob/main/SHA256SUMS
- Atomic Chat: https://atomic.chat/
- Guía de ejecución local de Hermes Agent: https://atomic.chat/blog/guides/how-to-run-hermes-agent-locally
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
