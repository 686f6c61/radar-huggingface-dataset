# divinetribe/AesCode-32B-abliterated-MLX-bf16

## Resumen

AesCode-32B-abliterated-MLX-bf16 es una conversión cuantizada en bfloat16 para Apple Silicon (formato MLX) del modelo microsoft/AesCode-32B, un finetune multimodal de Qwen/Qwen3-VL-32B-Instruct orientado a la generación de código HTML y CSS a partir de capturas de pantalla. Lo publica el usuario divinetribe y aplica una ablación direccional del vector de rechazo (método Arditi et al., 2024) sobre la torre de lenguaje, manteniendo intacta la torre de visión con sus 351 tensores.

El modelo resuelve una tarea concreta: dada una imagen de una interfaz (diapositiva, póster, dashboard, página de producto), reconstruirla como HTML y CSS. Su relevancia radica en que permite ejecutar localmente en un Mac con chip de la serie M un modelo de 33.357.390.064 parámetros en precisión completa bfloat16, sin cuantización, con capacidades de visión preservadas y sin dependencia de APIs en la nube.

La arquitectura es Qwen3VLForConditionalGeneration, con torre de visión y torre de lenguaje transformer. El repositorio ocupa 66,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de visión) |
| Parametros totales | 33.357.390.064 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; la familia incluye variantes 8-bit y 4-bit en repos separados |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct que hereda la arquitectura Qwen3VLForConditionalGeneration: una torre de visión acoplada a una torre de lenguaje transformer. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el entrenamiento con recompensas multimodales desacopladas para generación de código estético, pero los detalles concretos no aparecen en la información disponible.

La modificación específica de esta build es una ablación direccional según Arditi et al. (2024). La dirección de rechazo se extrae de la capa 44 de 64, seleccionada por la mayor separación normalizada entre instrucciones dañinas e inocuas en la ventana central de la pila. La calibración usa 32 instrucciones dañinas frente a 32 inocuas, en formato de chat, tomando el residuo del último token. La dirección se ortogonaliza contra `embed_tokens`, la proyección de salida de atención (`self_attn.o_proj`) de cada capa y `mlp.down_proj` de cada capa. Solo se modifica la torre de lenguaje; los 351 tensores `vision_tower.*` y el `vision_config` se conservan sin cambios. La precisión es bfloat16 sin cuantización.

## Capacidades

- Generación de código HTML y CSS a partir de imágenes: reconstrucción de capturas de pantalla de diapositivas, pósters, dashboards y páginas de producto.
- Comprensión de imagen y texto (pipeline image-text-to-text) con torre de visión intacta.
- Auditoría visual de páginas web: análisis SEO, marketing y accesibilidad, incluyendo generación de textos alternativos (alt-text).
- Generación de texto conversacional en inglés.
- Capacidades de razonamiento y código heredadas de Qwen3-VL-32B-Instruct.
- Ejecución local en Apple Silicon mediante mlx-vlm, sin API keys ni telemetría.
- Compatibilidad con Claude Code Local para uso como backend de codificación en Mac.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Reconstrucción de interfaces a partir de capturas: el modelo recibe una imagen de una página o dashboard y devuelve un único archivo HTML con CSS en línea, útil para prototipado rápido de front-end a partir de diseños existentes.
- Auditoría SEO y de accesibilidad automatizada: dado el screenshot de una página en producción, el modelo identifica elementos reales (título de producto, precio, botón de compra, selector de cantidad) y propone mejoras de title tag, jerarquía de encabezados y textos alternativos para imágenes.
- Generación de alt-text para catálogos de producto: el modelo describe imágenes de producto con detalle suficiente para cumplir requisitos de accesibilidad, como se muestra en la prueba de la model card sobre una página de producto real.
- Prototipado de diapositivas e infografías: el modelo está entrenado específicamente para generar código visual a partir de referencias, lo que permite convertir mockups en HTML reproducible.
- Asistente de codificación local en Mac: mediante Claude Code Local, el modelo actúa como backend offline para tareas de generación y edición de código sin enviar datos a la nube.
- Automatización de documentación visual: a partir de capturas de pantallas de aplicaciones, generar fragmentos HTML para documentación técnica o wikis internas.
- Evaluación de calidad visual de páginas: el modelo puede comparar una captura con el código generado y señalar discrepancias de layout, color o jerarquía.

## Benchmarks y rendimiento

Los números disponibles provienen del paper de AesCode (arXiv:2610.18860) y de la model card de microsoft/AesCode-32B. Corresponden al modelo base, no a esta build abliterada. La evaluación usa 300 muestras de estilo infografía, puntuadas en corrección de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No hay leaderboard público independiente que liste AesCode. La model card indica que la ablación solo afecta a la dirección de rechazo y no se espera que cambie la calidad de código o visión; se verificó con una prueba cualitativa sobre una página de producto real, sin métricas numéricas publicadas para la build abliterada.

## Requisitos de hardware

- VRAM/unified memory estimada para bf16: el repo ocupa 66,7 GB, por lo que se necesita un Mac con al menos 96 GB de memoria unificada para cargar el modelo completo con margen para el contexto.
- Variantes de menor tamaño: la familia incluye builds 8-bit (aproximadamente la mitad) y 4-bit (aproximadamente un cuarto), pensadas para máquinas más pequeñas.
- GPU recomendadas: Apple Silicon de la serie M (M2 Ultra, M3 Max, M4 Max con 96 GB o más para bf16). No está diseñado para GPU NVIDIA; requiere el runtime MLX.
- Cabe en GPU de consumo: sí, en Macs de gama alta con memoria unificada suficiente; no en GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`), Claude Code Local. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall, benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-bf16 | 33.357.390.064 | no disponible | no disponible (base: 85.89) | Apache 2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | no disponible | no disponible | 85.89 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | no disponible | no disponible | 61.10 (con referencia) | no disponible | Hugging Face |
| divinetribe/AesCode-32B-MLX-bf16 (línea fiel) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La ablación elimina la dirección de rechazo: el modelo puede generar contenido que el modelo base rechazaría. Debe evaluarse el cumplimiento de políticas antes de uso en producción.
- Riesgo de alucinación en la reconstrucción visual: el modelo puede inventar elementos de interfaz o textos que no aparecen en la imagen.
- Idioma: solo inglés declarado; el rendimiento en castellano no está verificado.
- Longitud de contexto: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ablación puede afectar a la idoneidad del modelo para entornos con requisitos de moderación.
- Solo funciona en Apple Silicon con MLX; no es portable directamente a CUDA sin reconversión.
- La evaluación de calidad de la build abliterada es cualitativa (una prueba sobre una página de producto), no un benchmark numérico completo.
- El modelo está especializado en generación de HTML/CSS desde imágenes; su rendimiento en otras tareas multimodales no está documentado en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Línea fiel (no abliterada): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper de referencia sobre ablación direccional: https://arxiv.org/abs/2406.11717
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
