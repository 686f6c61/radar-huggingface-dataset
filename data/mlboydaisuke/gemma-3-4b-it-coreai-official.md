# mlboydaisuke/gemma-3-4b-it-CoreAI-official

## Resumen

Gemma 3 4B IT — Core AI official es la exportación preconvertida del modelo Gemma 3 4B IT de Google al formato `.aimodel` de Core AI, el runtime de aprendizaje automático en dispositivo de Apple que sustituye a Core ML en iOS 27 y macOS 27. El artefacto lo publica el usuario mlboydaisuke a partir de la receta de exportación oficial del repositorio apple/coreai-models, sin modificaciones, e incluye hashes y entorno de conversión verificables.

El interés de esta ficha no reside en el modelo base —Gemma 3 4B IT, un transformer denso de 4.000 millones de parámetros con ventana de contexto de 128.000 tokens— sino en el empaquetado: un bundle int4 con cómputo en bfloat16 que se ejecuta sobre la GPU o el Neural Engine de los chips Apple Silicon. Según las mediciones publicadas, decodifica a 141,5 tokens por segundo en un M4 Max con un consumo pico de memoria de 4,5 GB.

Es relevante ahora porque Core AI acaba de aparecer en las betas de macOS 27 e iOS 27, y los artefactos `.aimodel` no son reproducibles de forma determinista: la misma receta de exportación produjo un binario 2,2 veces más lento al cruzar la frontera entre macOS 26 y macOS 27 beta. Disponer de bundles alojados con hashes públicos permite trabajar con una base reproducible mientras el ecosistema de herramientas madura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3), exportado a bundle `.aimodel` de Core AI |
| Parametros totales | 4.000 millones (modelo base Gemma 3 4B IT) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 4B IT soporta 128.000 tokens) |
| Tipos de cuantizacion | int4 con computo en bfloat16 (unico bundle publicado: `macos/`) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | `.aimodel` (bundle de Core AI con `main.mlirb` como artefacto principal) |
| Tamano del repositorio | 4,4 GB |
| Tamano de descarga en primera ejecucion | ~2.223 MB en Mac |
| SHA-256 de `main.mlirb` | `68b103aa2994ed50b9bb14f32bd9f746afc7eebae4b65d28c913a72dbd5fce91` |
| Entorno de exportacion | macOS 27.0 beta (26A5353q), Xcode 27.0 (27A5194q), coreai-core 1.0.0b1, coreai-torch 0.4.0, coreai-opt 0.2.0, torch 2.9.0, apple/coreai-models @ b1cb71b |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B IT, un transformer denso de Google con 4.000 millones de parámetros afinado para instrucciones. La model card de este repositorio no documenta el entrenamiento del modelo base: no hay datos sobre número de tokens, composición del dataset ni si se emplearon RLHF o DPO. Toda esa información corresponde a la model card original de google/gemma-3-4b-it, no incluida en la información proporcionada.

La contribución técnica de este artefacto es la cadena de exportación. Los modelos PyTorch se convierten con `coreai-torch` —para LLM, mediante `coreai.llm.export`— en bundles `.aimodel` que el runtime de Apple ejecuta sobre GPU o Neural Engine. El bundle publicado se generó con el preset de registro `gemma3-4b-it` en bfloat16 y cuantización int4. La model card advierte de que un `.aimodel` es un artefacto de compilación y no una función pura de la receta: la misma orden de exportación produjo un binario 2,2 veces más lento entre macOS 26 y macOS 27 beta, de ahí que se distribuyan artefactos alojados con hashes en lugar de solo instrucciones de conversión. La conversión requiere un Mac con mucha RAM (la exportación del modelo de 20B se hizo en una máquina de 128 GB); la ejecución solo necesita memoria suficiente para mapear el artefacto.

## Capacidades

- Generación de texto conversacional multi-turno: el `ChatSession` de CoreAIKit conserva el historial y `streamResponse(to:)` emite tokens conforme se decodifican.
- Modo instruct/chat heredado de Gemma 3 4B IT; el bundle se invoca con prompts de chat a través del runner oficial `llm-runner`.
- Resumen y operaciones de tarea de alto nivel mediante la API `CoreAI.summarize(text, options: .model("gemma-3-4b-it"))` de CoreAIOps.
- Ejecución totalmente en dispositivo y sin conexión una vez descargado el bundle (~2.223 MB en Mac), lo que permite escenarios offline.
- Integración en apps Swift mediante SPM (producto CoreAIKit, versión exacta 0.8.0), sin Info.plist ni entitlements adicionales en macOS.
- Ejecución headless para agentes y automatización mediante el CLI `chat-cli` en macOS.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada para este bundle.

## Casos de uso

- Asistentes conversacionales integrados en apps macOS: el bundle se carga desde la caché local tras la primera descarga y responde en dispositivo con 141,5 tok/s de decodificación en M4 Max, suficiente para una experiencia de chat fluida sin llamadas a red.
- Procesamiento de texto confidencial sin salida a la nube: al ejecutarse íntegramente sobre GPU o Neural Engine locales, es adecuado para resumir documentos o correos que no pueden enviarse a un proveedor externo.
- Funciones de resumen dentro de apps iOS 27 y macOS 27: la API `CoreAI.summarize` de CoreAIOps permite añadir resumen de texto con una sola línea de Swift, sin gestionar sesiones ni plomería de modelo.
- Automatización headless y pipelines de agentes en macOS: el CLI `chat-cli --model gemma-3-4b-it --prompt ...` permite invocar el modelo desde scripts y flujos de trabajo por lotes.
- Prototipado de funciones de IA en dispositivo para equipos Swift: el ChatDemo de CoreAIKit 0.8.0 sirve como referencia ejecutable y el código de `QuickStart.swift` se puede copiar directamente en una app.
- Evaluación comparativa de runtimes en Apple Silicon: al estar medido con el protocolo oficial `llm-benchmark` (512p/1024g, greedy) y con hashes publicados, sirve como referencia reproducible frente a MLX u otras pilas de inferencia local.
- Desarrollo de demos offline para ferias o entornos sin conectividad: el modelo se descarga una vez y después funciona desde la caché de Application Support.

