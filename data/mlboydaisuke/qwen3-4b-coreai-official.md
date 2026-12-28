# mlboydaisuke/qwen3-4b-CoreAI-official

## Resumen

Qwen3-4B-CoreAI-official es un paquete de pesos preconvertidos del modelo Qwen3-4B de Alibaba (4.000 millones de parametros) al formato `.aimodel` de Apple Core AI, el runtime de inferencia en dispositivo que sustituye a Core ML en iOS 27 y macOS 27. Lo publica el usuario mlboydaisuke en Hugging Face, a partir de la receta oficial de exportacion de Apple (`coreai-models`), sin modificar el modelo base.

El interes practico del repositorio no esta en el modelo en si, sino en el artefacto: evita al desarrollador tener que ejecutar la exportacion, un proceso que segun la propia model card alcanzo un pico de unos 19 GB de memoria en Linux con `coreai-models` 1.0.0. Incluye tres variantes (macOS dinamica int4, macOS con `coreai-models` 1.0.0 e iOS estatica con contexto de 4096 y cuantizacion mixta 4/8 bits con paletizado) junto con hashes SHA-256 para verificar integridad.

Es relevante ahora porque Core AI es la via de Apple para ejecutar LLM en GPU o Neural Engine de los chips Apple Silicon, y las cifras publicadas en junio de 2026 muestran velocidades competitivas frente a MLX (94 tok/s para Qwen3-8B en M4 Max frente a 90 tok/s con MLX bajo el mismo protocolo). La licencia del paquete es Apache-2.0, heredada del modelo base Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B); exportado a `.aimodel` para Core AI |
| Parametros totales | 4.000 millones (modelo base Qwen/Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 en el bundle de iOS; dinamica sin limite publicado en los bundles de macOS |
| Tipos de cuantizacion | int4 (bundles macOS); mixta 4/8 bits con paletizado (bundle iOS) |
| Idiomas soportados | no disponibles en la informacion del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (bundles Core AI); el repo ocupa 11,8 GB |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: son exportaciones del modelo Qwen3-4B oficial de Alibaba, un transformer denso de 4.000 millones de parametros. La transformacion consiste en pasar los pesos a traves del exportador `coreai.llm.export` de Apple (paquete `coreai-torch`), que compila el grafo a un programa MLIR (`.mlirb`) ejecutable en la GPU o en el Neural Engine de Apple Silicon. Segun la model card, el resultado de la exportacion no es una funcion pura de la receta: el mismo comando probado con Qwen3-0.6B produjo un programa distinto en macOS 26 que en la beta de macOS 27, lo que justifica publicar los artefactos con sus hashes en lugar de confiar solo en la receta.

No hay informacion en la ficha sobre la composicion del dataset de entrenamiento de Qwen3-4B, el numero de tokens, ni si hubo RLHF o DPO; esos datos corresponderian a la model card original de Qwen. Como innovacion tecnica del paquete cabe destacar la estrategia de cuantizacion diferenciada por plataforma: int4 simple en macOS (donde la memoria es menos restrictiva) y mixta 4/8 bits con paletizado en iOS, ademas de fijar la ventana de contexto en 4096 tokens en el bundle movil para acotar el consumo de memoria.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante `ChatSession`, que conserva el historial entre llamadas a `respond(to:)`.
- Streaming de tokens con `streamResponse(to:)`.
- Ejecucion completamente en dispositivo, sin conexion de red, sobre GPU o Neural Engine de Apple Silicon.
- Operaciones de alto nivel a traves de CoreAIOps (por ejemplo, `CoreAI.summarize(text)`), con descarga automatica del modelo en el primer uso.
- Integracion en apps iOS/macOS mediante Swift Package Manager (CoreAIKit 0.8.0) y en agentes o modo headless mediante el CLI `chat-cli`.
- Capacidades de razonamiento, codigo o matematicas del Qwen3-4B base: no disponibles de forma explicita en la informacion del repositorio.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no lista idiomas.

## Casos de uso

- Asistente conversacional offline en iOS: con el bundle `ios/` (contexto de 4096 y cuantizacion mixta 4/8 bits) y `ChatSession` se puede construir un chat multi-turno que no sale del dispositivo, adecuado para apps con requisitos de privacidad.
- Resumen de texto en la app: la operacion `CoreAI.summarize` descarga el modelo en el primer uso y devuelve un resumen sin que el desarrollador gestione sesiones ni el ciclo de vida del modelo.
- Procesamiento por lotes en macOS: el bundle `macos/` con decodificacion a 145,4 tok/s en M4 Max permite ejecutar tareas de generacion masiva en local desde un CLI (`chat-cli --model qwen3-4b`), util para pipelines de analisis de documentos.
- Funciones de escritura asistida en apps de productividad para macOS: redaccion y reformulacion de texto dentro de la app, con la ventaja de que el peso del modelo se descarga una sola vez (~2.279 MB en Mac) y queda en cache local.
- Automatizacion de agentes en local: el CLI en modo headless permite invocar el modelo desde scripts y flujos de trabajo sin interfaz grafica, manteniendo los datos en la maquina.
- Evaluacion comparativa de runtimes: el repositorio sirve para reproducir las mediciones de `apple-silicon-llm-bench` frente a MLX usando los hashes publicados como referencia de integridad.
- Prototipado de apps con Core AI: sirve como caso de referencia para entender el flujo de exportacion y despliegue de un LLM en el runtime de Apple antes de portar modelos propios.

## Benchmarks y rendimiento

La model card incluye mediciones de junio de 2026 con el benchmark oficial de Apple `llm-benchmark` (decodificacion greedy) en Mac y una app de prueba con los mismos recuentos de tokens en iPhone. La tabla aparece truncada en la informacion disponible; los datos legibles son:

| Bundle | Protocolo | Decode tok/s | Prefill | Carga en caliente |
|---|---|---:|---:|---:|
| macos | M4 Max, 512p/1024g | 145,4 | 1,63 (valor truncado) | no disponible |

Como referencia del mismo informe, Qwen3-8B 4-bit alcanza 94 tok/s en la GPU de un M4 Max frente a 90 tok/s con MLX bajo el mismo protocolo (macOS 27 beta 26A5353q). No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este paquete.

## Requisitos de hardware

- Inferencia en Mac: solo requiere RAM suficiente para mapear el artefacto en memoria; el peso descargado es de unos 2.279 MB para macOS.
- Inferencia en iPhone: descarga de unos 2.502 MB; requiere el entitlement `com.apple.developer.kernel.increased-memory-limit`.
- Exportacion (no necesaria si se usan los bundles): pico de unos 19 GB de memoria en Linux con `coreai-models` 1.0.0; la exportacion del modelo de 20B se hizo en un Mac de 128 GB.
- GPU compatibles: GPU o Neural Engine de Apple Silicon; las mediciones publicadas son en M4 Max.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con RAM suficiente para el bundle; no aplica a GPU NVIDIA/AMD porque Core AI es un runtime de Apple.
- Opciones de despliegue: CoreAIKit 0.8.0 via Swift Package Manager, ChatDemo (GUI y CLI `chat-cli`), y el propio exportador `coreai.llm.export` para generar los bundles. No hay soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 145,4 tok/s de decodificacion en M4 Max con el bundle macOS bajo el protocolo 512p/1024g (junio de 2026). Compilar en Release; en Debug la carga por token en CPU es unas 3 veces mas lenta.
- Requisitos de entorno: Xcode 27A266a (segun el archivo `.xcode-pin` de la release) y macOS 27 / iOS 27.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Core AI (este) | 4.000 M | 4096 en iOS; dinamico en macOS | 145,4 tok/s decode en M4 Max (bundle macOS) | Apache-2.0 | Hugging Face, formato `.aimodel` |
| Qwen3-8B 4-bit (referencia del informe) | 8.000 M | no disponible | 94 tok/s en M4 Max GPU (Core AI); 90 tok/s con MLX | Apache-2.0 (modelo base) | Bundles Core AI / MLX |
| Qwen3-4B original | 4.000 M | no disponible en esta ficha | no disponible | Apache-2.0 | Hugging Face, safetensors/GGUF |

La comparativa con modelos de otros runtimes (llama.cpp, MLX) no esta documentada en la informacion disponible salvo la cifra de MLX para Qwen3-8B citada arriba.

## Limitaciones y advertencias

- Dependencia total del ecosistema Apple: los bundles solo se ejecutan en iOS 27 / macOS 27 con Core AI; no son utilizables en Linux, Windows ni GPU NVIDIA.
- Fragilidad de la exportacion: la model card advierte de que un `.aimodel` no es una funcion pura de la receta y que el mismo comando produjo programas distintos entre macOS 26 y la beta de macOS 27; hay que confiar en los hashes publicados.
- Las velocidades publicadas se midieron en junio de 2026 sobre archivos anteriores; los hashes corresponden a los archivos actuales, por lo que las cifras pueden no reflejar el rendimiento exacto de los bundles vigentes.
- El bundle de iOS fija el contexto en 4096 tokens y usa cuantizacion mixta 4/8 bits, lo que puede degradar la calidad frente al int4 puro o al modelo en precision completa.
- Riesgo de alucinacion y sesgos del Qwen3-4B base: no documentados en la informacion disponible; deben consultarse en la model card de Qwen/Qwen3-4B.
- Idiomas soportados no declarados en el repositorio; no se garantiza un comportamiento multilingue concreto.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias de Apple (Core AI, coreai-models, CoreAIKit) que puedan imponer restricciones adicionales.
- El repositorio tiene 280 descargas y 0 likes, sin fila en el leaderboard DeviceMark; el soporte de la comunidad es minimo.
- El proceso de exportacion exige mucha memoria (~19 GB en Linux para este modelo), por lo que regenerar los bundles en equipos modestos no es viable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/qwen3-4b-CoreAI-official
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Receta oficial de exportacion de Apple: https://github.com/apple/coreai-models
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Metodologia de lowering de la exportacion Core AI: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Leaderboard DeviceMark: https://devicemark.github.io/
