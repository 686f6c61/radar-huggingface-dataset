# mlboydaisuke/MiniCPM5-2B-CoreAI

## Resumen

MiniCPM5-2B-CoreAI es una conversión a Apple Core AI (`.aimodel`) del modelo openbmb/MiniCPM5-2B, un LLM de 2.500 millones de parámetros desarrollado por OpenBMB para ejecución en dispositivo. La conversión, publicada por el usuario mlboydaisuke, permite ejecutar el modelo íntegramente en iPhone y en Macs con Apple Silicon, aprovechando la GPU o el Neural Engine mediante el runtime Core AI de Apple (iOS 27 / macOS 27), sucesor de Core ML.

El modelo base destaca por combinar razonamiento híbrido Think / No-Think, tool calling nativo y una ventana de contexto de 128.000 tokens en un tamaño de 2B, con resultados que OpenBMB presenta como estado del arte en la categoría 2B open source. La conversión incluye dos variantes: un bundle de 6 bits con paletización k-means (grupo 8) compilado AOT para Neural Engine en dispositivos iPhone 17, y una exportación estática portable para compilar en otros chips.

Su relevancia radica en que demuestra que un modelo de razonamiento con contexto largo y soporte de herramientas puede ejecutarse de forma privada y sin conexión en hardware de consumo de Apple, algo que hasta ahora requería modelos más pequeños y con menos capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 2,5B (modelo base MiniCPM5-2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | int8 block-32 (bundle principal); 6-bit k-means palettization grupo 8 con embeddings int8 (bundle Neural Engine); 4-bit grupo 32 (bundle anterior, descartado por divergencias) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (bundles Core AI); exportación estática portable en `ios-static/` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer y su tamaño de 2,5B parámetros, descrito por OpenBMB como el hermano de 42 capas del modelo de 1B. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable está en la conversión: el modelo se exporta con `coreai-torch` (`coreai.llm.export`) a bundles `.aimodel` que se ejecutan en GPU o Neural Engine. El bundle para Neural Engine usa paletización k-means de 6 bits con grupo 8, grafos estáticos (`prompt_opt`/`extend`) para contextos de 256 a 4.096 tokens y queries de 8, 16 y 64, compilado AOT con `coreai-build compile --platform iOS --preferred-compute neural-engine --architecture h18p` (31/31 regiones ANE, 2,5 GB). El autor documenta que el bundle de 4 bits anterior divergía de fp32 en el primer token de una respuesta libre de 109 tokens, mientras que el de 6 bits coincide token a token con fp32 en el mismo dispositivo.

## Capacidades

- Generación de texto con razonamiento híbrido Think / No-Think (modo de pensamiento activable o desactivable).
- Tool calling y function calling nativo.
- Razonamiento multi-paso y soporte para agentes.
- Generación de código: LiveCodeBench v6 de 69,1 según la model card de OpenBMB.
- Matemáticas: AIME 2026 de 86,5 según la model card de OpenBMB.
- Resolución de tareas de ingeniería de software: SWE-bench Verified de 46,4 según la model card de OpenBMB.
- Contexto largo de hasta 128K tokens para conversaciones multi-turno y documentos extensos.
- Ejecución completamente en dispositivo, sin conexión a red.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de chat offline en iPhone: el modelo se integra mediante CoreAIKit y un `ChatSession` que mantiene el historial entre turnos; al ejecutarse en el Neural Engine con grafos estáticos, ofrece respuestas privadas sin enviar datos a la nube.
- Resumen de documentos largos en el dispositivo: con 128K tokens de contexto, puede procesar informes, contratos o artículos extensos localmente; la API `CoreAI.summarize(text, options: .model("minicpm5-2b"))` permite invocarlo en una línea.
- Agentes locales con tool calling: el soporte nativo de function calling y razonamiento multi-paso permite construir agentes que consulten APIs locales o ejecuten acciones en el dispositivo mediante el runner `chat-cli` en macOS.
- Asistencia de programación sin conexión: con LiveCodeBench v6 de 69,1 y SWE-bench Verified de 46,4, es adecuado para autocompletado, explicación de código y corrección de errores en entornos sin red, como vuelos o zonas sin cobertura.
- Automatización de tareas en macOS: el CLI headless (`swift run -c release chat-cli --model minicpm5-2b --prompt ...`) permite integrar el modelo en scripts y pipelines de procesamiento de texto por lotes.
- Prototipado de aplicaciones iOS con IA generativa: la checklist de integración (SPM con CoreAIKit 0.8.0, entitlement de memoria ampliada en iPhone) facilita incorporar un LLM de razonamiento a apps nativas sin infraestructura de servidor.
- Resolución de problemas matemáticos y de razonamiento en entornos educativos: el modo Think permite obtener cadenas de razonamiento detalladas para tutoría offline en dispositivos de estudiantes.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los reportados por OpenBMB en la model card del modelo base:

| Benchmark | Resultado (MiniCPM5-2B) |
|---|---|
| LiveCodeBench v6 | 69,1 |
| AIME 2026 | 86,5 |
| BFCL v4 | 66,6 |
| SWE-bench Verified | 46,4 |

No se han publicado resultados de benchmarks específicos de la conversión Core AI en la información disponible. Como referencia de rendimiento del runtime, la model card cita que Qwen3-8B en 4 bits decodifica a 94 tok/s en GPU de M4 Max con Core AI, frente a 90 tok/s con MLX bajo el mismo protocolo; no hay cifras de throughput para MiniCPM5-2B-CoreAI.

## Requisitos de hardware

- VRAM/memoria: el bundle Neural Engine ocupa 2,5 GB; la primera ejecución descarga aproximadamente 2.685 MB tanto en Mac como en iPhone.
- El bundle de 2,7 GB en frío supera el límite jetsam por defecto de iPhone, por lo que la app necesita el entitlement `com.apple.developer.kernel.increased-memory-limit`.
- GPU recomendadas: GPU de Apple Silicon (M4 Max citado como referencia del runtime) o Neural Engine de dispositivos clase iPhone 17 (arquitectura h18p).
- Cabe en hardware de consumo: sí, en iPhone 17 y Macs con Apple Silicon; no se mencionan requisitos para GPU NVIDIA.
- Opciones de despliegue: runtime Core AI de Apple (iOS 27 / macOS 27), CoreAIKit 0.8.0 vía Swift Package Manager, ChatDemo (GUI y CLI) y `EngineFactory` → `StaticShapeEngine` de Apple.
- Latencia y throughput: no disponibles para este modelo concreto; se recomienda medir en Release, ya que Debug es aproximadamente 3 veces más lento en el trabajo de host por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Ejecucion en dispositivo |
|---|---|---|---|---|---|
| MiniCPM5-2B-CoreAI | 2,5B | 128K | Think / No-Think híbrido | Apache 2.0 | Sí (Core AI, iPhone y Mac) |
| Qwen3-8B (4-bit, Core AI) | 8B | No disponible | No disponible | No disponible | Sí (GPU M4 Max, 94 tok/s) |
| Qwen3-1.7B (preset iOS de Apple) | 1,7B | No disponible | No disponible | No disponible | Sí (Neural Engine) |

La comparativa se limita a los modelos mencionados en la información proporcionada; no hay datos suficientes para comparar benchmarks entre ellos.

## Limitaciones y advertencias

- La cuantización de 4 bits (grupo 32) del bundle anterior producía divergencias respecto a fp32 desde el primer token de respuestas libres y errores en contenido de física; el autor recomienda el bundle de 6 bits.
- El modelo requiere iOS 27 / macOS 27 y Xcode 27 (build 27A266a), versiones en fase beta en el momento de la publicación.
- En iPhone es obligatorio el entitlement de memoria ampliada; sin él, la especialización en frío de 2,7 GB no pasa el límite jetsam.
- El rendimiento en Debug es aproximadamente 3 veces peor que en Release; las mediciones deben hacerse en Release.
- No hay información sobre sesgos, tasas de alucinación ni cobertura de idiomas del modelo base en la documentación disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base openbmb/MiniCPM5-2B.
- El modelo no tiene fila en el leaderboard DeviceMark, por lo que no hay evaluación independiente publicada.
- El repositorio ocupa 10,3 GB, aunque la descarga en primera ejecución es de aproximadamente 2,7 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-2B-CoreAI
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Core AI model zoo: https://github.com/john-rocky/coreai-model-zoo
- CoreAIKit: https://github.com/john-rocky/coreai-kit
- ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Cookbook: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- DeviceMark: https://devicemark.github.io/
