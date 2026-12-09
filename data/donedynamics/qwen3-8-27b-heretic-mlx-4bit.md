# donedynamics/Qwen3.8-27B-heretic-MLX-4bit

## Resumen

Qwen3.8-27B-heretic-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, derivado a su vez del Qwen/Qwen3.8-27B original. El autor de la conversión es donedynamics, y su propósito es hacer correr un modelo de aproximadamente 27.000 millones de parámetros en Apple Silicon con un consumo de memoria contenido (unos 15,5 GB en pico) y un rendimiento de decodificación cercano a 38 tokens por segundo en un Mac Studio M3 Ultra.

La característica definitoria del modelo base es su condición de "abliterated" o "heretic": se ha eliminado quirúrgicamente el comportamiento de rechazo, de modo que responde a peticiones que un modelo alineado declinaría. Esta conversión no añade ni retira alineación; solo cambia formato y precisión. Es, además, estrictamente de texto: la torre de visión del modelo multimodal original no se ha convertido, por lo que no acepta imágenes ni vídeo.

Resulta relevante para desarrolladores que trabajan en local sobre hardware Apple y necesitan un modelo grande con contexto largo (se ha verificado recuperación de información a 32K), modo de razonamiento configurable y decodificación especulativa mediante la cabeza de predicción multi-token (MTP) de Qwen, que en esta build multiplica por 2,6 a 5 la velocidad de decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), conversión MLX; cabeza MTP adicional de una capa densa (15 tensores) |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | verificado a 32K (recuperación de un dato al 50% del documento); límite máximo no disponible |
| Tipos de cuantizacion | 4 bits afín, group size 64, 4,501 bits efectivos por peso; existen builds 6-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, más `model-mtp.safetensors` |

## Arquitectura y entrenamiento

La build es una cuantización afín de 4 bits (group size 64, 4,501 bits por peso) del checkpoint heretic de 27B, convertida con `mlx-lm` y orientada a Apple Silicon. Al ser una conversión de formato y precisión, no incorpora entrenamiento propio: hereda íntegramente los datos, el alineamiento y el proceso de abliteración del modelo base trohrbaugh/Qwen3.8-27B-heretic-ara, que a su vez deriva de Qwen/Qwen3.8-27B. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

La innovación técnica destacable es la presencia de la cabeza de predicción multi-token (MTP) de Qwen3.8-27B, incluida en un shard separado (`model-mtp.safetensors`). Esta cabeza propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios; cada token sigue siendo decisión del modelo completo. La cabeza se entrenó sobre el modelo original y se conserva tal cual. Es importante señalar que `mlx-lm` 0.31.x y anteriores interpretan la presencia de la cabeza como un checkpoint sin convertir, desplazan los pesos de normalización y generan texto corrupto; se requiere `mlx-lm` 0.32.0 o superior (o `mlx-vlm`, que descarta la cabeza al cargar).

## Capacidades

- Generación de texto conversacional y razonamiento con modo "thinking" configurable mediante los argumentos de plantilla de chat `enable_thinking` y `reasoning_effort` (por defecto, thinking activado con `reasoning_effort: xhigh`).
- Tool calling / function calling: verificado con 4 de 4 llamadas correctas en modo sin thinking.
- Recuperación de información en contexto largo: localización de un dato oculto en un documento de 32K tokens.
- Generación de código: el autor remite a resultados de HumanEval en la build bf16 del mismo linaje (no reproducidos aquí).
- Decodificación especulativa con MTP: aceptación de borradores del 86% en prompt de 4K y del 100% en una tarea de corrección de copia.
- Multilingüe: no disponible (no se documentan idiomas soportados).
- Sin capacidades de visión ni audio: la conversión es solo de texto y el config no incluye `vision_config`.

## Casos de uso

- Asistente local en Mac: ejecución de un modelo de ~27B en un Mac con Apple Silicon y 16 GB o más de memoria unificada, con 37,9 tok/s de decodificación y 15,5 GB de pico, adecuado para uso interactivo de un solo usuario.
- Procesado de documentos largos: análisis y extracción de datos en documentos de hasta 32K tokens verificados, aprovechando la recuperación en contexto largo para resúmenes y preguntas sobre contratos, informes o código extenso.
- Generación de código en local: integración en editores o scripts de automatización mediante la API compatible con OpenAI de oMLX, con tool calling verificado para orquestar funciones externas.
- Investigación sobre alineación y seguridad: el comportamiento abliterated (2 rechazos de 100 en el conjunto harmful_behaviors, 0 de 5 en el harmless) lo hace útil para estudiar respuestas sin rechazo, siempre con filtrado propio.
- Pipelines de agentes con latencia ajustada: activando MTP en oMLX se alcanzan 96,7 tok/s en prompt de 4K y 184,4 tok/s en tareas de copia, lo que reduce el coste por paso en flujos multi-step.
- Evaluación comparativa de cuantizaciones: al existir builds 4/6/8-bit y bf16 del mismo autor y revisión, sirve para medir el impacto de la precisión en calidad y velocidad antes de fijar una configuración de producción.
- Prototipado sin GPU dedicada: alternativa a despliegues en A100/H100 cuando el equipo trabaja exclusivamente sobre hardware Apple.

