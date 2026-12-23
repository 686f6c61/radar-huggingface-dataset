# mlboydaisuke/Qwen3.6-35B-A3B-CoreAI

## Resumen
Qwen3.6-35B-A3B-CoreAI es la conversión al runtime Core AI de Apple (`.aimodel`) del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario mlboydaisuke. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, pensado para ejecución local en dispositivos Apple (GPU Metal y Neural Engine) bajo iOS 27 / macOS 27.

El interés técnico principal de este bundle es un kernel personalizado `gather_qmm` implementado con `TorchMetalKernel` que, a diferencia del operador `GatherMM` nativo, solo lee los slabs de peso de los 8 expertos enrutados (8 de 256) en lugar de los 256, lo que reduce el ancho de banda efectivo al de un modelo de ~3B activos y multiplica por 2,1 la velocidad de decodificación (de 30,9 a 64,9 tok/s) sin cambios de calidad respecto al bundle int8 estándar.

La relevancia actual radica en que demuestra que un MoE de 35B puede ejecutarse a velocidades interactivas en hardware de consumo Apple mediante kernels específicos que evitan el cuello de botella de lectura de pesos, algo crítico para despliegues on-device sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: GatedDeltaNet + gated-attention con MoE disperso (256 expertos, top-8 + experto compartido) |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 simétrico lineal con bloques-K de 32 (`sym8`); referencia fp16/bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (bundle Core AI); repo de 112,0 GB |

## Arquitectura y entrenamiento
El modelo base Qwen3.6-35B-A3B emplea un cuerpo híbrido que combina capas GatedDeltaNet (atención lineal con estado recurrente) y capas de gated-attention, sobre un Mixture-of-Experts disperso de 256 expertos con selección top-8 más un experto compartido siempre activo. Esta configuración permite 35B parámetros totales con solo ~3B activos por token, lo que reduce el coste computacional por token a costa de un mayor footprint de memoria.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens, ni si se aplicaron etapas de RLHF o DPO. La innovación destacable de este bundle concreto es el kernel `gather_qmm`: Apple `GatherMM` realiza un matmul denso que lee los pesos de los 256 expertos en cada token, saturando el ancho de banda; el kernel personalizado recibe los índices enrutados como entrada y solo lee los 8 slabs correspondientes, alcanzando 64,9 tok/s frente a 30,9 tok/s. Según la model card, la cuantización `sym8` es bit-exacta respecto al receta int8 estándar (0 flips introducidos frente a fp16 en 18 muestras, frente a 14/16 del GatherMM int8).

## Capacidades
- Generación de texto en modo chat multi-turno mediante `ChatSession` y streaming con `streamResponse(to:)`.
- Razonamiento y respuesta a instrucciones propias de la familia Qwen3.6 (capacidades específicas de thinking mode no confirmadas en la información disponible).
- Ejecución completamente on-device en GPU Metal y Neural Engine de Apple.
- Integración con la API `FoundationModels` de Apple vía `KitLanguageModel` (sustitución de modelo en `LanguageModelSession`).
- Tool calling y guided generation: la model card advierte que dependen del dialecto del modelo y de un motor secuencial compatible, y remite a la matriz de soporte de CoreAIKit; no se confirma su disponibilidad para este bundle.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Asistentes conversacionales offline en macOS/iOS: el modelo mantiene historial multi-turno con `ChatSession` y decodifica a ~65 tok/s en un M4 Max, lo que permite conversaciones interactivas sin conexión ni envío de datos a la nube.
- Resumen de documentos locales: mediante la operación `CoreAI.summarize(text, options: .model("qwen3.6-35b-a3b"))` de CoreAIKit, se pueden resumir textos dentro de una app sin infraestructura de servidor.
- Automatización headless en macOS: el CLI `chat-cli --model qwen3.6-35b-a3b` permite integrar el modelo en scripts de agentes o pipelines locales invocando el binario en modo release.
- Privacidad en aplicaciones empresariales: al ejecutarse íntegramente en el dispositivo, es adecuado para flujos con datos sensibles (sanidad, legal, RRHH) donde no se permite salida a servicios externos.
- Prototipado de apps Apple con FoundationModels: `KitLanguageModel` permite sustituir el modelo integrado del sistema por este bundle sin reescribir la lógica de sesión.
- Investigación sobre MoE on-device: el kernel `gather_qmm` sirve como referencia reproducible para medir el impacto del enrutado selectivo en el ancho de banda y comparar con MLX (90 tok/s reportados bajo el mismo protocolo para Qwen3-8B 4-bit).
- Evaluación comparativa de runtimes: el repositorio `apple-silicon-llm-bench` permite contrastar Core AI frente a MLX en el mismo hardware y protocolo.

