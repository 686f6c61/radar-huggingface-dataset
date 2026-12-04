# mcemri/commenv-task-wiki-alone

## Resumen

`mcemri/commenv-task-wiki-alone` es un checkpoint de investigación publicado por el autor independiente mcemri (Mert Cemri), no un modelo de producción. Se trata de un ajuste fino mediante aprendizaje por refuerzo (GRPO) del modelo base Qwen/Qwen3-4B, entrenado durante 30 pasos para resolver una tarea concreta: responder preguntas buscando en una colección de 66.581 párrafos de Wikipedia, con un máximo de cinco búsquedas y tres coincidencias por búsqueda.

El propósito del checkpoint es servir de control experimental frente a `mcemri/commenv-task-wiki-untrained-start`, en el que se entrenan tres copias del modelo como equipo, cada una con acceso a un tercio de la colección. Aquí, en cambio, un único agente tiene acceso a toda la colección. Esto permite medir el efecto del entrenamiento en solitario frente al entrenamiento en equipo sobre el mismo sustrato (Qwen3-4B) y la misma tarea.

Es relevante ahora porque forma parte de una línea de investigación sobre sistemas multiagente y comunicación (repositorio `mert-cemri/mas_research`, carpeta `marl`), y porque publica resultados de evaluación sobre 600 preguntas reservadas, lo que permite reproducir y comparar. No es un modelo generalista: es un artefacto de investigación con un dominio de uso muy acotado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); ajuste fino con GRPO |
| Parámetros totales | 4.000 millones (aproximado, según el modelo base Qwen3-4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantización | no disponible (se distribuye en safetensors en precisión original) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); incluye checkpoint del entrenador en formato propio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de aproximadamente 4.000 millones de parámetros, y se ajusta con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization) durante 30 pasos. Cada paso consta de 96 preguntas con 8 intentos por pregunta, de modo que el número de intentos por paso iguala el de la ejecución en equipo. El entrenamiento arranca desde el modelo no entrenado (`commenv-task-wiki-untrained-start`), no desde el Qwen3-4B original.

La tarea consiste en responder preguntas consultando una colección de 66.581 párrafos de Wikipedia, con un presupuesto de cinco búsquedas y tres coincidencias por búsqueda. El modelo aprende a formular consultas y a integrar los resultados. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición del dataset más allá de la colección de Wikipedia, ni si hubo RLHF o DPO adicionales. La innovación metodológica es el diseño experimental: comparar un agente único con acceso completo frente a un equipo de tres agentes con acceso parcial y tablero compartido.

## Capacidades

- Generación de texto y respuesta a preguntas sobre un corpus de párrafos de Wikipedia.
- Búsqueda iterativa dentro de una colección acotada (hasta cinco búsquedas, tres coincidencias cada una).
- Razonamiento de varios pasos para localizar y sintetizar información.
- Ajuste específico para la tarea de búsqueda y respuesta; no se documentan capacidades generales de código, matemáticas o visión.
- Soporte de tool calling: no disponible explícitamente, aunque el bucle de búsqueda funciona como uso de herramienta.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.
- Capacidades de agente: sí, en el sentido restringido de ejecutar un bucle de búsqueda y respuesta.

## Casos de uso

- Investigación sobre sistemas multiagente: sirve como control en experimentos que comparan un agente único con un equipo de agentes, gracias a que comparte sustrato y tarea con `commenv-task-wiki-untrained-start`.
- Reproducción de experimentos de RL: el checkpoint del entrenador (`ckpt/global_step_30`, 22,5 GB) permite continuar el entrenamiento y verificar resultados.
- Estudio de la dinámica de comunicación: al medir el rendimiento en solitario (53%) frente al de equipo (43%), permite analizar cuándo la colaboración ayuda o perjudica.
- Evaluación de metodologías GRPO: útil para comparar variantes de optimización por refuerzo en tareas de búsqueda.
- Docencia e investigación académica: ejemplo reproducible de ajuste fino con RL sobre un modelo de 4.000 millones de parámetros.
- Análisis de eficiencia de acceso a información: permite estudiar el efecto de dar acceso completo frente a acceso parcial a un corpus.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 600 preguntas reservadas y 66.581 párrafos:

| Configuración | Acierto |
|---|---|
| Agente único con acceso completo, sin entrenar | 43% |
| Agente único con acceso completo, este modelo | 53% |
| Equipo de tres agentes (misma semilla), un tercio cada uno | 48% |
| Agente en equipo de tres, sin entrenar | 36% |
| Agente en equipo de tres, versión entrenada en equipo | 43% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (safetensors, ~8,8 GB de pesos): en torno a 10-12 GB con overhead, según el tamaño de contexto.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GB de VRAM (RTX 4080, 4090, etc.).
- Opciones de despliegue: Transformers (carga documentada con `subfolder="export/global_step_30/policy"`); vLLM, llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | ~4.000 M | no disponible | Búsqueda en Wikipedia | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B | ~4.000 M | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| commenv-task-wiki-untrained-start | ~4.000 M | no disponible | Control sin entrenar | Apache-2.0 | Hugging Face |
| commenv-task-wiki-alone-seed2 | ~4.000 M | no disponible | Búsqueda en Wikipedia (otra semilla) | Apache-2.0 | Hugging Face |

No se dispone de comparación con modelos de propósito general en benchmarks estándar.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un producto; el autor lo declara explícitamente.
- Dominio muy acotado: solo responde sobre la colección de párrafos de Wikipedia del entorno de entrenamiento.
- Riesgo de alucinación fuera de la tarea de búsqueda; no se ha evaluado su comportamiento general.
- Idiomas soportados no declarados; probablemente limitado al inglés de la colección.
- Sesgos conocidos: no disponibles, pero hereda los del modelo base Qwen3-4B.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está pensado para producción.
- El repositorio incluye un checkpoint del entrenador de 22,5 GB; el archivo `trainer_state.pt` no está incluido, lo que puede dificultar la reanudación exacta.
- Solo 30 pasos de entrenamiento; el margen de mejora es limitado y los resultados dependen de la semilla.

## Enlaces

- Hugging Face: https://huggingface.co/mcemri/commenv-task-wiki-alone
- Modelo de control sin entrenar: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start
- Segunda semilla: https://huggingface.co/mcemri/commenv-task-wiki-alone-seed2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de investigación: https://github.com/mert-cemri/mas_research (carpeta `marl`)
