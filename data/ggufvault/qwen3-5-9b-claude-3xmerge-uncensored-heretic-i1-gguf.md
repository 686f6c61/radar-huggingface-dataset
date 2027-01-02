# ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF

## Resumen

Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF es una reedición cuantizada en formato IQ4_XS, generada con llama.cpp, del modelo de texto xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, que a su vez es un merge de tres variantes basadas en la arquitectura Qwen3.5 (clase Qwen3_5ForConditionalGeneration) de aproximadamente 9,4 mil millones de parámetros. La publicación corre a cargo de ggufvault, un perfil especializado en cuantizaciones GGUF con calibración iMatrix, y está pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar en hardware de consumo un modelo de casi 9B con capacidades de razonamiento, código, tool calling y contexto largo, sin depender de GPU de datacenter. La variante "UNCENSORED-heretic" aplica una intervención de direccionado de comportamiento (steering) sobre las capas 16 a 23 que reduce drásticamente las negativas a responder: según los datos de la model card, las negativas bajan de 99/100 en el modelo original a 1/100, con una divergencia KL de 0,0205.

Es relevante ahora porque la familia Qwen3.5, con su plantilla ChatML "thinking-ready" y soporte de tool calling, se ha convertido en una de las bases más usadas para agentes locales, y esta reedición IQ4_XS ofrece una huella de 6,2 GB que cabe en GPUs de 8-12 GB de VRAM. Se publicó el 20 de diciembre de 2026 y acumula unas 2.471 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 9.197.093.888 (~9,41B en la model card; ~9,2B en metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS (este repo, con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo estático separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 6,2 GB) |
| Cuantizador | ggufvault (perfil kaggle_27b_q8, protección de tensores de salida/embedding en Q8_0) |
| Plantilla de chat | ChatML estilo Qwen, con soporte de razonamiento y `--jinja` (7.950 caracteres) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Corpus de calibración | bartowski_v6 (Bartowski calibration_datav5 + OpenHermes-2.5 + GSM8K + python_code_instructions_18k_alpaca) |
| Runtime compatible | llama.cpp, Ollama, LM Studio, Jan, Open WebUI; endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la clase Qwen3_5ForConditionalGeneration con unos 9,4 mil millones de parámetros. El modelo GGUF es una conversión de pesos mediante llama.cpp, no un entrenamiento nuevo; la calibración de los tensores IQ4_XS se ha hecho con iMatrix sobre un corpus híbrido de bartowski_v6 combinado con OpenHermes-2.5 (conversación multi-turno), GSM8K (razonamiento aritmético encadenado) y python_code_instructions_18k_alpaca (código), estratificado para cubrir chat, tool calling, CoT y snippets de código en la misma proporción.

El upstream es un merge de tres variantes del modelo Clase Qwen3.5-9B con trazas de distintos datasets de razonamiento: armand0e/claude-fable-5-claude-code, lambda/hermes-agent-reasoning-traces, Jackrong/Claude-opus-4.7-TraceInversion-5000x y Jackrong/Claude-opus-4.6-TraceInversion-9000x. Sobre esa mezcla se aplica una intervención de direccionado de actitudes "heretic/uncensored" entre las capas 16 y 23 con los parámetros preserve_good_behavior_weight=0,6496, steer_bad_behavior_weight=0,0006, overcorrect_relative_weight=0,9719 y neighbor_count=14. El resultado, tal como reporta la model card, es una reducción de negativas de 99/100 a 1/100 con KL divergence 0,0205 frente al merge sin intervenir, lo que indica que el cambio es quirúrgico y no generalizado a toda la distribución.

La plantilla Jinja2 embebida introduce una identidad propia ("Qwythos, un modelo creado por Empero AI") que solo debe mencionarse si el usuario pregunta por ella. La model card no documenta número de tokens de entrenamiento, composición completa del pretraining ni si hubo RLHF o DPO en el upstream, por lo que no es posible caracterizarlos con rigor.

## Capacidades

- Generación de texto en conversación multi-turno con plantilla ChatML y soporte de modo razonamiento ("thinking-ready", etiquetas think).
- Razonamiento encadenado y matemáticas, reforzado por la calibración con GSM8K y por los datasets de trazas de razonamiento de Claude Opus.
- Generación y edición de código, con trazas de Python y datasets orientados a código.
- Tool calling y function calling: la model card documenta un formato explícito de llamada a herramientas con `<tool_call>` y JSON de argumentos.
- Comportamiento agéntico y razonamiento multi-paso, derivado del dataset hermes-agent-reasoning-traces.
- Contexto largo (etiqueta `long-context`), aunque la longitud exacta no se ha especificado.
- Capacidades multimodales aparentes: la plantilla Jinja2 describe tokens `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` y el modelo declara la clase Qwen3_5ForConditionalGeneration; no obstante, la model card no documenta explícitamente un tower de visión ni ejemplos de uso con imagen, por lo que conviene tratarlo como no confirmado.
- Comportamiento "uncensored/heretic": se atenúan las negativas en temas sensibles como resultado de la intervención de direccionado descrita.
- Multilingüe: no documentado en la ficha (los datasets citados son predominantemente en inglés).

## Casos de uso

- Agente local de automatización de tareas: el modelo cabe en una GPU de 12 GB en cuantización IQ4_XS y soporta tool calling nativo, por lo que puede integrarse en un orquestador (Ollama, LM Studio, llama.cpp server) que exponga herramientas como shell, filesystem o API REST, con contexto largo suficiente para cadenas de varios pasos.
- Asistente de programación on-premise: combina salida de código y formato de tool call, lo que permite engancharlo a un harness tipo Codex/Claude Code local que ejecute tests y devuelva resultados en el mismo hilo de conversación, sin salida de datos a la nube.
- Atención al cliente con filtros de moderación propios: al venir "uncensored", no es adecuado como asistente de cara al público sin una capa de moderación superior, pero sí para agentes de soporte internos o simulaciones adversariales donde las negativas del modelo base interrumpen flujos legítimos.
- Investigación y red teaming de seguridad: su tasa de negativas de 1/100 con KL 0,0205 frente al base convierte a esta variante en una herramienta útil para estudiar jailbreaks, robustez y diferencias de distribución entre modelos con y sin direccionado.
- Generación de documentación técnica y resúmenes de repositorios: el modelo gestiona entradas largas y trazas de código, así que puede resumir PRs, generar changelogs o redactar documentación de API en inglés con un coste marginal nulo por inferencia local.
- Prototipado de razonamiento aritmético y tutoring educativo: con calibración específica en GSM8K y trazas de CoT, es útil para generar explicaciones paso a paso en cuadernos interactivos o entornos de estudio offline.
- Evaluación comparativa de cuantizaciones: el repo está pensado como contrapartida de la serie estática `Q8_0/Q6_K/Q5_K_M/Q4_K_M`, por lo que sirve como referencia de calidad de IQ4_XS frente a K-quants en el mismo modelo base.

## Benchmarks y rendimiento

Los únicos datos numéricos publicados en la ficha se refieren a la intervención "heretic" del modelo base, no a rendimiento estándar (MMLU, HumanEval, GSM8K):

| Métrica | Este modelo | Merge sin intervenir (xtools-at/Qwen3.5-9B-Claude-3xMerge) |
|---|---|---|
| Negativas (refusals) | 1/100 | 99/100 |
| Divergencia KL frente al merge base | 0,0205 | 0 (por definición) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K, MT-Bench u otros.

## Requisitos de hardware

- VRAM estimada: alrededor de 5,0-5,5 GB para los pesos en IQ4_XS (el repo ocupa 6,2 GB incluyendo otros artefactos) más 1-2 GB de caché KV para un contexto medio (8-16k), lo que da un total práctico de 6-8 GB en inferencia con llama.cpp u Ollama.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para contexto moderado; RTX 3060 Ti/4060 Ti 8 GB, RTX 4070 12 GB, RTX 4080/4090 para contexto muy largo y mayor throughput. En datacenter, una A100 o H100 sobreescaladas para el tamaño, pero cómodas si se quiere servir en batched.
- Cabe en GPU de consumo: sí, en modelos de 8 GB o más con cuantización IQ4_XS y contexto contenido; en GPUs de 6 GB conviene reducir contexto por debajo de 4k.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; la model card confirma compatibilidad de endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Soporte de offload CPU/GPU: el formato GGUF permite split parcial, de modo que un equipo con 16 GB de RAM y una GPU de 6 GB puede ejecutar el modelo con capas parciales en CPU.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo en la ficha, así que la comparación se ciñe a características estructurales. Solo se listan comparables del mismo entorno (familias Qwen3.5 9B y derivados cuantizados).

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF (este) | ~9,4B | No disponible | Apache 2.0 | GGUF (IQ4_XS) | Merge uncensored + calibración iMatrix |
| ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF | ~9,4B | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base, cuantización estática K-quant |
| xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic | ~9,4B | No disponible | Apache 2.0 | Safetensors | Modelo base sin cuantizar del que deriva este repo |
| xtools-at/Qwen3.5-9B-Claude-3xMerge | ~9,4B | No disponible | Apache 2.0 | Safetensors | Merge original sin intervención heretic (99/100 negativas) |

Otros modelos comparables de la misma categoría (p. ej. Qwen3.5-9B base oficial, Llama 3.1 8B, Mistral Nemo 12B) no figuran en la información proporcionada, por lo que no se compara su rendimiento.

## Limitaciones y advertencias

- Sesgos y contenido: la intervención "heretic" reduce negativas a 1/100, lo que implica que el modelo puede producir contenido sensible, ofensivo o inapropiado sin filtros. No debe exponerse a usuarios finales sin una capa de moderación propia.
- Riesgo de alucinación: al haberse afinado con trazas de razonamiento (datasets de tipo TraceInversion y claude-code), puede imitar estilos de razonamiento de otros modelos y presentar confianza espuria en hechos no verificados; no se han publicado benchmarks que lo cuantifiquen.
- Identidad inyectada: la plantilla Jinja2 introduce una identidad alternativa ("Qwythos, un modelo creado por Empero AI"). En producción conviene revisar o sanear la plantilla antes de desplegar si no se desea esa presentación.
- Multilingüe: los idiomas soportados no están documentados; los datasets de entrenamiento y calibración son principalmente en inglés, por lo que el rendimiento en castellano no está verificado.
- Contexto: la longitud exacta no está publicada; la etiqueta `long-context` indica capacidad, pero no hay número confirmado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo upstream procede de un merge con datos de trazas de modelos de terceros (Claude Opus, Hermes) cuya situación de derechos puede ser ambigua; conviene revisar la cadena antes de explotación comercial.
- Visión: la plantilla Jinja2 sugiere soporte multimodal y el nombre de clase es `ForConditionalGeneration`, pero la model card no documenta un encoder de visión ni pruebas de imagen, por lo que no debe asumirse multimodalidad.
- Cuantización IQ4_XS: introduce pérdida de precisión no medida en benchmarks en esta ficha; para casos sensibles a la calidad conviene usar Q5_K_M o Q6_K del repo estático.
- Producción: la variante "heretic" y el nombre de clase `Qwen3_5ForConditionalGeneration` indican un modelo experimental; no hay garantías de versionado estable ni evaluación de seguridad.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF
- Repo estático de cuantizaciones K-quant: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF
- Modelo base (heretic, sin cuantizar): https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
- Merge original: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración/trazas: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code
- Datasets de trazas agénticas: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Datasets de TraceInversion: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x y https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
