# mlboydaisuke/Youtu-LLM-2B-CoreAI

## Resumen

Youtu-LLM-2B-CoreAI es la conversión a Apple Core AI (el runtime de ML on-device de iOS 27 y macOS 27, sucesor de Core ML) del modelo Youtu-LLM-2B de Tencent, realizada por el usuario mlboydaisuke dentro del proyecto Core AI Model Zoo. El modelo original es un decoder denso de 1,96B parámetros con arquitectura Multi-head Latent Attention (MLA) al estilo DeepSeek-V2/V3, 32 capas, ventana de contexto de 128K, modo de razonamiento (etiquetas think) y capacidad nativa de uso de herramientas y agentes.

La relevancia de esta conversión es que se trata del primer modelo MLA que corre en un iPhone dentro del zoo de Core AI y el primer MLA denso del mismo (el otro MLA del zoo, GLM-4.7-Flash, es un MoE de 30B solo para Mac). El bundle int8 reproduce byte a byte la salida del oráculo fp32 de Hugging Face (16/16 en top-1) tanto en un M4 Max como en un iPhone 17 Pro, con una caché KV comprimida (latente de 512 + clave RoPE de 64 por token) que reduce drásticamente el consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso con Multi-head Latent Attention (MLA, estilo DeepSeek-V2/V3), RoPE intercalado con theta=1,6e6, FFN SwiGLU denso (dimensión 6144), cabeza con pesos compartidos (weight-tied) |
| Parametros totales | 1,96B (modelo base Youtu-LLM-2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | int8 por bloque de 32 (cuerpo y cabeza) en el bundle de decodificación; el modelo base admite otras cuantizaciones (no detalladas en la información disponible) |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el tokenizador es el de Llama-3) |
| Licencia | youtu-llm (licencia de Tencent; la conversión a Core AI no añade restricciones) |
| Formato de pesos | `.aimodel` (LanguageBundle de Apple Core AI) con `metadata.json` y tokenizador; bundle de decodificación de ~2,2 GB; repositorio total de 9,1 GB |

## Arquitectura y entrenamiento

Youtu-LLM-2B es un decoder denso con MLA: 32 capas, `kv_lora_rank` 512, `q_lora_rank` 1536, `qk_nope` 128 más `qk_rope` desacoplado de 64 (head_dim 192), `v_head_dim` 128, RoPE intercalado con theta=1,6e6, FFN SwiGLU denso de 6144 y cabeza con pesos compartidos. La conversión a Core AI implementa una caché de decodificación que almacena solo el latente comprimido ([512] + [64] de clave RoPE por token, en dos mitades de [288]) en lugar de K/V completas por cabeza, y pliega la proyección ascendente de KV en el lift de query y la lectura de value. Sobre esa caché opera un kernel Metal de flash-decode MLA absorbido, ejecutado mediante el motor GPU `coreai-pipelined` de Apple con un grafo de exportación solo-decodificación sin bucles (encode asíncrono, argmax en GPU, crecimiento de KV on-device).

No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada. La conversión se exportó con `coreai-torch` (`coreai.llm.export`) y se reexportó con `coreai-core 1.0.0b2` para el toolchain beta 3 de OS 27 (los bundles b1 fallan al cargar en esa versión por un error de IR versionado); el árbol b1 original se conserva.

## Capacidades

- Generación de texto en modo conversacional con plantilla de chat `<|begin_of_text|><|User|>…<|Assistant|>`.
- Modo de razonamiento ("thinking") mediante etiquetas think: el razonamiento llega como eventos `.thinking` y la respuesta final en `reply.content`.
- Uso nativo de herramientas (tool calling) y capacidad agéntica, según la model card.
- Razonamiento multi-paso y agentes.
- Contexto largo de hasta 128K tokens.
- Inferencia completamente on-device en GPU o Neural Engine de Apple (iOS 27 / macOS 27).
- Ejecución determinista y numéricamente exacta respecto al oráculo fp32 de Hugging Face (16/16 top-1 en Mac e iPhone).

## Casos de uso

- Asistente conversacional offline en iOS: con CoreAIKit, `ChatSession(catalog: "youtu-llm-2b")` descarga el bundle una vez y ejecuta el chat íntegramente en el dispositivo, sin red, con razonamiento visible como eventos `.thinking`. Adecuado por su tamaño de 2B y su caché KV comprimida.
- Agente local con uso de herramientas: el soporte nativo de tool calling y razonamiento multi-paso permite construir asistentes que consultan APIs locales o datos del dispositivo en un iPhone 17 Pro a ~19-24 tok/s.
- Procesamiento de documentos largos en el dispositivo: la ventana de 128K tokens permite resumir o extraer información de contratos, informes o historiales extensos sin enviar datos a la nube.
- Automatización de flujos de trabajo en macOS: el bundle corre en el motor GPU `coreai-pipelined` de un M4 Max a 102,8 tok/s en decodificación, lo que lo hace apto para tareas interactivas de escritorio (redacción, reescritura, clasificación de correo).
- Prototipado de aplicaciones Swift con CoreAIKit: el paquete SPM y el runner `chat-cli` permiten integrar un LLM en una app iOS/macOS con una línea de código; útil para demos y validación de producto.
- Investigación sobre MLA en hardware Apple: el repositorio incluye las notas de ingeniería y el código de exportación (`export_youtu_decode_pipelined.py`, `youtu.py`, `youtu_absorbed.py`), lo que sirve como referencia para portar otros modelos MLA a Core AI.
- Evaluación de cuantización int8 en dispositivo: el bundle int8 por bloque de 32 sirve para medir fidelidad numérica frente al oráculo fp32 en hardware real (Mac e iPhone).

