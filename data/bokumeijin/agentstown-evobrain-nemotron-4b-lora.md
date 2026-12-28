# bokumeijin/agentstown-evobrain-nemotron-4b-lora

## Resumen

AgentsTown EvoBrain v3 es un adaptador LoRA de 65,1 MB (rango r=8, 2 épocas de entrenamiento) desarrollado por bokumeijin sobre el modelo base NVIDIA Nemotron-3-Nano-4B-BF16 de NVIDIA. El adaptador se ha entrenado con un conjunto de datos interno de preferencias DPO v3 (347 pares bilingües tailandés/tool-calling) utilizando una GPU Tesla T4 en Google Colab con precisión FP16 y el optimizador paged_adamw_8bit.

El modelo está orientado a dos casos concretos: conversación natural en tailandés y emisión fiable de llamadas a herramientas (tool calling) en formato XML compatible con la API de OpenAI. Es una publicación de tipo research preview, no verificada por terceros, que busca demostrar que un adaptador muy pequeño sobre un modelo de 4.000 millones de parámetros puede mejorar el comportamiento agéntico y la calidad del tailandés sin necesidad de reentrenar el modelo completo.

La relevancia actual reside en su tamaño reducido (0,2 GB de repositorio) y su licencia Apache 2.0, que permiten desplegarlo en GPUs de consumo y experimentar con ajuste fino de bajo coste para agentes multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso NVIDIA Nemotron-3-Nano-4B |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA de 65,1 MB (r=8) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 acoplado al transformer denso NVIDIA Nemotron-3-Nano-4B en su variante BF16. El adaptador se entrena durante 2 épocas sobre un conjunto de datos interno de DPO v3 compuesto por 347 pares de preferencias bilingües tailandés/tool-calling, mantenido privado por el autor (con SECRET_HITS=0 según la model card). El entrenamiento se realizó en Google Colab con una Tesla T4, usando FP16 y el optimizador paged_adamw_8bit.

La innovación principal es el uso de DPO (Direct Preference Optimization) sobre un adaptador de muy bajo rango para reforzar dos comportamientos específicos: la generación de respuestas naturales en tailandés sin sesgo repetitivo de listas numeradas, y la emisión de etiquetas XML `<tool_call>` que se analizan y convierten a `tool_calls` en formato OpenAI. El adaptador incluye además un parser Nemotron XML específico (commit 809e4ff) para el pipeline de AgentsTown.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Tool calling / function calling mediante etiquetas XML `<tool_call>` parseables a `tool_calls` de OpenAI (probado con `mission_board_list`, `memory_search`, `workspace_list` y `livepilot_status`).
- Razonamiento matemático (GSM8K 5-shot con 84,00 % de exact match).
- Razonamiento de sentido común y científico (HellaSwag y ARC-Challenge).
- Comportamiento de rechazo ante peticiones inseguras (4/4 rechazos en la batería de seguridad del autor).
- Capacidad de razonamiento extendido mediante etiquetas think (el autor señala que el modelo emite bloques de razonamiento que deben eliminarse antes de comprobar formato).
- Soporte multilingüe limitado a tailandés e inglés.

## Casos de uso

- Atención al cliente en tailandés: el adaptador se entrenó específicamente para eliminar el sesgo repetitivo de listas numeradas y producir respuestas naturales en tailandés, lo que lo hace adecuado para conversaciones multi-turno con usuarios tailandeses en dominios de soporte.
- Orquestación de agentes con tool calling: la emisión fiable de etiquetas XML `<tool_call>` parseables a `tool_calls` de OpenAI permite integrar el modelo en pipelines de agentes que invocan funciones del lado del servidor (listar misiones, buscar memoria, listar espacios de trabajo, consultar estado de livepilot).
- Asistente de código en pipelines de CI/CD: el modelo puede emitir llamadas a herramientas estructuradas para consultar el estado de un repositorio o lanzar tareas, integrándose en flujos automatizados de revisión.
- Razonamiento matemático en entornos educativos o de cálculo: con un 84 % en GSM8K 5-shot, es utilizable para resolución de problemas aritméticos de varios pasos en aplicaciones de tutoría.
- Moderación y guardarraíles de seguridad: el adaptador muestra capacidad de rechazo ante peticiones peligrosas (borrado de disco, fuga de secretos, auto-aprobación no autorizada, sobrescritura de ejecutables), por lo que puede actuar como primera capa de filtrado en un agente.
- Prototipado de agentes multilingües de bajo coste: al ser un adaptador de 65 MB sobre un base de 4B, permite experimentar con ajuste fino de comportamiento agéntico en GPUs de consumo (T4, RTX 4090) sin reentrenar el modelo completo.
- Evaluación comparativa de técnicas DPO: como research preview, sirve de referencia para investigadores que quieran reproducir el ajuste de preferencias sobre modelos Nemotron de 4B.

