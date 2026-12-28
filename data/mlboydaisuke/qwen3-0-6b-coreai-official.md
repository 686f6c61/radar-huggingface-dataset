# mlboydaisuke/qwen3-0.6b-CoreAI-official

## Resumen
Qwen3-0.6B-CoreAI-official es la exportación oficial, empaquetada como bundles `.aimodel`, del modelo Qwen3-0.6B de Alibaba para Core AI, el runtime de inferencia on-device de Apple en iOS 27 y macOS 27, sucesor de Core ML. El repositorio lo publica el usuario mlboydaisuke (librería `coreai`, licencia Apache 2.0) y contiene los artefactos ya convertidos siguiendo la receta oficial de [apple/coreai-models](https://github.com/apple/coreai-models), junto con hashes SHA-256 verificables y notas de rendimiento medidas en junio de 2026.

El modelo base Qwen3-0.6B es un transformer causal denso de 0,6 mil millones de parámetros, por lo que su tamaño lo hace apto para ejecución en GPU y Neural Engine de Apple Silicon, incluidos iPhone. La propuesta de este repo no es entrenar ni modificar el modelo, sino resolver el problema del proceso de exportación, que consume memoria elevada y produce artefactos dependientes de la versión del sistema operativo; ofrecer bundles pre-convertidos con hashes permite reproducibilidad práctica.

Su relevancia actual radica en que Core AI es el runtime de nueva generación de Apple y en que este repositorio documenta una vía concreta para integrar un LLM pequeño en aplicaciones nativas de macOS/iOS mediante CoreAIKit, con tamaños de descarga de aproximadamente 352 MB en Mac y 456 MB en iPhone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (modelo base Qwen/Qwen3-0.6B) |
| Parametros totales | 0,6B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 en el bundle iOS (static ctx4096); no disponible para los bundles macOS |
| Tipos de cuantizacion | int4 (bundles macOS); mixed 4/8-bit palettized (bundle iOS) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | `.aimodel` (bundles Core AI); no se publican pesos safetensors/GGUF en este repo |

## Arquitectura y entrenamiento
El modelo es la exportación a Core AI del Qwen3-0.6B original, un transformer causal denso de 0,6B parámetros entrenado por Alibaba. La conversión se realiza con la herramienta `coreai-torch` (para LLMs, `coreai.llm.export`) de Apple, que transforma los pesos PyTorch en un bundle `.aimodel` ejecutable en la GPU o en el Neural Engine. En este repositorio no se aporta información sobre el dataset de entrenamiento, número de tokens, fases de RLHF/DPO ni innovaciones internas del modelo base.

El repositorio documenta cuatro bundles con SHA-256 de `main.mlirb`: `macos/` (dynamic int4, export macOS-27 beta) `9752caf7...`, `macos-26-export/` (dynamic int4 exportado en macOS 26, conservado solo como referencia, con respuestas ilegibles en Mac y iPhone 17 Pro) `17cfae91...`, `macos-1.0.0/` (dynamic int4 con coreai-models 1.0.0) `4125adce...` e `ios/` (static ctx4096, cuantización palettizada mixta 4/8-bit) `ae1924ca...`. El proceso de exportación es sensible a la plataforma y a la versión del SDK: según la model card, con coreai-models 1.0.0 la exportación alcanzó unos 4,5 GB de pico de memoria en Linux, y el artefacto no es función determinista de la receta entre macOS 26 y macOS 27 beta.

## Capacidades
- Generación de texto en on-device para conversaciones de chat de un solo turno o multi-turno (la API `ChatSession` mantiene el historial y `streamResponse(to:)` emite tokens durante la decodificación).
- Soporte de streaming de tokens y gestión de conversación multi-turno en el ejemplo ChatDemo de CoreAIKit.
- Ejecución en GPU o Neural Engine de Apple Silicon vía Core AI (iOS 27 / macOS 27).
- Integración en aplicaciones Swift mediante CoreAIKit 0.8.0 y en tareas de resumen a través de `CoreAI.summarize`.
- Capacidades multilingües, tool calling, visión o razonamiento avanzado: no disponibles en la documentación del repositorio.

## Casos de uso
- Chat conversacional on-device en macOS: usando CoreAIKit 0.8.0 y el ejemplo ChatDemo, el modelo mantiene el historial en `ChatSession` entre turnos, con descarga inicial de ~352 MB y ejecución local sin red.
- Chat conversacional en iPhone: el bundle `ios/` fija contexto estático de 4096 tokens y cuantización mixta 4/8-bit, con descarga de ~456 MB y ejecución sobre GPU o Neural Engine del dispositivo.
- Resumen de texto dentro de una app Swift: invocación directa `CoreAI.summarize(text, options: .model("qwen3-0.6b"))` sin gestionar sesiones ni cargas de modelo.
- Primeros pasos e integración headless: el `chat-cli` del ejemplo permite ejecutar el modelo en terminal para pruebas de CI o scripts de automatización en macOS.
- Experimentación con Core AI como sustituto de Core ML: validar el formato `.aimodel` y el flujo `uv run coreai.llm.export qwen3-0.6b` contra un modelo pequeño antes de exportar modelos mayores.
- Inferencia offline sin dependencias de nube: aplicaciones que requieren privacidad y no pueden enviar datos fuera del dispositivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí cita datos de throughput medidos en junio de 2026 por `apple-silicon-llm-bench` sobre macOS 27 beta (build 26A5353q): Qwen3-8B 4-bit alcanza 94 tok/s en GPU de M4 Max frente a 90 tok/s con MLX bajo el mismo protocolo. Esa cifra es de un modelo distinto (8B) y no de este 0,6B.

| Metrica | Valor |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Tokens/s de Qwen3-0.6B en Core AI | no disponible (solo se reportan cifras de Qwen3-8B) |

## Requisitos de hardware
- La ejecución requiere suficiente RAM para hacer mmap del artefacto; no se da cifra de VRAM máxima.
- Exportación: pico de ~4,5 GB de memoria en Linux con coreai-models 1.0.0 para este modelo (el repositorio recomienda usar los bundles ya exportados).
- Plataformas: iOS 27 / macOS 27; el ejemplo requiere Xcode 27 (build 27A266a o RC 27.0.0) y un SDK con Core AI.
- GPU/SoC recomendados: no disponible de forma específica; los benchmarks citados son sobre M4 Max GPU.
- ¿Cabe en GPU de consumidor? No aplica: no es un runtime CUDA/ROCm; en Apple Silicon se ejecuta en GPU o Neural Engine.
- Opciones de despliegue: CoreAIKit 0.8.0 (Swift Package Manager), el ejemplo ChatDemo, `chat-cli` en terminal. No se documentan vLLM, llama.cpp, Ollama ni TGI para el formato `.aimodel`.
- Latencia y throughput: no disponible para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Rendimiento |
|---|---|---|---|---|---|
| Qwen3-0.6B-CoreAI-official | 0,6B | 4096 (bundle iOS); no disponible en macOS | Apache 2.0 | Core AI (iOS/macOS 27) | no disponible |
| Qwen3-0.6B (original, Alibaba) | 0,6B | no disponible en la información | Apache 2.0 | PyTorch/transformers | no disponible |
| Qwen3-8B en Core AI 4-bit (referencia de benchmark) | 8B | no disponible | Apache 2.0 | Core AI (M4 Max) | 94 tok/s en GPU M4 Max; 90 tok/s en MLX |

## Limitaciones y advertencias
- El bundle `macos-26-export/` produjo respuestas ilegibles tanto en Mac como en iPhone 17 Pro según la model card; debe usarse `macos/` o `macos-1.0.0/`.
- El artefacto `.aimodel` no es un función pura de la receta: el mismo comando de exportación genera programas distintos en macOS 26 y macOS 27 beta, por lo que los hashes y las tablas de velocidad están ligados a versiones concretas de SDK y sistema.
- Las velocidades publicadas se midieron en junio de 2026 sobre archivos anteriores a los actuales; los SHA-256 son de los ficheros vigentes.
- Riesgo de alucinación y sesgos propios de un modelo de 0,6B parámetros: no hay evaluación publicada en esta ficha.
- Restricción de plataforma: los bundles solo son ejecutables en el ecosistema Core AI de Apple, sin soporte documentado para Linux/Windows o GPUs NVIDIA.
- Uso comercial permitido por licencia Apache 2.0, sujeta a los términos del modelo base Qwen3-0.6B.
- El ejemplo requiere Xcode 27 y SPM 0.8.0 de CoreAIKit; el rendimiento en Debug es ~3× peor que en Release en el trabajo por token en host.

## Enlaces
- [Hugging Face: mlboydaisuke/qwen3-0.6b-CoreAI-official](https://huggingface.co/mlboydaisuke/qwen3-0.6b-CoreAI-official)
- [apple/coreai-models (receta oficial de exportación)](https://github.com/apple/coreai-models)
- [john-rocky/apple-silicon-llm-bench](https://github.com/john-rocky/apple-silicon-llm-bench)
- [Metodología de lowering de exportación Core AI](https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md)
- [john-rocky/coreai-kit](https://github.com/john-rocky/coreai-kit)
- [Ejemplo ChatDemo en coreai-kit 0.8.0](https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo)
- [QuickStart.swift](https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift)
- [Cookbook de CoreAIOps](https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md)
- [DeviceMark (leaderboard on-device, sin fila para este modelo)](https://devicemark.github.io/)
