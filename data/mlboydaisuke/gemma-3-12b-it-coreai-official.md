# mlboydaisuke/gemma-3-12b-it-CoreAI-official

## Resumen

Gemma 3 12B IT Core AI Official es la exportación oficial del modelo Gemma 3 12B IT de Google al formato `.aimodel` de Apple Core AI, el runtime de ML en dispositivo que sustituye a Core ML en iOS 27 y macOS 27. El artefacto lo publica mlboydaisuke a partir de la receta de exportación oficial del repositorio `apple/coreai-models`, sin modificaciones, e incluye hashes SHA-256 y el entorno exacto de compilación para garantizar la reproducibilidad. El modelo base, Gemma 3 12B IT, es un transformer denso de 12 mil millones de parámetros desarrollado por Google DeepMind, ajustado para instrucciones y con ventana de contexto de 128 000 tokens.

La relevancia de esta ficha no reside en el modelo base, ampliamente conocido, sino en el formato de despliegue: un bundle `.aimodel` cuantizado a int4 con cómputo en bf16 que se ejecuta sobre la GPU o el Neural Engine de los chips Apple Silicon. Según las mediciones publicadas con el benchmark oficial `llm-benchmark` de Apple en modo greedy, el bundle alcanza 55,0 tok/s de decodificación en un M4 Max con protocolo 512p/1024g, un prefill de 578 y un pico de RSS de 13,4 GB.

