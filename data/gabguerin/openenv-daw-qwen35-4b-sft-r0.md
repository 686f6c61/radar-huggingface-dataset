# gabguerin/openenv-daw-qwen35-4b-sft-r0

## Resumen

openenv-daw-qwen35-4b-sft-r0 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario gabguerin, orientado al uso de herramientas en entornos de estación de trabajo de audio digital (DAW, *Digital Audio Workstation*). El modelo está especializado en tareas de manipulación musical a través de llamadas a herramientas mediante el protocolo MCP (*Model Context Protocol*), trabajando con MIDI y con la interfaz de Ableton dentro del entorno openenv-daw. Se trata de un modelo de 4.205.751.296 parámetros con arquitectura Qwen3.5, publicado en formato safetensors y con licencia Apache 2.0.

El modelo incorpora un modo de razonamiento selectivo adaptativo (etiquetas think) que se activa según la complejidad de la tarea, lo que le permite alternar entre respuestas directas y cadenas de razonamiento más elaboradas. Según la model card, ha sido evaluado sobre un conjunto de validación de 320 tareas, alcanzando un 76,2% de éxito global y una tasa de éxito del 95,0% en las familias de tareas de uso de herramientas, aunque con un rendimiento notablemente inferior (51,4%) en las tareas puramente musicales.

Su relevancia radica en que aborda un nicho poco cubierto: la automatización de operaciones complejas en DAW mediante agentes que interpretan instrucciones en lenguaje natural y las traducen en secuencias de llamadas a herramientas. Al estar construido sobre un modelo base de solo 4B parámetros, es desplegable en hardware relativamente modesto, lo que facilita su integración en flujos de producción musical asistidos por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos publicados); se menciona cuantizacion 4-bit MLX para despliegue |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205.751.296 parámetros, y se ha sometido a un ajuste fino supervisado (SFT) mediante LoRA, cuyos pesos se han fusionado posteriormente a bfloat16 para su publicación. Corresponde a la ronda 0 del ciclo 7 del proceso de entrenamiento del autor. El dataset de entrenamiento es gabguerin/openenv-daw-tasks, orientado a tareas de uso de herramientas en el entorno openenv-daw.

La innovación técnica destacable es el razonamiento selectivo adaptativo con etiquetas think: el modelo decide cuándo emitir una cadena de razonamiento antes de actuar, lo que reduce el coste computacional en tareas sencillas y mejora la precisión en tareas complejas. El entrenamiento se centra en el uso de herramientas mediante MCP para manipular MIDI y controlar Ableton. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición detallada del dataset, ni sobre si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional orientada a la interacción con herramientas.
- Uso de herramientas (*tool calling*) mediante el protocolo MCP para operar sobre DAW y datos MIDI.
- Razonamiento multi-paso con modo de pensamiento selectivo adaptativo (etiquetas think).
- Comprensión de entrada imagen-texto (*image-text-to-text*), según los tags del modelo.
- Manipulación de datos musicales: MIDI, audio y control de Ableton.
- Ejecución de tareas de agente en entornos estructurados con múltiples llamadas encadenadas (media de 6,0 llamadas por episodio).
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de edición MIDI en Ableton: el modelo traduce instrucciones en lenguaje natural ("transpone esta pista dos semitonos y cuantiza a 1/16") en secuencias de llamadas a herramientas MCP, adecuado por su 95,0% de éxito en familias de uso de herramientas.
- Asistente conversacional para producción musical: gestiona diálogos multi-turno en los que el usuario describe cambios en el proyecto y el modelo ejecuta las operaciones correspondientes sobre la DAW.
- Generación de arreglos y patrones musicales: a partir de descripciones textuales, el modelo puede invocar herramientas para crear o modificar clips MIDI, aunque su tasa de éxito en tareas musicales (51,4%) aconseja supervisión humana.
- Integración en pipelines de agentes con MCP: su soporte nativo de llamadas a herramientas y su bajo índice de error (3,4%) lo hacen apto para orquestar flujos de trabajo automatizados en estudios de producción.
- Prototipado rápido de asistentes para DAW: al ser un modelo de 4B parámetros desplegable con vLLM o MLX, permite iterar sobre prototipos en hardware de consumo.
- Investigación en agentes de uso de herramientas: el conjunto de evaluación por dificultades (L1 93,8%, L2 68,6%, L3 48,3%) lo convierte en un banco de pruebas útil para estudiar el rendimiento de agentes en tareas de complejidad creciente.
- Control por voz o texto de sesiones de grabación: combinado con un front-end de reconocimiento de voz, podría gestionar operaciones de transporte, mezcla y edición en tiempo real.

