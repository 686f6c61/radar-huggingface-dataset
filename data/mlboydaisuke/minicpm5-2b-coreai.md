# mlboydaisuke/MiniCPM5-2B-CoreAI

## Resumen

MiniCPM5-2B-CoreAI es la conversión al runtime Core AI de Apple del modelo openbmb/MiniCPM5-2B, un LLM de 2,5 mil millones de parámetros desarrollado por OpenBMB (Tsinghua) y publicado el 6 de septiembre de 2026. Este repositorio, mantenido por el usuario mlboydaisuke, empaqueta el checkpoint original como bundles `.aimodel` que se ejecutan íntegramente en el dispositivo, sobre la GPU o el Neural Engine de iPhone y Macs con Apple Silicon, sin necesidad de conexión a red ni de servidores externos.

El modelo base destaca por combinar razonamiento híbrido Think/No-Think, tool calling nativo y una ventana de contexto de 128K tokens en un tamaño de 2B, con resultados que OpenBMB presenta como estado del arte en su clase (LiveCodeBench v6 69,1; AIME 2026 86,5; BFCL v4 66,6; SWE-bench Verified 46,4). La conversión incluye dos variantes: un export estático para Neural Engine con paletización k-means de 6 bits y grupo 8, compilado AOT para la arquitectura h18p, y un export portable previo a la compilación.

