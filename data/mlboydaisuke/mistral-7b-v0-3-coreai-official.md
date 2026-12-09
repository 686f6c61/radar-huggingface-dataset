# mlboydaisuke/mistral-7b-v0.3-CoreAI-official

## Resumen

`mlboydaisuke/mistral-7b-v0.3-CoreAI-official` es una exportación preconvertida del modelo `mistralai/Mistral-7B-Instruct-v0.3` al formato `.aimodel` de Apple Core AI, el runtime de ML on-device que sustituye a Core ML en iOS 27 y macOS 27. El artefacto lo publica el usuario mlboydaisuke a partir de la receta oficial de exportación del repositorio `apple/coreai-models`, empleando la herramienta `coreai.llm.export` de `coreai-torch`. El objetivo es ofrecer un bundle listo para ejecutar en GPU o Neural Engine de Apple Silicon sin necesidad de realizar la conversión localmente.

La relevancia de esta ficha radica en que la conversión a `.aimodel` no es determinista: según la documentación del autor, la misma receta de exportación produjo un artefacto 2,2 veces más lento al cruzar la frontera entre macOS 26 y macOS 27 beta. Por eso se publican bundles preconvertidos con hashes SHA-256 verificables y métricas de rendimiento medidas. El bundle `macos/` (dinámico, int4) alcanza 101,7 tok/s de decodificación en un M4 Max con protocolo 512p/1024g y un pico de RSS de 8,3 GB.

El modelo base es un transformer denso de 7 mil millones de parámetros con licencia Apache 2.0, cuantizado a int4 para su ejecución en el runtime Core AI. El repositorio ocupa 8,2 GB y la descarga inicial del bundle en Mac ronda los 4.078 MB. No se trata de un modelo nuevo: es una distribución de artefactos de despliegue para el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral 7B Instruct v0.3) |
| Parametros totales | 7 mil millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 (bundle `macos/` dinamico) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (bundle Core AI; `main.mlirb` como artefacto principal) |

## Arquitectura y entrenamiento

El modelo subyacente es `mistralai/Mistral-7B-Instruct-v0.3`, un transformer decoder-only denso de 7B parámetros afinado por instrucciones. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la model card original de Mistral AI, no incluida aquí.

La innovación técnica de esta distribución no está en el modelo sino en el pipeline de exportación: `coreai.llm.export` (de `coreai-torch 0.4.0`) convierte los pesos a un bundle `.aimodel` que el runtime Core AI ejecuta sobre la GPU o el Neural Engine. El entorno de exportación documentado es macOS 27.0 beta (build 26A5353q), Xcode 27.0 (27A5194q), `coreai-core 1.0.0b1`, `coreai-opt 0.2.0` y `torch 2.9.0`, con `apple/coreai-models` en el commit `b1cb71b`. El bundle se distribuye con hash SHA-256 (`81c422124f0ccbf7e5e325a846e77656a4efeef0fc70bf0c5e1dfeb48de7581e`) para verificar integridad. La conversión requiere un Mac con gran cantidad de RAM (el export de 20B se hizo en 128 GB), mientras que la ejecución solo necesita memoria suficiente para mapear el artefacto.

## Capacidades

- Generación de texto conversacional multi-turno mediante `ChatSession`, que mantiene el historial entre llamadas a `respond(to:)`.
- Streaming de tokens con `streamResponse(to:)` para respuestas incrementales.
- Ejecución completamente on-device, sin conexión de red tras la descarga inicial del bundle.
- Integración con el SDK CoreAIKit 0.8.0 mediante SPM (producto `CoreAIKit`).
- Operaciones de alto nivel vía `CoreAIOps`, como `CoreAI.summarize(text, options: .model("mistral-7b-v0.3"))`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-step: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en macOS: usar `ChatSession` con `mistral-7b-v0.3` para mantener diálogos multi-turno sin conexión, aprovechando que el modelo se carga desde caché local (Application Support) tras la primera descarga de ~4.078 MB.
- Resumen de documentos en local: invocar `CoreAI.summarize` con `.model("mistral-7b-v0.3")` para procesar texto sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Automatización headless en macOS: el CLI `chat-cli --model mistral-7b-v0.3 --prompt "..."` permite integrar el modelo en scripts y pipelines de agentes sin interfaz gráfica.
- Prototipado de apps iOS/macOS con IA embebida: integrar CoreAIKit vía SPM (versión exacta 0.8.0) y usar `QuickStart.swift` como punto de partida para añadir generación de texto a una app existente.
- Evaluación de rendimiento on-device: reproducir las mediciones con `llm-benchmark` de Apple (protocolo greedy, 512p/1024g) para comparar el M4 Max (101,7 tok/s) con otros chips Apple Silicon.
- Distribución reproducible de artefactos: emplear el bundle preconvertido y su hash SHA-256 para garantizar que el modelo desplegado coincide exactamente con el medido, evitando la variabilidad de exportación entre versiones de macOS.
- Demos de chat con GUI: compilar el proyecto `ChatDemo` (Xcode 27A266a) y seleccionar "Mistral 7B v0.3" en el selector de modelos para probar la experiencia completa sin escribir glue code.

