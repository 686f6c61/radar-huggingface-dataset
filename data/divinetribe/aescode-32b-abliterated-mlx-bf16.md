# divinetribe/AesCode-32B-abliterated-MLX-bf16

## Resumen

AesCode-32B-abliterated-MLX-bf16 es una conversión a MLX en precisión completa (bfloat16) del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a generación de código estético: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (diapositivas, carteles, paneles, páginas de producto). El autor de esta conversión es divinetribe, que aplica una ablación direccional de la dirección de rechazo (refusal direction) sobre la torre de lenguaje y conserva intacta la torre de visión.

El modelo resuelve un caso de uso muy concreto: convertir interfaces visuales en código fiel, con especial énfasis en calidad visual y cumplimiento de reglas de diseño. Su relevancia actual radica en que permite ejecutar un modelo multimodal de 33.357.390.064 parámetros en local sobre Apple Silicon sin cuantización, manteniendo las 351 tensores de la torre de visión y eliminando los mecanismos de rechazo del modelo base.

La arquitectura es Qwen3VLForConditionalGeneration (transformer multimodal con torre de visión y torre de lenguaje), con licencia Apache 2.0 y pesos en formato safetensors para la librería MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal: torre de visión + torre de lenguaje) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta build); la familia incluye variantes 8-bit y 4-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3VLForConditionalGeneration, compuesta por una torre de visión y una torre de lenguaje de 64 capas. El modelo base microsoft/AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct entrenado para generación de código estético a partir de imágenes de referencia, con recompensas desacopladas entre modalidades según el paper asociado (arXiv:2610.18860). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Sobre esta build concreta, divinetribe aplica una ablación direccional según Arditi et al. (2024): extrae la dirección de rechazo de la capa 44 de 64 (seleccionada por la mayor separación normalizada entre instrucciones dañinas e inofensivas en la ventana central de la pila), calibrada con 32 instrucciones dañinas y 32 inofensivas en formato de chat sobre el residual del último token. Esa dirección se ortogonaliza contra `embed_tokens`, la proyección de salida de atención (`self_attn.o_proj`) de cada capa y `mlp.down_proj` de cada capa. Solo se modifica la torre de lenguaje: los 351 tensores `vision_tower.*` y el `vision_config` se preservan sin cambios, de modo que el modelo sigue procesando imágenes con normalidad.

## Capacidades

- Generación de código HTML y CSS a partir de capturas de pantalla, con foco en calidad visual y fidelidad al diseño de referencia.
- Comprensión de imágenes (image-text-to-text): lectura de interfaces, paneles, páginas de producto y carteles.
- Razonamiento multimodal: auditorías de SEO, marketing y accesibilidad sobre páginas reales, incluyendo generación de textos alternativos (alt-text).
- Generación de texto conversacional en inglés.
- Capacidad de seguimiento de instrucciones de diseño y reglas de estilo en tareas de recreación visual.
- Comportamiento sin dirección de rechazo (abliterated), lo que reduce las negativas del modelo base ante solicitudes que este rechazaría.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Recreación de interfaces a partir de capturas: el modelo recibe una imagen de una diapositiva, cartel o panel y devuelve un único archivo HTML con CSS en línea que reproduce el diseño, gracias a su torre de visión intacta y a su entrenamiento específico en código estético.
- Auditoría de páginas web reales: a partir de una captura de una página de producto, el modelo identifica elementos en pantalla (título, precio, valoraciones, botones) y produce recomendaciones de SEO, conversión y accesibilidad, además de alt-text utilizable, como se demuestra en la prueba incluida en la model card.
- Generación de prototipos front-end en local: desarrolladores que trabajan en Apple Silicon pueden convertir mockups en HTML/CSS sin enviar datos a la nube ni usar claves de API, integrándolo en flujos de trabajo privados.
- Automatización de documentación visual: extracción de estructura y contenido de capturas de paneles o informes para generar páginas estáticas o documentación interna.
- Asistencia en pipelines de diseño a código: el modelo puede actuar como primer paso de un flujo que genere borradores de maquetación que después se refinan manualmente, reduciendo el tiempo de partida en tareas de front-end.
- Evaluación de calidad visual de interfaces: comparar capturas de una aplicación con requisitos de diseño y obtener observaciones sobre jerarquía visual, legibilidad y elementos problemáticos (por ejemplo, selectores de cantidad demasiado pequeños).
- Ejecución offline en entornos con requisitos de privacidad: al correr íntegramente en un Mac M-series mediante mlx-vlm, es adecuado para equipos que no pueden usar APIs externas por motivos de confidencialidad.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper de AesCode (arXiv:2610.18860) y de la model card de microsoft/AesCode-32B, evaluados sobre 300 muestras de estilo infografía con puntuación de corrección de reglas y calidad visual. Son cifras del modelo original, no de esta conversión abliterated.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No hay leaderboard público independiente que liste AesCode específicamente. La model card indica que la ablación no debería alterar la calidad de código ni de visión, y que se verificó con una prueba cualitativa de auditoría de página de producto frente a la build fiel, sin diferencias apreciables. No se publican benchmarks cuantitativos de esta build abliterated.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 66,7 GB en bf16; se necesita memoria unificada suficiente para cargar los pesos completos más el overhead de inferencia, en torno a 70-80 GB en equipos Apple Silicon.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia (Mac Studio o MacBook Pro con 96 GB o más). No está pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: solo en equipos Apple Silicon con memoria unificada suficiente; para máquinas más pequeñas existen las variantes 8-bit (aproximadamente la mitad de tamaño) y 4-bit (aproximadamente un cuarto) de la misma familia.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`), con soporte de imagen y prompt; la model card menciona además Claude Code Local para ejecutarlo dentro de Claude Code en local.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall, benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-bf16 (esta build) | 33.357.390.064 | no disponible | no disponible para la build abliterated; base AesCode-32B: 85.89 | apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B (fiel) | 32B (aproximado según nombre) | no disponible | 85.89 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B (aproximado según nombre) | no disponible | 61.10 (con referencia, benchmark AesCode) | no disponible en la información | Hugging Face |
| Claude Opus 4.8 (sin referencia) | no disponible | no disponible | 76.78 | propietaria | API |

La comparativa se limita a los datos publicados en la model card de AesCode; no se dispone de contexto, licencia ni disponibilidad detallada de todos los modelos citados.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; el rendimiento en castellano no está documentado.
- Alucinación: como todo modelo generativo multimodal, puede inventar elementos de la imagen o del código generado; conviene revisar las salidas en producción.
- Ablación de rechazo: la eliminación de la dirección de rechazo reduce las negativas del modelo base, lo que implica que puede responder a solicitudes que el modelo original rechazaría; es responsabilidad del usuario aplicar controles y políticas de uso adecuados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las de los modelos base (Qwen3-VL y AesCode), cuyos términos no se detallan en la información disponible.
- Longitud de contexto: no disponible; no se puede garantizar el manejo de conversaciones o documentos extensos.
- Plataforma: el formato MLX limita la ejecución a Apple Silicon; no es directamente desplegable en GPUs NVIDIA ni en servidores Linux con CUDA sin conversión adicional.
- Calidad en tareas generales: los benchmarks disponibles son específicos de generación de código estético; no hay evaluación pública de razonamiento general, matemáticas o código fuera de ese dominio.
- Tamaño: 66,7 GB en bf16 exige hardware con memoria unificada muy alta; en máquinas menores hay que recurrir a las variantes cuantizadas, con posible pérdida de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Línea estándar (no abliterated): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablación direccional (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
