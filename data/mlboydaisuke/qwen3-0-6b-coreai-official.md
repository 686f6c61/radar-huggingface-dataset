# mlboydaisuke/qwen3-0.6b-CoreAI-official

## Resumen

Qwen3-0.6B-CoreAI-official es un paquete de artefactos preconvertidos del modelo Qwen3-0.6B de Alibaba Qwen, exportado al formato `.aimodel` de Core AI, el runtime de machine learning on-device de Apple que sustituye a Core ML en iOS 27 y macOS 27. El repositorio lo publica el usuario mlboydaisuke a partir de la receta oficial de exportación de Apple (`coreai-models`, comando `coreai.llm.export qwen3-0.6b`), sin modificaciones, e incluye hashes SHA-256 y métricas medidas para cada bundle.

El interés del artefacto no reside en el modelo base, un transformer denso de 0,6 mil millones de parámetros con licencia Apache 2.0, sino en el pipeline de despliegue: demuestra cómo ejecutar un LLM pequeño en la GPU o en el Neural Engine de un Apple Silicon, desde un iPhone 17 Pro hasta un M4 Max, con decodificación de hasta 1.121 tokens por segundo en el bundle macOS-26-export. Es relevante ahora porque Core AI acaba de sustituir a Core ML y porque el autor documenta un fenómeno poco habitual: el mismo comando de exportación produce artefactos con rendimiento muy distinto según la versión del sistema operativo.

El repositorio ocupa 2,2 GB e incluye tres bundles: uno dinámico para macOS en int4, una variante del mismo exportada con macOS 26 (2,2 veces más rápida y no reproducible en macOS 27 beta) y uno estático para iOS con contexto de 4096 tokens y cuantización paletizada mixta 4/8 bits. El modelo base cubre generación de texto y razonamiento multilingüe con etiquetas think, aunque la model card no documenta capacidades adicionales del artefacto exportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B), exportado a bundle `.aimodel` de Core AI |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en el bundle iOS (contexto estático); no especificado para los bundles macOS |
| Tipos de cuantizacion | int4 (bundles macOS); paletizada mixta 4/8 bits (bundle iOS) |
| Idiomas soportados | no disponible en la model card del artefacto |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (bundle de Core AI con `main.mlirb`); no se distribuyen safetensors ni GGUF |
| Runtime | Core AI (iOS 27 / macOS 27), GPU o Neural Engine |
| Tamano del repo | 2,2 GB |
| Descarga en primer uso | ~352 MB (Mac) / ~456 MB (iPhone) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3 de Alibaba Qwen. La model card del artefacto no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde a la model card original de Qwen3-0.6B, que no forma parte de la información proporcionada.

La innovación técnica del repositorio está en la cadena de exportación. Los pesos PyTorch se convierten con `coreai-torch` (para LLM, `coreai.llm.export`) en bundles `.aimodel` que contienen un grafo MLIR (`main.mlirb`) ejecutable sobre la GPU o el Neural Engine. El autor documenta que el artefacto no es una función pura de la receta: el mismo comando produjo un binario 2,2 veces más lento al cruzar la frontera de macOS 26 a 27 beta, por lo que publica los artefactos hospedados con hashes como fuente de verdad reproducible. El bundle iOS usa contexto estático de 4096 tokens y cuantización paletizada mixta 4/8 bits para aprovechar el Neural Engine del iPhone 17 Pro (chip h18p).

## Capacidades

- Generación de texto conversacional multi-turno, con gestión de historial mediante `ChatSession` y streaming token a token con `streamResponse(to:)`.
- Razonamiento y resumen de texto: el kit expone una operación `summarize` de una línea sobre este modelo.
- Ejecución completamente on-device, sin llamadas de red tras la descarga inicial del bundle.
- Inferencia en GPU (bundles macOS dinámicos) y en Neural Engine (bundle iOS estático).
- Etiquetas think heredadas del modelo base Qwen3, según la familia Qwen3; la model card del artefacto no las detalla.
- Soporte de tool calling, function calling, agentes y multimodalidad: no disponible en la información proporcionada para este artefacto.

## Casos de uso

- Asistente conversacional embebido en apps iOS: el bundle `ios/` con contexto de 4096 tokens y cuantización 4/8 bits permite mantener diálogos multi-turno en el Neural Engine de un iPhone 17 Pro a 69,6 tok/s de decodificación, sin salir del dispositivo.
- Resumen de documentos en local: la operación `CoreAI.summarize` del kit aplica el modelo a texto del usuario en una sola llamada, adecuada para notas, correos o artículos donde la privacidad impide enviar contenido a la nube.
- Prototipado rápido de funciones LLM en macOS: con `ChatSession` y el bundle macOS se puede integrar generación de texto en una app de escritorio con unas pocas líneas de Swift y sin gestionar sesiones ni plumbing de modelo.
- Automatización headless en macOS: el CLI `chat-cli --model qwen3-0.6b --prompt ...` permite usar el modelo en scripts y pipelines de agentes locales, con la ventaja de que el artefacto macOS-26-export decodifica a 1.121 tok/s en un M4 Max.
- Evaluación comparativa de runtimes on-device: al publicar hashes y métricas por bundle, el repositorio sirve como referencia reproducible para medir el impacto de la versión de macOS en el rendimiento de Core AI frente a MLX.
- Base para fine-tuning o destilación de tareas concretas: al ser un modelo de 0,6B con licencia Apache 2.0, es viable adaptarlo a clasificación, extracción de entidades o generación de respuestas cortas antes de exportarlo de nuevo a `.aimodel`.

