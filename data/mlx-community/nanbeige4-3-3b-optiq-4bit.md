# mlx-community/Nanbeige4.3-3B-OptiQ-4bit

## Resumen

Nanbeige4.3-3B-OptiQ-4bit es una cuantizacion de precision mixta en formato MLX del modelo Nanbeige/Nanbeige4.3-3B, publicada por la comunidad mlx-community con la herramienta mlx-optiq. El modelo base es un transformer compacto de tipo "looped transformer", en el que una misma pila de capas compartidas se ejecuta dos veces por token, disenado para cargas de trabajo agenticas. Esta version cuantizada ocupa 3,3 GB en disco y esta pensada para inferencia local en Apple Silicon sin PyTorch ni servicios en la nube.

La relevancia de esta ficha radica en que permite ejecutar un modelo agentico de 3B parametros en equipos con memoria unificada de Apple, con soporte de modo de razonamiento activado por defecto y una API compatible con OpenAI y Anthropic mediante `optiq serve`. La cuantizacion es mixta: 93 capas en 4 bits y 63 capas en 8 bits, con una asignacion de bits reutilizada de Nanbeige4.2-3B-OptiQ-4bit.

No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (pila de capas compartidas ejecutada dos veces por token); cuantizacion OptiQ de precision mixta |
| Parametros totales | 3B (segun el nombre del modelo base; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits y 8 bits por capa (93 capas a 4 bits, 63 capas a 8 bits); cache KV de precision mixta via `kv_config.json` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); tamano del repo 3,3 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer con capas compartidas ("looped transformer"): una unica pila de capas se recorre dos veces por cada token generado, lo que incrementa la profundidad efectiva sin aumentar el numero de parametros. Sobre esta arquitectura, mlx-community aplica la cuantizacion OptiQ de precision mixta, que elige el ancho de bits por capa. La asignacion concreta (93 capas a 4 bits y 63 capas a 8 bits) se reutiliza de Nanbeige4.2-3B-OptiQ-4bit, modelo con la misma arquitectura y tamanos de capa, y no se volvio a medir sobre esta version. La etiqueta "4bit" designa la familia de cuantizacion, no una media de bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base fue sometido a RLHF o DPO. El modelo incluye un modo de razonamiento activado por defecto, con recomendacion de temperatura 0,6 y top-p 0,95, y permite desactivarlo con `enable_thinking=False`.

## Capacidades

- Generacion de texto conversacional mediante plantilla de chat (`apply_chat_template`).
- Razonamiento en modo "thinking" activado por defecto, desactivable para modo rapido.
- Capacidades agenticas declaradas en las etiquetas del modelo ("agentic").
- Generacion de codigo (el ejemplo de la model card muestra una funcion Python para comprobar palindromos).
- Servido como endpoint compatible con OpenAI y Anthropic via `optiq serve`.
- Inferencia local en Apple Silicon con MLX, sin dependencia de PyTorch.
- No se documentan capacidades de vision, audio, tool calling explicito ni multilingue en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Mac: cargar el modelo con `mlx_lm.load` y generar funciones Python o fragmentos de codigo sin conexion a la nube, aprovechando los 3,3 GB en disco para encajar en equipos con memoria unificada de 8 GB o mas.
- Agente autonomo en estacion de trabajo Apple: usar el modo de razonamiento por defecto para tareas de varios pasos y desactivarlo con `enable_thinking=False` cuando se prioriza la latencia en tareas simples.
- Servidor local compatible con OpenAI/Anthropic: lanzar `optiq serve --model mlx-community/Nanbeige4.3-3B-OptiQ-4bit` para exponer una API que clientes existentes puedan consumir sin cambios de codigo.
- Prototipado de aplicaciones conversacionales: integrar el modelo via `apply_chat_template` en scripts de chat multi-turno para pruebas de concepto antes de migrar a un modelo mayor en produccion.
- Evaluacion de cuantizaciones mixtas: comparar la calidad y el rendimiento de la asignacion 93/63 (4/8 bits) frente al modelo base Nanbeige4.3-3B en tareas de generacion de codigo y razonamiento.
- Inferencia privada sin nube: procesar prompts sensibles en local en una Mac con Apple Silicon, evitando el envio de datos a servicios externos gracias al soporte MLX nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 3,3 GB en disco; con cache KV de precision mixta se recomienda al menos 8 GB de memoria unificada, aunque no se proporciona una cifra oficial.
- GPU recomendadas: Apple Silicon (requisito de la libreria MLX); no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en equipos consumer: si, en Mac con Apple Silicon; no se documentan requisitos para GPUs consumer convencionales.
- Opciones de despliegue: MLX (`mlx_lm`), `mlx-optiq` y `optiq serve` (endpoint compatible con OpenAI y Anthropic). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-OptiQ-4bit | 3B (no verificado) | No disponible | safetensors MLX, 3,3 GB | Apache 2.0 | Hugging Face (mlx-community) |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | No disponible | safetensors | Apache 2.0 | Hugging Face |
| Nanbeige4.2-3B-OptiQ-4bit | 3B (misma arquitectura) | No disponible | safetensors MLX | Apache 2.0 | Hugging Face (mlx-community) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La asignacion de bits (93 capas a 4 bits, 63 a 8 bits) se reutilizo de Nanbeige4.2-3B-OptiQ-4bit y no se volvio a medir sobre este modelo; puede no ser optima para Nanbeige4.3-3B.
- La etiqueta "4bit" no representa una media de bits; el modelo mezcla capas de 4 y 8 bits.
- Alcance del recuento de parametros sin verificar; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Dependencia de MLX y Apple Silicon: no es ejecutable directamente en GPUs NVIDIA ni en entornos Linux/Windows sin adaptaciones.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan evaluarlo.
- Idioma y contexto no documentados; el soporte multilingue no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Nanbeige4.3-3B-OptiQ-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo de referencia para la asignacion de bits: https://huggingface.co/mlx-community/Nanbeige4.2-3B-OptiQ-4bit
- Proyecto mlx-optiq: https://mlx-optiq.com/
- Todos los cuantizados OptiQ: https://mlx-optiq.com/models
- Documentacion de mlx-optiq: https://mlx-optiq.com/docs/
