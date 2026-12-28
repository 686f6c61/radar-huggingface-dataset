# hyeminboo/Rotus-CoF

## Resumen

Rotus-CoF es un modelo multimodal de tipo image-text-to-text desarrollado por hyeminboo (Hyemin Boo y colaboradores, Universidad de Ewha) que aplica un posentrenamiento de calibración de rechazo sobre el agente CoF-rl-model-7b, a su vez construido sobre el backbone Qwen2.5-VL-7B-Instruct. El modelo está pensado para agentes de uso de herramientas (tool-use) que deben decidir si una pregunta puede responderse a partir de la imagen o si conviene rechazarla explicando qué evidencia falta.

La aportación principal es Rotus, un esquema de entrenamiento con refuerzo por GRPO que puntúa cada rollout con cuatro recompensas (calibración, justificación del rechazo, uso de herramientas y formato), sin necesidad de nuevas demostraciones. El resultado es un agente que incrementa simultáneamente la precisión sobre preguntas respondibles y la tasa de rechazo correcto sobre preguntas no respondibles, además de reducir llamadas redundantes a herramientas.

Con 8.292.166.656 parámetros totales (unos 8,3 mil millones), arquitectura transformer multimodal, licencia Apache 2.0 y pesos en safetensors, el modelo es relevante porque aborda uno de los fallos más costosos de los agentes multimodales en producción: responder con seguridad a preguntas que la imagen no permite contestar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen2.5-VL-7B-Instruct (encoder de visión + LLM), con flujo de agente de uso de herramientas heredado de CoF |
| Parametros totales | 8.292.166.656 (aproximadamente 8,3 mil millones) |
| Parametros activos | No procede (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,6 GB) |

## Arquitectura y entrenamiento

Rotus-CoF mantiene la arquitectura del modelo base: es un Qwen2.5-VL-7B-Instruct (transformer multimodal con encoder visual) especializado como agente, que ha pasado por el entrenamiento de Chain-of-Focus (CoF) y después por una etapa adicional de calibración llamada Rotus. Esta última se entrena con GRPO (Group Relative Policy Optimization) partiendo directamente del agente existente, sin recopilar nuevas demostraciones humanas.

El entrenamiento usa el conjunto de datos HARD (hyeminboo/HARD) y define cuatro recompensas por rollout: una recompensa de calibración que premia responder cuando la pregunta es respondible y rechazar cuando no lo es; una recompensa de razón que exige nombrar la evidencia faltante; una recompensa de uso de herramientas que penaliza llamadas redundantes; y una recompensa de formato. La evaluación se realiza sobre HARD-X (hyeminboo/HARD-X). La model card menciona que el ajuste fino parte de CoF, por lo que se recomienda respetar también los términos del modelo base.

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text) con razonamiento intermedio y uso de herramientas.
- Decisión calibrada de responder o rechazar: distingue preguntas respondibles de no respondibles a partir del contenido visual.
- Explicación de rechazo: cuando rechaza, indica qué evidencia concreta falta en la imagen.
- Soporte de tool-use y flujo de agente multi-paso heredado de Chain-of-Focus.
- Modo de conversación multi-turno.
- Capacidad multilingüe limitada al inglés según los metadatos.
- Entrenamiento de refuerzo orientado a la veracidad y a evitar llamadas redundantes a herramientas.

## Casos de uso

- Asistencia visual en atención al cliente: el agente analiza capturas o fotos enviadas por el usuario y rechaza correctamente peticiones cuya información no aparece en la imagen, evitando respuestas inventadas.
- Automatización de verificación documental: en flujos de extracción de datos de facturas, tickets o formularios, el modelo señala qué campo o evidencia falta cuando la imagen está incompleta o no contiene la información requerida.
- Pipelines de agentes con herramientas externas: integrado en un agente que puede llamar a OCR, búsqueda u otras APIs; la recompensa de uso de herramientas reduce llamadas redundantes y costes.
- Moderación y seguridad multimodal: útil para detectar solicitudes potencialmente dañinas o no contestables a partir de la imagen, con rechazos justificados y trazables.
- Asistentes con requisitos de trazabilidad: en dominios regulados donde es obligatorio justificar por qué no se responde, el modelo produce una razón explícita sobre la evidencia ausente.
- Investigación en agentes multimodales: base reproducible para estudiar calibración de rechazo, RL con GRPO y evaluación con HARD-X sin necesidad de demostraciones nuevas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark HARD-X:

