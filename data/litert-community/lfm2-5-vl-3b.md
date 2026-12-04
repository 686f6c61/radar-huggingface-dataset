# litert-community/LFM2.5-VL-3B

## Resumen

LFM2.5-VL-3B es un modelo de visión-lenguaje (VLM) de 3.000 millones de parámetros desarrollado por Liquid AI, distribuido aquí por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo (on-device) con el runtime de Google LiteRT-LM. El modelo base combina un backbone de texto híbrido (bloques de convolución corta con compuertas y capas de atención con consultas agrupadas) con una torre de visión SigLIP2, lo que lo sitúa en la categoría de modelos pequeños multimodales optimizados para edge.

La relevancia de esta ficha concreta no está en el modelo en sí, sino en el empaquetado: es una conversión del modelo original de LiquidAI a un formato ejecutable en Android, macOS y navegador, con mediciones reales de latencia y throughput en un Galaxy S26 y en un Mac M4 Max. El repositorio incluye además builds corregidos que solucionan un fallo conocido del runtime en el camino de visión.

El modelo resuelve el problema de llevar capacidades de image-text-to-text a hardware sin GPU dedicada, manteniendo un contexto de 128k tokens de vocabulario y un pipeline de visión funcional. Es relevante ahora porque el ecosistema LiteRT-LM acaba de alcanzar la versión 0.20.0 con soporte GPU estable en WebGPU, y porque la familia LFM2.5-VL presenta una idiosincrasia técnica (el pixel-unshuffle en el adaptador de visión) que ha requerido parches específicos en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de texto con 22 bloques de convolución corta con compuertas + 8 capas de atención con consultas agrupadas (GQA); torre de visión SigLIP2 de 27 capas |
| Parametros totales | 3.000 millones (aproximado, según denominación del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int4 (variantes `_int8`, `_int4`, `_int4_fixB`, `_int4_fixB_v0200`) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM); repo de 24,8 GB con múltiples variantes |

## Arquitectura y entrenamiento

El backbone de texto es híbrido: 22 bloques de convolución corta con compuertas (gated short-convolution) combinados con 8 capas de atención con consultas agrupadas, sobre un vocabulario de 128k tokens. Esta mezcla busca reducir el coste de atención en secuencias largas manteniendo capacidad expresiva, un patrón habitual en la familia LFM de Liquid AI. La torre de visión es SigLIP2, con 27 capas según la información disponible.

Un detalle técnico crítico de esta familia es que realiza el pixel-unshuffle 2×2 dentro del adaptador de visión, no en el codificador. El runtime LiteRT-LM asumía lo contrario, lo que provocaba que solo el cuarto superior de la imagen llegara al modelo en las builds con grafos de visión estándar. Este repositorio publica builds reparados (`_fixB`) que reexportan los grafos de visión para que el unshuffle ocurra dentro del codificador, manteniendo intactos los pesos de texto, el tokenizador y los metadatos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e image-text-to-text: descripción de imágenes, respuesta a preguntas visuales y OCR de sujetos dominantes.
- Comprensión de imágenes con preguntas en lenguaje natural mediante adjuntos en el CLI (`--attachment`).
- Capacidad de captioning y preguntas sobre color, según las pruebas documentadas.
- Ejecución en dispositivo: Android (Galaxy S26), macOS (M4 Max con WebGPU) y navegador web.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Descripción automática de imágenes en aplicaciones móviles: el modelo corre en un Galaxy S26 con 20 tok/s de decodificación en GPU, suficiente para generar un caption en pocos segundos sin salir del dispositivo, lo que preserva la privacidad del usuario.
- OCR de sujetos dominantes en capturas de pantalla: útil para extraer texto de interfaces o documentos fotografiados, con la advertencia de que las respuestas posicionales requieren las builds `_fixB`.
- Asistentes de accesibilidad: descripción de escenas o imágenes para usuarios con discapacidad visual, ejecutándose localmente en el teléfono sin conexión.
- Demos interactivas en navegador: el demo web de LiteRT-LM carga la variante int4 de 2,35 GB, lo que permite probar el modelo sin instalación y con retroalimentación inmediata.
- Prototipado de pipelines multimodales en macOS: con `litert-lm` 0.20.0 desde PyPI y `--backend gpu` sobre WebGPU, un desarrollador puede validar flujos de imagen-pregunta-respuesta en un M4 Max antes de portarlos a Android.
- Clasificación y moderación de imágenes en edge: preguntas dirigidas sobre el contenido de una imagen (por ejemplo, presencia de objetos o texto) que se resuelven en el dispositivo con TTFT de 0,33 s en GPU.
- Investigación en eficiencia de VLMs: la arquitectura híbrida y las mediciones de prefill/decode publicadas sirven como referencia para estudiar el equilibrio entre convolución y atención en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay mediciones de rendimiento en dispositivo:

