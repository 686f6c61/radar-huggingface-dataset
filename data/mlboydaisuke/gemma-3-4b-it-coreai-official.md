# mlboydaisuke/gemma-3-4b-it-CoreAI-official

## Resumen
Gemma 3 4B IT CoreAI Official es una exportación preconvertida del modelo google/gemma-3-4b-it al formato .aimodel de Apple Core AI, el runtime de inferencia en dispositivo que sustituye a Core ML en iOS 27 y macOS 27. La publica el usuario mlboydaisuke a partir de la receta oficial no modificada de apple/coreai-models, de modo que el artefacto es una build reproducible con hashes publicados.

El modelo base es un transformer de 4.000 millones de parámetros ajustado para instrucciones (IT), convertido en esta versión con cuantización int4 y cómputo en bfloat16 para ejecutarse en GPU o Neural Engine de silicio de Apple. Resuelve la necesidad de desplegar un LLM de tamaño medio de forma local y offline en macOS sin depender de la nube, algo relevante ahora que Core AI permite exportar modelos de PyTorch con coreai-torch y ejecutarlos con rendimiento medido de 141,5 tok/s en decodificación sobre un M4 Max.

El repositorio ocupa 4,4 GB y la descarga en Mac se cifra en unos 2.223 MB. La ficha se centra en la versión Core AI; para las especificaciones originales del modelo base (contexto, idiomas, licencia Gemma) se remite a google/gemma-3-4b-it.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: google/gemma-3-4b-it) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no indicada en la información proporcionada; consultar el modelo base) |
| Tipos de cuantizacion | int4 con cómputo en bfloat16 (bundle macos/) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | .aimodel (bundle Apple Core AI con main.mlirb); exportado desde PyTorch con coreai-torch |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Gemma 3 4B IT, un transformer de 4.000 millones de parámetros ajustado para instrucciones por Google. Esta ficha no proporciona datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), por lo que esos detalles deben consultarse en la model card original de google/gemma-3-4b-it.

La innovación de esta versión reside en el proceso de conversión: Apple Core AI es el runtime de ML en dispositivo de iOS 27 y macOS 27, sucesor de Core ML, y los modelos PyTorch se exportan con coreai-torch mediante coreai.llm.export a bundles .aimodel que se ejecutan en GPU o Neural Engine. El bundle macos/ es dinámico, int4 con cómputo bf16, y su artefacto principal main.mlirb tiene el hash SHA-256 600024be98c68be92499644d38afde87652bfbeeb900c2e1d37138c00f086869. El entorno de exportación documentado es macOS 27.0 beta (26A5353q), Xcode 27.0 (27A5194q), coreai-core 1.0.0b1 (metadata.json indica 1.0.0b2), coreai-torch 0.4.0, coreai-opt 0.2.0, torch 2.9.0 y apple/coreai-models en el commit b1cb71b.

## Capacidades
- Generación de texto conversacional e instrucciones (modelo IT) ejecutándose completamente en dispositivo.
- Funciones de resumen y otras tareas mediante CoreAIOps, por ejemplo CoreAI.summarize con el modelo gemma-3-4b-it.
- Diálogo multiturno con ChatSession, que mantiene el historial y permite streaming de tokens.
- Ejecución offline y sin peticiones a la nube, tanto en app con GUI como en modo agente o headless con chat-cli.
- No se ha documentado en la información proporcionada soporte específico de tool calling, visión o modo thinking para esta exportación.

## Casos de uso
- Asistentes conversacionales locales en macOS: con ChatSession se mantiene el historial entre turnos y se genera la respuesta en el dispositivo, lo que encaja en apps que no pueden enviar datos a servidores externos.
- Resumen de documentos sin conexión: la operación CoreAI.summarize permite resumir texto localmente en pocas líneas de código, adecuada para procesar contenido sensible que no debe salir del equipo.
- Agentes headless en pipelines de macOS: chat-cli permite lanzar el modelo desde scripts de terminal en modo release, útil para automatizar tareas de línea de comandos.
- Prototipado rápido de apps Swift con IA: CoreAIKit 0.8.0 y el ejemplo ChatDemo permiten integrar el modelo con SPM y una única función QuickStart.swift, sin gestión manual de sesiones.
- Procesamiento por lotes en Apple Silicon: sus 141,5 tok/s de decodificación en M4 Max y una carga en caliente de 0,32 s lo hacen apropiado para tareas repetidas donde la latencia inicial importa.
- Despliegue en dispositivos sin conexión fiable: al ser un bundle que se descarga una vez (~2.223 MB) y se carga desde caché local, resulta apto para entornos con red intermitente.