## Benchmarks y rendimiento

| Superficie (bundle int8) | Prefill (S=1) | Decode | Numerica |
|---|---:|---:|---|
| M4 Max (release `llm-runner`, greedy) | 95,9 | 102,8 tok/s | 16/16 top-1 = oraculo HF fp32 |
| iPhone 17 Pro (PipelinedBench p=128 g=256; en app en caliente ~24) | 20,5 | ~19 tok/s | 16/16, dispositivo = Mac = HF |
| iPhone 17 Pro (DeviceMark, bundle int8) | no disponible | 23,3 tok/s | no disponible |

La model card indica además que el modelo Core AI es token-exacto respecto a la referencia fp32 de Hugging Face (formas naive y absorbida, coseno de prefill 1,000002, 0 flips en greedy) y que el bundle int8 reproduce el oráculo byte a byte, 16/16, en Mac y en iPhone 17 Pro. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Bundle de decodificación int8: ~2,2 GB; el repositorio completo ocupa 9,1 GB.
- Los bundles de 2B (≥2 GB) requieren el entitlement `com.apple.developer.kernel.increased-memory-limit` en la app anfitriona.
- Hardware verificado: iPhone 17 Pro (~19-24 tok/s en decodificación) y Mac con M4 Max (102,8 tok/s).
- No cabe en GPU consumer NVIDIA: el formato `.aimodel` solo se ejecuta en el runtime Core AI de Apple (GPU o Neural Engine de iOS 27 / macOS 27).
- Despliegue: CoreAIKit (SPM), runner `chat-cli`, app CoreAIChat del zoo; el contrato del motor exige `COREAI_CHUNK_THRESHOLD=1` antes de crear el motor (el prefill se ejecuta como pasos S=1 en pipeline) y no llamar a `engine.warmup()` (calienta longitud de query 256); un generate de 1 token tras la carga actúa como warmup.
- Latencia y throughput: ver tabla de benchmarks (prefill 95,9 en M4 Max y 20,5 en iPhone 17 Pro con S=1; decodificación 102,8 y ~19 tok/s respectivamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Youtu-LLM-2B-CoreAI | 1,96B | 128K | MLA densa, formato `.aimodel` | youtu-llm | Hugging Face (Core AI Model Zoo) |
| Youtu-LLM-2B (Tencent) | 1,96B | 128K | MLA densa, pesos HF | youtu-llm | Hugging Face |
| GLM-4.7-Flash (Core AI) | 30B MoE | no disponible | MLA MoE, solo Mac | no disponible | Core AI Model Zoo |
| Qwen3-8B (Core AI, 4-bit) | 8B | no disponible | Transformer denso | no disponible | 94 tok/s en M4 Max GPU según la model card |

El punto diferencial de Youtu-LLM-2B-CoreAI frente a los otros modelos del zoo es ser el único MLA que corre en iPhone y el único MLA denso; GLM-4.7-Flash es un MoE de 30B restringido a Mac y Qwen3-8B es un transformer convencional de mayor tamaño.

## Limitaciones y advertencias

- La licencia youtu-llm de Tencent establece explícitamente que Youtu-LLM no está destinado a su uso dentro de la Unión Europea; esto afecta a cualquier despliegue en la UE.
- La licencia permite uso comercial y redistribución de derivados con atribución, pero es una licencia "other" no estándar: conviene revisar el texto completo antes de producción.
- Riesgo de alucinación no cuantificado en la información disponible; el modo de razonamiento (etiquetas think) puede aumentar la latencia y el consumo de tokens.
- El bundle solo funciona en iOS 27 / macOS 27 con el toolchain Core AI correspondiente; los bundles b1 fallan en beta 3 y hay que usar los b2.
- Requiere el entitlement de límite de memoria incrementado en la app anfitriona para bundles de 2B o más.
- El contrato del motor impone restricciones de uso (umbral de chunk a 1, no llamar a warmup, plantilla de chat específica); ignorarlas degrada el rendimiento o rompe la inferencia.
- Idiomas soportados no documentados; el tokenizador Llama-3 sugiere cobertura multilingüe, pero no hay confirmación en la model card.
- Sesgos conocidos no documentados en la información disponible.
- El repositorio tiene 91 descargas y 1 like: es una conversión de nicho con validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Youtu-LLM-2B-CoreAI
- Modelo base: https://huggingface.co/tencent/Youtu-LLM-2B
- Licencia: https://huggingface.co/tencent/Youtu-LLM-2B/blob/main/LICENSE.txt
- Core AI Model Zoo: https://github.com/john-rocky/coreai-model-zoo
- CoreAIKit: https://github.com/john-rocky/coreai-kit
- ChatDemo: https://github.com/john-rocky/coreai-kit/tree/main/Examples/ChatDemo
- App CoreAIChat: https://github.com/john-rocky/coreai-model-zoo/tree/main/apps/CoreAIChat
- DeviceMark: https://devicemark.github.io/
- Datos de DeviceMark: https://huggingface.co/datasets/devicemark/results
- Bench Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Colección Core AI Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ai-model-zoo-6a7ff330f753e8dcae04671a
- Peticiones de modelos on-device: https://github.com/john-rocky/on-device-requests