## Benchmarks y rendimiento

Mediciones publicadas en la model card con el benchmark oficial de Apple (`llm-benchmark`, decodificación greedy, protocolo 512p/1024g):

| Bundle | Dispositivo | Decode (tok/s) | Prefill | Carga en caliente | RSS pico |
|---|---|---:|---:|---:|---:|
| `macos/` | M4 Max | 141,5 | 1.669 | 0,32 s | 4,5 GB |

Dato de contexto adicional de la model card: Qwen3-8B en 4 bits decodifica a 94 tok/s en GPU de M4 Max con Core AI, frente a 90 tok/s con MLX bajo el mismo protocolo (macOS 27 beta 26A5353q, 2026-06-11).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el bundle ocupa ~2.223 MB en descarga y registra un RSS pico de 4,5 GB durante la ejecución en M4 Max; se recomienda al menos 8 GB de memoria unificada para dejar margen al sistema.
- GPU recomendadas: Apple Silicon con GPU o Neural Engine compatibles con Core AI (macOS 27 / iOS 27). La medición publicada corresponde a un M4 Max.
- Cabe en equipos de consumo: sí, en Macs con Apple Silicon; no está pensado para GPUs NVIDIA ni AMD, ya que el runtime es exclusivo de Apple.
- Despliegue: Core AI (runtime del sistema), CoreAIKit 0.8.0 vía SPM, runner oficial `llm-runner` y `llm-benchmark` desde un checkout de coreai-models, o ChatDemo (GUI y CLI). No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 141,5 tok/s de decodificación y 1.669 tok/s de prefill en M4 Max; carga en caliente de 0,32 s. Compilar en Release: en Debug el trabajo por token en host es aproximadamente 3 veces más lento.
- La conversión (no la ejecución) requiere un Mac con gran cantidad de RAM; la exportación del modelo de 20B se realizó en una máquina de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 4B IT — Core AI (este) | 4.000 M | no disponible en la ficha | `.aimodel` / Core AI (Apple) | Gemma | Hugging Face, 92 descargas |
| Gemma 3 4B IT (google) | 4.000 M | 128.000 tokens (modelo base) | safetensors / PyTorch, transformers | Gemma | Hugging Face oficial |
| Qwen3-8B 4-bit en Core AI | 8.000 M | no disponible | `.aimodel` / Core AI | no disponible | Referenciado en la model card, 94 tok/s en M4 Max |
| Qwen3-8B 4-bit en MLX | 8.000 M | no disponible | MLX | no disponible | Referenciado en la model card, 90 tok/s en M4 Max |

La comparación relevante es de runtime más que de calidad: este bundle ofrece el modelo de 4B de Google en el runtime nativo de Apple, mientras que las alternativas de la misma categoría en Apple Silicon pasan por MLX o por llama.cpp. No hay datos de calidad comparada en la información disponible.

## Limitaciones y advertencias

- Artefacto no reproducible de forma determinista: la model card documenta que la misma receta de exportación generó un binario 2,2 veces más lento al cambiar de versión de macOS; conviene fijar el hash `68b103aa...` y no regenerar el bundle salvo necesidad.
- Dependencia de versiones muy concretas: macOS 27.0 beta (26A5353q), Xcode 27.0 (27A5194q) y CoreAIKit exactamente 0.8.0. Fuera de ese entorno, el comportamiento y el rendimiento no están garantizados.
- Exclusivo de Apple Silicon y de las versiones de sistema indicadas; no es desplegable en Linux, Windows ni GPUs NVIDIA.
- Solo se publica un bundle para macOS; no hay variante para iOS en la información disponible, pese a que el runtime lo soporta.
- Licencia Gemma: el uso comercial está sujeto a los términos de uso de Gemma de Google, que imponen obligaciones de atribución y restricciones de uso aceptable; conviene revisarlos antes de distribuir una app.
- Sesgos y riesgo de alucinación del modelo base: no documentados en esta ficha; son los propios de Gemma 3 4B IT y deben evaluarse con la model card original de Google.
- Idiomas soportados no declarados en este repositorio; la cobertura multilingüe debe verificarse contra el modelo base.
- El repositorio tiene 92 descargas y 0 likes, sin fila en el leaderboard DeviceMark: no hay validación independiente de la comunidad sobre este artefacto concreto.
- La primera ejecución descarga ~2.223 MB; en entornos con red restringida hay que preaprovisionar la caché de Application Support.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/gemma-3-4b-it-CoreAI-official
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio oficial de recetas de exportación de Apple: https://github.com/apple/coreai-models
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit
- ChatDemo (GUI y CLI): https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Benchmark de LLM en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench
- Metodología de exportación de Core AI: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- Leaderboard DeviceMark: https://devicemark.github.io/