## Benchmarks y rendimiento

Resultados medidos con el `llm-benchmark` oficial de Apple en modo greedy, publicados en la model card:

| Bundle | Protocolo | Decodificacion (tok/s) | Prefill (tok/s) | Carga en caliente (s) |
|---|---|---:|---:|---:|
| macos (27β) | M4 Max, 512p/1024g | 484 | 9.396 | 0,10 |
| macos-26-export | M4 Max, 512p/512g warm | 1.121 | no disponible | no disponible |
| macos-26-export | iPhone 17 Pro GPU (h18p), 512p/1024g | 115 | 5.807 | 0,07 |
| ios (ANE, h18p) | iPhone 17 Pro, 512p/1024g | 69,6 | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- RAM: suficiente para mapear el artefacto en memoria; la descarga en primer uso es de ~352 MB en Mac y ~456 MB en iPhone.
- La conversión requiere un Mac con mucha RAM (el export de 20B se hizo en 128 GB), pero la ejecución solo necesita memoria para el mmap.
- GPU recomendadas: Apple Silicon con Core AI, validado en M4 Max (GPU) e iPhone 17 Pro (GPU h18p y Neural Engine).
- Cabe en hardware de consumo Apple: cualquier Mac o iPhone compatible con iOS 27 / macOS 27 y Core AI.
- Despliegue: Core AI nativo mediante CoreAIKit 0.8.0 (SPM, producto `CoreAIKit`) o el runner ChatDemo; requiere Xcode 27 (build 27A266a según el pin del release). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput medido: 1.121 tok/s de decodificación en M4 Max con el bundle macOS-26-export; 69,6 tok/s en Neural Engine de iPhone 17 Pro; prefill de 9.396 tok/s en M4 Max.
- Nota: medir en Release; en Debug el trabajo por token en host es ~3 veces más lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-CoreAI-official | 0,6B | 4096 (bundle iOS) | `.aimodel`, Core AI | Apache 2.0 | Hugging Face, 309 descargas |
| Qwen3-0.6B (original) | 0,6B | según model card original, no disponible aquí | safetensors, PyTorch | Apache 2.0 | Hugging Face |
| Qwen3-8B (referencia de la model card) | 8B | no disponible | `.aimodel` 4 bits, Core AI | no disponible en la información | Apple coreai-models |
| MLX (referencia de la model card) | no aplica | no aplica | MLX | no disponible | apple-silicon-llm-bench |

La model card cita una comparación directa de runtime: Qwen3-8B 4 bits decodifica a 94 tok/s en GPU M4 Max con Core AI frente a 90 tok/s con MLX bajo el mismo protocolo. No se dispone de comparativas de calidad con otros modelos pequeños en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,6B parámetros: capacidad de razonamiento y conocimiento factual limitada; alto riesgo de alucinación en preguntas abiertas o datos actuales.
- El artefacto no incluye información sobre sesgos; deben evaluarse en el modelo base Qwen3-0.6B antes de usarlo en producción.
- El bundle iOS está limitado a contexto estático de 4096 tokens; los bundles macOS no declaran longitud de contexto en la model card.
- Idiomas soportados no documentados en la model card del artefacto; verificar en la del modelo base.
- Dependencia fuerte del sistema: requiere iOS 27 / macOS 27 y Xcode 27; el bundle macOS-26-export no puede recrearse en macOS 27 beta, lo que complica la reproducibilidad futura.
- El rendimiento varía hasta 2,2 veces según la versión del SO que generó el artefacto; no asumir que reexportar dará las métricas publicadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de Apple (Core AI, CoreAIKit) tienen sus propios términos que deben revisarse.
- Repositorio con 0 likes y 309 descargas: ecosistema pequeño, sin garantías de mantenimiento por parte del autor.
- No se distribuyen pesos en safetensors ni GGUF; no es utilizable fuera del runtime Core AI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/qwen3-0.6b-CoreAI-official
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Recetas oficiales de exportación de Apple: https://github.com/apple/coreai-models
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit
- ChatDemo (runner GUI y CLI): https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Metodología forense del lowering de export: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- Leaderboard DeviceMark: https://devicemark.github.io/
