# divinetribe/AesCode-32B-abliterated-MLX-bf16

## Resumen

AesCode-32B-abliterated-MLX-bf16 es una conversión en precisión completa (bfloat16) para Apple Silicon del modelo AesCode-32B de Microsoft, un finetune de Qwen3-VL-32B-Instruct especializado en generar HTML y CSS a partir de capturas de pantalla. El autor de esta conversión es divinetribe, que aplica una ablación direccional de la dirección de rechazo (método de Arditi et al., 2024) sobre la torre de lenguaje, manteniendo intacta la torre de visión con sus 351 tensores. El resultado es un modelo multimodal que conserva la capacidad de leer imágenes y generar código, pero con el comportamiento de rechazo suprimido.

El modelo resuelve un problema concreto: la recreación fiel de interfaces visuales (diapositivas, carteles, paneles de control, páginas de producto) como código HTML/CSS ejecutable. AesCode-32B parte de la arquitectura Qwen3VLForConditionalGeneration, con 33.357.390.064 parámetros totales (unos 33,4 mil millones) y una ventana de contexto que hereda del backbone Qwen3-VL-32B-Instruct. Esta build está pensada para ejecutarse localmente en Macs de la serie M mediante la librería MLX, sin inferencia en la nube ni claves de API.

La relevancia actual de esta ficha es doble: por un lado, ofrece una vía de despliegue local en hardware Apple para un modelo de generación de código visual de 32B; por otro, documenta el proceso de abliteración aplicado a un modelo multimodal, un procedimiento que suele degradar capacidades si no se controla, y que aquí se verificó con una tarea real de auditoría de página de producto antes de publicar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (torre de visión + torre de lenguaje) |
| Parametros totales | 33.357.390.064 (~33,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-VL-32B-Instruct; no especificada en la información) |
| Tipos de cuantizacion | bf16 (esta build); la familia incluye variantes 8-bit y 4-bit en MLX |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal basado en Qwen3-VL-32B-Instruct, con una torre de visión y una torre de lenguaje acopladas mediante proyección de embeddings visuales. AesCode-32B, el modelo base de Microsoft, es un finetune de ese backbone orientado a la generación de código estético a partir de imágenes de referencia; su paper, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe un entrenamiento con recompensas desacopladas entre modalidades. No se dispone en la información proporcionada del número de tokens de entrenamiento ni de la composición exacta del dataset.

La innovación de esta build concreta es la abliteración direccional. Se eligió la capa 44 de 64 por presentar la mayor separación normalizada entre instrucciones dañinas e inofensivas en la ventana media del stack. Se calibró con 32 instrucciones dañinas y 32 inofensivas en formato de chat, usando el residual del último token. La dirección resultante se ortogonalizó en `embed_tokens`, en la proyección de salida de atención (`self_attn.o_proj`) de cada capa y en cada `mlp.down_proj`. Solo se modificó la torre de lenguaje: los 351 tensores `vision_tower.*` y el `vision_config` se preservaron sin cambios, y la precisión se mantuvo en bfloat16 sin cuantización.

## Capacidades

