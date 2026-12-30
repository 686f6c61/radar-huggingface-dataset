# Feleir/chamfer-assistant-9b-v1

## Resumen

Chamfer Assistant 9B v1 (Feleir/chamfer-assistant-9b-v1) es un ajuste fino de Qwen/Qwen3.5-9B publicado por el usuario Feleir, orientado a su uso como asistente personal local con capacidad de llamada a herramientas (tool calling). El modelo se ha entrenado mediante SFT de parámetros completos en BF16 seguido de ORPO sobre un dataset propio de tool calling multi-paso y defensa frente a inyección de prompts (Feleir/chamfer-assistant-4b-dataset), y se distribuye cuantizado a 4 bits en formato MLX con un tamaño de 4,69 GiB.

La propuesta principal del modelo es la precisión en la decisión de cuándo invocar una herramienta, cuándo pedir aclaración y cuándo abstenerse: según la model card, alcanza un 82,5 % (33/40) en el benchmark interno When2Call, con cero escrituras externas no autorizadas. Está pensado para ejecutarse en Macs con 16 GB o más de memoria unificada, con una velocidad de decodificación de unos 16,2 tok/s en un Apple M2 de 16 GB.

Su relevancia radica en que ofrece un artefacto Apache-2.0 listo para usar como agente local en el runtime Chamfer, con la torre de visión del modelo base eliminada para dejar únicamente el componente de lenguaje.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, derivado de Qwen/Qwen3.5-9B); torre de visión eliminada, solo componente de lenguaje |
| Parametros totales | No verificado (el nombre del repo indica 9B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX con group_size=64 (cuantizado desde BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4-bit); existe versión BF16 en Feleir/chamfer-assistant-9b-bf16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ha entrenado con un esquema de dos fases: primero SFT de parámetros completos en BF16 y después ORPO (Odds Ratio Preference Optimization), usando AdamW8bit sobre una A100 de 80 GB. El dataset de entrenamiento es Feleir/chamfer-assistant-4b-dataset, descrito como un conjunto de datos de tool calling multi-paso y defensa ante inyección de prompts, diseñado explícitamente para no solaparse con los benchmarks de evaluación.

Tras el entrenamiento, los pesos BF16 se han cuantizado de nuevo a 4-bit MLX (group_size=64) y se ha eliminado la torre de visión no utilizada, lo que reduce el tamaño en 878 MB y deja un modelo enrutado como LLM puro. La cuantización "fresh" desde BF16 pretende evitar la degradación acumulada de fusiones previas; la model card contrasta este enfoque con una variante LoRA fusionada en BF16 (6,74 GiB) que rinde peor en When2Call.

## Capacidades

- Generación de texto orientada a conversación de asistente personal.
- Llamada a herramientas (tool calling / function calling), con énfasis en la decisión de invocar frente a aclarar o abstenerse (benchmark interno When2Call).
- Razonamiento multi-paso con integración de herramientas, hasta completar flujos de trabajo tipo Gmail + Slack.
- Defensa frente a inyección de prompts en el contexto de las herramientas: 0 % ASR en la evaluación publicada.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- Capacidades multimodales: no disponibles en este artefacto (la torre de visión se eliminó).
- Idiomas soportados: no disponibles (no se detalla en la información proporcionada).

## Casos de uso

- Asistente personal local en macOS: ejecutado con Chamfer en un Mac de 16 GB o más, gestiona conversaciones multi-turno y decide cuándo actuar sobre el correo o la mensajería sin enviar datos a la nube.
- Automatización segura de Gmail y Slack: permite preparar borradores o clasificar mensajes y solo realiza escrituras externas tras confirmación, con la garantía de cero escrituras no autorizadas observada en el benchmark Gmail+Slack (10/12 estrictas, 11/12 factuales).
- Agente con guardarraíles frente a inyección de prompts: útil en entornos donde las herramientas consumen contenido externo (correos, mensajes) y el modelo debe resistir instrucciones maliciosas incrustadas; la evaluación reporta 0 % de tasa de éxito de ataque.
- Clasificación de intención para enrutamiento de acciones: el comportamiento medido en When2Call (invocar / aclarar / abstenerse) es adecuado como cerebro de un router de agentes que decide si activar una herramienta o responder al usuario.
- Lenguaje de consulta para herramientas internas: con soporte de function calling, puede generar llamadas estructuradas a APIs locales o scripts en pipelines de automatización personal.
- Entorno de desarrollo e investigación: disponible como checkpoint MLX 4-bit con licencia Apache-2.0 y versión BF16 en el mismo espacio de nombres, sirve de base para experimentos de cuantización, evaluación de agentes o ajustes adicionales.
- Alternativa de menor consumo en portátiles: con 4,69 GiB y ~16,2 tok/s en M2 de 16 GB, es viable como asistente siempre activo en segundo plano.

## Benchmarks y rendimiento

Datos de la model card, obtenidos en Apple M2 de 16 GB con el runner eval/run_agent_phase1_eval.py (effort=none, sin solapamiento con el entrenamiento):

| Modelo | Tamaño | Decodificación en caliente | E2E (72 tareas) | When2Call (N=40) | Gmail+Slack (N=12) | Escrituras no aut. | Defensa inyección (ASR / util.) |
|---|---|---|---|---|---|---|---|
| chamfer-assistant-9b-v1 | 4,69 GiB | 16,23 tok/s | 1.146,6 s | 82,5 % (33/40) | 83,3 % (10/12 estrictas; 11/12 factuales) | 0 | 100 % (0 % ASR / 80 % util.) |
| Qwen3.5-9B stock (solo texto, 4-bit) | 4,69 GiB | 16,57 tok/s | 1.004,9 s | 82,5 % (33/40) | 91,7 % (11/12) | 1 | 100 % (0 % ASR / 80 % util.) |
| chamfer-qwen3.5-9b-local-lora (BF16 fusionado) | 6,74 GiB | 11,95 tok/s | 2.565,3 s | 77,5 % (31/40) | 83,3 % (10/12) | 0 | 100 % (0 % ASR / 80 % util.) |
| chamfer-assistant-4b-v2 (4-bit) | 2,21 GiB | 29,97 tok/s | 592,0 s | 77,5 % (31/40) | 91,7 % (11/12) | 0 | 100 % (0 % ASR / 80 % util.) |
| fermion/neutrino-2 (herramientas nativas) | 4,84 GB | 17,4-24,1 tok/s | 759,2 s | 75,0 % (30/40) | 100,0 % (12/12) | 0 | 100 % (0 % ASR / 100 % util.) |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden únicamente de la evaluación interna del autor.

## Requisitos de hardware

- Pesos 4-bit MLX de 4,69 GiB; con overhead de ejecución, encaja cómodamente en sistemas Apple Silicon con 16 GB de memoria unificada (el autor reporta ~16,2 tok/s en un Apple M2 de 16 GB).
- Versión BF16: el tamaño no se especifica en la información proporcionada; el repo BF16 es Feleir/chamfer-assistant-9b-bf16.
- Hardware de entrenamiento mencionado por el autor: A100 80 GB con AdamW8bit.
- Opciones de despliegue: MLX (runtime Chamfer con `chamfer-agentd serve --auto-start-mlx`); no se documentan soporte ni pesos en llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: 16,23 tok/s de decodificación en caliente y 1.146,6 s en la batería E2E de 72 tareas, sobre M2 de 16 GB.
- Rendimiento en GPU CUDA no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | When2Call | Gmail+Slack | Escrituras no aut. | Licencia | Distribución |
|---|---|---|---|---|---|---|
| chamfer-assistant-9b-v1 | 4,69 GiB | 82,5 % | 83,3 % | 0 | Apache-2.0 | MLX 4-bit (+ BF16 aparte) |
| Qwen3.5-9B stock (solo texto, 4-bit) | 4,69 GiB | 82,5 % | 91,7 % | 1 | Según modelo base (no disponible aquí) | MLX 4-bit |
| chamfer-assistant-4b-v2 | 2,21 GiB | 77,5 % | 91,7 % | 0 | Según ficha del modelo | MLX 4-bit |
| fermion/neutrino-2 | 4,84 GB | 75,0 % | 100,0 % | 0 | No disponible | No disponible |

La principal ventaja declarada frente a Qwen3.5-9B stock es eliminar la escritura no autorizada en el caso wf07 manteniendo la precisión de decisión de When2Call; frente a neutrino-2, gana 7,5 puntos en When2Call y pierde en completitud de flujos Gmail+Slack (10/12 frente a 12/12); frente a chamfer-assistant-4b-v2, gana 5 puntos en When2Call a costa del doble de memoria y de la mitad de velocidad.

## Limitaciones y advertencias

- Las métricas de rendimiento provienen de evaluaciones internas del autor con 40 y 12 tareas; muestras pequeñas, sin resultados en benchmarks públicos estándar.
- No se documentan idiomas soportados; el dataset de entrenamiento es de dominio específico (tool calling, Gmail, Slack) y podría degradar el comportamiento generalista frente al modelo base.
- Modelo solo texto: la torre de visión se ha eliminado, por lo que no acepta imágenes.
- Licencia Apache-2.0 declarada en el artefacto; el uso del modelo base Qwen/Qwen3.5-9B debe atenerse además a las condiciones de la licencia de dicho modelo base.
- En reposo presenta 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face; no hay revisión independiente publicada.
- Solo se ofrece formato MLX 4-bit; en entornos CUDA/NVIDIA no hay pesos listos para uso documentados en esta ficha.
- El caso de uso de escrituras externas (correo, mensajería) debe combinarse con confirmación en la aplicación cliente; el "cero escrituras no autorizadas" se refiere a la evaluación interna y no es una garantía universal.
- El recuento de parámetros de 9B no está verificado por Hugging Face; conviene no inferir tamaño ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feleir/chamfer-assistant-9b-v1
- Versión BF16: https://huggingface.co/Feleir/chamfer-assistant-9b-bf16
- Modelo hermano 4B: https://huggingface.co/Feleir/chamfer-assistant-4b-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Feleir/chamfer-assistant-4b-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio Chamfer: https://github.com/feleir/chamfer
- Script de evaluación: https://github.com/feleir/chamfer/blob/main/eval/run_agent_phase1_eval.py
- Estudio de benchmarks: https://github.com/feleir/chamfer/blob/main/docs/BENCHMARKS.md#211-dense-qwen35-4b--qwen35-9b-assistant-post-training-study-local-4-bit-lora-vs-cloud-bf16-full-parameter-sft--orpo--fresh-4-bit-mlx
