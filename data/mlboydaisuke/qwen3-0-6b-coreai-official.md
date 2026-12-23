# mlboydaisuke/qwen3-0.6b-CoreAI-official

## Resumen

Qwen3-0.6B-CoreAI-official es un paquete de pesos ya convertidos (bundles `.aimodel`) del modelo Qwen3-0.6B de Qwen (Alibaba) para el runtime Core AI de Apple, publicado por el usuario mlboydaisuke. Core AI es el entorno de ejecución de machine learning en dispositivo de Apple en iOS 27 y macOS 27, sucesor de Core ML, que ejecuta modelos exportados desde PyTorch mediante `coreai-torch` en GPU o Neural Engine.

El modelo base es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros con modo de razonamiento por etiquetas think, orientado a inferencia local en dispositivos con recursos limitados. Este repositorio no aporta un modelo nuevo, sino los artefactos de exportación oficiales de Apple (receta `coreai-models`) sin modificar, junto con hashes SHA-256 y mediciones de rendimiento reproducibles.

Su relevancia radica en que permite ejecutar un LLM de 0,6B completamente en dispositivo en Apple Silicon (Mac con M4 Max o iPhone 17 Pro) con velocidades de decodificación de hasta 1.121 tokens por segundo en el artefacto exportado con macOS 26, y de 69,6 tokens por segundo en Neural Engine en iPhone. Es una opción práctica para aplicaciones iOS/macOS que necesitan privacidad total y funcionamiento sin red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en el bundle iOS (static ctx4096); no disponible para los bundles macOS |
| Tipos de cuantizacion | int4 (bundles macOS); mixto 4/8-bit palettizado (bundle iOS) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (bundles Core AI, con `main.mlirb` como artefacto principal) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6B de parametros de la familia Qwen3. La model card de este repositorio no describe los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esa informacion corresponde a la model card del modelo base Qwen/Qwen3-0.6B y no se incluye aqui.

La innovacion tecnica de este repositorio es la cadena de exportación a Core AI: los modelos PyTorch se exportan con `coreai-torch` (para LLMs, `coreai.llm.export`) a bundles `.aimodel` que se ejecutan en la GPU o en el Neural Engine de Apple. Se incluyen tres bundles: `macos/` (dinamico, int4, exportado con macOS 27 beta), `macos-26-export/` (dinamico, int4, artefacto de la era macOS 26, 2,2 veces mas rapido y no reproducible en 27 beta) e `ios/` (estatico, contexto 4096, cuantizacion mixta 4/8-bit palettizada). El autor advierte que un `.aimodel` es un artefacto de compilacion y no una funcion pura de la receta: la misma orden de exportación produjo un artefacto 2,2 veces mas lento al cruzar de macOS 26 a 27 beta, por lo que publica hashes y artefactos alojados como fuente de verdad reproducible.

## Capacidades

- Generacion de texto en dispositivo, con decodificacion token a token y soporte de streaming (`streamResponse(to:)` en CoreAIKit).
- Conversaciones multi-turno: la clase `ChatSession` mantiene el historial de la conversacion entre llamadas.
- Modo de razonamiento del modelo base Qwen3 (etiquetas think), segun las capacidades de Qwen3-0.6B.
- Ejecucion en GPU o Neural Engine de Apple Silicon mediante el runtime Core AI.
- Integracion con CoreAIKit 0.8.0: operaciones de alto nivel como `CoreAI.summarize(text, options: .model("qwen3-0.6b"))` sin gestion manual de sesiones.
- Soporte de CLI headless (`chat-cli`) y aplicacion GUI de chat (ChatDemo) para macOS.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Resumen de texto en dispositivo: la operacion `CoreAI.summarize` de CoreAIKit ejecuta el modelo sobre texto local sin salida a red, adecuada para aplicaciones que procesan documentos privados en iPhone o Mac.
- Chat local en aplicaciones iOS/macOS: con `ChatSession` y `respond(to:)` se construye un asistente conversacional multi-turno que conserva el historial y descarga el bundle (~352 MB en Mac, ~456 MB en iPhone) en el primer uso.
- Asistentes de linea de comandos en macOS: el `chat-cli` de ChatDemo permite usar el modelo en scripts y flujos headless sin interfaz grafica, util para automatizacion local.
- Prototipado de funciones de IA en apps Apple: el modelo sirve como primer modelo del catalogo CoreAIKit para validar la integracion (SPM con producto CoreAIKit, sin entitlements ni Info.plist adicionales) antes de escalar a modelos mayores.
- Inferencia de baja latencia en movilidad: en iPhone 17 Pro con Neural Engine el bundle iOS decodifica a 69,6 tok/s con prefill de 5.807 tok/s, suficiente para respuestas interactivas en apps moviles.
- Procesamiento por lotes en Mac: en M4 Max el bundle `macos-26-export` alcanza 1.121 tok/s en decodificacion, adecuado para tareas de generacion masiva local en estaciones de trabajo Apple Silicon.
- Evaluacion reproducible de runtimes: los hashes SHA-256 y las mediciones publicadas permiten comparar el rendimiento de Core AI frente a MLX (90 tok/s en Qwen3-8B 4-bit en M4 Max GPU, frente a 94 tok/s de Core AI en el mismo protocolo).