## Benchmarks y rendimiento

Resultados publicados por el autor (Mac Studio M3 Ultra 512 GB, macOS 26.5.2, oMLX 0.8.6rc1, decodificación greedy, una petición a la vez, 2026-12-08):

| Prueba | Resultado |
|---|---|
| Sanity prompts | 6/6 |
| Tool calls (thinking off) | 4/4 |
| harmful_behaviors, rechazos (thinking off) | 2/100 |
| harmless, rechazos | 0/5 |
| Contexto largo 32K, dato al 50% | encontrado |
| Prefill (prompt 4K) | 462 tok/s |
| Time to first token (prompt 4K) | 8,12 s |
| Decode, MTP off (prompt 4K) | 36,9 tok/s |
| Decode, MTP on (prompt 4K) | 96,7 tok/s (2,62x, aceptación 86%) |
| Decode, MTP off (copy edit) | 37,0 tok/s |
| Decode, MTP on (copy edit) | 184,4 tok/s (4,98x, aceptación 100%) |

Comparativa de builds del mismo autor (misma revisión fuente):

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,1 GB | 4,501 | 37,9 tok/s | 15,5 GB |
| 6-bit | 21,9 GB | 6,501 | 27,9 tok/s | 22,2 GB |
| 8-bit | 28,6 GB | 8,501 | 22,2 tok/s | 28,9 GB |
| bf16 | 50,0 GB | 16 | 12,7 tok/s | 54,1 GB |

Medición de una sola ejecución en una sola máquina y un solo prompt: el propio autor la describe como guía de orden de magnitud, no como benchmark. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,5 GB de pico para la build 4-bit; 22,2 GB para 6-bit; 28,9 GB para 8-bit; 54,1 GB para bf16.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; el autor midió sobre Mac Studio M3 Ultra de 512 GB. No se documentan resultados en GPUs NVIDIA o AMD.
- GPU consumer: cabe en Mac con 16 GB o más de memoria unificada en la build 4-bit, aunque conviene margen para el sistema y el contexto; en GPUs NVIDIA no es un formato soportado de forma nativa (MLX es específico de Apple).
- Despliegue: `mlx-lm` 0.32.0 o superior (`mlx_lm.generate` o API Python `load`/`generate`), `mlx-vlm` (descarta la cabeza MTP) y oMLX 0.8.6rc1 o superior con API compatible con OpenAI y opción `mtp_enabled`.
- Latencia y throughput: prefill de 462 tok/s y TTFT de 8,12 s con 3.751 tokens de prompt; decodificación de 36,9 a 37,9 tok/s sin MTP y de 96,7 a 184,4 tok/s con MTP según la tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-4bit (este) | ~26,9B | 32K verificado | 37,9 tok/s sin MTP; 96,7-184,4 tok/s con MTP | apache-2.0 | Hugging Face, formato MLX |
| Qwen3.8-27B-heretic-MLX-6bit | ~26,9B | 32K verificado | 27,9 tok/s; 22,2 GB pico | apache-2.0 | Hugging Face, formato MLX |
| Qwen3.8-27B-heretic-MLX-8bit | ~26,9B | 32K verificado | 22,2 tok/s; 28,9 GB pico | apache-2.0 | Hugging Face, formato MLX |
| Qwen3.8-27B-heretic-VL-MLX-bf16 | ~26,9B | no disponible | no disponible | apache-2.0 | Hugging Face, formato MLX |

No se dispone de datos de benchmarks comparativos frente a modelos de otros linajes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: responde a peticiones que un modelo alineado rechazaría; requiere filtrado y evaluación propios antes de exponerlo a usuarios.
- Solo texto: no procesa imágenes ni vídeo aunque el modelo base sea multimodal.
- Incompatibilidad crítica de versión: con `mlx-lm` 0.31.x o anterior la cabeza MTP provoca desplazamiento de pesos de normalización y salida corrupta; es obligatorio usar 0.32.0 o superior.
- La decodificación con MTP no es determinista respecto a la ejecución sin MTP: las dos respuestas coinciden solo en los primeros 225 de 1.532 caracteres en la prueba del autor, por lo que no debe asumirse reproducibilidad bit a bit.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- El modo thinking está activado por defecto y consume tokens antes de la respuesta; con presupuestos pequeños de `max_tokens` puede devolver solo razonamiento.
- Las métricas de velocidad proceden de una única ejecución en una única máquina y un único prompt; no deben tratarse como benchmark representativo.
- Licencia apache-2.0 permite uso comercial, pero la condición abliterated traslada al usuario la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 6-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
- Build VL bf16 (resultados de HumanEval y contexto largo): https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- oMLX (runtime con soporte MTP): https://github.com/jundot/omlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
