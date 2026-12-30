# mlboydaisuke/mistral-7b-v0.3-CoreAI-official

## Resumen

Mistral 7B Instruct v0.3 — exportación oficial de Apple Core AI es un bundle `.aimodel` preconvertido del modelo Mistral 7B Instruct v0.3 de Mistral AI, preparado por el usuario mlboydaisuke a partir de la receta de exportación oficial de Apple (`apple/coreai-models`). No se trata de un modelo nuevo: es el mismo Mistral 7B Instruct v0.3, de 7.200 millones de parámetros, cuantizado a 4 bits (int4) para ejecutarse en el runtime Core AI de Apple, el sucesor de Core ML que llega en iOS 27 y macOS 27.

Su relevancia es práctica: permite ejecutar un LLM de 7B en inferencia local sobre hardware Apple Silicon (GPU o Neural Engine) sin necesidad de compilar ni convertir nada. Según las mediciones publicadas por el autor con el benchmark oficial de Apple (`llm-benchmark`, decodificación greedy), el bundle alcanza 101,7 tok/s de decodificación en un M4 Max, con 976 tok/s de prefill, 0,56 s de carga en caliente y un pico de RSS de 8,3 GB.

Es un artefacto orientado a desarrolladores de ecosistema Apple (Swift, CoreAIKit) que quieren integración on-device con privacidad total, sin depender de API remotas. El modelo hereda la licencia Apache 2.0 del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B), exportado a formato `.aimodel` de Core AI |
| Parametros totales | 7.000 millones (Mistral 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion (el modelo base Mistral 7B v0.3 soporta 32.768 tokens; no confirmado en el bundle) |
| Tipos de cuantizacion | int4 (unicamente el bundle `macos/` publicado) |
| Idiomas soportados | No disponible en la informacion (el base es multilingue: ingles, frances, espanol, aleman, italiano, portugues, neerlandes, polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (bundle Core AI con `main.mlirb`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral 7B Instruct v0.3, un transformer decoder-only denso de 7.000 millones de parámetros con atención de ventana deslizante y cabeceo por grupos (GQA), afinado para instrucciones. El artefacto publicado no entrena nada nuevo: es una conversión de los pesos del base mediante `coreai-torch` (versión 0.4.0) y `coreai-opt` (0.2.0), ejecutando el comando `uv run coreai.llm.export mistral-7b-instruct-v0.3` de la receta oficial de `apple/coreai-models` (commit `b1cb71b`), con cuantización int4.

El entorno exacto de exportación está documentado: macOS 27.0 beta (build 26A5353q), Xcode 27.0 (27A5194q), `coreai-core 1.0.0b1`, `torch 2.9.0`. El autor advierte de que un `.aimodel` no es una función pura de la receta: el mismo comando de exportación puede generar un programa distinto segun la version del sistema operativo (hay un caso documentado con Qwen3-0.6B entre macOS 26 y macOS 27 beta). Por eso publica hashes SHA-256 del `main.mlirb` (`4aadb8705206881e2f232ddb6de2335e575ec013355c85a9b77ba2abfdf6a4cd`) como fuente de verdad reproducible. La conversión original requiere un Mac con mucha RAM (el autor menciona 128 GB para una exportación de 20B); la ejecución solo necesita RAM suficiente para mapear el artefacto.

## Capacidades

- Generación de texto e instrucciones conversacionales multi-turno (el bundle conserva el comportamiento Instruct del base).
- Razonamiento y matemáticas de nivel 7B, con las limitaciones propias del tamaño.
- Generación de código (capacidad inherente de Mistral 7B Instruct, no verificada de forma específica en el bundle).
- Ejecución 100 % on-device: sin llamadas de red, con privacidad de datos por diseño.
- Integración con Swift via CoreAIKit 0.8.0: `ChatSession` con historial persistente entre turnos y `streamResponse(to:)` para streaming token a token.
- Operaciones de alto nivel en una línea: por ejemplo `CoreAI.summarize(text, options: .model("mistral-7b-v0.3"))`.
- Uso headless / CLI en macOS via `chat-cli --model mistral-7b-v0.3 --prompt ...`.
- No hay evidencia en la información proporcionada de soporte de tool calling, function calling, modo visión, audio ni agentes multi-paso.

## Casos de uso

- Asistente de chat offline en macOS: el bundle se arranca con CoreAIKit y mantiene historial en `ChatSession`; adecuado para entornos con requisitos de privacidad donde no se puede salir a una API.
- Resumen de documentos locales: la operación `CoreAI.summarize` permite resumir texto sin salir del dispositivo; el pico de RSS de 8,3 GB indica que cabe en Macs modernos con 16 GB o más.
- Automatización headless en pipelines de macos: el CLI `chat-cli` permite encadenar prompts en scripts de shell y procesos batch, con 101,7 tok/s en M4 Max para tareas de volumen.
- Prototipado de apps iOS 27 / macOS 27: sirve para validar experiencias de chat on-device antes de integrar un modelo propio exportado con la misma receta.
- Evaluación comparativa de runtimes: útil como referencia reproducible (hash publicado) para comparar Core AI frente a MLX o llama.cpp en el mismo hardware.
- Procesamiento de texto intradepartamento (documentación interna, correos, borradores) en equipos Apple sin exposición de datos a terceros.

## Benchmarks y rendimiento

Mediciones publicadas por el autor con el benchmark oficial `llm-benchmark` de Apple, decodificación greedy:

| Bundle | Protocolo | Decode (tok/s) | Prefill (tok/s) | Carga en caliente | Pico RSS |
|---|---|---:|---:|---:|---:|
| macos (int4) | M4 Max, 512p/1024g | 101,7 | 976 | 0,56 s | 8,3 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor señala que las cifras de velocidad se midieron sobre archivos anteriores y que los hashes publicados corresponden a los archivos actuales; también menciona, como referencia del runtime, que Qwen3-8B 4-bit alcanza 94 tok/s en M4 Max GPU frente a 90 tok/s de MLX bajo el mismo protocolo.

## Requisitos de hardware

- VRAM/RAM: el bundle pesa ~4.078 MB según la model card; el pico de RSS medido es de 8,3 GB, por lo que se recomienda al menos 16 GB de memoria unificada.
- GPU/hardware: probado en Apple Silicon (M4 Max). Teóricamente compatible con otros chips Apple Silicon; no hay mediciones publicadas para ellos en la información disponible.
- No está pensado para GPU consumer x86 (RTX, etc.): es un artefacto exclusivo del runtime Core AI de Apple.
- Despliegue: CoreAIKit 0.8.0 via Swift Package Manager (producto `CoreAIKit`), ejemplo ChatDemo y CLI incluidos; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Requiere macOS 27 con Xcode 27 (build 27A266a fijada en el `.xcode-pin`); no se requieren entitles ni claves de Info.plist en macOS.
- Latencia/throughput: 0,56 s de carga en caliente, 976 tok/s de prefill y 101,7 tok/s de decodificación en M4 Max. Nota del autor: las build de Debug son ~3× más lentas en trabajo de host por token; medir siempre en Release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|---|
| Mistral 7B Instruct v0.3 Core AI (este) | 7.000 M | No disponible en la info | 101,7 tok/s decodificacion en M4 Max | Apache 2.0 | `.aimodel` Core AI (on-device Apple) |
| Qwen3-8B 4-bit (Core AI) | 8.000 M | No disponible | 94 tok/s decodificacion en M4 Max | Apache 2.0 | `.aimodel` Core AI |
| Qwen3-8B 4-bit (MLX) | 8.000 M | No disponible | 90 tok/s decodificacion en M4 Max | Apache 2.0 | MLX |
| Mistral 7B Instruct v0.3 original (HF) | 7.000 M | 32.768 | Calidad no medida en la info | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo reentrenado: cualquier sesgo o limitación de Mistral 7B Instruct v0.3 se traslada intacta (sesgos de entrenamiento, riesgo de alucinación propio de modelos de 7B).
- Solo se distribuye el bundle `macos/` en int4; no hay variantes para iOS, otros niveles de cuantización ni otros formatos.
- El `.aimodel` no es reproducible de forma determinista entre versiones del sistema: el mismo comando de exportación puede producir un programa distinto, por lo que conviene fijar el hash del `main.mlirb`.
- Requiere macOS 27 (versión beta en el momento de la publicación) y Xcode 27; no funciona en versiones anteriores.
- La model card advierte de que las cifras de rendimiento se midieron sobre archivos anteriores y los hashes corresponden a los actuales: no están garantizadas para los archivos publicados.
- La conversión manual con la receta oficial descarga 27 GB (duplica `consolidated.safetensors`); usar el bundle publicado evita ese coste.
- No consta soporte de tool calling, function calling, visión ni agentes; no asumir estas capacidades sin verificación.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones estándar; no hay restricciones adicionales conocidas.
- El repositorio tiene 35 descargas y 0 likes, sin fila en DeviceMark: es un artefacto reciente y sin validación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/mistral-7b-v0.3-CoreAI-official
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Receta de exportación oficial de Apple: https://github.com/apple/coreai-models
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Metodología de exportación (forensics): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- DeviceMark (leaderboard on-device): https://devicemark.github.io/