## Benchmarks y rendimiento

Mediciones publicadas por el autor con el benchmark oficial de Apple (`llm-benchmark`, decodificacion greedy):

| Bundle | Protocolo | Decode (tok/s) | Prefill (tok/s) | Carga en caliente (s) |
|---|---|---:|---:|---:|
| macos (27β) | M4 Max, 512p/1024g | 484 | 9.396 | 0,10 |
| macos-26-export | M4 Max, 512p/512g warm | 1.121 | — | — |
| macos-26-export | iPhone 17 Pro GPU (h18p), 512p/1024g | 115 | 5.807 | 0,07 |
| ios (ANE, h18p) | iPhone 17 Pro, 512p/1024g | 69,6 | — | — |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- RAM: suficiente para mapear en memoria el artefacto; el repo ocupa 2,2 GB en total, y la descarga en primer uso es de ~352 MB en Mac y ~456 MB en iPhone.
- GPU/SoC recomendados: Apple Silicon. Las mediciones se hicieron en M4 Max (Mac) e iPhone 17 Pro (GPU h18p y Neural Engine h18p).
- Cabe en hardware de consumo Apple: si, en Mac con Apple Silicon e iPhone 17 Pro; no hay datos para otros modelos de iPhone o chips anteriores.
- Opciones de despliegue: runtime Core AI en iOS 27 / macOS 27; CoreAIKit 0.8.0 via Swift Package Manager; ChatDemo (GUI y CLI `chat-cli`). Requiere Xcode 27A266a (build fijada en `.xcode-pin`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al ser un formato `.aimodel` especifico de Apple.
- Latencia y throughput: ver tabla de benchmarks; la carga en caliente es de 0,07-0,10 s. El autor advierte que medir en Release es obligatorio: Debug es ~3 veces mas lento por el trabajo de host por token.
- Nota de exportación: la conversion requiere un Mac con mucha RAM (la exportación del modelo 20B se hizo en 128 GB); la ejecucion solo necesita RAM suficiente para mmap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-CoreAI-official (este) | 0,6B | 4096 (bundle iOS) | Core AI (Apple) | Apache-2.0 | Hugging Face, 363 descargas |
| Qwen3-0.6B (base, Qwen) | 0,6B | No disponible | Multiples (PyTorch, GGUF, etc.) | Apache-2.0 | Hugging Face |
| Qwen3-8B en Core AI | 8B | No disponible | Core AI (Apple) | No disponible | Referenciado en la model card (94 tok/s en M4 Max GPU) |
| Qwen3-8B en MLX | 8B | No disponible | MLX (Apple) | No disponible | Referenciado (90 tok/s en M4 Max GPU) |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento de este modelo frente a alternativas; la comparativa se limita a parametros, runtime y velocidad de decodificacion publicada.

## Limitaciones y advertencias

- Es un artefacto de exportación, no un modelo nuevo: la calidad de generacion depende integramente de Qwen3-0.6B, con 0,6B de parametros, lo que limita su capacidad en tareas complejas de razonamiento, codigo y matematicas.
- El bundle `macos/` exportado con macOS 27 beta es 2,2 veces mas lento que el artefacto de la era macOS 26 (`macos-26-export`), que no puede recrearse en 27 beta; hay que elegir el bundle segun el sistema objetivo.
- Requiere iOS 27 / macOS 27 y Xcode 27A266a; no es ejecutable en versiones anteriores ni en plataformas no Apple.
- El bundle iOS tiene contexto fijo de 4096 tokens y cuantizacion mixta 4/8-bit; el contexto de los bundles macOS no esta especificado.
- Riesgo de alucinacion inherente a un modelo de 0,6B; no hay datos publicados de evaluaciones de fiabilidad.
- Sesgos conocidos e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B, que comparte licencia.
- El autor no tiene fila en DeviceMark (leaderboard de LLMs en dispositivo), por lo que no hay comparativa independiente verificada.
- La model card no documenta soporte de tool calling ni de agentes; no asumir estas capacidades en produccion sin validacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/qwen3-0.6b-CoreAI-official
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Receta de exportacion oficial de Apple: https://github.com/apple/coreai-models
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit#readme
- ChatDemo (ejemplo de CoreAIKit): https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Cookbook de CoreAIKit: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Benchmark apple-silicon-llm-bench: https://github.com/john-rocky/apple-silicon-llm-bench
- Forensics de exportacion Core AI: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- DeviceMark: https://devicemark.github.io/