La relevancia de esta ficha reside en que demuestra que un modelo de razonamiento de 2B con contexto largo puede desplegarse en un teléfono de gama alta con calidad equiparable a fp32, algo que hasta hace poco exigía hardware de servidor. El bundle pesa unos 2,7 GB, se integra mediante el paquete Swift CoreAIKit 0.8.0 y está pensado para aplicaciones iOS 27 / macOS 27.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B); runtime Core AI con grafos estáticos para prompt y extensión |
| Parametros totales | 2,5 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 128K tokens (modelo base); grafos estáticos exportados para contextos de 256, 512, 1024, 2048 y 4096 tokens |
| Tipos de cuantizacion | int8 block-32 (bundle principal); 6 bits k-means palettization con grupo 8 y embeddings int8 (bundle Neural Engine); 4 bits grupo 32 (bundle anterior, descartado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (bundle Core AI); export estático iOS AOT y export estático portable como IR |
| Tamano del repo | 10,3 GB |
| Descargas | 199 |
| Libreria | coreai (CoreAIKit 0.8.0, Swift Package Manager) |
| Modelo base | openbmb/MiniCPM5-2B |
| Fecha de creacion | 2026-09-07 |
| Ultima actualizacion | 2026-11-14 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de 2,5B parámetros descrito por OpenBMB como el hermano de 42 capas del MiniCPM de 1B. El modelo base incorpora razonamiento híbrido con modos Think y No-Think, tool calling nativo y una ventana de 128K tokens; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO, por lo que esos datos deben considerarse no disponibles en esta fuente.

La conversión a Core AI se realiza con `coreai-torch` mediante `coreai.llm.export`, que produce bundles `.aimodel` ejecutables en GPU o Neural Engine. Para el bundle de Neural Engine se emplea un export estático con grafos `prompt_opt` y `extend` parametrizados por contexto (256 a 4096 tokens) y por consulta (8, 16 y 64), compilados AOT con `xcrun coreai-build compile --platform iOS --preferred-compute neural-engine --architecture h18p`, cubriendo 31 de 31 regiones del ANE con 2,5 GB. La decisión de subir de 4 a 6 bits se justifica en la propia model card: el bundle de 4 bits divergía de fp32 en el primer token de una respuesta libre de 109 tokens y erraba en física, mientras que a 6 bits el mismo teléfono coincide token a token con fp32.

## Capacidades

- Generación de texto y razonamiento con modos híbridos Think y No-Think, con etiquetas think para el modo explícito de razonamiento.
- Tool calling y function calling nativo, con resultados reportados en BFCL v4 de 66,6.
- Razonamiento multi-paso y uso como agente en flujos de varios turnos.
- Generación y razonamiento sobre código, con LiveCodeBench v6 de 69,1 y SWE-bench Verified de 46,4.
- Razonamiento matemático, con AIME 2026 de 86,5.
- Procesamiento de contexto largo de hasta 128K tokens en el modelo base.
- Ejecución completamente offline en dispositivo, sin llamadas a servicios externos.
- Streaming de tokens mediante `streamResponse(to:)` y gestión de historial multi-turno con `ChatSession`.
- Operaciones de alto nivel del kit, como resumen de texto con `CoreAI.summarize(text, options: .model("minicpm5-2b"))`.

## Casos de uso

- Asistentes conversacionales offline en iPhone: la app mantiene una `ChatSession` y llama a `respond(to:)` en cada turno, conservando el historial sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de privacidad estricta.
- Resumen de documentos en el dispositivo: la operación `CoreAI.summarize` permite condensar notas, correos o artículos localmente, aprovechando el contexto largo del modelo base sin coste de API.
- Agentes headless en macOS: el CLI `chat-cli --model minicpm5-2b` permite integrar el modelo en scripts y pipelines de automatización que requieren generación de texto sin interfaz gráfica.
- Autocompletado y generación de código en editores para Apple Silicon: el modelo cubre tareas de programación con un rendimiento declarado alto en LiveCodeBench v6, y puede invocarse desde una app nativa sin latencia de red.
- Atención al cliente en modo avión o en entornos sin conectividad: el bundle de 2,7 GB se descarga una vez y se carga desde la caché local, de modo que el asistente sigue operativo en campo, transporte o zonas rurales.
- Prototipado de funciones de IA en apps iOS 27 antes de invertir en infraestructura: CoreAIKit 0.8.0 ofrece una integración por SPM con una única dependencia y sin entitlements en Mac, lo que reduce el tiempo hasta el primer resultado funcional.
- Procesamiento por lotes en Mac con GPU: el motor canalizado permite ejecutar el modelo sobre Metal en Macs con Apple Silicon para tareas de clasificación, extracción o reescritura de textos en local.

## Benchmarks y rendimiento

Resultados reportados por OpenBMB en la model card del modelo base:

| Benchmark | Resultado |
|---|---|
| LiveCodeBench v6 | 69,1 |
| AIME 2026 | 86,5 |
| BFCL v4 | 66,6 |
| SWE-bench Verified | 46,4 |

Datos de rendimiento del runtime aportados en la model card (Qwen3-8B 4 bits como referencia del motor, no de este modelo): 94 tok/s en GPU M4 Max, frente a 90 tok/s de MLX bajo el mismo protocolo, según apple-silicon-llm-bench con macOS 27 beta 26A5353q. No se han publicado resultados de throughput ni latencia específicos para MiniCPM5-2B-CoreAI en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el bundle principal ocupa unos 2.685 MB de descarga; el bundle Neural Engine compilado ocupa 2,5 GB. La especialización en frío requiere 2,7 GB de memoria.
- GPU recomendadas: GPU de Apple Silicon (M4 Max citado en las pruebas del motor); Neural Engine de dispositivos de clase iPhone 17 con arquitectura h18p.
- Compatibilidad con hardware de consumo: sí, el modelo está diseñado para ejecutarse en iPhone y en Macs con Apple Silicon; no se contemplan GPU NVIDIA en esta conversión.
- Opciones de despliegue: Core AI (`.aimodel`) mediante CoreAIKit 0.8.0 con Swift Package Manager; export estático portable (`ios-static/`) recompilable para otros chips con `coreai-build`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de plataforma: iOS 27 / macOS 27, Xcode 27 (build 27A266a según el pin de la release), y en iPhone el entitlement `com.apple.developer.kernel.increased-memory-limit`.
- Latencia y throughput: no disponibles para este modelo concreto; la model card solo aporta la cifra de 94 tok/s para Qwen3-8B 4 bits en M4 Max como referencia del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-CoreAI | 2,5B | 128K (base); grafos hasta 4096 | Apache 2.0 | Core AI en iPhone y Mac | Esta ficha; conversión on-device |
| openbmb/MiniCPM5-2B | 2,5B | 128K | Apache 2.0 | PyTorch, safetensors | Modelo base original; mismos benchmarks |
| Qwen3-8B (4 bits, Core AI) | 8B | no disponible | no disponible | Core AI | Referencia del motor: 94 tok/s en M4 Max |
| Qwen3-1.7B (preset iOS de Apple) | 1,7B | no disponible | no disponible | Core AI Neural Engine | Referencia del preset de paletización 6 bits grupo 8 |

No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El bundle de 4 bits, antes usado por defecto en iOS, divergía de fp32 en el primer token de respuestas libres y producía errores de contenido; debe usarse el bundle de 6 bits para calidad equiparable a fp32.
- El bundle Neural Engine está compilado específicamente para la arquitectura h18p y no es portable a otros chips sin recompilar el export estático.
- El contexto efectivo en los grafos estáticos exportados llega a 4096 tokens, muy por debajo de los 128K del modelo base; las tareas de contexto largo requieren otra configuración.
- El modelo base es de 2,5B parámetros, por lo que cabe esperar mayor tasa de alucinación y menor robustez que modelos de mayor tamaño en tareas abiertas.
- No se han publicado datos sobre sesgos, composición del dataset ni idiomas soportados; la cobertura multilingüe no puede confirmarse.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de los componentes de Apple (Core AI, Xcode 27) y de las dependencias del kit.
- El repositorio tiene 199 descargas y 0 likes, y no figura en el leaderboard DeviceMark; se trata de una conversión comunitaria sin validación independiente más allá de las pruebas del autor.
- En iPhone se requiere el entitlement de límite de memoria ampliado; sin él, la especialización en frío de 2,7 GB supera el límite de jetsam por defecto.
- Las mediciones deben hacerse en Release: la compilación Debug es aproximadamente 3 veces más lenta por el trabajo de host por token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-2B-CoreAI
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Core AI model zoo: https://github.com/john-rocky/coreai-model-zoo
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit#readme
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Leaderboard DeviceMark: https://devicemark.github.io/
