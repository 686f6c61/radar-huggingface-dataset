# donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit

## Resumen

Qwen3.8-27B-heretic-VL-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX de un modelo multimodal de 27.000 millones de parámetros, publicada por el usuario donedynamics para ejecución en Apple Silicon. Deriva de trohrbaugh/Qwen3.8-27B-heretic-ara, a su vez una versión "abliterated" (con el comportamiento de rechazo eliminado quirúrgicamente) de Qwen/Qwen3.8-27B. La conversión conserva el tower de visión intacto: 333 de los 2180 tensores pertenecen a `vision_tower`, y el autor verificó la lectura de imágenes con una prueba sintética de formas geométricas y texto OCR.

El modelo resuelve el problema de desplegar un modelo multimodal grande en hardware de Apple sin perder la capacidad de visión, algo que `mlx-lm` no permite porque solo convierte el tower de lenguaje. Requiere `mlx-vlm`. Incluye además la cabeza de predicción multi-token (MTP) de Qwen, que actúa como borrador para decodificación especulativa y acelera la generación entre 2,96x y 6,59x según el prompt.

Es relevante ahora porque combina tres tendencias: modelos abliterated sin filtros de rechazo, cuantización agresiva para consumo en equipos locales y decodificación especulativa integrada. El repo ocupa 23,2 GB, se distribuye en 5 shards y reporta 29,2 tok/s de generación con 27,0 GB de memoria pico en un Mac Studio M3 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tower de lenguaje Qwen3.8 + vision tower), con cabeza MTP para decodificación especulativa |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (6,661 bits/peso); el autor publica también builds de 4, 8 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (5 shards + `model-mtp.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con dos componentes: un tower de lenguaje Qwen3.8-27B y un vision encoder que procesa parches de imagen. La conversión a MLX mantiene ambos, a diferencia de las herramientas de solo texto. El modelo base es una derivación "abliterated" de Qwen3.8-27B: se ha eliminado el comportamiento de rechazo mediante edición de pesos, sin añadir alineación nueva. La cadena de linaje es `Qwen/Qwen3.8-27B` → `trohrbaugh/Qwen3.8-27B-heretic-ara` → esta build MLX.

La innovación técnica destacable es la cabeza de predicción multi-token (MTP), un layer denso de 15 tensores tomado del repo fuente heretic y almacenado en su propio shard. El head propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios. La aceptación medida es del 86% en un prompt de 4K y del 100% en una tarea de copy edit. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (el chat template soporta `enable_thinking` y `reasoning_effort`).
- Comprensión de imágenes: lectura de formas, colores, posiciones y OCR de cadenas de texto, verificado por el autor con una imagen de prueba.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen3.8-27B, sin benchmarks publicados en esta ficha).
- Decodificación especulativa mediante cabeza MTP, con aceleraciones de 2,96x a 6,59x.
- Conversación multi-turno en pipeline `image-text-to-text`.
- Comportamiento sin filtros de rechazo (abliterated): responde a prompts que un modelo alineado rechazaría.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente multimodal local en Mac: el modelo lee imágenes y responde en lenguaje natural sin depender de la nube, con 27,0 GB de memoria pico en un M3 Ultra, lo que lo hace viable en un equipo de sobremesa Apple de gama alta.
- OCR y extracción de datos de documentos: la prueba del autor demuestra lectura exacta de cadenas como `7391-ZQ`, útil para digitalizar facturas, etiquetas o formularios en un flujo local.
- Generación de código asistida con contexto visual: al combinar visión y capacidad de código, puede analizar capturas de pantalla de errores o diagramas y proponer correcciones, integrándose en editores o pipelines de CI/CD.
- Atención al cliente con contenido visual: gestiona conversaciones multi-turno donde el usuario adjunta imágenes, con la ventaja de que el modo thinking permite razonamiento previo a la respuesta.
- Investigación sobre alineación y seguridad: al ser una versión abliterated, sirve para estudiar el comportamiento de modelos sin filtros de rechazo y comparar con el modelo original alineado.
- Procesamiento por lotes de imágenes en local: con MTP activado y aceptación del 86-100%, la generación alcanza hasta 183,2 tok/s en tareas de copy edit, adecuada para tareas de descripción o etiquetado masivo.
- Evaluación de decodificación especulativa: el repo documenta el comportamiento de la cabeza MTP con y sin ella, útil como referencia para quien investigue técnicas de aceleración de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de velocidad y memoria en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, `mlx-vlm` 0.6.13, con un prompt multimodal de 470 tokens:

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,0 GB | 4,695 | 38,9 tok/s | 19,2 GB |
| 6-bit (este) | 21,3 GB | 6,661 | 29,2 tok/s | 27,0 GB |
| 8-bit | 27,5 GB | 8,627 | 23,1 tok/s | 34,7 GB |
| bf16 | 51,0 GB | 16 | 13,2 tok/s | 55,8 GB |

El procesamiento de prompt fue de 303-331 tok/s en las cuatro builds. Con la cabeza MTP activada en la build de 6 bits:

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion |
|---|---|---|---|---|---|
| 4K | off | 27,7 tok/s | 81,9 tok/s | 2,96x | 86% |
| copy edit | off | 27,8 tok/s | 183,2 tok/s | 6,59x | 100% |

## Requisitos de hardware

- VRAM/memoria unificada: 27,0 GB de pico para la build de 6 bits con prompt multimodal de 470 tokens; el repo pesa 23,2 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; las mediciones se hicieron en un Mac Studio M3 Ultra de 512 GB.
- Cabe en GPU de consumo: no aplica directamente, ya que el formato MLX está pensado para Apple Silicon; no se indica compatibilidad con CUDA ni con GPUs NVIDIA.
- Despliegue: `mlx-vlm` (obligatorio para visión), `mlx-lm` 0.32.0 o superior (las versiones 0.31.x y anteriores generan basura con la cabeza MTP), y oMLX con `mtp_enabled` y `mtp_adaptive_max_depth` para servir una API compatible con OpenAI.
- Latencia y throughput: 29,2 tok/s de generación sin MTP y hasta 183,2 tok/s con MTP en tareas de copy edit; prefill de 303-331 tok/s en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-6bit (este) | 27B | no disponible | Si | apache-2.0 | Hugging Face, formato MLX |
| Qwen3.8-27B-heretic-VL-MLX-4bit | 27B | no disponible | Si | apache-2.0 | Hugging Face; 38,9 tok/s, 19,2 GB |
| Qwen3.8-27B-heretic-MLX-6bit (solo texto) | 27B | no disponible | No | apache-2.0 | Hugging Face; 4-6 GB menos de memoria pico |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | no disponible | no disponible | no disponible | Hugging Face, modelo base |

La comparativa se limita a las builds del mismo autor y al modelo base, porque no se dispone de datos de otros modelos de 27B multimodales en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo se ha eliminado, por lo que responderá a prompts que un modelo alineado declinaría. Hay que evaluarlo y aplicar filtrado propio antes de exponerlo a usuarios.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; la eliminación de la alineación puede aumentar la probabilidad de respuestas incorrectas presentadas con confianza.
- Deriva con MTP: con la cabeza activada y decodificación greedy, la salida no es idéntica a la de sin MTP; en la prueba del autor las dos respuestas coinciden solo en los primeros 608 de 1562 caracteres.
- Bug conocido en `mlx_lm.server` 0.32.2: las respuestas largas (más de ~10K tokens) fallan con `[metal::malloc] Resource limit (499000) exceeded` por un problema de caché en capas recurrentes, no por falta de memoria.
- Versiones antiguas de `mlx-lm` (0.31.x o anteriores) interpretan la cabeza MTP como checkpoint sin convertir, desplazan los pesos de normalización y generan basura; es obligatorio actualizar.
- El modo thinking está activado por defecto y consume tokens antes de la respuesta; con presupuestos pequeños de `max_tokens` puede devolver solo razonamiento.
- Solo Apple Silicon: no hay soporte indicado para CUDA, GPUs NVIDIA ni despliegue en servidores x86.
- Idiomas y longitud de contexto no disponibles: no se puede garantizar cobertura multilingüe ni planificar tareas de contexto largo.
- Licencia apache-2.0 en esta build, pero la licencia y condiciones del modelo base heretic no se detallan en la información disponible; conviene verificarlas antes de uso comercial.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Build de solo texto 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
