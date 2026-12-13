# divinetribe/AesCode-32B-abliterated-MLX-bf16

## Resumen

AesCode-32B-abliterated-MLX-bf16 es una conversión a formato MLX en precisión bfloat16 del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generación de código estético. El modelo original toma una captura de pantalla o imagen de referencia y genera el HTML y CSS necesarios para recrearla (presentaciones, pósters, dashboards, páginas de producto). Esta versión concreta, publicada por el usuario divinetribe, aplica una ablación direccional de rechazo ("abliterated") sobre la torre de lenguaje y conserva intacta la torre de visión, empaquetándolo todo para ejecución local en Apple Silicon.

La relevancia de esta ficha es doble. Por un lado, AesCode-32B es un modelo multimodal especializado en una tarea concreta y medible (recreación visual a código) con resultados reportados por sus autores en el paper arXiv:2610.18860. Por otro, esta build demuestra una técnica de modificación de pesos (ablación direccional según Arditi et al., 2024) aplicada sobre un modelo de 33.357 millones de parámetros sin cuantizar, manteniendo los 351 tensores de la torre de visión.

El modelo está pensado para ejecutarse en Macs con chip de la serie M mediante `mlx-vlm`, sin inferencia en la nube ni claves de API. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. El repositorio ocupa 66,7 GB por el peso de los pesos en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3VLForConditionalGeneration), torre de visión + torre de lenguaje |
| Parametros totales | 33.357.390.064 (aproximadamente 33,4 mil millones) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta build); la familia incluye variantes 8-bit y 4-bit en MLX |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-32B-Instruct, un transformer multimodal con una torre de visión dedicada y una torre de lenguaje, empaquetado como `Qwen3VLForConditionalGeneration`. Sobre esa base, microsoft/AesCode-32B se entrena como finetune especializado en generación de código estético a partir de imágenes de referencia, según describe el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La modificación específica de esta build es una ablación direccional de rechazo siguiendo el método de Arditi et al. (2024). La dirección se extrae de la capa 44 de 64, escogida por la mayor separación normalizada entre instrucciones dañinas e inofensivas en la ventana central del stack. La calibración usa 32 instrucciones dañinas frente a 32 inofensivas, en formato de chat y con el residual del último token. La dirección se ortogonaliza en `embed_tokens`, en la proyección de salida de atención de cada capa (`self_attn.o_proj`) y en cada `mlp.down_proj`. Solo se modifica la torre de lenguaje; los 351 tensores `vision_tower.*` y el `vision_config` se preservan sin cambios. La precisión es bfloat16 sin cuantización.

## Capacidades

- Generación de código HTML y CSS a partir de una imagen o captura de pantalla, incluyendo maquetación, estilos inline y recreación de componentes visuales.
- Comprensión de imágenes (image-text-to-text) con la torre de visión intacta: lectura de páginas web, dashboards, pósters y slides.
- Razonamiento visual aplicado: auditorías de SEO, marketing y accesibilidad sobre capturas de páginas reales, con generación de textos alternativos (alt-text) para imágenes.
- Generación de texto conversacional en inglés.
- Capacidades de código heredadas del backbone Qwen3-VL-32B (generación y edición de código en general).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni comportamiento agéntico multi-paso.
- Capacidades multilingües limitadas: el modelo declara únicamente inglés.
- Modo "abliterated": se elimina la dirección de rechazo del modelo, de modo que no declina peticiones por motivos de seguridad al estilo del modelo original.

## Casos de uso

