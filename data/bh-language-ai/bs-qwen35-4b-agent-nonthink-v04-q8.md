# BH-Language-AI/bs-qwen35-4b-agent-nonthink-v04-q8

## Resumen

BH-AgentMujo-1-4B-8Q es la distribución cuantizada en GGUF Q8_0 del modelo de agente en bosnio de la familia BH-AgentMujo, desarrollada por el equipo GAMA / BH-Language-AI (Kolektiv d.o.o.). Se construye sobre el modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768` (Apache-2.0, 32 capas, dimensión oculta 2560, vocabulario de 32768 tokens) mediante un proceso de SFT en seis iteraciones (joint-01 a joint-06) seguido de DPO-01, con un merge en dos etapas. El resultado es un modelo especializado en la selección y el formateo de llamadas a herramientas (tool calling) en lengua bosnia, pensado para integrarse en un motor de políticas denominado AgentMujo Policy Engine.

El modelo resuelve un problema muy concreto: la orquestación de agentes que proponen acciones sobre un sistema Linux en bosnio, devolviendo llamadas a herramientas en formato legible por máquina que luego son validadas y ejecutadas por el Policy Engine (con decisiones de permitir, requerir confirmación o denegar). No ejecuta herramientas por sí mismo; su función es proponer la herramienta y los argumentos correctos. Con 3.653.938.176 parámetros reales (etiquetado comercial como "4B") y una ventana de contexto heredada del modelo base de 32768 tokens, está optimizado para despliegue ligero sin stack de Python.

Su relevancia actual radica en que demuestra un ciclo completo de ajuste (SFT + DPO) sobre un modelo pequeño con métricas de evaluación propias y verificables, orientado a un nicho lingüístico poco cubierto (bosnio) y a un caso de uso de agentes con control de seguridad explícito. La licencia Apache-2.0 facilita su adopción comercial, aunque el alcance lingüístico y de dominio es deliberadamente estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5; 32 capas, hidden 2560, vocab 32768) |
| Parametros totales | 3.653.938.176 (etiquetado como 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (heredada del modelo base `Qwen3.5-4B-bos-32768`) |
| Tipos de cuantizacion | Q8_0 (GGUF); el repo bf16 hermano ofrece pesos completos |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0); bf16 en el repo hermano `bh-agentmujo-1-4b` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only heredado del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768` (commit `34a62191`), con 32 capas, dimensión oculta de 2560 y vocabulario de 32768 tokens. El entrenamiento se realizó sobre el framework propio `agentmujo-training` en dos fases: primero un SFT en seis iteraciones (joint-01 a joint-06, con mix v0.31 y evaluación de 0.7614), y después un ajuste DPO-01 (train loss 0.67, 9 pasos, ejecutado en una GPU T4). El proceso concluye con un merge en dos etapas para combinar los pesos ajustados con los del modelo base.

La cuantización se generó con `convert_hf_to_gguf.py --no-mtp` de llama.cpp y el tipo `Q8_0`, produciendo archivos de aproximadamente 3.9 GB cada uno, con `qwen35.block_count=32` y 426 tensores. El repo incluye varias versiones GGUF (v0.1, v0.2, v0.3, dpo01, dpo02 y v0.5), siendo `model-q8-4b-dpo01.gguf` la versión "live" según la model card y `model-q8-v0.5.gguf` la que sigue al modelo completo v05. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de la referencia al "mix v0.31".

## Capacidades

- Selección de herramientas (tool selection) y generación de llamadas a herramientas en formato legible por máquina, en bosnio.
- Razonamiento de múltiples pasos (multi-step) para descomponer tareas de agente.
- Comportamiento de confirmación: el modelo distingue cuándo debe solicitar confirmación al usuario antes de proponer una acción.
- Preferencia de alto nivel (high-level preference) y respeto de políticas de seguridad, con rechazo (refusal) cuando corresponde.
- Generación de JSON estructurado y modo "notool" (respuesta sin invocar herramientas).
- Conversación multi-turno en bosnio.
- Integración con el AgentMujo Policy Engine para la ejecución controlada de acciones sobre Linux.
- No dispone de modo "thinking" en esta variante (nonthink); el modo think se mantiene en la versión v0.4-think.

## Casos de uso

