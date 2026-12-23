# mlboydaisuke/qwen3.5-2B-CoreAI

## Resumen

Qwen3.5-2B-CoreAI es una conversión del modelo Qwen3.5-2B de Alibaba Qwen al formato `.aimodel` de Apple Core AI, el runtime de inferencia on-device que sustituye a Core ML en iOS 27 y macOS 27. El artefacto lo publica el usuario mlboydaisuke en Hugging Face bajo licencia Apache 2.0, con un tamaño de repositorio de 17,0 GB y más de 600 descargas.

El modelo conserva la arquitectura original de Qwen3.5-2B: un híbrido GDN con 18 capas de atención lineal y 6 capas de atención completa, con 2.000 millones de parámetros. La conversión emplea el exportador `coreai.llm.export` de Apple y el motor `coreai-pipelined` para GPU, con un bucle de decodificación sin bucles, muestreo argmax en GPU, crecimiento de caché KV on-device y sin kernels personalizados.

Su relevancia radica en que demuestra que un LLM de 2B puede ejecutarse íntegramente en dispositivos Apple con rendimiento competitivo: según la model card, alcanza 160,8 tok/s en decodificación sobre un M4 Max y 28-30 tok/s en un iPhone 17 Pro, con fidelidad numérica verificada frente al oráculo fp32 de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GDN: 18 capas de atención lineal + 6 capas de atención completa |
| Parametros totales | 2B (heredados de Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8hu (int8 con head unificada), block32 simétrico; bundle `qwen3_5_2b_decode_int8hu_block32_sym` |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (bundle de Apple Core AI); exportado desde PyTorch con `coreai-torch` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura híbrida GDN (Gated Delta Network) que combina 18 capas de atención lineal con 6 capas de atención completa, lo que reduce el coste computacional de la atención en secuencias largas manteniendo capacidad de recuperación de contexto. La conversión a Core AI no modifica los pesos del modelo original: se re-exporta el grafo con `coreai.llm.export` hacia un bundle `.aimodel` ejecutable en GPU o Neural Engine.

El bundle de decodificación utiliza el motor `coreai-pipelined` con un export sin bucles (loop-free), codificación asíncrona, muestreo argmax en GPU, crecimiento de la caché KV en el dispositivo y cero kernels personalizados. La versión `gpu-pipelined-b2/` se re-exportó con `coreai-core 1.0.0b2` para ser cargable en la toolchain beta 3 de OS 27; el árbol b1 original se conserva para aplicaciones existentes. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en modo chat multi-turno mediante `ChatSession`, que mantiene el historial de conversación entre turnos.
- Streaming de tokens con `streamResponse(to:)`.
- Decodificación greedy con salidas token-idénticas al bundle fp16-head.
- Operaciones de alto nivel a través de CoreAIOps (por ejemplo, `CoreAI.summarize`).
- Integración con la API `LanguageModelSession` de Apple FoundationModels mediante `KitLanguageModel`, lo que permite sustituir el modelo del sistema por este bundle.
- Tool calling y generación guiada: dependen del dialecto del modelo y de un motor secuencial compatible; la model card remite a la matriz de soporte de CoreAIKit antes de usarlos.
- Ejecución totalmente on-device, sin conexión de red.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de chat offline en iOS y macOS: el bundle se integra con `ChatSession` de CoreAIKit y mantiene el historial multi-turno, lo que permite construir asistentes que funcionan sin conexión en iPhone 17 Pro a 28-30 tok/s.
- Resumen de texto en el dispositivo: la operación `CoreAI.summarize` de CoreAIOps descarga el modelo en el primer uso y ejecuta el resumen localmente, adecuado para aplicaciones de notas o correo que no pueden enviar contenido a la nube.
- Sustitución del modelo integrado de FoundationModels: `KitLanguageModel` permite reutilizar el código de `LanguageModelSession` existente y cambiar a Qwen3.5-2B cuando el modelo del sistema no basta, sin reescribir la sesión.
- Procesamiento por lotes en macOS: el CLI `chat-cli` de ChatDemo permite ejecutar prompts de forma headless en un Mac con M4 Max a 160,8 tok/s de decodificación, útil para tareas de generación masiva en local.
- Prototipado de agentes on-device: la combinación de tool calling (sujeto a compatibilidad de dialecto) y ejecución local permite experimentar con agentes que no dependen de APIs externas.
- Evaluación y benchmarking de runtime: el bundle es el artefacto medido en DeviceMark y en el protocolo de apple-silicon-llm-bench, por lo que sirve como referencia para comparar Core AI frente a MLX en el mismo hardware.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en GPU o Neural Engine local, el modelo es adecuado para escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

| Superficie | Prefill (S=1) | Decode |
|---|---:|---:|
| M4 Max (release `llm-benchmark`, p=128 g=256) | 161,2 | 160,8 tok/s |
| iPhone 17 Pro (one-shot runner, 2 runs × 2 trials) | 29,7-30,3 | 28-30 tok/s |

Datos adicionales de la model card:

- DeviceMark (bundle `int8hu`): iPhone 17 Pro 29 tok/s; Mac M4 Max 165 tok/s.
- Fidelidad numérica: 16/16 en top-1 teacher-forced de un solo paso frente al oráculo fp32 de Hugging Face, con paso de decodificación sembrado con la caché de HF.
- Las secuencias en iPhone son 24/24 token-idénticas a las del Mac GPU en ambos prompts fijos.
- El puerto CoreML de qwen3.5-2B rinde aproximadamente 27 tok/s en iPhone 17 Pro, por debajo de este bundle.
- Referencia de contexto: Qwen3-8B 4-bit decodifica a 94 tok/s en GPU M4 Max con Core AI, frente a 90 tok/s con MLX bajo el mismo protocolo.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 17,0 GB; el bundle de decodificación cuantizado en int8hu es el artefacto recomendado para dispositivos.
- GPU recomendadas: Apple Silicon (M4 Max medido); iPhone 17 Pro medido como dispositivo móvil.
- Compatibilidad con GPU de consumo: el modelo está pensado para hardware Apple; no se proporcionan datos para GPU NVIDIA o AMD.
- Opciones de despliegue: runtime Core AI en iOS 27 / macOS 27; CoreAIKit 0.8.0 con ChatDemo (GUI y CLI); Xcode 27A266a según el `.xcode-pin` de la release; toolchain beta 3 de OS 27 para el bundle b2.
- Latencia y throughput: 160,8 tok/s de decodificación y 161,2 de prefill en M4 Max; 28-30 tok/s en iPhone 17 Pro.
- Requisito de sistema: los bundles b1 fallan al cargar en la toolchain beta 3 con un error de IR versionado; debe usarse el bundle b2 en ese entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-CoreAI (este) | 2B | no disponible | 160,8 tok/s decode en M4 Max; 28-30 tok/s en iPhone 17 Pro | Apache 2.0 | Hugging Face, formato `.aimodel` |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos PyTorch |
| Puerto CoreML de qwen3.5-2B | 2B | no disponible | ~27 tok/s en iPhone 17 Pro | no disponible | no disponible |
| Qwen3-8B 4-bit en Core AI | 8B | no disponible | 94 tok/s decode en M4 Max GPU | no disponible | no disponible |

La comparativa se limita a los datos citados en la model card; no se dispone de información sobre otros modelos de 2B comparables en el mismo runtime.

## Limitaciones y advertencias

- El modelo es una conversión de formato, no un modelo nuevo: hereda los sesgos, el riesgo de alucinación y las limitaciones del Qwen3.5-2B original, sobre los que no se aporta información.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Tool calling y generación guiada no están garantizados: dependen del dialecto del modelo y de un motor secuencial compatible; hay que consultar la matriz de soporte de CoreAIKit.
- Requiere iOS 27 / macOS 27 y Xcode 27A266a; los bundles b1 no cargan en la toolchain beta 3 (error de IR versionado), por lo que en ese entorno es obligatorio el bundle b2.
- El repositorio pesa 17,0 GB, lo que puede ser prohibitivo para descargas en dispositivos con poco almacenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3.5-2B.
- El autor es un usuario individual (mlboydaisuke) y el modelo tiene 1 like y 604 descargas; no hay evidencia de validación comunitaria extensa más allá de las comprobaciones del zoo de Core AI.
- No se han publicado benchmarks académicos que permitan evaluar calidad de razonamiento, código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/qwen3.5-2B-CoreAI
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- DeviceMark: https://devicemark.github.io/
- Datos de DeviceMark: https://huggingface.co/datasets/devicemark/results
- apple-silicon-llm-bench: https://github.com/john-rocky/apple-silicon-llm-bench
- coreai-model-zoo: https://github.com/john-rocky/coreai-model-zoo
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit#readme
- ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
