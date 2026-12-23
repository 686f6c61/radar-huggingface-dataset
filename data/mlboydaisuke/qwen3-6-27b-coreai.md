# mlboydaisuke/Qwen3.6-27B-CoreAI

## Resumen

Qwen3.6-27B-CoreAI es un bundle de inferencia listo para ejecutar del modelo denso Qwen/Qwen3.6-27B, convertido por el usuario mlboydaisuke al runtime Core AI de Apple (sucesor de Core ML en iOS 27 / macOS 27). El paquete incluye el bundle `.aimodel`, el `metadata.json` y el tokenizador, con un tamaño de repositorio de 59,6 GB y unas descargas de primera ejecución de aproximadamente 29.803 MB en Mac.

El modelo base es un decoder híbrido Qwen3.5 de 27.000 millones de parámetros completamente denso, con 64 capas que intercalan mixers de atención lineal GatedDeltaNet y atención completa con puerta (intercalado 3:1), cabezas GQA 24 query / 4 KV y un FFN denso `MLP(17408)` sin MoE. Frente a su hermano Qwen3.6-35B-A3B-CoreAI (MoE con unos 3B activos), este modelo lee todos los parámetros en cada token, lo que implica calidad de modelo denso grande a costa de mayor ancho de banda de memoria.

Su relevancia radica en que permite ejecutar un modelo de clase 27B de forma local y offline en hardware Apple Silicon mediante el runtime Core AI, orientado a GPU y Neural Engine, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido Qwen3.5: 64 capas con intercalado 3:1 de GatedDeltaNet (atención lineal) y atención completa con puerta; FFN denso MLP(17408); cabeza `lm_head` sin atar de vocabulario 248320 |
| Parametros totales | 27B (todos densos) |
| Parametros activos | No aplica (modelo denso, sin MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Bundle int8 con bloque 32 simétrico (`decode_int8hu_block32_sym`); el bundle ocupa 28 GB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle Core AI `.aimodel` + `metadata.json` + tokenizador (runtime `coreai`, librería CoreAI) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura híbrida Qwen3.5: 64 capas que combinan mixers de atención lineal GatedDeltaNet con atención completa con puerta en proporción 3:1. La atención completa usa `head_dim` 256, GQA con 24 cabezas query y 4 cabezas KV, mRoPE parcial con theta 1e7 y puerta de salida swish. La parte lineal (GatedDeltaNet) emplea 48 cabezas de valor sobre 16 cabezas de clave (GVA: cada cabeza k/q se comparte entre tres cabezas de valor, frente a las dos del modelo 35B-A3B). Cada FFN es un `MLP(17408)` denso, sin expertos ni router, y la cabeza de salida `lm_head` no está atada al embedding.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La conversión a Core AI se realizó con `coreai-torch` (exportación de LLM mediante `coreai.llm.export`) y produce un bundle de decodificación sin bucles ("decode-only loop-free") optimizado para el pipeline de GPU de Apple. El bundle está cuantizado a int8 con bloques de 32 y simetría, reduciendo el peso a 28 GB.

## Capacidades

- Generación de texto en inglés, orientada a conversación multi-turno mediante sesiones (`ChatSession`) que conservan el historial.
- Decodificación en streaming token a token (`streamResponse`).
- Ejecución completamente en dispositivo (on-device) y offline en GPU o Neural Engine de Apple Silicon.
- Integración con la API `FoundationModels` de Apple mediante `KitLanguageModel`, sustituyendo el modelo del sistema con una línea de código.
- Soporte de tool calling sujeto al dialecto del modelo (según la matriz de compatibilidad de CoreAIKit).
- Generación guiada (guided generation) si se dispone de un motor secuencial compatible.
- Operaciones de alto nivel vía CoreAIOps (por ejemplo, `CoreAI.summarize` con `options: .model("qwen3.6-27b")`).
- Capacidades de razonamiento y código: no documentadas explícitamente en la información disponible.

## Casos de uso

- Asistentes conversacionales offline en macOS/iOS: el modelo se integra en una app mediante `ChatSession`, manteniendo el historial entre turnos con `respond(to:)` y ofreciendo respuestas generadas íntegramente en el dispositivo sin conexión a red.
- Resumen de documentos local: la operación `CoreAI.summarize(text, options: .model("qwen3.6-27b"))` permite resumir textos en una sola llamada sin gestionar sesiones ni descargas manuales, adecuada para apps de notas o correo con requisitos de privacidad.
- Sustituto del modelo integrado de FoundationModels: cuando el modelo del sistema resulta insuficiente, `KitLanguageModel` permite cambiar a este bundle de 27B manteniendo el código de sesión, útil para apps que necesitan mayor calidad de generación sin salir del ecosistema Apple.
- Agentes y ejecución headless en macOS: el CLI `chat-cli --model qwen3.6-27b` permite lanzar prompts desde scripts y pipelines de automatización local, con la ventaja de no requerir backend remoto.
- Procesamiento por lotes en estaciones de trabajo Mac: al ser un modelo denso de 27B con decodificación int8, puede emplearse para tareas de generación de texto de alta calidad en local sobre Mac con GPU Apple Silicon, evitando costes de API.
- Prototipado de apps con IA generativa en Xcode: el ejemplo ChatDemo (GUI + CLI) sirve como base para integrar generación de texto en aplicaciones Swift, con el modelo seleccionable desde el selector de modelos del catálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la información disponible. La model card únicamente cita, como referencia del runtime Core AI, que Qwen3-8B en 4 bits decodifica a 94 tok/s en GPU M4 Max, frente a 90 tok/s de MLX bajo el mismo protocolo (fuente: apple-silicon-llm-bench, macOS 27 beta 26A5353q, 2026-06-11). No hay cifras específicas de rendimiento para este bundle de 27B.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el bundle ocupa 28 GB en disco y la primera ejecución descarga unos 29.803 MB en Mac; se necesita memoria unificada suficiente para cargar el modelo int8 completo (cifra exacta de memoria en ejecución no disponible).
- GPU recomendadas: hardware Apple Silicon con GPU o Neural Engine compatible con Core AI (iOS 27 / macOS 27); no se especifican modelos concretos de chip.
- No es compatible con GPU consumer NVIDIA/AMD: el formato `.aimodel` es específico del runtime Core AI de Apple.
- Opciones de despliegue: runtime Core AI mediante CoreAIKit 0.8.0 (SPM: `https://github.com/john-rocky/coreai-kit`), ejemplo ChatDemo (GUI y CLI `chat-cli`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este modelo; la referencia del runtime (94 tok/s para un 8B en 4 bits en M4 Max) no es extrapolable a un 27B denso en int8.
- Nota de rendimiento: medir en configuración Release; en Debug el trabajo por token en host es aproximadamente 3 veces más lento.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-CoreAI | 27B densos | Híbrida Qwen3.5 (GatedDeltaNet + atención completa), bundle Core AI int8 | No disponible | Apache 2.0 | Hugging Face (43 descargas, 1 like) |
| Qwen3.6-35B-A3B-CoreAI | 35B totales, ~3B activos | MoE disperso, bundle Core AI | No disponible | No disponible | Hugging Face (repo hermano del mismo autor) |
| Qwen/Qwen3.6-27B | 27B densos | Híbrida Qwen3.5 | No disponible | No disponible | Hugging Face (modelo base original) |

La diferencia clave frente al 35B-A3B es la densidad: el 27B lee todos los parámetros por token (sin router ni expertos), mientras que el MoE activa aproximadamente 3B. Frente al modelo base original, este bundle añade la cuantización int8 con bloques de 32 y el formato `.aimodel` para ejecución en dispositivo Apple.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés (`language: en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: la longitud de contexto no se especifica en la información disponible, por lo que no debe asumirse una ventana concreta en producción.
- Plataforma: el bundle depende de Core AI (iOS 27 / macOS 27) y de Xcode 27 (build 27A266a según el pin de la release); no es portable a otros runtimes ni a hardware no Apple.
- Dependencia de terceros: la integración práctica requiere CoreAIKit 0.8.0 y sus ejemplos; el tool calling y la generación guiada dependen del dialecto del modelo y de un motor secuencial compatible, según la matriz de soporte del kit.
- Descarga y almacenamiento: la primera ejecución descarga unos 29.803 MB y el repositorio ocupa 59,6 GB, lo que exige espacio en disco y conectividad inicial.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen/Qwen3.6-27B, no detalladas aquí.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación en la información proporcionada; al ser un modelo de 27B denso sin datos de benchmarks publicados, la calidad real en tareas concretas debe validarse empíricamente.
- Madurez: el modelo tiene 43 descargas y 1 like, y no figura en el leaderboard DeviceMark, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.6-27B-CoreAI
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repo hermano MoE: https://huggingface.co/mlboydaisuke/Qwen3.6-35B-A3B-CoreAI
- CoreAIKit: https://github.com/john-rocky/coreai-kit
- CoreAIKit 0.8.0 (README): https://github.com/john-rocky/coreai-kit#readme
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- DeviceMark: https://devicemark.github.io/