- Orquestación de agentes sobre Linux en bosnio: el modelo propone la herramienta y los argumentos (por ejemplo, comprobar el estado de un servicio nginx) y el Policy Engine decide si ejecutar, pedir confirmación o denegar. Es adecuado por su entrenamiento específico en tool selection y su salida estructurada.
- Asistentes de operaciones con control de seguridad: en entornos donde las acciones destructivas requieren confirmación explícita, el modelo activa el comportamiento de confirmación entrenado y evita ejecuciones no supervisadas.
- Automatización de atención al cliente en bosnio: gestión de conversaciones multi-turno con contexto de hasta 32768 tokens para consultas de inventario, precios o estado de pedidos.
- Integración en pipelines de agentes vía Ollama o llama.cpp: al ser GGUF Q8_0, se despliega sin stack de Python, lo que simplifica su incorporación en entornos de producción ligeros.
- Enrutamiento de intenciones a herramientas internas: dado un mensaje de usuario, el modelo selecciona la herramienta correcta y rellena los argumentos, sirviendo como capa de decisión previa a la ejecución.
- Evaluación y prototipado de sistemas de agentes en lenguas eslavas del sur: su conjunto de benchmarks propio (tool_selection, argument_accuracy, multi_step, safety) permite medir la calidad del enrutamiento antes de desplegar.
- Moderación y rechazo controlado: el modo refusal y la política de denegación permiten construir asistentes que declinan peticiones fuera de alcance de forma consistente.

## Benchmarks y rendimiento

Datos publicados en la model card (gate limpio, sin las muestras contaminadas 010/035):

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

El resultado global del gate se resume como 13W-25T-0L (cero regresiones) frente a 2B v0.5, y 0W-45T-0L frente a 4B v0.3 limpio. La única muestra fallida es bench-045, atribuida a la estrictez del scorer y no al modelo. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: en torno a 4-5 GB para los pesos, más overhead de contexto; con 32768 tokens de contexto la memoria KV puede añadir varios GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para uso con contexto moderado; A100 o H100 para despliegues con contexto completo y concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y similares con 8 GB o más.
- Opciones de despliegue: Ollama (`ollama create` con Modelfile apuntando al GGUF), llama.cpp (`llama serve -hf`), y potencialmente vLLM o TGI si se convierte a un formato compatible; el repo está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-4B-8Q | 3.65B | 32768 | Agente tool calling en bosnio, Q8 GGUF | Apache-2.0 | Hugging Face (este repo) |
| bh-agentmujo-1-4b | 3.65B | 32768 | Mismo modelo en bf16 completo | Apache-2.0 | Hugging Face (repo hermano) |
| bh-agentmujo-1-2b | no disponible | no disponible | Clase ligera de la misma familia | Apache-2.0 | Hugging Face |
| bh-agentmujo-1-9b | no disponible | no disponible | Clase más potente de la familia (gold06) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q8 introduce una ligera pérdida en la precisión de argumentos respecto a los pesos completos (documentada como 1.0→0.8 en el modelo de 2B; en el 4B DPO se midió 0.962 en el gate).
- El modelo propone herramientas pero no las ejecuta; la ejecución depende exclusivamente del AgentMujo Policy Engine, lo que obliga a desplegar esa infraestructura.
- El soporte lingüístico se limita al bosnio; no se garantiza un rendimiento equivalente en otros idiomas.
- La model card retira explícitamente una afirmación anterior sobre mejoras del DPO, al haberse detectado contaminación de datos (prompts de benchmark introducidos en el entrenamiento); conviene tratar con cautela las métricas históricas de versiones previas.
- Riesgo de alucinación en la selección de herramientas o argumentos fuera del dominio entrenado; el Policy Engine actúa como salvaguarda.
- El repo incluye múltiples archivos GGUF de versiones distintas; es necesario seleccionar el archivo correcto (`model-q8-4b-dpo01.gguf` como versión live) para evitar usar builds archivados.
- No se documentan sesgos específicos más allá de los heredados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-4b-agent-nonthink-v04-q8
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Repo bf16 hermano: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo ligero: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo más potente: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Bundle 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Versión 9B Q8: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Modelo relacionado (base Qwen3.5-9B BOS): https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Código de entrenamiento: https://github.com/gamai-io/bh-language-ai
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Organización: https://huggingface.co/BH-Language-AI
- Notas de verificación: https://gamai.io
