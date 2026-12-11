# divinetribe/AesCode-32B-abliterated-MLX-8bit

## Resumen

AesCode-32B-abliterated-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo microsoft/AesCode-32B, publicada por el usuario divinetribe para su ejecución nativa en Apple Silicon. AesCode-32B es a su vez un finetune de Qwen/Qwen3-VL-32B-Instruct (arquitectura `Qwen3VLForConditionalGeneration`) especializado en generación estética de código: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (presentaciones, pósters, dashboards, páginas de producto). El modelo desarrollado por Microsoft resuelve el problema de la conversión fiel de diseño visual a código front-end con calidad estética.

Esta variante concreta aplica dos transformaciones sobre el modelo original. Por un lado, una cuantización de 8 bits limitada a la torre de lenguaje, manteniendo los 351 tensores de `vision_tower.*` en bfloat16 para preservar la calidad del procesamiento de imagen. Por otro, una ablación direccional de rechazo (técnica de Arditi et al. 2024) aplicada únicamente sobre la torre de lenguaje, usando la dirección extraída de la capa 44 de 64, que elimina el comportamiento de rechazo del modelo.

El resultado es un paquete de aproximadamente 34 GB que se ejecuta con `mlx-vlm` en Macs de la serie M, sin necesidad de claves de API ni telemetría. Con 33.357.390.064 parámetros totales y licencia Apache 2.0, el modelo está orientado a flujos de trabajo de desarrollo front-end asistido por visión sobre hardware de consumo de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3VLForConditionalGeneration` (torre de visión + torre de lenguaje) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en torre de lenguaje; bfloat16 en torre de visión (351 tensores `vision_tower.*`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Modelo base | microsoft/AesCode-32B (finetune de Qwen/Qwen3-VL-32B-Instruct) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 36.0 GB (aprox. 34 GB en disco) |
| Framework de ejecucion | mlx-vlm sobre Apple Silicon |
| Descargas | 649 |
| Fecha de creacion | 2026-10-28 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3-VL-32B-Instruct: una torre de visión que procesa imágenes y una torre de lenguaje tipo transformer que genera texto y código a partir de las representaciones visuales y del prompt. Sobre esa base, el equipo de Microsoft realizó un finetune específico para generación de código estético, descrito en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que emplea una estrategia de recompensas multimodales desacopladas para alinear la salida con criterios de calidad visual y de seguimiento de reglas.

Esta publicación de divinetribe no reentrena el modelo, sino que aplica dos post-procesos. Primero, una ablación direccional de rechazo según Arditi et al. (arXiv:2406.11717), calculando la dirección de rechazo en la capa 44 de 64 de la torre de lenguaje y restándola de las activaciones; la torre de visión no se modifica. Segundo, una cuantización a 8 bits exclusiva de la torre de lenguaje, dejando la torre de visión en bfloat16. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo original.

## Capacidades

- Generación de código HTML y CSS a partir de una imagen de referencia (capturas de pantalla de slides, pósters, dashboards, páginas de producto).
- Comprensión de imágenes y razonamiento visual: identifica elementos de la interfaz, jerarquía tipográfica, colores y disposición.
- Generación de texto descriptivo asociado a la imagen, como textos alternativos (alt-text) y auditorías de SEO, marketing y accesibilidad.
- Conversación multi-turno (pipeline conversacional).
- Capacidades heredadas del backbone Qwen3-VL-32B-Instruct en razonamiento y código general (no verificadas específicamente en esta ficha).
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma del modelo.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Recreación de maquetas a partir de capturas: el modelo recibe una captura de un diseño aprobado y devuelve un único archivo HTML con CSS en línea, útil para prototipado rápido de front-end.
- Generación de dashboards y páginas de producto: a partir de una imagen de referencia, produce la estructura HTML y los estilos necesarios para reproducir tarjetas de producto, botones y valoraciones.
- Auditoría de accesibilidad y SEO sobre capturas de páginas: el modelo puede analizar una imagen de una página y señalar jerarquía de encabezados, textos alternativos y elementos de conversión, como se documenta en su prueba de visión sobre una página real.
- Generación de texto alternativo para imágenes: produce descripciones útiles para catálogos o CMS a partir de la imagen del producto.
- Asistencia de diseño en local y sin conexión: al ejecutarse con `mlx-vlm` en un Mac, permite flujos de trabajo privados sin enviar capturas a servicios en la nube ni usar claves de API.
- Integración en Claude Code Local: el autor indica que el modelo puede ejecutarse dentro de esta herramienta para asistencia de código offline en Mac.
- Conversión de presentaciones y pósters a HTML: útil para equipos que necesitan pasar material de marketing visual a formato web editable.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper del modelo original (benchmark de 300 muestras de estilo infográfico, puntuadas por seguimiento de reglas y calidad visual) y no de una evaluación independiente de esta cuantización.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados específicos de esta variante cuantizada a 8 bits. El autor indica que la build pasó una prueba cualitativa de visión (auditoría de una página de producto real) comparable a la versión de precisión completa, pero no se ofrecen métricas numéricas de esa comparación.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 34 GB de pesos en disco; se recomienda al menos 36-40 GB de memoria unificada disponible para inferencia con margen para el contexto.
- Hardware objetivo: Apple Silicon de la serie M (el autor indica "an M-series Mac"); no está diseñado para GPU NVIDIA.
- Cabe en consumer hardware de Apple con 48 GB o más de memoria unificada (por ejemplo, M2/M3/M4 Max o Ultra); en configuraciones de 32 GB o menos no es viable.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Existen variantes de la familia en bf16 (calidad completa) y 4 bits (un cuarto del tamaño) para máquinas con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-8bit | 33,36 B | no disponible | Imagen a HTML/CSS, sin rechazo, MLX 8-bit | Apache 2.0 | Hugging Face (divinetribe) |
| microsoft/AesCode-32B | 32 B (aprox.) | no disponible | Imagen a HTML/CSS | Apache 2.0 | Hugging Face (Microsoft) |
| Qwen/Qwen3-VL-32B-Instruct | 32 B (aprox.) | no disponible | Visión-lenguaje general | no disponible | Hugging Face (Qwen) |
| Claude Opus 4.8 | no disponible | no disponible | Propietario, multimodal | Propietaria | API de Anthropic |

La comparación directa más relevante es con el modelo base sin cuantizar ni abliterar: esta variante sacrifica algo de precisión en la torre de lenguaje y elimina el rechazo, a cambio de reducir el tamaño a la mitad y permitir su ejecución en Macs. Frente a Qwen3-VL-32B-Instruct, el finetune de AesCode mejora sustancialmente la tarea específica de recreación visual (85,89 frente a 61,10 en el benchmark del paper), a costa de especialización.

## Limitaciones y advertencias

- La ablación elimina la dirección de rechazo del modelo; esto puede hacer que genere contenido que el modelo original rechazaría. El usuario es responsable del uso que haga de esa capacidad.
- La cuantización a 8 bits introduce pérdida de precisión en la torre de lenguaje; el autor no publica métricas numéricas que cuantifiquen esa degradación.
- Riesgo de alucinación inherente a los modelos generativos: la cuantización no añade conocimiento ni garantiza la corrección de la salida.
- Idioma: el modelo está etiquetado únicamente para inglés; el rendimiento en castellano no está documentado.
- Longitud de contexto no documentada en la información disponible.
- Formato MLX exclusivo para Apple Silicon; no es desplegable en GPUs NVIDIA ni en servidores x86 convencionales sin conversión.
- Es una publicación de terceros (divinetribe), no oficial de Microsoft ni de Qwen; la calidad del proceso de cuantización y ablación no está avalada por los autores originales.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y del backbone Qwen3-VL.
- El benchmark citado procede del paper del modelo original y no evalúa esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablación de rechazo: https://arxiv.org/abs/2406.11717
- Herramienta Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Repositorio del autor: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