## Benchmarks y rendimiento

| Bundle | Protocolo | Decode tok/s | Prefill | Load (warm) | Peak RSS |
|---|---|---:|---:|---:|---:|
| macos | M4 Max, 512p/1024g, greedy | 101,7 | 976 | 0,56 s | 8,3 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son mediciones de rendimiento del runtime, no de capacidad del modelo.

## Requisitos de hardware

- VRAM/RAM: pico de RSS de 8,3 GB en el bundle int4 para macOS; la ejecución requiere memoria suficiente para mapear el artefacto (mmap).
- GPU: medida sobre M4 Max (GPU). No hay datos publicados para otros chips en esta ficha.
- Consumidor: sí, cabe en Apple Silicon de gama alta con al menos ~8,3 GB de memoria disponible; no aplica a GPUs NVIDIA/AMD.
- Despliegue: runtime Core AI (iOS 27 / macOS 27), SDK CoreAIKit 0.8.0 vía SPM, CLI `llm-runner` de `coreai-models` y `chat-cli` de CoreAIKit. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: load en caliente de 0,56 s; decodificación de 101,7 tok/s y prefill de 976 en M4 Max con el protocolo indicado.
- Nota: medir en Release; en Debug el trabajo por token en host es ~3 veces más lento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mistral-7b-v0.3-CoreAI-official | 7B (int4) | no disponible | 101,7 tok/s (M4 Max, bundle macos) | Apache 2.0 | Hugging Face (`.aimodel`) |
| Qwen3-8B (referencia Core AI) | 8B (4-bit) | no disponible | 94 tok/s (M4 Max GPU, según model card) | no disponible | Core AI |
| MLX (referencia misma prueba) | no disponible | no disponible | 90 tok/s (mismo protocolo) | no disponible | MLX |

La comparación se limita al entorno Apple Silicon y al protocolo de `apple-silicon-llm-bench`; no hay datos de benchmarks de calidad que permitan comparar con alternativas de otros ecosistemas.

## Limitaciones y advertencias

- Los artefactos `.aimodel` no son deterministas entre versiones del sistema: la misma receta produjo un bundle 2,2 veces más lento al pasar de macOS 26 a 27 beta. Fijar la versión de macOS y Xcode es imprescindible en producción.
- El bundle está atado a macOS 27 beta (build 26A5353q) y Xcode 27 (27A266a); no se garantiza su funcionamiento en versiones anteriores o posteriores.
- Requiere hardware Apple Silicon; no es desplegable en GPUs NVIDIA, AMD ni en servidores x86 convencionales.
- La primera ejecución descarga ~4.078 MB; en entornos sin red o con cuotas estrictas hay que preaprovisionar la caché.
- El modelo base Mistral 7B Instruct v0.3 puede alucinar y presenta sesgos heredados de sus datos de entrenamiento; esta ficha no documenta evaluaciones de seguridad específicas.
- No hay información sobre idiomas soportados ni sobre calidad multilingüe en esta distribución.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base original y del runtime Core AI de Apple por separado.
- El autor del bundle es un tercero (mlboydaisuke), no Apple; la trazabilidad depende del hash SHA-256 publicado.
- El repositorio de origen descarga 27 GB por safetensors duplicados; el bundle preconvertido evita ese paso, pero conviene auditar el contenido antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/mistral-7b-v0.3-CoreAI-official
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio de recetas de exportación de Apple: https://github.com/apple/coreai-models
- CoreAIKit (SDK Swift): https://github.com/john-rocky/coreai-kit
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Metodología de lowering de exportación: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- Leaderboard DeviceMark: https://devicemark.github.io/
