# jiehangwu/qwen3-4b-agent-lora-mlx

## Resumen

`jiehangwu/qwen3-4b-agent-lora-mlx` es un adaptador LoRA (QLoRA sobre pesos congelados en 4 bits) entrenado en MLX para `mlx-community/Qwen3-4B-Instruct-2507-4bit`, la cuantizacion de 4 bits del modelo `Qwen/Qwen3-4B-Instruct-2507` de Qwen. Ocupa unos 28 MB y anade 7,34 millones de parametros entrenables (0,18% del modelo base). Su proposito es corregir y reforzar el formateo estructurado de llamadas a herramientas y el comportamiento de agente en entornos locales de Apple Silicon.

El problema que resuelve es concreto: el modelo base cuantizado a 4 bits a veces omite la etiqueta de cierre de la llamada a herramienta, lo que provoca que los parsers en streaming descarten la llamada completa. El adaptador mejora la fiabilidad de ese formato, mantiene la calidad de respuesta directa y la prudencia ante parametros ausentes (preguntar en lugar de inventar argumentos), e incluye una plantilla de chat parcheada que evita inyectar etiquetas think vacias en turnos no razonadores.

Es relevante porque permite ejecutar un backend local de agente de codigo y tool calling en un MacBook con Apple Silicon, con un consumo de memoria GPU de entre 2,74 y 3,12 GB, sirviendo mediante `mlx_lm.server` un endpoint compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador LoRA de bajo rango sobre pesos congelados en 4 bits |
| Parametros totales | 4B (modelo base) |
| Parametros activos | 7,34M entrenables en el adaptador (0,18% del base) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_seq_length de entrenamiento: 2048) |
| Tipos de cuantizacion | 4 bits (MLX), compatible con fusion mediante `mlx_lm.fuse` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato MLX (adaptador LoRA, ~28 MB) |
| Libreria | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado con `mlx-lm` en modo QLoRA: los pesos del modelo base de 4 bits permanecen congelados y se entrenan adaptadores de bajo rango. La configuracion es `rank = 8`, `scale = 2.0`, `dropout = 0.05`, aplicada sobre las 16 capas superiores de las 36 del modelo. La optimizacion usa AdamW con pico de learning rate de 3e-5 (8 pasos de warmup, decaimiento coseno hasta 3e-6), tamano de lote efectivo 8 (`batch_size = 2`, `grad_accumulation_steps = 4`), 80 iteraciones, `max_seq_length = 2048` y `mask_prompt = true`.

El dataset de entrenamiento consta de 964 muestras normalizadas y divididas en conversaciones con prefijo desenrollado (791 de train, 86 de validacion, 87 de test), con la mascara de prompt activada para entrenar unicamente sobre las llamadas a herramienta y respuestas finales del asistente. La composicion aproximada es: 50% tool calling MCP multiturno general (`Agent-Ark/Toucan-1.5M`, subconjunto Qwen3), 33% llamadas de herramienta de codigo sobre repositorios verificadas por ejecucion (`nebius/SWE-rebench-openhands-trajectories`, filtrado con `resolved == True`), 9% preguntas de aclaracion ante parametros ausentes (`nvidia/When2Call`, filtrado frente a rechazos genericos) y 8% Q&A directo de codigo con herramientas presentes (`nvidia/Nemotron-SFT-OpenCode-v1`). La perdida de validacion paso de 1,031 a 0,334, con una perdida de test en held-out de 0,591 (perplejidad 1,806). No se documenta RLHF ni DPO en la informacion disponible.

La innovacion tecnica destacable es el parche de `chat_template.jinja`, que evita que los turnos no razonadores con `reasoning_content` vacio inyecten etiquetas think vacias al formatear el historial multiturno o durante el entrenamiento.

## Capacidades

- Generacion de texto y Q&A directo, incluyendo preguntas genericas sobre codigo.
- Tool calling y function calling con formato estructurado de llamada a herramienta, reforzado para servidores locales compatibles con OpenAI.
- Agentes de codigo: llamadas a herramientas de edicion y ejecucion verificadas sobre repositorios.
- Razonamiento multi-paso dentro de bucles de agente con historial multiturno.
- Prudencia ante parametros ausentes: solicita aclaracion en lugar de inventar argumentos.
- Salida en JSON valido (100% de JSON valido en la evaluacion documentada).
- Plantilla de chat corregida para turnos sin modo razonador.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Backend local de agente de codigo en MacBook: servir el adaptador fusionado con `mlx_lm.server` como endpoint compatible con OpenAI y conectarlo a arneses como DeepSeek Harness, OpenCode o Goose, con consumo de GPU de unos 2,74 GB tras la fusion.
- Automatizacion de tool calling en desarrollo local: el adaptador corrige la omission de la etiqueta de cierre de la llamada a herramienta que provoca que los parsers en streaming descarten llamadas, reduciendo fallos en pipelines de agente.
- Asistentes que piden aclaracion antes de ejecutar acciones: al entrenarse con filas de `When2Call`, el modelo pregunta por parametros ausentes en lugar de fabricar argumentos, lo que es util en agentes con efectos secundarios como escritura de ficheros o llamadas a API.
- Edicion de codigo asistida sobre repositorios locales: con un 33% de trayectorias de codigo verificadas por ejecucion, es adecuado para tareas de parche y navegacion de codigo en un entorno offline.
- Prototipado de agentes MCP: el 50% del entrenamiento proviene de tool calling MCP multiturno, por lo que encaja en pruebas de integracion con servidores MCP.
- Evaluacion de harness de agentes sin coste de API: el modelo permite iterar sobre prompts, esquemas de herramientas y parsers en local, sin depender de servicios externos.
- Servidores de desarrollo sin conexion: despliegue en portatil para pruebas de integracion con latencia baja y sin salida a internet.

