# ICTNLP/LiveAct

## Resumen

LiveAct (publicado como adaptador bajo `ICTNLP/LiveAct`, referido en la model card como AgenticDuplex) es un modelo de voz a voz (speech-to-speech) en modo full-duplex con capacidades de agente, desarrollado por ICTNLP sobre el backbone multimodal `openbmb/MiniCPM-o-4_5`. No es un modelo completo, sino un adaptador PEFT (LoRA más capa de proyección de audio) que actualiza únicamente el 1,32 % de los parámetros del modelo base (113,3 M de 8,61 B) tras un entrenamiento en dos etapas sobre 1.082 horas de audio y una fusión WiSE-FT con alpha = 0,85.

El problema que resuelve es la delegación asíncrona de herramientas durante una conversación hablada continua: el modelo escucha y habla a la vez, tolera distractores y puede abortar instantáneamente ante una interrupción del usuario (barge-in). En la evaluación end-to-end Full-Duplex-Bench v3.0 obtiene 62,0 % Pass@1, 97,7 % Tool F1, 100,0 % Turn-Taking y 3,0 % de interrupción temprana, manteniendo la inteligencia conversacional general del modelo base.

Es relevante ahora porque combina agentes con tool calling y un bucle de audio full-duplex en un adaptador ligero (0,4 GB de repo) sobre un backbone abierto de 8,61 B, lo que permite desplegar asistentes de voz interactivos con interrupciones naturales sin reentrenar el modelo completo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el LLM multimodal MiniCPM-o 4.5 (transformer) más capa de proyección de audio adaptada |
| Parametros totales | 8,61 B (modelo base); adaptador de 113,3 M de parámetros entrenables (1,32 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (el modelo base se rige por su propia licencia) |
| Formato de pesos | Safetensors (LoRA: `adapter_model.safetensors`, ~369 MB) y PyTorch (`audio_projection_layer.pt`, ~41 MB) |

Configuración LoRA: r = 64, lora_alpha = 128, aplicada a `q/k/v/o_proj`, `gate/up/down_proj` y `lm_head`. Fusión WiSE-FT con alpha = 0,85.

## Arquitectura y entrenamiento

El modelo es un adaptador de dos componentes sobre `openbmb/MiniCPM-o-4_5`, configurado con `init_vision=False`, `init_audio=True` e `init_tts=True`: un adaptador LoRA PEFT sobre el LLM y una capa de proyección de audio reentrenada. El entrenamiento se realizó en dos etapas de adaptación sobre 1.082 horas de audio, seguido de una fusión WiSE-FT (alpha = 0,85) que combina los pesos adaptados con los originales para preservar las capacidades generales de conversación hablada.

La innovación técnica destacable es la operación full-duplex con un reloj de 1 segundo: el sistema alterna escucha y generación, permite delegación asíncrona de herramientas independiente del esquema (schema-agnostic), inmunidad frente a distractores y aborto instantáneo ante barge-in. El LLM de respaldo para la ejecución de herramientas es externo y se conecta a través de cualquier backend compatible con OpenAI (el ejemplo de la model card usa Qwen/Qwen3.8-27B). La demo también emplea Whisper large-v3 para transcripción.

## Capacidades

- Generación de voz a voz en modo full-duplex (audio de entrada, audio de salida) con alternancia de turnos continua.
- Delegación asíncrona de herramientas (tool calling) durante la conversación, independiente del esquema de la herramienta.
- Tolerancia a distractores en el audio de entrada.
- Aborto instantáneo de la respuesta ante interrupción del usuario (barge-in).
- Ejecución multi-paso de agentes: el adaptador gestiona el flujo duplex mientras un LLM backend de OpenAI completado resuelve las llamadas a herramientas.
- Trazas por unidad en JSON en la demo interactiva (Gradio) para depurar el comportamiento del agente.
- Síntesis de voz (TTS) a través del backbone MiniCPM-o 4.5.
- Capacidad multilingüe limitada al inglés según la tarjeta del modelo.

## Casos de uso

- Asistentes de voz con interrupciones naturales: el modelo acepta el barge-in del usuario sin cortar la conversación y reanuda el turno, lo que permite atención telefónica automatizada con interacción humana fluida.
- Agentes de voz que consultan APIs en tiempo real: delegación asíncrona de herramientas mientras el modelo sigue hablando permite, por ejemplo, reservar una cita o consultar un pedido sin silencios.
- Centros de llamadas con ruido de fondo: la inmunidad a distractores y el filtrado de audio permiten operar en entornos con televisión, conversaciones paralelas o música de fondo.
- Pruebas de agentes conversacionales en CI: la demo CLI y Gradio con trazas JSON por unidad permiten automatizar evaluaciones end-to-end de agentes de voz sobre Full-Duplex-Bench v3.0.
- Asistentes embebidos en hardware con presupuesto moderado: al ser un adaptador de 0,4 GB sobre un backbone de 8,61 B, se puede desplegar con cuantización del modelo base en servidores con GPU único.
- Integración en pipelines de agentes existentes: cualquier backend compatible con OpenAI (vLLM, TGI, Ollama con API OpenAI) puede servir de LLM ejecutor mientras LiveAct actúa como interfaz de voz full-duplex.

## Benchmarks y rendimiento

Evaluación end-to-end sobre Full-Duplex-Bench (FDB) v3.0 (100 grabaciones con disfluencias):

| Metrica | Resultado |
|---|---|
| Pass@1 | 62,0 % |
| Tool F1 | 97,7 % |
| Turn-Taking | 100,0 % |
| Early Interruption (Early Intr) | 3,0 % |

La model card indica que estos resultados se comparan con sistemas open source y propietarios en tiempo real, pero no incluye la tabla numérica completa de la comparación en el texto disponible. No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. El backbone MiniCPM-o 4.5 de 8,61 B en BF16 requiere en torno a 17-18 GB de pesos, más las activaciones de audio y TTS; la estimación exacta no está publicada.
- GPU recomendadas: no disponible en la documentación. Por tamaño del backbone, encajan A100 40/80 GB, H100 o GPU de 24 GB o más con cuantización (RTX 4090, L40S).
- Cabe en GPU consumer: previsiblemente sí en RTX 4090 (24 GB) o superiores con cuantización del modelo base, si bien no hay confirmación en la model card.
- Opciones de despliegue: script de demo propio (`demo/run_demo.py`, `demo/app_gradio.py`) sobre `transformers` con `attn_implementation="sdpa"` y `torch_dtype=torch.bfloat16`; el backend de herramientas se comunica con cualquier servidor compatible con OpenAI. No se documentan soportes oficiales para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. La model card menciona un reloj full-duplex de 1 segundo para la alternancia de turnos, sin valores medidos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiveAct / AgenticDuplex | 8,61 B base + 113,3 M adaptador | No disponible | FDB v3.0: Pass@1 62,0 %; Tool F1 97,7 %; Turn-Taking 100,0 %; Early Intr 3,0 % | Apache 2.0 (base con su licencia) | Hugging Face (`ICTNLP/LiveAct`) |
| `openbmb/MiniCPM-o-4_5` (modelo base) | 8,61 B | No disponible | No disponible | Según su propia tarjeta | Hugging Face |
| Sistemas open source y propietarios de tiempo real comparados en FDB v3.0 | No disponible | No disponible | No disponible (la model card no da la tabla numérica) | No disponible | No disponible |

No se dispone de una comparativa numérica completa con alternativas concretas en la información disponible.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente para inglés; no hay cobertura multilingüe documentada.
- No es un modelo autónomo: debe cargarse junto a `openbmb/MiniCPM-o-4_5` con las banderas `init_audio=True` e `init_tts=True`, y la ejecución de herramientas requiere un backend LLM compatible con OpenAI.
- El modelo tiene 0 descargas y 1 me gusta en el momento de la consulta; el ecosistema de evaluación pública es escaso y los benchmarks proceden del propio autor.
- Riesgo de alucinación en las respuestas habladas y en las llamadas a herramientas no cuantificado; no hay datos publicados sobre tasas de error fuera de FDB v3.0.
- La longitud de contexto y los requisitos de hardware no están documentados, lo que dificulta dimensionar despliegues en producción.
- La licencia del adaptador es Apache 2.0, pero el uso del modelo base queda sujeto a los términos de MiniCPM-o 4.5; es necesario revisarlos antes de uso comercial.
- El adaptador no se publica cuantizado; el soporte de cuantización depende del modelo base y no está confirmado oficialmente.

## Enlaces

- Hugging Face: https://huggingface.co/ICTNLP/LiveAct
- Repositorio GitHub: https://github.com/ictnlp/AgenticDuplex
- Artículo arXiv: https://arxiv.org/abs/2612.32383
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Perfil del autor principal: https://scholar.google.com/citations?user=XwHtPyAAAAAJ&hl=zh-CN
- Contacto: guoshoutao@ict.ac.cn