## Benchmarks y rendimiento

Evaluación sobre el conjunto v9 held-out de 320 tareas (datos de la model card):

| Metrica | Resultado |
|---|---|
| Exito global | 244/320 (76,2%; IC 95%: 71,3%–80,6%) |
| Recompensa media | 0,773 |
| Familias de uso de herramientas | 173/182 (95,0%; 0 truncadas) |
| Familias musicales | 71/138 (51,4%) |
| Llamadas por episodio | 6,0 (1,37× la longitud del oráculo) |
| Tasa de error de herramienta | 3,4% |
| Dificultad L1 | 93,8% (135/144) |
| Dificultad L2 | 68,6% (81/118) |
| Dificultad L3 | 48,3% (28/58) |
| Tareas bloqueadas | 93,1% (27/29) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,4 GB solo para los pesos (tamaño del repo), más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB para contexto moderado.
- Con cuantización 4-bit MLX: el modelo puede ocupar alrededor de 2,5-3 GB, lo que permite ejecutarlo en GPUs de consumo con 8 GB o más.
- GPU recomendadas: A100 o H100 para despliegue en producción con vLLM; RTX 4090 (24 GB) para inferencia en bfloat16 sin problemas; RTX 3060/4060 (8-12 GB) viables con cuantización 4-bit.
- Cabe en GPU de consumo: sí, especialmente con cuantización 4-bit MLX o GGUF.
- Opciones de despliegue: transformers (AutoModelForCausalLM), vLLM, mlx_lm.server (tras cuantización 4-bit MLX), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponible.
- Decodificación recomendada por el autor: temperature=0.6, max_tokens=2048, enable_thinking=True.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| openenv-daw-qwen35-4b-sft-r0 | 4,2B | no disponible | Apache 2.0 | Uso de herramientas en DAW (MIDI/Ableton) |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | Apache 2.0 | Propósito general |
| Alternativas especializadas en tool-use para DAW | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables especializados en uso de herramientas para DAW en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento desigual: aunque el éxito en tareas de uso de herramientas es alto (95,0%), las tareas musicales puras solo alcanzan el 51,4%, lo que limita su fiabilidad en escenarios de composición o arreglos complejos.
- Caída acusada con la dificultad: el éxito pasa del 93,8% en L1 al 48,3% en L3, por lo que no es recomendable para tareas de alta complejidad sin supervisión.
- Longitud de las secuencias de acciones: 6,0 llamadas por episodio frente a 1,37× la longitud del oráculo indica cierta verbosidad en la planificación, lo que puede incrementar la latencia y el coste en producción.
- Tasa de error de herramienta del 3,4%: requiere mecanismos de recuperación o validación en entornos críticos.
- Riesgo de alucinación: como todo modelo generativo, puede inventar parámetros de herramientas o acciones inexistentes; es necesario validar las llamadas antes de ejecutarlas sobre una DAW real.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingüe más allá del inglés.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B y del dataset de entrenamiento.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no ha sido validado por la comunidad, por lo que su robustez fuera del conjunto de evaluación del autor es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gabguerin/openenv-daw-qwen35-4b-sft-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/gabguerin/openenv-daw-tasks
- Repositorio openenv-daw: https://github.com/gabguerin/openenv-daw
