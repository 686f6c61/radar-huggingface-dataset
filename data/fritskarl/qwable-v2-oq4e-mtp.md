# fritskarl/Qwable-v2-oQ4e-mtp

## Resumen

Qwable-v2-oQ4e-mtp es una versión cuantizada en 4 bits (formato oQ4e, con soporte de multi-token prediction) del modelo Qwable-v2, desarrollado por el usuario fritskarl a partir del trabajo original de lordx64. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos, construido sobre Qwen3.6-35B-A3B mediante una cadena de destilación: primero se destiló el razonamiento de Claude Opus 4.7 y después se superpuso el comportamiento agéntico de uso de herramientas de Claude Fable-5.

El objetivo principal del modelo es actuar como un agente de programación con pesos abiertos, capaz de emitir llamadas a herramientas en XML con nombres y esquemas de campos reales de Claude Code (`Read`, `Edit`, `Bash`), además de cadenas de razonamiento explícitas mediante etiquetas think. La versión v2 duplica los datos de ajuste supervisado (9.842 filas frente a 4.659 de v1), cuadruplica el rango LoRA (de 16 a 64) y amplía la longitud de secuencia de 4.096 a 8.192 tokens para corregir el fallo dominante de v1: el cierre prematuro de bloques de uso de herramientas.