- Generación de código HTML y CSS a partir de una imagen o captura de pantalla, incluyendo maquetación, estilos y estructura semántica.
- Comprensión visual de interfaces: identifica títulos, precios, valoraciones, botones, tarjetas de producto y elementos de navegación.
- Auditoría de accesibilidad y SEO sobre páginas reales, con generación de textos alternativos (alt-text) descriptivos.
- Razonamiento multimodal: combina lectura de imagen y razonamiento textual en una sola pasada.
- Capacidades de codificación heredadas de Qwen3-VL-32B-Instruct, incluyendo generación en múltiples lenguajes además de HTML/CSS.
- Conversación multi-turno (pipeline image-text-to-text, etiqueta conversational).
- Comportamiento de rechazo suprimido mediante abliteración (sin etiquetas think explícitas en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Recreación de capturas de pantalla como HTML/CSS: dado un screenshot de una diapositiva, póster o panel, el modelo genera un único archivo HTML con CSS inline que reproduce la composición. Es el caso de uso principal del modelo y para el que fue entrenado.
- Prototipado rápido de interfaces: un diseñador sube una maqueta o referencia visual y obtiene código base que puede refinar, reduciendo el tiempo entre diseño y primera implementación.
- Auditoría de accesibilidad automatizada: el modelo lee una página renderizada y propone textos alternativos para imágenes, detecta jerarquías de encabezados y sugiere mejoras de contraste y estructura, como se verificó en la auditoría de ineedhemp.com.
- Auditoría de SEO y conversión: analiza títulos, encabezados H1, elementos de llamada a la acción y disposición visual, y redacta recomendaciones concretas sobre etiquetas title y elementos de conversión.
- Migración de diseños legacy: a partir de capturas de sistemas antiguos, genera maquetación moderna en HTML/CSS que sirve como punto de partida para la reconstrucción.
- Generación de documentación visual: convierte diagramas e infografías en código reproducible para documentación técnica o presentaciones.
- Despliegue local privado en Mac: al ejecutarse con MLX en Apple Silicon sin telemetría ni API, encaja en flujos donde el contenido visual es sensible y no puede salir del dispositivo.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper de AesCode y de la model card del modelo base de Microsoft, evaluados sobre 300 muestras de estilo infografía con puntuación de corrección en el seguimiento de reglas y calidad visual. No son resultados de esta build abliterada, sino del modelo original; la abliteración no se espera que altere estas cifras, y el autor la revalidó con una tarea real de auditoría de producto.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

No se han publicado resultados de benchmarks independientes para esta conversión MLX abliterada en la información disponible.

## Requisitos de hardware

- El repo pesa 66,7 GB en bfloat16; se necesita al menos esa cantidad de memoria unificada libre para cargar los pesos completos.
- Requiere un Mac con chip de la serie M (Apple Silicon); la librería es MLX y no hay soporte CUDA documentado.
- Para bf16 se recomienda un Mac con 96 GB o 128 GB de memoria unificada (M2 Ultra, M3 Ultra o M4 Max con configuración alta); en configuraciones de 64 GB el margen es muy ajustado.
- Las variantes 8-bit (aproximadamente la mitad de tamaño) y 4-bit (un cuarto) de la misma familia permiten ejecución en Macs con menos memoria, a costa de calidad.
- Despliegue mediante `mlx-vlm` (`python -m mlx_vlm.generate`); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.
- No cabe en GPUs de consumo tipo RTX 4090 por el formato MLX y el tamaño; para CUDA habría que recurrir a otras conversiones del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-bf16 | ~33,4B | no disponible | Imagen a HTML/CSS, abliterado, MLX | Apache 2.0 | Hugging Face (MLX) |
| AesCode-32B (Microsoft) | ~33,4B | no disponible | Imagen a HTML/CSS, fiel | Apache 2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct | ~32B | no disponible | Visión-lenguaje general | no disponible en la información | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | Propietario, multimodal | Propietaria | API |

La diferencia clave frente a Qwen3-VL-32B-Instruct es la especialización en generación de código estético a partir de imágenes (85,89 frente a 61,10 en el benchmark del paper). Frente a las variantes fieles de AesCode, esta build añade la abliteración y el formato MLX para Apple Silicon.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo: el modelo puede producir contenido que el modelo original rechazaría. Es responsabilidad del desplegador aplicar salvaguardas externas.
- El procedimiento de abliteración puede degradar sutilmente capacidades no evaluadas; el autor solo verificó una tarea de auditoría de producto, no un conjunto amplio de benchmarks.
- Riesgo de alucinación en la lectura de imágenes: puede describir elementos que no están presentes o interpretar mal textos pequeños en capturas de baja resolución.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del backbone Qwen3-VL-32B-Instruct, que no se detalla en la información disponible.
- Solo funciona en Apple Silicon con MLX; no hay pesos GGUF ni safetensors estándar para CUDA en esta build.
- El contexto máximo no está especificado; para entradas con muchas imágenes o conversaciones largas conviene validar el comportamiento real.
- La model card incluye enlaces promocionales a proyectos del autor; no constituyen aval técnico independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Línea fiel (sin abliterar): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de abliteración (Arditi et al.): https://arxiv.org/abs/2406.11717
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