## Benchmarks y rendimiento

Suite de evaluacion de 10 casos de codigo y tool calling general documentada por el autor:

| Modelo | Aprobados | Precision de decision | JSON valido | Memoria GPU pico |
|---|---|---|---|---|
| Base `mlx-community/Qwen3-4B-Instruct-2507-4bit` | 8 / 10 | 80% | 100% | 2,74 GB |
| Base + adaptador LoRA | 10 / 10 | 100% | 100% | 3,12 GB |
| Fusionado en 4 bits (`mlx_lm.fuse`) | 10 / 10 | 100% | 100% | 2,74 GB |

Perdidas de entrenamiento documentadas: validacion 1,031 a 0,334; test en held-out 0,591 (perplejidad 1,806). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM (memoria unificada en Apple Silicon) estimada: 2,74 GB con el modelo fusionado en 4 bits; 3,12 GB con el adaptador adjunto sin fusionar; rango aproximado de 2,7 a 3,1 GB segun el autor.
- GPU recomendadas: Apple Silicon (MacBook con chip de la familia M). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: `mlx_lm.server` (endpoint compatible con OpenAI, con soporte de tool_calls, `--max-tokens 2048 --temp 0.1`), `mlx_lm.generate`, y fusionado previo con `mlx_lm.fuse`. No se documenta soporte para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jiehangwu/qwen3-4b-agent-lora-mlx` | 4B + 7,34M LoRA | no disponible (entrenamiento a 2048) | 10/10 en suite propia de 10 casos; JSON valido 100% | Apache-2.0 | Hugging Face, formato MLX |
| `mlx-community/Qwen3-4B-Instruct-2507-4bit` (base) | 4B en 4 bits | no disponible | 8/10 en la misma suite; JSON valido 100% | Apache-2.0 | Hugging Face, formato MLX |
| `Qwen/Qwen3-4B-Instruct-2507` (original) | 4B | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face, safetensors |
| Modelos de 8B-9B o frontera | >= 8B | no disponible | el autor indica mayor capacidad en refactorizaciones grandes | variable | no disponible |

## Limitaciones y advertencias

- Es un modelo de 4B parametros cuantizado a 4 bits: para refactorizaciones grandes de multiples ficheros o planificacion de horizonte largo, modelos de 8B-9B o frontera seran mas capaces segun el propio autor.
- El contexto maximo de entrenamiento es 2048 tokens y no se documenta la longitud de contexto efectiva del modelo base; conviene no asumir ventanas mayores sin verificar.
- La evaluacion se limita a una suite propia de 10 casos; no hay resultados de benchmarks publicos estandar, por lo que la comparacion con otros modelos es limitada.
- Al conectar con un arnes de agente, mantener habilitados solo los plugins de herramientas necesarios para evitar que los esquemas de herramienta ocupen la ventana de contexto.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el entrenamiento con `When2Call` mitiga la fabricacion de argumentos, pero no elimina el riesgo en otros dominios.
- Idiomas soportados: no disponible; el adaptador se entreno con datasets en ingles, lo que puede degradar el rendimiento en castellano.
- Restricciones de licencia: Apache-2.0 para el adaptador y el modelo base; los datasets de entrenamiento incluyen componentes CC-BY-4.0 (`SWE-rebench-openhands-trajectories`, `When2Call`, `Nemotron-SFT-OpenCode-v1`), por lo que conviene revisar las obligaciones de atribucion en productos derivados.
- El formato de pesos es exclusivo de MLX; ejecutarlo fuera de Apple Silicon requiere reconversion a otro formato, lo cual no esta documentado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jiehangwu/qwen3-4b-agent-lora-mlx
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base cuantizado (MLX 4 bits): https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- DeepSeek Harness: https://github.com/deepseek-ai/deepseek-harness
- Dataset `Agent-Ark/Toucan-1.5M`: https://huggingface.co/datasets/Agent-Ark/Toucan-1.5M
- Dataset `nebius/SWE-rebench-openhands-trajectories`: https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- Dataset `nvidia/When2Call`: https://huggingface.co/datasets/nvidia/When2Call
- Dataset `nvidia/Nemotron-SFT-OpenCode-v1`: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