| Plataforma | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT (s) |
|---|---|---|---|---|
| Galaxy S26, LiteRT-LM 0.16.0 | GPU | 20,15–20,23 | 670–744 | 0,33–0,36 |
| Galaxy S26, LiteRT-LM 0.16.0 | CPU | 18,77–19,87 | 228–277 | 0,79–0,95 |

Medición adicional de fidelidad de conversión: un modelo PyTorch convertido con `litert_torch.convert` coincidió con el original hasta 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05). En la prueba de posicionamiento con 16 bandas numeradas, las builds `_fixB` devolvieron las 16 bandas frente a 9 valores incorrectos de las builds estándar; en una captura de pantalla con 10 objetivos, la build reparada puntuó 10/10 frente a 2/10 de la estándar (LiteRT-LM 0.16.0, 2026-08-14).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los ficheros int4 (2,35 GB) e int8 da una orientación del espacio necesario en almacenamiento y memoria.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; las pruebas se hicieron en GPU integrada de Galaxy S26 y en Mac M4 Max vía WebGPU.
- ¿Cabe en GPU de consumo? Sí, por tamaño (3B en int4 ≈ 2,35 GB), aunque las pruebas publicadas se centran en móvil y Mac, no en tarjetas dedicadas.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm` desde PyPI, versión 0.20.0 recomendada para GPU; requiere Python 3.10 o superior), demo web de LiteRT-LM, runtime Android (`com.google.ai.edge.litert:litert`).
- Latencia y throughput: ver tabla de benchmarks; TTFT de 0,33 s en GPU móvil y decodificación de ~20 tok/s.
- Advertencia de descarga: el CLI puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-3B/` y reutilizarlas sin verificar tamaño; si aparece un bus error (exit 138) o el log contiene `too large for file size`, hay que borrar el fichero y reintentar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-3B (este repo) | ~3B | no disponible | `.litertlm` (int4/int8) | lfm-open-license-v1.0 | Hugging Face, demo web, Android |
| LiquidAI/LFM2.5-VL-3B | ~3B | no disponible | safetensors (original) | lfm-open-license-v1.0 | Hugging Face |
| Otros VLM pequeños de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (por ejemplo, otros VLM de ~3B para edge) no está disponible en la información proporcionada. La diferencia principal de este repositorio frente al modelo original es el formato y las optimizaciones para LiteRT-LM, no la arquitectura.

## Limitaciones y advertencias

- Fallo posicional en builds estándar: con los grafos de visión de serie, solo el cuarto superior de la imagen llega al modelo; las preguntas de localización, conteo, enumeración o "cuál está abajo" pueden devolver respuestas incorrectas sin error. Usar las builds `_fixB` o `_fixB_v0200` para estos casos.
- Compatibilidad de versiones: los ficheros `_v0200` requieren LiteRT-LM 0.20.0 en GPU; con 0.19.2 producen texto corrupto sin error y con código de salida 0.
- Los ficheros `_v0200` no se han probado en teléfono, solo en Mac M4 Max.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es un riesgo inherente a modelos de 3B.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- Licencia: lfm-open-license-v1.0 (etiquetada "other"); es necesario revisar el texto de la licencia antes de uso comercial, ya que no es una licencia open source estándar.
- Contexto máximo: no documentado, lo que impide planificar cargas de trabajo de contexto largo con garantías.
- El demo web descarga una versión anterior del fichero int4; si falla con "Failed to modify graph with delegate", hay que cambiar Vision a CPU en Experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-3B
- Issue del fallo de visión: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Tarjeta de medición edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-vl-3b-int8/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Script de reexportación de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de repack de visión: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