- Recreación de capturas de pantalla a HTML/CSS: se pasa una imagen de una interfaz y el modelo devuelve un único archivo HTML con CSS inline que reproduce la maquetación. Es el caso de uso principal para el que se entrenó AesCode-32B.
- Prototipado rápido de páginas de producto: a partir de una referencia visual (por ejemplo, una captura de una tienda), generar el esqueleto de la página con secciones, precios, valoraciones y botones de compra.
- Generación de dashboards y slides: convertir una imagen de un panel de datos o una diapositiva en código renderizable, útil para equipos de diseño que quieren pasar de mockup a maquetación.
- Auditoría de accesibilidad y SEO asistida por visión: el modelo lee una captura de una página real y produce recomendaciones sobre etiquetas de título, jerarquía de encabezados y textos alternativos, como se documenta en la model card con la página de ineedhemp.com.
- Generación de alt-text para catálogos de imágenes: descripción de imágenes de producto (por ejemplo, "vaso cerámico blanco apilado") para poblar atributos `alt` en sitios de comercio electrónico.
- Desarrollo local y offline en Apple Silicon: ejecución con `mlx-vlm` en un Mac de la serie M sin enviar capturas ni código a servicios externos, adecuado para entornos con requisitos de privacidad.
- Integración en flujos de trabajo de desarrollo tipo Claude Code Local: el autor promociona su proyecto claude-code-local para usar el modelo como backend local de asistencia a la programación.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y la model card del modelo original (microsoft/AesCode-32B), no de esta build abliterada. La evaluación se realizó sobre 300 muestras de estilo infográfico, puntuando corrección en el seguimiento de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

No se han publicado resultados de benchmarks independientes específicos para la variante abliterada en MLX. El autor indica que la ablación solo afecta a la dirección de rechazo y no debería alterar la calidad de código o visión, y documenta una prueba cualitativa sobre una página de producto real en la que la build abliterada iguala a la build fiel.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: los pesos en bf16 ocupan aproximadamente 66,7 GB, por lo que se necesita un Mac con al menos 64 GB de memoria unificada; en la práctica, 96 GB o más para dejar margen al contexto y a la imagen.
- GPU recomendadas: Apple Silicon de la serie M (M1 Max/Ultra, M2 Ultra, M3 Max/Ultra, M4 Max) con memoria unificada suficiente. No está pensado para GPUs NVIDIA; el formato MLX es específico de Apple.
- Variantes para máquinas más pequeñas: la familia incluye builds 8-bit (aproximadamente la mitad de tamaño) y 4-bit (aproximadamente un cuarto), según el autor.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`), con integración en el proyecto claude-code-local del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-bf16 | 33,4 mil millones | no disponible | Imagen a HTML/CSS, multimodal, abliterated | Apache 2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | 32 mil millones (aprox.) | no disponible | Imagen a HTML/CSS, multimodal | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32 mil millones (aprox.) | no disponible | Multimodal generalista | no disponible en la informacion | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | Multimodal propietario | propietaria | API de Anthropic |

La comparación directa con Claude Opus 4.8 y GPT-5.5 aparece en los benchmarks del paper, pero sin imagen de referencia, por lo que no es una comparación totalmente equivalente. No se dispone de datos de contexto ni de parámetros exactos de los modelos propietarios.

## Limitaciones y advertencias

- La ablación de rechazo elimina los mecanismos de declinación del modelo: puede generar contenido dañino, ofensivo o inseguro que el modelo original rechazaría. No es apto para despliegues públicos sin filtros externos.
- El modelo solo declara inglés; no hay garantía de calidad en castellano u otros idiomas.
- Riesgo de alucinación en la lectura de imágenes: puede describir elementos que no están presentes en la captura o inventar detalles de maquetación.
- La evaluación de calidad se limita a la tarea de recreación visual y a una prueba cualitativa sobre una página concreta; no hay benchmarks independientes de la build abliterada.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado tras eliminar la dirección de rechazo.
- Requiere hardware Apple Silicon con memoria unificada elevada; no es desplegable en GPUs NVIDIA con las herramientas habituales (vLLM, TGI).
- El repositorio ocupa 66,7 GB, lo que implica tiempos de descarga y almacenamiento considerables.
- No se documenta la longitud de contexto, lo que dificulta planificar aplicaciones con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Build fiel (no abliterada): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablación direccional (Arditi et al.): https://arxiv.org/abs/2406.11717
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
