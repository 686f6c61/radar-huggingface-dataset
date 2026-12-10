# divinetribe/AesCode-32B-abliterated-MLX-bf16

## Resumen

AesCode-32B-abliterated-MLX-bf16 es una conversión a formato MLX en precisión bfloat16 del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct especializado en generar HTML y CSS a partir de capturas de pantalla (diapositivas, pósters, dashboards, páginas de producto). Lo publica el usuario divinetribe, que aplica una ablación direccional de rechazo (Arditi et al., 2024) sobre la torre lingüística y conserva intacta la torre de visión, con el objetivo de eliminar la dirección de rechazo sin degradar las capacidades de código y visión.

El modelo resuelve el problema de la generación de código estético a partir de una referencia visual: recibe una imagen y devuelve el HTML/CSS que la reconstruye. La arquitectura subyacente es Qwen3VLForConditionalGeneration (transformer multimodal con torre de visión y torre de lenguaje), con 33.357.390.064 parámetros totales según los safetensors del repositorio, empaquetados en MLX para ejecución local en Apple Silicon.

Es relevante porque permite ejecutar un modelo multimodal de 32B en un Mac de la serie M sin nube, sin claves de API y sin telemetría, con licencia Apache 2.0 y con la torre de visión completa (351 tensores vision_tower.* preservados). La build está pensada para integrarse en herramientas de desarrollo locales y para tareas de reconstrucción de interfaz a partir de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal: torre de visión + torre de lenguaje) |
| Parámetros totales | 33.357.390.064 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (esta build); la familia incluye variantes 8-bit y 4-bit en MLX |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, bfloat16) |

## Arquitectura y entrenamiento

El modelo base microsoft/AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct con arquitectura Qwen3VLForConditionalGeneration, es decir, un transformer multimodal que combina una torre de visión con una torre de lenguaje y que recibe entradas image-text-to-text. El finetune de AesCode se orienta a la generación de código estético (HTML/CSS) a partir de una imagen de referencia, según el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada.

Sobre esta base, la build de divinetribe aplica una ablación direccional de rechazo siguiendo el método de Arditi et al. (2024). La dirección se extrae de la capa 44 de 64, elegida por la mayor separación normalizada entre instrucciones dañinas e inofensivas en la ventana central de la pila. La calibración usa 32 instrucciones dañinas frente a 32 inofensivas, en formato de chat, con el residual del último token. La dirección se ortogonaliza contra embed_tokens, la proyección de salida de atención de cada capa (self_attn.o_proj) y cada mlp.down_proj. Solo se modifica la torre de lenguaje; los 351 tensores vision_tower.* y vision_config se conservan sin tocar. La precisión es bfloat16 sin cuantización.

## Capacidades

- Generación de código HTML y CSS a partir de una captura de pantalla, incluyendo diapositivas, pósters, dashboards y páginas de producto.
- Comprensión de imágenes (image-text-to-text) con la torre de visión intacta.
- Auditoría de páginas web a partir de captura: SEO, marketing/conversión y accesibilidad, además de generación de textos alternativos (alt-text).
- Generación de texto y conversación multi-turno en formato chat.
- Capacidades de código heredadas del backbone Qwen3-VL-32B-Instruct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo language.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Reconstrucción de interfaz a partir de captura: el modelo recibe una imagen de una página o dashboard y devuelve un único archivo HTML con CSS en línea, adecuado para prototipado rápido de UI a partir de referencias visuales.
- Auditoría SEO automatizada: a partir de la captura de una página de producto, el modelo identifica carencias de title tag, valora el H1 y propone términos clave, como se documenta en la model card con la página de ineedhemp.com.
- Auditoría de accesibilidad y alt-text: genera descripciones alternativas para imágenes de producto y señala elementos de conversión problemáticos (por ejemplo, selectores de cantidad demasiado pequeños), útil en revisiones de accesibilidad previas a publicación.
- Generación de diapositivas y pósters: dado un diseño de referencia en imagen, produce el HTML/CSS que lo reproduce, lo que agiliza la creación de plantillas de presentación o material promocional.
- Desarrollo local privado en Mac: al ejecutarse con mlx-vlm sobre Apple Silicon sin nube ni telemetría, encaja en flujos de trabajo donde el código y las capturas no pueden salir del dispositivo.
- Integración en herramientas de desarrollo locales: la model card menciona su uso dentro de Claude Code Local sobre el propio Mac, lo que permite asistencia de código offline sin claves de API.
- Maquetación de páginas de producto de comercio electrónico: a partir de una captura de referencia, genera la estructura HTML/CSS de la ficha de producto para iterar sobre el diseño.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper de AesCode y de la model card del modelo base microsoft/AesCode-32B, no de una evaluación independiente de esta build abliterada. El benchmark cubre 300 muestras de estilo infográfico, puntuadas por cumplimiento de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

La model card indica que la ablación solo afecta a la dirección de rechazo y no debería cambiar la calidad de código o visión; la build se re-probó en la tarea de auditoría de página de producto con resultados equivalentes a la build fiel. No se han publicado resultados de benchmarks independientes específicos de esta conversión MLX en la información disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: al ser bfloat16 con 33.357.390.064 parámetros, los pesos ocupan aproximadamente 66,7 GB (tamaño del repo), por lo que se necesita un Mac con memoria unificada suficiente para pesos más overhead de inferencia; las variantes 8-bit y 4-bit de la familia reducen el requisito a la mitad y a un cuarto respectivamente.
- GPU recomendadas: Apple Silicon de la serie M (la build está empaquetada para MLX); no está pensada para GPU NVIDIA.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual: requiere un Mac con memoria unificada amplia; las builds 8-bit y 4-bit están orientadas a máquinas más pequeñas.
- Opciones de despliegue: mlx-vlm (comando python -m mlx_vlm.generate), con soporte de entrada de imagen y prompt; otras opciones como vLLM, llama.cpp, Ollama o TGI no están indicadas para este formato MLX en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-bf16 (esta build) | 33.357.390.064 | no disponible | HTML/CSS desde imagen, sin rechazo, MLX | apache-2.0 | Hugging Face, MLX |
| microsoft/AesCode-32B (base, fiel) | no disponible en la información | no disponible | HTML/CSS desde imagen | no disponible en la información | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct (backbone) | no disponible en la información | no disponible | Visión-lenguaje general | no disponible en la información | Hugging Face |
| divinetribe/AesCode-32B-MLX-bf16 (línea estándar) | misma familia | no disponible | HTML/CSS desde imagen, fiel, MLX | apache-2.0 | Hugging Face, MLX |

## Limitaciones y advertencias

- La ablación de rechazo elimina la dirección de rechazo del modelo; esto puede aumentar la probabilidad de generar contenido dañino o no filtrado, lo que exige salvaguardas externas en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente al describir elementos de una imagen o al inferir metadatos de una página a partir de una captura.
- Idiomas soportados limitados a inglés según el campo language; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada en la información disponible.
- Solo se ha modificado la torre de lenguaje; la torre de visión se conserva intacta, pero no se documentan evaluaciones de visión independientes más allá de la prueba cualitativa de la model card.
- Los benchmarks citados corresponden al modelo base AesCode-32B, no a esta build abliterada; no hay leaderboard independiente que liste AesCode.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado tras la ablación.
- Requiere hardware Apple Silicon con memoria unificada suficiente; no es desplegable en GPU NVIDIA con los formatos indicados.
- El repositorio tiene un número reducido de likes (1) y descargas moderadas (1115), lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Línea estándar (fiel): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablación direccional (Arditi et al.): https://arxiv.org/abs/2406.11717
- Herramienta Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