Esta variante concreta está cuantizada a 4 bits e incluye MTP, lo que reduce el tamaño del repositorio a 21,6 GB y permite su despliegue en GPU de consumo con 24 GB o más de VRAM, manteniendo la licencia AGPL-3.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen3.6-35B-A3B, con capas de atención y expertos; incluye multi-token prediction (MTP) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible de forma explícita; la longitud de secuencia de entrenamiento SFT fue de 8.192 tokens |
| Tipos de cuantizacion | oQ4e (4 bits), con MTP; la model card original menciona IQ4_XS como alternativa para GPU de consumo |
| Idiomas soportados | Inglés (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts derivada de Qwen3.6-35B-A3B, con 35B parámetros totales y 3B activos por token. Sobre esa base se aplicó una destilación encadenada en dos fases: primero se destiló el razonamiento de Claude Opus 4.7 (modelo base `lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled`) y después se añadió el comportamiento agéntico de Claude Fable-5 mediante ajuste supervisado con LoRA.

El entrenamiento de v2 utilizó el dataset `fable-sft-combined-v2` (9.842 filas, unión de `agentic-distill-fable-5-sft` y `fable-tool-use-sft`, sin solapamiento SHA-256 en el contenido de usuario), con una mezcla del 46% de ejemplos con etiquetas think y 54% sin ellas para razonamiento condicional. Los hiperparámetros clave fueron rango LoRA 64, longitud de secuencia 8.192, 3 épocas, tasa de aprendizaje 1,5e-5 y módulos objetivo limitados a atención (q/k/v/o) para no tocar los pesos de los expertos MoE. El entrenamiento se ejecutó en una H200 durante 37,5 horas. La versión publicada aquí añade cuantización oQ4e y MTP sobre el modelo original.

## Capacidades

- Generación de texto y razonamiento en cadenas de pensamiento explícitas mediante etiquetas think, heredadas del prior de Opus 4.7.
- Comportamiento agéntico de estilo Claude Code: emite bloques XML de uso de herramientas con nombres reales (`Read`, `Edit`, `Bash`) y esquemas de campos correctos (`file_path`, `old_string`, `new_string`).
- Soporte de tool calling condicional al prompt de sistema: el formato XML aparece de forma fiable con un prompt de sistema de estilo agente o tras un turno previo de resultado de herramienta; con prompts sin contexto agente recurre a explicaciones en texto o a un envoltorio alternativo.
- Razonamiento multi-paso orientado a tareas de programación y edición de ficheros.
- Capacidad multimodal de entrada imagen-texto según los tags del modelo (image-text-to-text), aunque la model card no detalla su alcance.
- Soporte únicamente en inglés.

## Casos de uso

- Agente de programación autónomo en terminal: el modelo puede recibir un prompt de sistema de estilo Claude Code y emitir llamadas `Read`, `Edit` y `Bash` con firmas correctas, integrándose en bucles de agente que ejecutan las herramientas y devuelven resultados.
- Edición de código asistida en IDE: con un turno previo de resultado de herramienta, el modelo genera bloques `Edit` con `file_path`, `old_string` y `new_string`, adecuados para aplicar parches quirúrgicos sobre ficheros existentes.
- Resolución de tareas de tipo SWE-bench Lite: el modelo está entrenado específicamente para reducir el cierre prematuro de bloques de herramienta, lo que lo hace apto para pipelines de evaluación de agentes sobre repositorios reales.
- Automatización de tareas de shell: mediante la herramienta `Bash`, puede encadenar comandos en flujos de configuración, inspección de repositorios o ejecución de pruebas dentro de un agente.
- Despliegue en estación de trabajo con GPU de consumo: al estar cuantizado a 4 bits y ocupar 21,6 GB, puede ejecutarse en GPU con 24 GB o más de VRAM para prototipado local de agentes de código.
- Generación de razonamiento condicional: la mezcla de ejemplos con y sin etiquetas think permite usarlo tanto en modo razonamiento explícito como en respuestas directas según el prompt.
- Evaluación comparativa de destilación: sirve como referencia para estudiar el efecto de la destilación encadenada (Opus 4.7 → Fable-5) sobre modelos MoE de pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la prueba definitiva de la corrección del cierre prematuro de bloques de herramienta requiere una nueva ejecución completa de SWE-bench Lite, cuyos resultados estaban pendientes en el momento de la publicación. Solo se documentan pruebas cualitativas (spot-check) que muestran que v2 emite nombres de herramienta reales de Claude Code frente a los nombres inventados de v1.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21,6 GB en el formato oQ4e publicado (tamaño del repositorio); la model card original indica que la cuantización IQ4_XS cabe en GPU de consumo con 24 GB o más.
- GPU recomendadas: una H200 o 2× A100-80GB en bf16 para el modelo sin cuantizar; para esta versión cuantizada, cualquier GPU con 24 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más (por ejemplo, RTX 4090 o RTX 3090) usando la cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints; no se detallan otras opciones como vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwable-v2-oQ4e-mtp (este) | 35B totales / 3B activos | Secuencia SFT 8.192 | Agente de código destilado (Opus 4.7 + Fable-5), cuantizado 4 bits | AGPL-3.0 | Hugging Face |
| Qwable-v1 | 35B totales / 3B activos | Secuencia SFT 4.096 | Primera iteración del mismo linaje, LoRA r=16 | AGPL-3.0 (según linaje) | Hugging Face |
| Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled | 35B totales / 3B activos | No disponible | Destilación de razonamiento de Opus 4.7 sin capa agéntica | No disponible | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | No disponible | Modelo MoE base sin destilación | No disponible | Hugging Face |

## Limitaciones y advertencias

- El formato XML de uso de herramientas es condicional al prompt de sistema: con prompts sin contexto agente el modelo recurre a explicaciones en texto o a un envoltorio `<tool_code>` de estilo Gemini en lugar de `<tool_use>`.
- La corrección del fallo de cierre prematuro de bloques de herramienta (que afectaba a cerca del 48% de las ejecuciones completadas de SWE-bench Lite en v1) no estaba verificada con una ejecución completa de benchmarks en el momento de la publicación.
- Soporte exclusivo de inglés; no se declaran capacidades multilingües.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden restringir el uso comercial cerrado y la distribución de derivados.
- Riesgo de alucinación en nombres de herramientas y campos si el prompt no establece el contexto agente adecuado, como demostró v1 con nombres inventados.
- El ajuste LoRA se limitó a módulos de atención para evitar tocar los pesos de los expertos MoE, lo que puede limitar la adaptación de las capas de expertos.
- La model card original está truncada en la información disponible, por lo que pueden existir advertencias adicionales no recogidas aquí.
- El modelo es una cuantización de terceros (fritskarl) sobre el trabajo de lordx64; la calidad puede diferir de la versión original sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Qwable-v2-oQ4e-mtp
- Modelo original Qwable-v2: https://huggingface.co/lordx64/Qwable-v2
- Versión anterior Qwable-v1: https://huggingface.co/lordx64/Qwable-v1
- Modelo base: https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled
- Dataset SFT combinado: https://huggingface.co/datasets/lordx64/fable-sft-combined-v2
- Dataset de destilación agéntica: https://huggingface.co/datasets/lordx64/agentic-distill-fable-5-sft
- Dataset de uso de herramientas: https://huggingface.co/datasets/lordx64/fable-tool-use-sft
