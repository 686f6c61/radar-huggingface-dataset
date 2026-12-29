# mlx-community/Agent-Venus-35BA3B-OptiQ-4bit

## Resumen

Agent-Venus-35BA3B-OptiQ-4bit es una cuantización mixta en precisión para Apple Silicon (formato MLX) del modelo inclusionAI/Agent-Venus-35BA3B, un fine-tune de Qwen4-35B-A3B orientado a agentes que operan con herramientas, ficheros, navegadores y aplicaciones de escritorio. Lo publica la comunidad mlx-community mediante la herramienta mlx-optiq, que permite cuantizar, ajustar y servir modelos localmente en Apple Silicon sin PyTorch ni servicios en la nube.

El modelo combina una arquitectura MoE con capacidades multimodales (entrada de imagen y texto), ya que incluye una torre de visión en bf16 dentro del paquete (`optiq_vision.safetensors`). La cuantización elige el ancho de bits por capa en lugar de aplicar un 4 bits uniforme, y reutiliza la asignación calculada sobre Qwen4-35B-A3B-OptiQ-4bit, que comparte arquitectura y tamaños de capa. El resultado ocupa 33,4 GB en disco y está pensado para ejecutarse en Macs con suficiente memoria unificada, con opción de streaming de pesos expertos desde SSD si la memoria es insuficiente.

