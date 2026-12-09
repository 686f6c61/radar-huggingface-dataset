# mlboydaisuke/qwen3-8b-CoreAI-official

## Resumen

Qwen3-8B-CoreAI-official es una exportación preconvertida del modelo Qwen3-8B de Alibaba para el runtime Core AI de Apple, el sucesor de Core ML disponible en iOS 27 y macOS 27. El paquete lo publica el usuario mlboydaisuke en Hugging Face y contiene bundles en formato `.aimodel` generados con la receta oficial de exportación del repositorio apple/coreai-models, sin modificaciones respecto al artefacto de referencia. El objetivo es permitir la inferencia local del modelo en hardware Apple Silicon (GPU o Neural Engine) sin necesidad de ejecutar la conversión, que requiere un Mac con gran cantidad de RAM.

El modelo base es Qwen3-8B, un transformer denso de 8 mil millones de parámetros con licencia Apache 2.0. La versión publicada aquí está cuantizada a int4 y empaquetada como artefacto dinámico para macOS, con un tamaño de descarga de aproximadamente 4.624 MB. Según las mediciones del autor, decodifica a 94,1 tokens por segundo en un M4 Max con una ventana de prefill de 512 tokens y generación de 1024, con un pico de RSS de 9,3 GB.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de despliegue on-device de un LLM de 8B en el ecosistema Apple; por otro, ilustra las peculiaridades de Core AI como formato de distribución, donde los bundles no son una función pura de la receta de exportación y dependen de la versión del sistema operativo y de las herramientas. El autor publica hashes SHA-256 del artefacto principal para garantizar la reproducibilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B) |
| Parámetros totales | 8 mil millones (modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada para el bundle exportado |
| Tipos de cuantización | int4 (bundle macOS dinámico) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (bundle Core AI, `main.mlirb`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de 8 mil millones de parámetros desarrollado por Alibaba. La información disponible en esta ficha no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden a la model card original de Qwen3-8B, que no se ha incluido en la información proporcionada.

La innovación técnica de esta publicación no está en el modelo base, sino en el pipeline de exportación. Core AI sustituye a Core ML y utiliza `coreai-torch` con el módulo `coreai.llm.export` para convertir modelos PyTorch en bundles `.aimodel` que se ejecutan en la GPU o en el Neural Engine. El autor documenta un hallazgo relevante: el mismo comando de exportación produjo un artefacto 2,2 veces más lento al cruzar la frontera entre macOS 26 y macOS 27 beta, lo que justifica la distribución de artefactos precompilados con hashes en lugar de confiar en la reproducibilidad de la receta. El entorno de exportación declarado incluye macOS 27.0 beta (build 26A5353q), Xcode 27.0 (27A5194q), `coreai-core 1.0.0b1`, `coreai-torch 0.4.0`, `coreai-opt 0.2.0`, `torch 2.9.0` y apple/coreai-models en el commit `b1cb71b`.

## Capacidades

- Generación de texto conversacional multirretorno, con gestión de historial mediante `ChatSession` y `respond(to:)`.
- Streaming de tokens mediante `streamResponse(to:)` en la API de CoreAIKit.
- Ejecución completamente on-device, sin llamadas a red una vez descargado el bundle.
- Capacidades heredadas de Qwen3-8B en razonamiento, código y matemáticas, aunque no se documentan en la información proporcionada para esta exportación.
- Integración con la API de tareas de CoreAIKit, por ejemplo `CoreAI.summarize(text, options: .model("qwen3-8b"))`.
- Soporte de agentes y ejecución headless mediante el CLI `chat-cli` en macOS.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en macOS: el bundle se ejecuta íntegramente en el dispositivo con 9,3 GB de pico de RSS, lo que permite desplegar un chat privado sin conexión en un M4 Max con 32 GB o más de RAM unificada.
- Resumen de documentos local: la API `CoreAI.summarize` permite invocar el modelo como operación de alto nivel sin gestionar sesiones ni plomería de modelo, adecuada para procesar textos sensibles que no deben salir del equipo.
- Automatización headless en pipelines de macOS: el CLI `chat-cli --model qwen3-8b --prompt` permite integrar el modelo en scripts y tareas de CI que se ejecuten en runners con Apple Silicon.
- Prototipado de aplicaciones iOS/macOS con IA generativa: el proyecto ChatDemo y el paquete SPM CoreAIKit 0.8.0 ofrecen una base funcional para validar experiencias de chat antes de invertir en infraestructura propia.
- Evaluación de Core AI como runtime: el bundle sirve como referencia reproducible (con hash SHA-256) para comparar el rendimiento de Core AI frente a MLX en el mismo hardware y protocolo.
- Demostración de inferencia en el Neural Engine o GPU de Apple: útil para equipos que necesitan justificar la viabilidad de un LLM de 8B en hardware de consumo frente a alternativas en la nube.

## Benchmarks y rendimiento

| Bundle | Protocolo | Decode (tok/s) | Prefill | Carga en caliente | Pico de RSS |
|---|---|---:|---:|---:|---:|
| macos | M4 Max, 512p/1024g | 94,1 | 912 | 0,64 s | 9,3 GB |

El autor compara además con MLX, que alcanza 90 tok/s bajo el mismo protocolo en el mismo hardware, según el repositorio apple-silicon-llm-bench. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: el pico de RSS medido es de 9,3 GB; se recomienda un Mac con al menos 16 GB de memoria unificada, y 32 GB para margen con el sistema operativo y otras aplicaciones.
- GPU: M4 Max es el hardware de referencia medido; el bundle está compilado para macOS y utiliza la GPU o el Neural Engine según la ruta de ejecución que seleccione Core AI.
- Compatibilidad con GPU de consumo: el modelo está pensado para Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en esta exportación.
- Sistemas operativos: macOS 27 (build 26A5353q en las pruebas) e iOS 27; el bundle incluido es el dinámico de macOS.
- Despliegue: Core AI runtime con CoreAIKit 0.8.0 vía Swift Package Manager, o el CLI `llm-runner` del checkout de coreai-models. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 94,1 tok/s de decodificación y 912 tok/s de prefill en M4 Max con el protocolo indicado; la carga en caliente tarda 0,64 s.
- Descarga inicial: aproximadamente 4.624 MB en Mac, con caché local en Application Support y callback de progreso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-CoreAI-official | 8B (denso) | No disponible | 94,1 tok/s en M4 Max (Core AI) | Apache 2.0 | Hugging Face, bundle `.aimodel` |
| Qwen3-8B (original) | 8B (denso) | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face, safetensors |
| Qwen3-8B en MLX | 8B (denso) | No disponible | 90 tok/s en M4 Max (mismo protocolo) | Apache 2.0 | Conversión propia con MLX |

La comparación con otras alternativas on-device de tamaño similar (por ejemplo, Llama 3.1 8B o Gemma 2 9B en MLX) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El bundle es un artefacto de compilación dependiente del entorno: el autor documenta una degradación de 2,2 veces en el rendimiento al cambiar de versión de macOS, por lo que actualizar el sistema puede invalidar las cifras publicadas.
- Solo se distribuye el bundle dinámico de macOS; no se incluye el bundle estático para iOS en la información proporcionada.
- La cuantización int4 puede degradar la calidad respecto al modelo en precisión completa; no se han publicado evaluaciones de calidad para esta exportación.
- No se documentan los sesgos del modelo base ni las limitaciones idiomáticas en esta ficha; deben consultarse en la model card original de Qwen3-8B.
- Riesgo de alucinación inherente a los LLM de 8B, sin mitigaciones específicas documentadas en esta exportación.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y de las herramientas de Apple utilizadas en la exportación.
- El rendimiento medido corresponde a un único hardware (M4 Max) y a un protocolo concreto (greedy, 512 de prefill y 1024 de generación); no debe extrapolarse a otros chips sin medición.
- El proyecto depende de versiones beta de macOS y Xcode 27, lo que implica riesgo de inestabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/qwen3-8b-CoreAI-official
- Repositorio de recetas de exportación de Apple: https://github.com/apple/coreai-models
- Benchmark de LLM en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench
- Metodología de exportación de Core AI: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- CoreAIKit: https://github.com/john-rocky/coreai-kit
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook de CoreAIKit: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Muestras de Core AI: https://github.com/john-rocky/coreai-samples
- Leaderboard DeviceMark: https://devicemark.github.io/
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
