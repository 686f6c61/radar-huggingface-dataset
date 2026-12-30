# CerebralCoding/Inkling-2-Mini-Refract-HINT8

## Resumen

Inkling-2-Mini-Refract-HINT8 es un checkpoint cuantizado y empaquetado por CerebralCoding a partir de thinkingmachines/Inkling-2-Mini (26,4 B de parámetros totales, 3,4 B activos en arquitectura MoE con 128 expertos y top-8) y del drafter incoai/Inkling-2-Mini-DFlash2. El artefacto es un único fichero binario `RFRT v1` de 17,28 GiB que conserva sin recuantizar los pesos nativos de los expertos MoE (NVFP4 E2M1 en las capas 0-19 y MXFP8 FP8_E4M3 en las 20-23) y convierte a HINT8-PC las proyecciones densas en BF16, el `lm_head`, la torre de visión de 23 capas y los drafters.

El modelo resuelve la inferencia multimodal (texto e imagen) con contexto de hasta 1.048.576 tokens sobre Apple Silicon mediante Refract, un motor en Zig + Metal 4 sin dependencias de Python, MLX, PyTorch ni llama.cpp. Incluye decodificación especulativa con dos drafters embebidos (DFlash-2 de 5 capas y DSpark de 3 capas, ambos con `block_size=8`) y troceado de imagen nativo de 40 px con caché de prefijo en los límites de bloque de imagen.