Su relevancia radica en que acerca un modelo de agentes multimodal y orientado a computer use a un portátil o estación de trabajo Apple, con un endpoint compatible con OpenAI y Anthropic (`optiq serve`) y un coste de despliegue muy inferior al del modelo original en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tipo qwen4_moe), transformer con torre de vision en bf16 |
| Parametros totales | No disponible de forma verificada; el nombre indica 35B totales y 3B activos (dato no verificado en la informacion disponible) |
| Parametros activos | No disponible de forma verificada; el nombre indica 3B (dato no verificado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta por capa: 63 capas a 3 bits, 41 a 4 bits, 69 a 5 bits, 80 a 6 bits y 449 a 8 bits; torre de vision en bf16; KV cache de precision mixta (`kv_config.json`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (incluye `optiq_vision.safetensors` y `kv_config.json`) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Agent-Venus-35BA3B, un fine-tune de Qwen4-35B-A3B sobre una arquitectura MoE con encoder de visión. La cuantización OptiQ asigna un ancho de bits distinto a cada capa (de 3 a 8 bits) en lugar de un 4 bits homogéneo; la etiqueta "4bit" identifica la familia de cuantización, no una media. La asignación de bits se reutilizó de Qwen4-35B-A3B-OptiQ-4bit por compartir arquitectura y tamaños de capa, y no se volvió a medir sobre este modelo concreto. La torre de visión se mantiene en bf16 para preservar la calidad de la entrada de imagen.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens, si hubo RLHF o DPO, ni de innovaciones técnicas específicas del fine-tune de agentes. Tampoco se indica la longitud de contexto soportada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Entrada multimodal: imágenes junto con texto (pipeline image-text-to-text).
- Uso de herramientas (tool calling / function calling) y computer use orientado a ficheros, navegadores y aplicaciones de escritorio.
- Capacidades de agente y razonamiento multi-paso derivadas del fine-tune sobre Qwen4-35B-A3B.
- Servido como endpoint compatible con las APIs de OpenAI y Anthropic mediante `optiq serve`.
- Soporte de KV cache de precisión mixta para reducir el consumo de memoria durante la generación.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de escritorio con computer use: el modelo está ajustado para operar aplicaciones de escritorio y ficheros, por lo que puede emplearse en tareas como rellenar formularios, mover ficheros o ejecutar acciones en una sesión de macOS local.
- Agente de navegador: puede inspeccionar páginas y ejecutar tool calls para navegar, extraer información y completar flujos web, integrándose en pipelines de automatización.
- Asistente de código en local: al ejecutarse en Apple Silicon con MLX, permite un asistente con tool calling en el propio portátil sin enviar código a la nube, útil en entornos con requisitos de privacidad.
- Extracción de información de documentos con imágenes: la torre de visión permite procesar capturas, gráficos o páginas escaneadas junto con instrucciones de texto para extraer datos estructurados.
- Endpoint local compatible con OpenAI/Anthropic: con `optiq serve` se puede exponer el modelo como API local para que herramientas existentes (clientes de chat, frameworks de agentes) lo consuman sin cambios de código.
- Prototipado de agentes en estaciones de trabajo Apple: el formato de cuantización mixta reduce el requisito de memoria frente a bf16, lo que permite iterar sobre flujos de agentes en un Mac con suficiente RAM unificada.
- Atención conversacional con contexto: el modelo hereda las capacidades conversacionales del base; sin embargo, la longitud de contexto no está disponible, por lo que el diseño debe validarse antes de usarlo en conversaciones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios en la información disponible para este modelo. La model card incluye la puntuación de la familia, medida sobre Qwen4-35B-A3B-OptiQ-4bit, del que se reutilizó la asignación de bits:

| Metrica (Qwen4-35B-A3B-OptiQ-4bit) | Puntuacion |
|---|---:|
| MMLU (5-shot) | 79,8 |
| GSM8K | 92,9 |
| IFEval (strict) | 74,3 |
| BFCL-V3 simple (tool calls) | 72,5 |
| HumanEval (pass@1) | 93,9 |
| HashHop (~8,8k tokens de contexto) | 77,0 |
| Capability Score | 81,73 |

## Requisitos de hardware

- Tamaño en disco: 33,4 GB, con la torre de visión incluida.
- Memoria unificada: se necesita espacio para los pesos (33,4 GB) más el KV cache de precisión mixta y los buffers de inferencia; el modelo está destinado a Macs Apple Silicon con memoria unificada suficiente.
- Si la memoria es inferior al tamaño del modelo, `optiq serve` transmite los pesos de los expertos desde SSD, lo que reduce el requisito de RAM a costa de latencia.
- GPU no Apple (A100, H100, RTX 4090): no aplica, el formato MLX está diseñado para Apple Silicon.
- Requisito de software: mlx-optiq 0.9.1 o posterior, más mlx-lm para carga directa.
- Opciones de despliegue: API de Python con `mlx_lm.load`/`generate`, o servidor `optiq serve` con endpoint compatible OpenAI y Anthropic.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-OptiQ-4bit (este) | 35B totales / 3B activos segun el nombre, no verificado | No disponible | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face (mlx-community) |
| inclusionAI/Agent-Venus-35BA3B | No disponible en la informacion | No disponible | Safetensors original (bf16) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-OptiQ-4bit | Misma arquitectura que este | No disponible | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face (mlx-community) |
| Qwen/Qwen4-35B-A3B | No disponible en la informacion | No disponible | Safetensors | No disponible | Hugging Face |

En cuanto a rendimiento comparado, no se han publicado datos propios de este modelo; los de la tabla de benchmarks corresponden a Qwen4-35B-A3B-OptiQ-4bit y no son intercambiables.

## Limitaciones y advertencias

- No se han publicado benchmarks de este modelo; las puntuaciones de la model card corresponden al cuantizado de Qwen4, no a Agent-Venus.
- La asignación de bits se reutilizó de Qwen4-35B-A3B-OptiQ-4bit sin volver a medirla, por lo que el impacto en calidad del fine-tune de agentes no está cuantificado.
- La longitud de contexto e idiomas no están documentados; no asumir capacidades de contexto largo sin validar.
- La cuantización mixta puede degradar tareas sensibles a precisión (razonamiento numérico, tool calling complejo); conviene evaluar en las tareas concretas de producción.
- La etiqueta "4bit" no representa una media de bits: hay capas a 3 y a 8 bits.
- Requiere Apple Silicon y mlx-optiq 0.9.1 o posterior; no es directamente portable a GPU NVIDIA en formato MLX.
- Riesgo de alucinación inherente a modelos de lenguaje; en computer use, las acciones erróneas pueden tener consecuencias reales en el sistema, por lo que se recomienda supervisión.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las condiciones del modelo base y del fine-tune original.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- [mlx-community/Agent-Venus-35BA3B-OptiQ-4bit en Hugging Face](https://huggingface.co/mlx-community/Agent-Venus-35BA3B-OptiQ-4bit)
- [inclusionAI/Agent-Venus-35BA3B (modelo base del quantizado)](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- [Qwen/Qwen4-35B-A3B (modelo base original)](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [mlx-community/Qwen4-35B-A3B-OptiQ-4bit (origen de la asignación de bits)](https://huggingface.co/mlx-community/Qwen4-35B-A3B-OptiQ-4bit)
- [Sitio del proyecto mlx-optiq](https://mlx-optiq.com/)
- [Modelos OptiQ](https://mlx-optiq.com/models)
- [Documentación de mlx-optiq](https://mlx-optiq.com/docs/)
