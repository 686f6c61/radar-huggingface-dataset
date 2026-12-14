# divinetribe/AesCode-32B-MLX-bf16

## Resumen

AesCode-32B-MLX-bf16 es una conversión a formato MLX en precisión completa (bfloat16) del modelo microsoft/AesCode-32B, desarrollada por el usuario divinetribe para su ejecución nativa en Apple Silicon. AesCode-32B es a su vez un finetune de Qwen3-VL-32B-Instruct, orientado a la generación de artefactos visuales (presentaciones, pósters, dashboards, páginas de producto) en HTML y CSS a partir de una imagen de referencia y un prompt. El modelo es multimodal: recibe imagen y texto y produce código.

La relevancia de esta conversión concreta reside en que preserva el vision tower completo (351 tensores `vision_tower.*`, junto con `vision_config` y los procesadores), algo que muchas conversiones MLX de modelos visión-lenguaje descuidan, dejando el modelo incapaz de procesar imágenes. El resultado es un paquete de aproximadamente 62 GB en disco que se ejecuta con mlx-vlm sobre Macs de la serie M, sin PyTorch ni servicios en la nube.

El modelo cuenta con 33.357.390.064 parámetros en pesos completos, licencia Apache 2.0 y está pensado para flujos de generación de código visual y auditoría de interfaces. La conversión no altera el comportamiento del modelo original: son los mismos pesos bf16 re-troceados al formato MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal visión-lenguaje) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta build); existen variantes MLX 8-bit y 4-bit en la misma familia |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base es un finetune de Qwen3-VL-32B-Instruct, un transformer multimodal de la familia Qwen3-VL que combina un codificador visual con un decodificador de lenguaje. AesCode-32B se entrena específicamente para la tarea de "aesthetic code generation": dado un prompt y una imagen de referencia, generar HTML y CSS que reproduzcan o materialicen artefactos visuales ricos en información. El vision tower se mantiene íntegro en esta conversión (351 tensores), junto con `vision_config` y los configs del procesador.

El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el enfoque de entrenamiento con recompensas desacopladas entre modalidades. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre RLHF/DPO más allá de lo que sugiere el título del paper. La conversión MLX en sí no modifica los pesos ni el comportamiento: únicamente re-trocea los tensores bf16 para su carga nativa en Apple Silicon mediante mlx-vlm.

## Capacidades

- Generación de código HTML y CSS a partir de una imagen de referencia y un prompt (image-text-to-text).
- Comprensión visual: lectura de capturas de pantalla, páginas de producto, elementos de interfaz, precios, breadcrumbs, ratings y botones.
- Generación de artefactos visuales ricos: slides, pósters, dashboards y páginas de producto.
- Auditoría de interfaces: análisis SEO, marketing/conversión y accesibilidad sobre capturas reales.
- Generación de textos alternativos (alt-text) para imágenes de producto.
- Seguimiento de instrucciones de formato (salida en un único archivo HTML con CSS inline, por ejemplo).
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio: no disponible en la información proporcionada.

## Casos de uso

- Recreación de capturas de pantalla en HTML/CSS: se introduce una screenshot y el modelo genera un único archivo HTML con CSS inline que reproduce el diseño; útil para prototipado rápido de interfaces a partir de referencias visuales.
- Generación de páginas de producto: a partir de una imagen de referencia y un prompt, el modelo produce el markup completo de una página de producto con estructura, estilos y jerarquía visual.
- Auditoría SEO y de accesibilidad de páginas existentes: se alimenta una captura de la página y el modelo devuelve recomendaciones sobre title tags, meta descripciones, schema markup, jerarquía de encabezados y alt-text para cada imagen.
- Creación de dashboards y slides: el modelo transforma una referencia visual en HTML/CSS estructurado, adecuado para informes y presentaciones generadas programáticamente.
- Análisis de conversión y marketing: el modelo identifica CTAs, rangos de precio, ratings y elementos visuales enterrados, aportando recomendaciones de mejora sobre la captura.
- Generación de alt-text a escala: procesamiento por lotes de imágenes de producto para producir descripciones accesibles, ejecutado localmente en Mac sin enviar datos a la nube.
- Flujos de desarrollo locales y privados: integración en herramientas tipo Claude Code Local para generar y auditar código visual de forma offline, sin API keys ni telemetría.

## Benchmarks y rendimiento

Los datos provienen del paper de AesCode y del model card del modelo base, sobre un benchmark de 300 muestras de estilo infográfico, puntuadas por seguimiento de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

AesCode-32B supera al baseline Qwen3-VL-32B del mismo tamaño en 22,4 puntos de calidad visual. No existe un leaderboard público independiente que liste AesCode específicamente. Para evaluaciones generales de visión del backbone, deben consultarse las del Qwen3-VL-32B-Instruct oficial.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 62 GB en disco para la build bf16; se requiere memoria unificada suficiente para cargar los pesos completos más el contexto.
- GPU recomendadas: Apple Silicon de la serie M con memoria unificada amplia (M-series Mac); no está pensado para GPUs NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere un Mac con memoria unificada suficiente. Para máquinas más pequeñas existen las variantes MLX 8-bit (mitad de tamaño) y 4-bit (cuarto de tamaño).
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-bf16 | 33,4B | no disponible | 85.89 (AesCode bench) | apache-2.0 | Hugging Face (MLX) |
| Qwen3-VL-32B-Instruct | 32B (aprox.) | no disponible | 61.10 (mismo bench, con referencia) | no disponible en la información | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76.78 (sin referencia) | propietaria | API |
| GPT-5.5 | no disponible | no disponible | 76.31 (sin referencia) | propietaria | API |

La comparación con los modelos propietarios no es estrictamente equivalente, ya que estos se evaluaron sin imagen de referencia.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como modelo generativo de código y descripciones visuales, puede producir markup o textos que no correspondan fielmente a la imagen de entrada.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; aplican los del backbone Qwen3-VL y los datos de entrenamiento de AesCode.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del backbone Qwen3-VL.
- Restricción de plataforma: esta build está pensada exclusivamente para Apple Silicon vía mlx-vlm; no es directamente portable a otros runtimes sin conversión.
- Tamaño: 62 GB en bf16 limita su ejecución a máquinas con memoria unificada amplia; para equipos menores deben usarse las variantes 8-bit o 4-bit, con posible pérdida de calidad.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que impide planificar despliegues con ventanas largas.
- Benchmarks: los resultados provienen del propio autor del modelo base, no de una evaluación independiente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Variante abliterated: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
