# divinetribe/AesCode-32B-abliterated-MLX-bf16

## Resumen

AesCode-32B-abliterated-MLX-bf16 es una conversión a formato MLX en bfloat16 del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct especializado en generar HTML y CSS a partir de capturas de pantalla (slides, pósters, dashboards, páginas de producto). Lo publica el usuario divinetribe y su rasgo distintivo es la aplicación de una ablación direccional de rechazo (abliteration) sobre la torre de lenguaje, manteniendo intacta la torre de visión con sus 351 tensores.

El modelo resuelve el problema de la generación de código estético a partir de imágenes: recibe un screenshot y devuelve código HTML/CSS que lo recrea. La variante abliterated elimina la dirección de rechazo del modelo base mediante la técnica de Arditi et al. (2024), proyectándola fuera de embed_tokens, las proyecciones de salida de atención y las down_proj de MLP, sin tocar las partes de la red que leen la imagen.

Es relevante para desarrolladores que trabajan en Apple Silicon y quieren ejecutar localmente un modelo multimodal de 33.357 millones de parámetros en precisión completa, sin cuantización, sin API keys ni telemetría, orientado a tareas de recreación visual y auditoría de interfaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (torre de visión + torre de lenguaje) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (esta build); la familia incluye variantes 8-bit y 4-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), bfloat16 |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen3-VL-32B-Instruct, que a su vez es un transformer multimodal con una torre de visión y una torre de lenguaje. La model card no detalla la composición del dataset de entrenamiento ni el número de tokens, pero sí referencia el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que describe el enfoque de generación de código estético con recompensas multimodales desacopladas.

La innovación técnica de esta build concreta es la ablación direccional: se calcula la dirección de rechazo a partir de la capa 44 de 64 (elegida por la mayor separación normalizada harmful/harmless en la ventana media del stack), calibrada con 32 instrucciones dañinas frente a 32 inofensivas en formato chat y residual del último token. Esa dirección se ortogonaliza en embed_tokens, en cada self_attn.o_proj y en cada mlp.down_proj. Los 351 tensores vision_tower.* y el vision_config se preservan sin modificar. La precisión es bfloat16 sin cuantización.

## Capacidades

- Generación de código HTML y CSS a partir de una imagen (image-text-to-text).
- Recreación de interfaces: slides, pósters, dashboards y páginas de producto.
- Visión artificial: lectura de capturas de pantalla, identificación de elementos de UI (títulos, precios, botones, selectores, miniaturas).
- Auditoría de páginas: SEO, marketing/conversión y accesibilidad, incluyendo generación de textos alternativos (alt-text).
- Conversación multi-turno en formato chat.
- Capacidades de codificación heredadas de Qwen3-VL-32B-Instruct.
- Operación local offline en Apple Silicon, sin telemetría ni claves de API.
- No se documenta soporte explícito de tool calling ni de modo thinking en la información disponible.

## Casos de uso

- Recreación de mockups a código: dado un screenshot de un diseño, el modelo genera un único archivo HTML con CSS inline que lo reproduce, útil para prototipado rápido de front-end.
- Auditoría SEO automatizada: se le pasa una captura de una página de producto y devuelve recomendaciones sobre title tag, H1 y estructura semántica, como se demuestra en la model card con ineedhemp.com.
- Generación de alt-text accesible: analiza las imágenes de una página y redacta descripciones para cada miniatura y producto, mejorando la accesibilidad del sitio.
- Análisis de conversión en e-commerce: evalúa jerarquía visual, prominencia de botones y disposición de elementos en una página de producto para proponer mejoras de marketing.
- Reconstrucción de dashboards: a partir de una captura de un panel de datos, genera el HTML/CSS de la maqueta para integrarla en un proyecto web.
- Desarrollo local privado en Mac: ejecución con mlx-vlm en un equipo M-series para tareas de visión y código sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Recreación de presentaciones y pósters: convierte capturas de slides o carteles en código web editable.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper de AesCode y de la model card del modelo base microsoft/AesCode-32B, evaluados sobre 300 muestras de estilo infográfico y puntuados por corrección en el seguimiento de reglas y calidad visual. No hay leaderboard público independiente que liste AesCode.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

Estos son los números del modelo original. La ablación no se espera que altere la calidad de código o visión, y la build fue re-testada en la tarea de auditoría de página de producto con resultados equivalentes a la build fiel. No se han publicado benchmarks específicos de esta conversión MLX abliterated.

## Requisitos de hardware

- VRAM/unified memory estimada: al ser bf16 con 33.357 millones de parámetros, el peso ocupa aproximadamente 66,7 GB, por lo que se necesita un Mac con al menos 96 GB de memoria unificada para cargarlo con margen.
- GPU recomendadas: Apple Silicon M-series con memoria unificada amplia (M2/M3/M4 Max y Ultra). No está pensado para GPUs NVIDIA por su formato MLX.
- Cabe en consumer GPU: no en GPUs de consumo convencionales; requiere Apple Silicon de gama alta. Las variantes 8-bit y 4-bit de la familia reducen el requisito para máquinas más pequeñas.
- Opciones de despliegue: mlx-vlm (librería oficial de esta build); también puede integrarse en Claude Code Local según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-bf16 | 33,36 B | no disponible | HTML/CSS desde imagen, abliterated, MLX | apache-2.0 | Hugging Face (divinetribe) |
| microsoft/AesCode-32B | 32 B (aprox.) | no disponible | HTML/CSS desde imagen, fiel | apache-2.0 | Hugging Face (microsoft) |
| Qwen/Qwen3-VL-32B-Instruct | 32 B (aprox.) | no disponible | Visión-lenguaje general | no disponible en la información | Hugging Face (Qwen) |
| divinetribe/AesCode-32B-MLX-bf16 | 32 B (aprox.) | no disponible | HTML/CSS desde imagen, fiel, MLX | apache-2.0 | Hugging Face (divinetribe) |

La diferencia clave frente al modelo base es la ablación de rechazo y el formato MLX para Apple Silicon; frente a Qwen3-VL-32B-Instruct, el finetune de AesCode está especializado en generación de código estético desde imagen, con una puntuación Overall de 85,89 frente a 61,10 del backbone en el benchmark del paper.

## Limitaciones y advertencias

- La ablación de rechazo elimina la dirección de rechazo, lo que puede reducir las salvaguardas del modelo frente a solicitudes dañinas; debe desplegarse con controles adicionales en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente al interpretar detalles finos de imágenes o elementos no visibles.
- Solo se declara soporte de inglés (en); el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada en la información disponible.
- Requiere hardware Apple Silicon con memoria unificada elevada para la versión bf16; las variantes 8-bit y 4-bit sacrifican calidad.
- No hay leaderboard independiente que valide los benchmarks del paper; los números provienen de los autores.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-32B-Instruct.
- El modelo está orientado a recreación de UI y auditoría visual; su uso como asistente general de código no está validado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Línea estándar (fiel): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Paper: https://arxiv.org/abs/2610.18860
- Paper de ablación: https://arxiv.org/abs/2406.11717
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
