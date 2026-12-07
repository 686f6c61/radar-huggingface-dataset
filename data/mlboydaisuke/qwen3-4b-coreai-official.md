# mlboydaisuke/qwen3-4b-CoreAI-official

## Resumen

Qwen3-4B-CoreAI-official es una conversión pre-empaquetada del modelo Qwen3-4B de Alibaba Qwen al formato `.aimodel` de Core AI, el runtime de machine learning on-device de Apple que sustituye a Core ML en iOS 27 y macOS 27. El paquete lo publica el usuario mlboydaisuke a partir de la receta oficial de exportación del repositorio apple/coreai-models, sin modificaciones, e incluye dos bundles: uno dinámico para macOS en int4 y otro estático con contexto de 4096 tokens para iOS con cuantización mixta 4/8 bits paletizada.

El modelo subyacente es Qwen3-4B, un transformer denso de 4 mil millones de parámetros de la familia Qwen3, con modo de razonamiento (thinking) y soporte multilingüe. Esta conversión no cambia los pesos lógicos: el interés está en que permite ejecutar el modelo íntegramente en el dispositivo, sobre la GPU de un Mac con Apple Silicon o sobre la Neural Engine de un iPhone, sin conexión a red ni servidores externos.

Es relevante ahora porque Core AI es el runtime sucesor de Core ML y el ecosistema de artefactos preconvertidos todavía es escaso. Los bundles publicados incluyen hashes SHA-256 y mediciones reproducibles (145,4 tok/s de decodificación en un M4 Max, 13,2 tok/s en la Neural Engine de un iPhone 17 Pro), lo que los convierte en una referencia práctica para desarrolladores que quieran integrar un LLM local en apps de macOS o iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado a formato `.aimodel` de Core AI |
| Parametros totales | 4 mil millones (modelo base Qwen/Qwen3-4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en el bundle de iOS (contexto estático); no especificado para el bundle de macOS |
| Tipos de cuantizacion | macOS: int4; iOS: mixta 4/8 bits paletizada |
| Idiomas soportados | no disponible en la información proporcionada (heredados de Qwen3-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | bundles `.aimodel` (Core AI); fichero principal `main.mlirb` |
| Tamano del repo | 9,5 GB |
| Descarga en primer uso | ~2.279 MB (Mac) / ~2.502 MB (iPhone) |
| Runtime | Core AI (iOS 27 / macOS 27), librería `coreai` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de la familia Qwen3 desarrollada por Alibaba Qwen. La model card de esta conversión no aporta detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF o DPO), por lo que esos datos deben consultarse en la model card original de Qwen/Qwen3-4B.

La innovación técnica de este repositorio no está en el entrenamiento, sino en el pipeline de exportación. Los pesos PyTorch se convierten con `coreai-torch` (para LLMs, el comando `coreai.llm.export`) en bundles `.aimodel` que Core AI ejecuta sobre la GPU o la Neural Engine. El autor documenta un hallazgo importante: un `.aimodel` no es una función pura de la receta, ya que el mismo comando de exportación produjo un artefacto 2,2 veces más lento al cruzar la frontera de macOS 26 a macOS 27 beta. Por eso publica los artefactos ya construidos junto con sus hashes SHA-256 (`e9d1e9e4…` para macOS, `a1c45800…` para iOS) y el entorno exacto de exportación: macOS 27.0 beta build 26A5353q, Xcode 27.0, `coreai-core 1.0.0b1`, `coreai-torch 0.4.0`, `coreai-opt 0.2.0`, `torch 2.9.0` y apple/coreai-models en el commit `b1cb71b`.

## Capacidades

- Generación de texto y conversación multi-turno: la API `ChatSession` mantiene el historial de la conversación entre turnos y permite streaming token a token mediante `streamResponse(to:)`.
- Razonamiento: hereda el modo de razonamiento de Qwen3, con etiquetas think en la generación (según el modelo base).
- Generación de código y matemáticas: capacidades propias de Qwen3-4B, no documentadas de forma específica en esta conversión.
- Ejecución totalmente on-device: inferencia local sin red, sobre GPU (macOS) o Neural Engine (iOS).
- Integración en apps Apple: disponible a través de CoreAIKit 0.8.0 (Swift Package Manager) con API de alto nivel (`CoreAI.summarize(text)` y operaciones del catálogo `CoreAIOps`).
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente multi-paso: no documentadas en la información disponible.
- Multilingüismo: no disponible en la información proporcionada.
- Vision o audio: no soportado (modelo exclusivamente de texto).

## Casos de uso

- Asistentes de chat offline en apps iOS y macOS: el bundle de iOS está pensado para ejecutarse en la Neural Engine del iPhone (13,2 tok/s en un iPhone 17 Pro) y el de macOS en la GPU del Mac (145,4 tok/s en un M4 Max), lo que permite conversaciones fluidas sin conexión y sin enviar datos a la nube.
- Resumen de documentos en local: la API de CoreAIKit expone una operación de resumen en una línea (`CoreAI.summarize(text)`); con 4096 tokens de contexto en el bundle de iOS es adecuado para resumir correos, notas o artículos sin salir del dispositivo.
- Privacidad por diseño en sectores regulados: al no requerir red, el modelo es apropiado para aplicaciones sanitarias, legales o financieras donde el texto del usuario no puede salir del dispositivo.
- Herramientas de desarrollo headless en macOS: el CLI `chat-cli --model qwen3-4b` permite usar el modelo desde scripts, pipelines de documentación o automatizaciones de terminal en un Mac con Apple Silicon.
- Prototipado de features de IA en apps Apple: con CoreAIKit 0.8.0 y el ChatDemo como referencia, un equipo puede integrar un chat local en una app SwiftUI sin montar infraestructura de servidores.
- Demos y evaluaciones de rendimiento on-device: los bundles con hashes y mediciones reproducibles sirven como base para comparar latencia y throughput entre dispositivos Apple (GPU frente a Neural Engine) dentro del benchmark apple-silicon-llm-bench.
- Distribución de apps con IA sin coste de inferencia en servidor: al ejecutarse en el hardware del usuario, se eliminan los costes por token y la dependencia de APIs externas.

## Benchmarks y rendimiento

Mediciones publicadas por el autor con el `llm-benchmark` oficial de Apple, decodificación greedy, protocolo 512 prompt / 1024 generación:

| Bundle | Dispositivo | Decode (tok/s) | Prefill (tok/s) | Carga en caliente |
|---|---|---:|---:|---:|
| macOS (int4) | M4 Max | 145,4 | 1.635 | 0,36 s |
| iOS (ANE, h18p) | iPhone 17 Pro | 13,2 | 546 | 0,46 s (en frío ≈194 s) |

La model card cita además, como contexto del runtime, que un Qwen3-8B en 4 bits alcanza 94 tok/s en la GPU de un M4 Max con Core AI, frente a 90 tok/s con MLX bajo el mismo protocolo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; deben consultarse en la model card de Qwen/Qwen3-4B.

## Requisitos de hardware

- RAM: suficiente para mapear el artefacto en memoria; la descarga ocupa ~2.279 MB en Mac y ~2.502 MB en iPhone. La conversión, en cambio, requiere un Mac con mucha RAM (el export del 20B se hizo en una máquina de 128 GB).
- macOS: GPU de Apple Silicon; el rendimiento medido más alto corresponde a un M4 Max (145,4 tok/s). No se publican cifras para otros chips M.
- iOS: Neural Engine de iPhone 17 Pro (13,2 tok/s); en iOS se requiere el entitlement `com.apple.developer.kernel.increased-memory-limit`.
- Compatibilidad con GPUs consumer de PC (RTX 4090, etc.): no aplica, el formato `.aimodel` es exclusivo de Core AI en plataformas Apple.
- Despliegue: runtime Core AI (iOS 27 / macOS 27), exportación con `coreai.llm.export`, integración vía CoreAIKit 0.8.0 (SPM) o el ejemplo ChatDemo (GUI y CLI). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: carga en caliente de 0,36 s en macOS y 0,46 s en iOS; la primera ejecución en iOS en frío puede tardar unos 194 s según la especificación.
- Nota de rendimiento: medir siempre en Release; en Debug el trabajo por token en host es aproximadamente 3 veces más lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-CoreAI-official | 4B | 4096 (bundle iOS) | `.aimodel` / Core AI | Apache 2.0 | Hugging Face, bundles preconvertidos |
| Qwen3-4B (original) | 4B | según model card de Qwen | safetensors / transformers, GGUF | Apache 2.0 | Hugging Face |
| Qwen3-8B en Core AI (citado en la model card) | 8B | no disponible | `.aimodel` / Core AI, 4 bits | Apache 2.0 (modelo base) | referencia de rendimiento: 94 tok/s en M4 Max |

La comparación de calidad frente a otros modelos de 4B no está disponible en la información proporcionada; para alternativas en el mismo rango conviene consultar los resultados publicados de Qwen3-4B frente a modelos densos de tamaño similar.

## Limitaciones y advertencias

- Dependencia de plataforma: los bundles solo funcionan en Core AI sobre iOS 27 / macOS 27; no son utilizables en Linux, Windows ni Android.
- Fragilidad del artefacto: el mismo comando de exportación produjo un artefacto 2,2 veces más lento al cambiar de versión de macOS, por lo que conviene usar los bundles publicados con sus hashes en lugar de reexportar sin verificar.
- Contexto limitado en iOS: el bundle de iOS usa contexto estático de 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Idiomas: no se especifican en esta conversión; deben verificarse en la model card de Qwen3-4B antes de asumir cobertura multilingüe.
- Alucinación y sesgos: no se documentan en esta model card; son los heredados del modelo base Qwen3-4B y deben evaluarse por caso de uso.
- Tool calling y agentes: no documentados; no asumir su disponibilidad en esta conversión.
- Licencia: Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3-4B y las condiciones de uso de Core AI y las herramientas de Apple.
- Madurez: el ecosistema Core AI está en fase beta (macOS 27 beta, Xcode 27 RC); las APIs y el rendimiento pueden cambiar entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/qwen3-4b-CoreAI-official
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio oficial de recetas de exportación de Apple: https://github.com/apple/coreai-models
- CoreAIKit (SDK Swift): https://github.com/john-rocky/coreai-kit
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook de CoreAIKit: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Benchmark apple-silicon-llm-bench: https://github.com/john-rocky/apple-silicon-llm-bench
- Metodología de exportación de Core AI: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- Leaderboard DeviceMark: https://devicemark.github.io/