El paquete está pensado para desarrolladores que quieran integrar un LLM de 12B completamente en dispositivo en aplicaciones macOS 27 sin pasar por el proceso de conversión, que requiere un Mac con gran cantidad de RAM (la exportación del modelo de 20B se hizo en una máquina de 128 GB) y un entorno de herramientas muy concreto (Xcode 27, `coreai-torch` 0.4.0, `coreai-core` 1.0.0b1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3), exportado a formato `.aimodel` de Apple Core AI |
| Parametros totales | 12 mil millones (modelo base `google/gemma-3-12b-it`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 3 12B IT soporta 128 000 tokens) |
| Tipos de cuantizacion | int4 con computo en bf16 (unico bundle publicado: `macos/`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | Bundle `.aimodel` (artefacto compilado de Core AI, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 3, ajustado para instrucciones (IT) por Google DeepMind. La model card de esta exportación no detalla la composición del dataset de preentrenamiento, el número de tokens ni las etapas de alineación (RLHF/DPO) del modelo original; esa información corresponde a la documentación oficial de `google/gemma-3-12b-it`, no incluida aquí. Lo que sí documenta el autor es la cadena de conversión: el checkpoint de PyTorch se exporta con `coreai.llm.export gemma3-12b-it` (paquete `coreai-torch` 0.4.0) y se compila a un bundle `.aimodel` que Core AI ejecuta en la GPU o el Neural Engine.

La innovación técnica relevante es el propio pipeline de exportación y su reproducibilidad. El autor advierte de que un `.aimodel` es un artefacto de compilación y no una función pura de la receta: la misma orden de exportación produjo un artefacto 2,2 veces más lento al cruzar la frontera de macOS 26 a 27 beta. Por eso publica el bundle exacto que se midió, junto con el hash SHA-256 de `main.mlirb` (`21f9976e535b53c514801dbaf264cc76d7e3691e53f9199a01171328a48118f0`) y el entorno de compilación: macOS 27.0 beta (26A5353q), Xcode 27.0 (27A5194q), `coreai-core` 1.0.0b1, `coreai-torch` 0.4.0, `coreai-opt` 0.2.0, `torch` 2.9.0 y `apple/coreai-models` en el commit `b1cb71b`.

## Capacidades

- Generación de texto conversacional multi-turno en dispositivo, con historial gestionado por `ChatSession` y streaming token a token mediante `streamResponse(to:)`.
- Ajuste para instrucciones (variante IT del modelo base), orientado a preguntas y respuestas y tareas de asistente.
- Ejecución completamente offline: el modelo se descarga una vez (~6 660 MB en Mac) y se carga desde la caché local en Application Support.
- Integración con el runtime Core AI de Apple, con ejecución en GPU o Neural Engine según el bundle.
- Operaciones de alto nivel a través de CoreAIKit 0.8.0, como `CoreAI.summarize(text, options: .model("gemma-3-12b-it"))`.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio o modo thinking: no disponible en la información proporcionada para esta exportación concreta.

## Casos de uso

- Asistentes de escritorio offline en macOS: una app puede mantener una `ChatSession` persistente y responder por turnos sin conexión de red, usando el bundle int4 que ocupa 13,4 GB de RSS en un M4 Max.
- Resumen de documentos local: la operación `CoreAI.summarize` de CoreAIKit permite resumir texto con una sola llamada, adecuada para procesar documentos sensibles que no deben salir del dispositivo.
- Automatización headless en CI o scripts: el ejecutable `chat-cli` de CoreAIChatMac permite invocar el modelo con `--model gemma-3-12b-it --prompt "..."` desde terminal, útil para pipelines de agentes o generación de texto por lotes en un Mac de desarrollo.
- Prototipado de apps iOS/macOS con LLM integrado: el proyecto `ChatDemo` sirve como base para añadir chat a una app SwiftUI con SPM (`CoreAIKit` 0.8.0), sin entitlements ni claves de Info.plist adicionales en macOS.
- Evaluación comparativa de runtimes en dispositivo: al ser un bundle oficial con hashes y mediciones publicadas, sirve como referencia reproducible para comparar Core AI frente a MLX (90 tok/s en Qwen3-8B 4-bit en el mismo protocolo) en un M4 Max.
- Demos y formación: el modelo se puede distribuir como parte de un taller o curso sobre IA en dispositivo, ya que el artefacto está precompilado y evita a los asistentes el coste de un Mac con 128 GB de RAM para exportar.

## Benchmarks y rendimiento

Mediciones publicadas por el autor con el benchmark oficial `llm-benchmark` de Apple en modo greedy:

| Bundle | Protocolo | Decode (tok/s) | Prefill | Carga en caliente | Pico de RSS |
|---|---|---:|---:|---:|---:|
| `macos/` (int4, bf16) | M4 Max, 512p/1024g | 55,0 | 578 | 5,4–7,7 s | 13,4 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible para esta exportación.

## Requisitos de hardware

- VRAM/RAM: el bundle int4 requiere memoria suficiente para mapear el artefacto; el pico de RSS medido es de 13,4 GB en un M4 Max.
- GPU recomendadas: Apple Silicon con GPU o Neural Engine compatible con Core AI (macOS 27 / iOS 27). La medición de referencia se hizo en un M4 Max.
- Cabe en hardware de consumo: sí, en Macs con Apple Silicon y al menos ~14 GB de memoria unificada disponibles; no aplica a GPUs NVIDIA o AMD, ya que el formato `.aimodel` es específico de Core AI.
- Despliegue: runtime Core AI de Apple, con los ejecutables `llm-runner` y `llm-benchmark` de `coreai-models`, o mediante CoreAIKit 0.8.0 (SPM) y la app CoreAIChatMac. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 55,0 tok/s de decodificación y prefill de 578 en el protocolo indicado; carga en caliente de 5,4–7,7 s. El autor advierte de que compilar en Debug es aproximadamente 3 veces más lento en el trabajo por token en host, por lo que las mediciones deben hacerse en Release.
- La conversión del modelo requiere un Mac con gran cantidad de RAM (la exportación del modelo de 20B se realizó en 128 GB); la ejecución solo necesita memoria para mapear el artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 3 12B IT Core AI (esta ficha) | 12B denso | No disponible | `.aimodel` / Apple Core AI | Gemma | 55,0 tok/s decode en M4 Max (int4) |
| Qwen3-8B 4-bit (Core AI) | 8B denso | No disponible | `.aimodel` / Apple Core AI | Apache 2.0 (modelo base Qwen3) | 94 tok/s decode en M4 Max GPU según la model card; referencia del mismo runtime |
| Qwen3-8B 4-bit (MLX) | 8B denso | No disponible | MLX | Apache 2.0 | 90 tok/s en el mismo protocolo según la model card |
| `google/gemma-3-12b-it` (original) | 12B denso | 128 000 tokens | safetensors / PyTorch | Gemma | Modelo base sin cuantizar; requiere GPU o runtime de servidor |

La comparación directa de calidad con alternativas no está disponible: no se han publicado resultados de benchmarks de calidad para esta exportación.

## Limitaciones y advertencias

- El bundle solo está publicado para macOS (`macos/`); no hay variante iOS en la información disponible.
- El artefacto es específico de Core AI y de Apple Silicon: no se puede ejecutar en GPUs NVIDIA, AMD ni en servidores Linux.
- Un `.aimodel` no es una función pura de la receta de exportación; el mismo comando produjo un artefacto 2,2 veces más lento al cambiar de versión de macOS. Cualquier reexportación debe validarse con benchmarks, no asumirse equivalente.
- La cuantización int4 puede degradar la calidad respecto al modelo en bf16 original; no se han publicado evaluaciones de calidad que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los LLM: no se documentan mitigaciones específicas en esta exportación.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; aplican los del modelo base Gemma 3 12B IT.
- Restricciones de licencia: la licencia Gemma impone términos de uso de Google, con obligaciones específicas para uso comercial y redistribución; conviene revisar los términos completos antes de desplegar en producción.
- Requiere macOS 27 beta y Xcode 27 (build 27A266a según el pin del release), lo que limita su uso a entornos de desarrollo muy actualizados.
- La primera ejecución descarga ~6 660 MB; en entornos sin red o con cuotas de disco ajustadas hay que preaprovisionar la caché.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/gemma-3-12b-it-CoreAI-official
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Repositorio oficial de recetas de exportación de Apple: https://github.com/apple/coreai-models
- Benchmark de LLM en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench
- Metodología forense de la exportación Core AI: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- CoreAIChatMac y samples: https://github.com/john-rocky/coreai-samples
- Leaderboard DeviceMark: https://devicemark.github.io/