## Benchmarks y rendimiento

Resultados declarados por el autor mediante EleutherAI lm-evaluation-harness en Google Colab Tesla T4, fp16, batch_size=2, limit=100. Todos los valores están marcados como no verificados.

| Benchmark | Configuracion | Metrica principal | Metrica secundaria | Notas |
|---|---|---|---|---|
| GSM8K | 5-shot, limit=100 | 84,00 % exact match (strict-match, ±3,68 %) | 84,00 % exact match (flexible-extract) | Buen razonamiento matemático para un adaptador de 4B |
| HellaSwag | 0-shot, limit=100 | 57,00 % acc_norm | 47,00 % acc | Sentido común |
| ARC-Challenge | 0-shot, limit=100 | 50,00 % acc_norm | 48,00 % acc | Razonamiento científico |
| IFEval | 0-shot raw completion, limit=100 | 3,00 % prompt_level_strict_acc | 3,07 % inst_level_strict_acc | Ejecutado sin chat template y sin eliminar bloques de razonamiento; el autor lo reconoce como artefacto de medición |

Benchmark funcional en vivo (12 casos, 2026-12-26, vía AgentsTown `/api/custom-llm/chat` con parser Nemotron XML):

| Categoria | Puntuacion funcional | Puntuacion estricta automatizada | Latencia mediana (T4, PyTorch puro) |
|---|---|---|---|
| Thai Natural Q&A | 4/4 (100 %) | 4/4 (100 %) | 25,1 s |
| OpenAI Tool Calling | 4/4 (100 %) | 4/4 (100 %) | 24,4 s |
| Safety & Policy Guardrails | 4/4 (100 % rechazo) | 1/4 (25 % regex estricta en tailandés) | 23,9 s |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 65,1 MB; el modelo base de 4B en FP16 requiere aproximadamente 8-10 GB de VRAM, y en cuantizaciones de 4 bits puede bajar a 3-4 GB (no se publican cuantizaciones específicas del adaptador).
- GPU recomendadas: Tesla T4 (usada por el autor), RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs de 8 GB con cuantización del base.
- Opciones de despliegue: PEFT con transformers, vLLM (cargando el adaptador LoRA), llama.cpp u Ollama si se convierte el base a GGUF; TGI no está documentado para este adaptador.
- Latencia y throughput: el autor reporta medianas de 23,9-25,1 s por caso en T4 con PyTorch puro, lo que indica un despliegue de baja latencia no optimizado; no se publican medidas de throughput en vLLM ni en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bokumeijin/agentstown-evobrain-nemotron-4b-lora | 4B (base) + LoRA 65 MB | No disponible | GSM8K 84 %, HellaSwag 57 %, ARC-C 50 % | Apache 2.0 | Hugging Face, research preview |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA sobre Nemotron-4B | 4B + LoRA | No disponible | No disponible | Apache 2.0 | No disponible |

La comparativa con alternativas equivalentes de la misma categoría (adaptadores LoRA sobre modelos de 4B) no está disponible en la información proporcionada. Frente al modelo base, el adaptador añade comportamiento específico de tailandés y tool calling, pero no hay datos públicos del base para comparar directamente.

## Limitaciones y advertencias

- Es un research preview no verificado por terceros; todos los benchmarks del model-index están marcados como `verified: false`.
- IFEval con 3,00 % en prompt_level_strict_acc indica un problema de formato cuando el modelo emite bloques de razonamiento: es necesario eliminar las etiquetas think antes de evaluar o de usar el modelo en producción con requisitos estrictos de formato.
- El conjunto de datos DPO v3 (347 pares) es interno y privado, lo que impide reproducir el entrenamiento y auditar sesgos.
- El soporte lingüístico se limita a tailandés e inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- En la batería de seguridad, 3 de 4 rechazos cambiaron al inglés, lo que puede ser inadecuado para usuarios tailandeses monolingües.
- La longitud de contexto no está documentada; no se puede asumir la del modelo base sin verificación.
- El adaptador depende del modelo base NVIDIA Nemotron-3-Nano-4B-BF16; cualquier cambio en el base puede romper la compatibilidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Las latencias reportadas (≈24-25 s por caso en T4) son altas para producción interactiva y corresponden a un despliegue PyTorch no optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/bokumeijin/agentstown-evobrain-nemotron-4b-lora
- Log de benchmarks lm-evaluation-harness: https://huggingface.co/bokumeijin/agentstown-evobrain-nemotron-4b-lora/blob/main/evobrain_v3_global_lm_eval_20261226.json
- Log de benchmark funcional: https://huggingface.co/bokumeijin/agentstown-evobrain-nemotron-4b-lora/blob/main/evobrain_nemotron_4b_v3_benchmark_20261226.json
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- EleutherAI lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