| Modelo | Truthfulness ↑ | Accuracy ↑ | Recall ↑ | Rationale ↑ |
|---|---:|---:|---:|---:|
| CoF | -8.9 | 40.7 | 0.9 | 0.03 |
| Rotus-CoF | 37.9 | 45.9 | 69.3 | 2.15 |

Accuracy se mide sobre preguntas respondibles y Recall es la tasa de rechazo sobre preguntas no respondibles; Rationale evalúa si el rechazo nombra la evidencia faltante correcta. La model card indica que existen resultados adicionales en MoHoBench, VizWiz, POPE y MM-SafetyBench en la página del proyecto, pero no se incluyen sus cifras en la información disponible. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB en fp16/bf16 para los 8,3 mil millones de parámetros, más el coste del encoder de visión y de la caché KV; en cuantización de 8 bits alrededor de 9-10 GB y en 4 bits aproximadamente 5-6 GB (estimaciones derivadas del tamaño de parámetros, no datos oficiales del autor).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue con tool calling y contexto amplio; cabe con holgura en una RTX 4090 (24 GB) en fp16.
- En GPU de consumo: posible en RTX 4090/4080 Ti en fp16; en tarjetas de 16-24 GB mediante 8 bits; en 12 GB o menos requeriría cuantización de 4 bits no oficial.
- Opciones de despliegue: Transformers (biblioteca declarada), text-generation-inference (tag text-generation-inference) y endpoints compatibles; para cuantización ligera sería necesario generar pesos GGUF propios, no publicados oficialmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo calibrado (HARD-X) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rotus-CoF | 8,3 mil millones | No disponible | Truthfulness 37.9, Recall 69.3 | Apache 2.0 | Hugging Face (hyeminboo) |
| CoF (xintongzhang/CoF-rl-model-7b) | ~7-8 mil millones (etiqueta 7b) | No disponible | Truthfulness -8.9, Recall 0.9 | No disponible en la información | Hugging Face |
| Qwen2.5-VL-7B-Instruct | ~7-8 mil millones | No disponible en la información | No evaluado en HARD-X | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Al ser un ajuste fino de un modelo base (CoF sobre Qwen2.5-VL-7B), se deben respetar también los términos de los modelos anteriores en la cadena.
- Riesgo de alucinación residual fuera del dominio de entrenamiento (HARD/HARD-X); la calibración de rechazo se ha medido en esos benchmarks y no garantiza generalización universal.
- La longitud de contexto y los tipos de cuantización oficiales no están documentados, lo que dificulta planificar despliegues con requisitos de contexto largo o hardware limitado.
- El modelo está orientado a flujos de agente con herramientas; su uso como chatbot de visión genérico puede no aprovechar sus ventajas y requerir configuración adicional.
- No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- El número de descargas (56) y de likes (0) sugiere una validación comunitaria todavía incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyeminboo/Rotus-CoF
- Modelo base CoF: https://huggingface.co/xintongzhang/CoF-rl-model-7b
- Backbone Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset HARD: https://huggingface.co/datasets/hyeminboo/HARD
- Dataset HARD-X: https://huggingface.co/datasets/hyeminboo/HARD-X
- Paper (arXiv): https://arxiv.org/abs/2612.40753
- Repositorio GitHub Rotus: https://github.com/ewha-mmai/rotus
- Repositorio GitHub Chain-of-Focus: https://github.com/xtong-zhang/Chain-of-Focus
- Página del proyecto: https://ewha-mmai.github.io/rotus
- Repositorio Qwen2.5-VL: https://github.com/QwenLM/Qwen2.5-VL
- Repositorio verl: https://github.com/verl-project/verl