## Benchmarks y rendimiento

Mediciones de Apple con llm-benchmark oficial (decodificación greedy, protocolo 512p/1024g):

| Bundle | Protocolo | Decode tok/s | Prefill | Carga (en caliente) | RSS pico |
|---|---|---:|---:|---:|---:|
| macos | M4 Max, 512p/1024g | 141,5 | 1.669 | 0,32 s | 4,5 GB |

Nota: las velocidades se midieron en junio de 2026 sobre archivos anteriores; los hashes SHA-256 publicados corresponden a los archivos actuales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta exportación.

## Requisitos de hardware
- VRAM equivalente: bundle int4 dinámico; en M4 Max el uso pico de memoria (RSS) medido es de 4,5 GB.
- GPU recomendadas: chips de Apple Silicon con Core AI en iOS 27/macOS 27; la medición de referencia es M4 Max.
- Ejecución en GPU o Neural Engine según el bundle .aimodel; no se documenta compatibilidad con GPU no Apple.
- Despliegue mediante Apple Core AI en macOS 27 beta / iOS 27, Xcode 27 (27A5194q; la guía indica build 27A266a) y CoreAIKit 0.8.0 con Swift Package Manager.
- Rendimiento medido en M4 Max: 141,5 tok/s en decodificación, prefill 1.669 y carga en caliente de 0,32 s; en Debug los cálculos por token son aproximadamente tres veces más lentos, por lo que se recomienda medir en Release.
- Requiere un Mac con RAM suficiente para mapear el artefacto; la conversión original requiere un Mac de RAM grande, motivo por el que se distribuyen bundles preconvertidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-CoreAI-official | 4B | no disponible | 141,5 tok/s decode, prefill 1.669 (M4 Max, 512p/1024g) | gemma | HF, bundle macOS |
| Qwen3-8B 4-bit (Core AI) | 8B | no disponible | 94 tok/s decode en M4 Max GPU | no disponible | referencia de la model card |
| Qwen3-8B 4-bit (MLX) | 8B | no disponible | 90 tok/s decode en el mismo protocolo | no disponible | referencia de la model card |
| google/gemma-3-4b-it (original) | 4B | consultar modelo base | no disponible en la información proporcionada | gemma | HF |

La comparación con Qwen3-8B proviene del benchmark apple-silicon-llm-bench citado en la model card (macOS 27 beta 26A5353q, 2026-06-11).

## Limitaciones y advertencias
- Modelo base de 4B: tiene la capacidad y el riesgo de alucinación habituales en este rango de tamaño; conviene validar las salidas en producción.
- Sesgos y composición de datos: no se ha documentado información específica en la información proporcionada; remitirse a la model card de google/gemma-3-4b-it.
- Idiomas soportados: no disponible en esta ficha; hay que verificar la cobertura idiomática del modelo base.
- Longitud de contexto: no disponible en esta ficha; confirmarla en el modelo base antes de diseñar flujos con contexto largo.
- Licencia gemma: existen términos de uso de Google asociados, por lo que debe revisarse su compatibilidad con el uso comercial previsto.
- Dependencia de plataforma: el bundle .aimodel requiere Core AI en iOS 27/macOS 27 y silicio de Apple; no es portable a CUDA, vLLM ni llama.cpp.
- La exportación no es determinista entre versiones del sistema (los artefactos y hashes son la referencia reproducible); las velocidades citadas corresponden a archivos anteriores a los hashes actuales.
- En compilación Debug el rendimiento es aproximadamente tres veces peor por el trabajo en host por token; medir siempre en Release.
- El modelo no tiene fila en DeviceMark, por lo que no hay una entrada contrastada en el ranking de LLM en dispositivo.

## Enlaces
- Hugging Face: https://huggingface.co/mlboydaisuke/gemma-3-4b-it-CoreAI-official
- Repositorio oficial de recetas de exportación: https://github.com/apple/coreai-models
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit/tree/0.8.0
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Cookbook de CoreAIKit: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Benchmark apple-silicon-llm-bench: https://github.com/john-rocky/apple-silicon-llm-bench
- Metodología de exportación: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Leaderboard DeviceMark: https://devicemark.github.io/
