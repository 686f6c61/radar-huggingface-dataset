# mlboydaisuke/MiniCPM-V-4.7-1B-CoreAI

## Resumen

MiniCPM-V-4.7-1B-CoreAI es una conversión del modelo visión-lenguaje MiniCPM-V-4.7-1B de OpenBMB al formato Core AI de Apple, realizada por el usuario mlboydaisuke. El paquete separa el modelo en dos grafos `.aimodel`: una torre de visión SigLIP-type de 27 capas y un decodificador de texto híbrido Qwen3.5 de 24 capas (18 Gated DeltaNet y 6 de atención completa), con 1.024 dimensiones ocultas y un vocabulario de 248.094 tokens. El objetivo es ejecutar inferencia de imagen-texto completamente en dispositivo en iPhone y macOS mediante el motor GPU con pipeline de Core AI.

La relevancia de esta ficha radica en que demuestra la viabilidad de llevar un VLM de ~1.000 millones de parámetros a hardware de consumo Apple con cuantización int8 y un rendimiento medido de 98,0 tokens por segundo en un iPhone 18 Pro con iOS 27.2. Frente a la versión original en transformers, el port introduce cambios técnicos sustanciales: posiciones canvas M-RoPE con tres planos (T, H, W), cabeza `lm_head` desligada del embedding y soporte de plantilla de chat con interruptor `enable_thinking` (desactivado en este port). La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: torre SigLIP-type (27 capas, ancho 1152, patch 14) + decodificador híbrido Qwen3.5 (24 capas: 18 Gated DeltaNet + 6 full attention) |
| Parametros totales | ~1.000 millones (modelo base MiniCPM-V-4.7-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (decodificador); el repositorio ocupa 3,0 GB en total |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.aimodel` (Core AI), empaquetado en tres carpetas bajo `gpu-pipelined/` |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7-1B combina una torre de visión SigLIP-type de 27 capas (ancho 1152, patch 14) con un merger de atención de ventana tras la capa 6 y un MLP de downsample 2×2, que produce 64 tokens para una imagen de 448×448. El decodificador de texto es un Qwen3.5 híbrido de 24 capas: 18 capas Gated DeltaNet y 6 capas de atención completa, con dimensión oculta 1024 y vocabulario de 248.094 tokens. La cabeza `lm_head.weight` está desligada del embedding (tensor propio de 248.094×1.024, ~0,51 GB en bf16 del checkpoint), con una diferencia máxima de 4,9e-4 respecto al embedding.

El port a Core AI introduce tres cambios respecto a MiniCPM-V-4.6: posiciones canvas M-RoPE con tres planos intercalados (T, H, W, secciones [11, 11, 10]), que el decodificador deriva dentro del grafo; cabeza desligada conservada del checkpoint; y una plantilla de chat con interruptor `enable_thinking`, que este port ejecuta desactivado. La conversión se realizó con coreai-torch 0.4.1 y coreai-core 1.0.0b2 desde el repositorio coreai-model-zoo. No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO).

## Capacidades

- Generación de texto a partir de imagen y pregunta (image-text-to-text).
- Comprensión de imágenes: descripción, respuesta a preguntas visuales, extracción de información de la imagen.
- Conversaciones multi-turno sobre la misma imagen manteniendo la sesión (`LanguageModelSession`).
- Soporte de plantilla de chat con interruptor `enable_thinking` (desactivado en este port).
- Capacidades multilingües limitadas a inglés y chino.
- Ejecución completamente en dispositivo (on-device) en iPhone y macOS.
- No se documenta soporte de tool calling, function calling, agentes ni visión de vídeo en la información disponible.

## Casos de uso

- Asistente visual en iPhone: el modelo puede responder preguntas sobre fotos tomadas con la cámara o seleccionadas del carrete, con inferencia local a 98 tokens/s en iPhone 18 Pro y sin enviar imágenes a la nube.
- Accesibilidad: descripción de imágenes para usuarios con discapacidad visual, ejecutada en el propio dispositivo para preservar la privacidad del contenido fotográfico.
- Clasificación y etiquetado de imágenes en macOS: uso desde CLI (`vlchat-cli`) para procesar lotes de imágenes con prompts específicos en pipelines de organización de archivos.
- Extracción de información de documentos fotografiados: lectura de texto y datos estructurados en capturas o fotos, aprovechando el soporte de inglés y chino.
- Prototipado de aplicaciones VLM en Apple: integración mediante CoreAIKit 0.8.0 y `KitVisionModel` en apps Swift con `LanguageModelSession`, útil para validar flujos de visión antes de escalar a modelos mayores.
- Demos interactivas de conversación multi-turno sobre una imagen: mantener la sesión y llamar a `respond(to:)` por turno para preguntas encadenadas sobre el mismo contenido visual.
- Automatización headless en macOS: ejecución desde agentes o scripts mediante `vlchat-cli` para tareas de descripción y QA visual sin interfaz gráfica.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput de decodificación (int8) | 98,0 tokens/s | iPhone 18 Pro, iOS 27.2, medido 2026-10-13 |
| Tamano de descarga del modelo | ~1.942 MB | Mac y iPhone |
| Tamano del repositorio | 3,0 GB | Hugging Face |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el modelo ocupa ~1.942 MB en descarga; el repositorio completo pesa 3,0 GB. La cuantización int8 del decodificador reduce el consumo respecto al checkpoint bf16.
- GPU recomendadas: hardware Apple con soporte Core AI; el rendimiento medido corresponde a un iPhone 18 Pro (iOS 27.2). En macOS se ejecuta mediante CoreAIKit.
- Cabe en hardware de consumo: sí, en iPhone y Mac Apple; no se documenta soporte para GPU NVIDIA ni otros aceleradores.
- Opciones de despliegue: CoreAIKit 0.8.0 (SPM), ejemplo VLChat (GUI + CLI `vlchat-cli`), Xcode build 27A266a. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 98,0 tokens/s en iPhone 18 Pro; en Debug la ejecución es ~3× más lenta por el trabajo de host por token.
- Entitlement iOS requerido: `com.apple.developer.kernel.increased-memory-limit`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-CoreAI (este) | ~1B | no disponible | 98,0 tok/s en iPhone 18 Pro (int8) | apache-2.0 | Core AI / Apple on-device |
| MiniCPM-V-4.7-1B (openbmb) | ~1B | no disponible | no disponible | apache-2.0 | Hugging Face, transformers |
| MiniCPM-V-4.6 (coreai-model-zoo) | no disponible | no disponible | no disponible | no disponible | Core AI, familia anterior |

El modelo base openbmb/MiniCPM-V-4.7-1B es la alternativa directa en formato transformers; comparte arquitectura y licencia, pero no está optimizado para Core AI. MiniCPM-V-4.6 es el predecesor en el mismo catálogo Core AI, con posiciones 1-D en lugar de canvas M-RoPE.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: presente como en cualquier VLM de ~1B parámetros; no se han publicado evaluaciones de fidelidad visual.
- Limitaciones de idioma: solo inglés y chino; no se documenta soporte de castellano.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el modelo base también es Apache-2.0.
- Caveat de producción: el port ejecuta con `enable_thinking` desactivado; si se requiere modo de razonamiento, no está habilitado en este bundle.
- Caveat de plataforma: dependencia de Core AI y CoreAIKit 0.8.0 con Xcode build 27A266a; no hay soporte documentado fuera del ecosistema Apple.
- Caveat de medición: el throughput de 98,0 tokens/s se midió en Release; en Debug es ~3× más lento.
- La cabeza `lm_head` desligada debe conservarse del checkpoint: usar el embedding como cabeza altera los logits hasta 0,196 y reordena el top-5 en 2 de 48 posiciones.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM-V-4.7-1B-CoreAI
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B/tree/984a89aafcd5160164f4f0d04b4be0f4eec03cb8
- Repositorio de conversión: https://github.com/john-rocky/coreai-model-zoo/tree/main/conversion/minicpmv47
- Medición de rendimiento: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/minicpm-v-4.7-1b/gate-minicpm-v-4.7-1b-iphone.json
- CoreAIKit: https://github.com/john-rocky/coreai-kit
- Ejemplo VLChat: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/VLChat
- QuickStart: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/VLChat/Sources/QuickStart.swift
- Modelo predecesor MiniCPM-V-4.6: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/minicpm-v-4.6/README.md