Es relevante porque demuestra un paradigma de cuantización híbrida que evita la pérdida por recuantización de los expertos ya entrenados en formatos de baja precisión, y porque expone una superficie de servicio compatible con OpenAI y Anthropic. No obstante, es una prepublicación experimental (Refract 0.6.0-experimental), no lista para producción, sin afiliación con Thinking Machines Lab ni con Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo en bucle (`inkling2-loop`): 24 capas físicas (20 SWA-1024 locales + 4 globales), bucle 6..18 x 3 = 48 visitas de capa |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B (MoE con 128 expertos enrutados, top-8, `ff = 1152`) |
| Longitud de contexto | 1.048.576 tokens (`max_context = 1,048,576`) |
| Tipos de cuantizacion | HINT8-PC (int8 rotado con Walsh-Hadamard de 256 puntos, per-channel) en proyecciones densas, `lm_head`, torre de visión y drafters; embeddings en Affine-U8-G64; expertos MoE en NVFP4 (E2M1 + escalas FP8_E4M3 por bloque de 16, 20 capas) y MXFP8 (FP8_E4M3 + escalas UE8M0 por bloque de 32, 4 capas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RFRT v1 (fichero binario único, alineación de 256 bytes, `mmap` zero-copy); no safetensors ni GGUF |

Otras dimensiones del modelo base: `hidden_size = 2304`, 24 cabezas Q y 8 cabezas KV (`head_dim = 128`), vocabulario de 200.058 tokens (201.024 con padding).

## Arquitectura y entrenamiento

La arquitectura del modelo base Inkling-2-Mini es un transformer MoE con mecanismo de bucle: 24 capas físicas de las cuales 20 son de atención local con ventana deslizante de 1024 tokens y 4 son globales, y un núcleo de capas 6..18 que se recorre tres veces, resultando en 48 visitas de capa efectivas. El componente MoE tiene 128 expertos enrutados con activación top-8 y dimensión de feed-forward de 1152, con 26,4 B de parámetros totales y 3,4 B activos. El modelo acepta texto e imagen como entrada y soporta un contexto máximo de 1.048.576 tokens.

Sobre los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no hay información en la documentación disponible. El repositorio es una cuantización y repackaging, no un entrenamiento nuevo: conserva los bytes nativos de los expertos en NVFP4 (9,49 GiB en 20 capas) y MXFP8 (4,98 GiB más 121,5 MiB de escalas UE8M0 en 4 capas) sin recuantización, y convierte a HINT8-PC las proyecciones densas en BF16, el `lm_head`, la torre de visión (140 lineales en 23 capas) y los pesos de los drafters. Los embeddings se almacenan en Affine-U8-G64 (441,70 MiB, frente al equivalente en BF16).

Las innovaciones destacables del empaquetado son la cuantización híbrida por tipo de tensor (que respeta el formato de entrenamiento de cada bloque), los kernels NAX W8A8 con Dual-FP16 `hi+lo` para Apple M5 (`MTLGPUFamilyApple10`), la decodificación especulativa con dos drafters embebidos (DFlash-2, 5 capas con codebooks INT8, y DSpark, 3 capas con `markov_rank=256`) y el troceado de visión nativo de 40 px con checkpoints ShortConv en los límites de bloque de imagen.

## Capacidades

- Generación de texto y razonamiento conversacional multirrondo, con separación nativa del razonamiento mediante etiquetas think y control de esfuerzo (`none | minimal | low | medium | high | xhigh | max`).
- Entrada de imagen en texto e imagen (pipeline `image-text-to-text`): torre de visión de 23 capas, hasta 4.096 tokens visuales y 2560x2560, con troceado nativo de 40 px manteniendo el ratio de aspecto y relleno cero en borde derecho e inferior.
- Tool calling estructurado y function calling mediante la etiqueta `<|content_invoke_tool_json|>`.
- Decodificación especulativa integrada: DFlash-2 con SuffixDecoding en modo automático o cascada, y DSpark bajo demanda; DSpark se omite automáticamente cuando DFlash-2 está activo.
- Caché de prefijo híbrida KV + ShortConv con múltiples slots, y caché específica en los límites de bloque de imagen (98,6 % en preguntas repetidas sobre la misma imagen, 24,6 ms).
- Descodificación en lote continuo con tamaño de lote `B = 1..8`.
- Superficie de servicio compatible con OpenAI y Anthropic: `/v1/chat/completions`, `/v1/responses`, `/v1/messages` y streaming SSE.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno sobre documentación e imágenes con hasta 1.048.576 tokens de contexto, lo que permite mantener el historial completo sin truncar; el streaming SSE y la separación de razonamiento facilitan respuestas progresivas.
- Análisis de documentos e imágenes en local: con troceado nativo a ratio de aspecto y 4.096 tokens visuales, puede procesar capturas, diagramas y páginas de hasta 2560x2560 en equipos Apple Silicon sin salida a la nube.
- Asistente de código con tool calling: la etiqueta `<|content_invoke_tool_json|>` permite invocar funciones y comandos desde el propio modelo, integrándose en flujos de desarrollo locales en macOS.
- Agentes de múltiples pasos: la combinación de contexto de 1M tokens, tool calling y caché de prefijo multicapa reduce el coste de reutilizar el mismo contexto entre pasos del agente.
- Servidor self-hosted compatible con OpenAI y Anthropic: los endpoints `/v1/chat/completions`, `/v1/responses` y `/v1/messages` permiten sustituir clientes existentes sin cambios de integración.
- Preguntas repetidas sobre una misma imagen: la caché de prefijo en límites de bloque de imagen reutiliza el 98,6 % del cómputo visual, útil en interfaces de chat donde el usuario consulta varias veces la misma captura.
- Inferencia en lote moderado en estación de trabajo: descodificación continua con `B = 1..8` sobre un único checkpoint de 17,28 GiB sirve varios usuarios concurrentes en un solo Mac con M5 Max.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos que aparecen en la documentación son de arranque y latencia operativa, no de calidad:

| Medida | Valor |
|---|---|
| Arranque en frío hasta listo (Apple M5 Max) | 1,61 s |
| Tamaño del checkpoint | 17,28 GiB (18.553.590.048 bytes) |
| Reserva GPU en reposo | 17,76 GiB |
| Huella física sucia tras cargas de texto + visión | 2,4 GiB |
| TTFT en frío para imagen 1024x1024 | 226 ms |
| Reutilización de caché en pregunta repetida de imagen | 24,6 ms / 98,6 % en caché |

## Requisitos de hardware

- VRAM/residencia: 17,28 GiB en `mmap` de solo lectura; 17,76 GiB de asignación GPU en reposo y 2,4 GiB de huella física sucia tras turnos de texto y visión. Con DFlash-2 activo en modo automático se ahorran unos 360 MiB de residencia y unos 225 ms de arranque al omitir DSpark.
- GPU recomendadas: Apple Silicon con Metal 4 y kernels NAX, en concreto Apple M5 (`MTLGPUFamilyApple10`); las mediciones documentadas se hicieron en Apple M5 Max. No hay soporte documentado para NVIDIA (A100, H100) ni RTX 4090, dado que el motor especifica Metal 4 y macOS 26.0+ arm64.
- Cabe en GPU de consumo: sí, en configuraciones Apple Silicon con al menos ~18 GiB de memoria unificada; en tarjetas NVIDIA de consumo, no disponible con Refract.
- Opciones de despliegue: exclusivamente el motor Refract (Zig + Metal 4) con el formato `RFRT v1`; no es compatible con vLLM, Ollama, TGI ni llama.cpp, ya que no hay pesos en safetensors ni GGUF.
- Latencia y throughput: latencia de TTFT de 226 ms en frío para 1024x1024 y 24,6 ms en caché para preguntas repetidas; arranque en frío de 1,61 s. Throughput de generación: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada: al ser una cuantización empaquetada para un motor propio (Refract), no hay datos de rendimiento frente a alternativas de cuantización (GGUF, MLX, AWQ) ni frente a pesos base en safetensors. Se puede comparar únicamente frente a sus propios antecedentes de origen:

| Modelo | Formato y cuantizacion | Tamano | Contexto | Licencia |
|---|---|---|---|---|
| CerebralCoding/Inkling-2-Mini-Refract-HINT8 | RFRT v1, híbrido NVFP4 + MXFP8 + HINT8-PC | 17,28 GiB en disco | 1.048.576 | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini | Pesos oficiales (formato no disponible en la info) | no disponible | 1.048.576 | Apache 2.0 |
| incoai/Inkling-2-Mini-DFlash2 | Drafter de bloques cuantizado a HINT8-PC en este paquete | no disponible | no disponible | no disponible |

No hay datos comparativos de rendimiento ni de latencia entre estas tres variantes.

## Limitaciones y advertencias

- Software experimental: Refract y el formato `RFRT v1` están en fase `0.6.0-experimental`, no listos para producción; los formatos binarios, las banderas de línea de comandos y las API de servicio pueden cambiar antes de la versión 1.0.
- Restricción de plataforma: requiere Apple Silicon con Metal 4 y macOS 26.0+ arm64; no se ha documentado soporte para Linux, Windows ni GPUs NVIDIA. Esto excluye su uso en la mayoría de clústeres de entrenamiento e inferencia convencionales.
- Licencia: Apache 2.0 permite uso comercial, pero el paquete es una reempaquetación comunitaria sin afiliación ni respaldo de Thinking Machines Lab, Inc. ni de Apple.
- Riesgo de alucinación y sesgos: no hay información sobre evaluaciones de sesgo, tasas de alucinación ni benchmarks de calidad en la documentación disponible; no pueden cuantificarse.
- Idiomas: no disponibles en la documentación; la cobertura multilingüe no está verificada.
- Cuantización: las proyecciones densas, el `lm_head`, la torre de visión y los drafters pasan a int8, lo que introduce una pérdida de precisión no medida frente al modelo base en BF16; los expertos MoE sí conservan sus bytes nativos.
- Estado del repositorio: 0 descargas y 0 favoritos en el momento de los datos, sin validación externa conocida de su funcionamiento más allá de las mediciones del propio autor.
- Entrenamiento: se desconoce la composición del dataset original (tokens, filtrado, RLHF/DPO), por lo que no se pueden evaluar riesgos de contaminación o sesgo del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CerebralCoding/Inkling-2-Mini-Refract-HINT8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash-2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor Refract: https://github.com/CerebralCoding/refract
- Paper, blog o demo adicionales: no disponible