## Benchmarks y rendimiento
La model card reporta únicamente métricas de velocidad y fidelidad de cuantización, no benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Decodificacion con kernel `gather_qmm` | 64,9 tok/s |
| Decodificacion con `GatherMM` nativo | 30,9 tok/s |
| Mejora | 2,1x |
| Flips de cuantizacion `sym8` vs fp16 | 0/18 |
| Flips del GatherMM int8 vs oraculo bf16 | 14/16 |
| Referencia Qwen3-8B 4-bit en M4 Max (Core AI) | 94 tok/s |
| Referencia Qwen3-8B 4-bit en M4 Max (MLX) | 90 tok/s |

No se han publicado resultados de benchmarks de calidad (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada: el bundle Mac ocupa ~37 349 MB en descarga (repo completo de 112,0 GB); requiere un Mac con al menos 48 GB de memoria unificada para cargarlo con margen.
- GPU recomendadas: Apple Silicon de gama alta (M4 Max confirmado en las cifras de rendimiento); no se especifican cifras para M1/M2/M3 ni para Neural Engine.
- GPU de consumo NVIDIA: no aplicable; el formato `.aimodel` solo se ejecuta en el runtime Core AI de Apple (iOS 27 / macOS 27).
- Opciones de despliegue: Core AI runtime con Xcode 27 (build 27A266a), CoreAIKit 0.8.0 vía SPM, ChatDemo (GUI y CLI `chat-cli`), y operaciones de alto nivel con `CoreAIOps`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 64,9 tok/s en decodificación sobre M4 Max GPU; medir siempre en configuración Release (Debug es ~3x más lento por trabajo de host por token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-CoreAI | 35B totales / ~3B activos | no disponible | 64,9 tok/s (M4 Max, `gather_qmm`) | Apache 2.0 | Core AI (Apple) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, formato original |
| Qwen3-8B 4-bit (Core AI) | 8B densos | no disponible | 94 tok/s (M4 Max) | no disponible | Core AI (Apple) |
| Qwen3-8B 4-bit (MLX) | 8B densos | no disponible | 90 tok/s (M4 Max) | no disponible | MLX |

El bundle CoreAI ofrece mayor capacidad de parámetros totales que Qwen3-8B a costa de menor velocidad (64,9 frente a 94 tok/s) y mayor requisito de memoria (~37 GB frente a un modelo 8B cuantizado a 4 bits).

## Limitaciones y advertencias
- Solo ejecutable en el runtime Core AI de Apple (iOS 27 / macOS 27); no es portable a CUDA, ROCm ni CPU genérica.
- Requiere Xcode 27 y la versión exacta de CoreAIKit (0.8.0) y build 27A266a; versiones distintas pueden romper la integración.
- Tool calling y guided generation no están confirmados para este bundle: dependen del dialecto del modelo y de un motor secuencial compatible.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse una ventana concreta en producción.
- Los idiomas soportados no están documentados; no se garantiza cobertura multilingüe más allá de lo que herede del modelo base.
- Riesgo de alucinación y sesgos: no hay evaluación publicada de calidad ni de sesgos para este bundle; al ser una cuantización int8, la fidelidad respecto al modelo base está verificada solo en 18 muestras.
- El repo ocupa 112,0 GB y la primera ejecución descarga ~37 GB; planificar espacio en disco y gestión de caché en Application Support.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.6-35B-A3B y del runtime propietario de Apple.
- El modelo no tiene fila en el leaderboard DeviceMark, por lo que no hay comparación independiente de rendimiento on-device.

## Enlaces
- Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.6-35B-A3B-CoreAI
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Core AI model zoo: https://github.com/john-rocky/coreai-model-zoo
- Ficha completa en el zoo: https://github.com/john-rocky/coreai-model-zoo/blob/main/zoo/qwen3.6.md
- CoreAIKit: https://github.com/john-rocky/coreai-kit
- ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- DeviceMark: https://devicemark.github.io/
