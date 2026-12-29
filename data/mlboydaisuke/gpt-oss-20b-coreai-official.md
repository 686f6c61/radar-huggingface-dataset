# mlboydaisuke/gpt-oss-20b-CoreAI-official

## Resumen

`gpt-oss-20b-CoreAI-official` es la exportación oficial de los pesos abiertos de OpenAI `gpt-oss-20b` al formato `.aimodel` de Core AI, el runtime de aprendizaje automático en dispositivo de Apple que sustituye a Core ML en iOS 27 y macOS 27. El repositorio lo mantiene `mlboydaisuke` y contiene los bundles ya convertidos con la receta oficial de `apple/coreai-models`, junto con los hashes SHA-256 y el entorno exacto de exportación, de modo que el artefacto sea reproducible sin necesidad de repetir la conversión.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 20 000 millones de parámetros totales, con cuantización MXFP4 tal como la distribuye OpenAI, pensado para ejecutarse en GPU o Neural Engine de Apple Silicon. La conversión requiere una máquina con mucha RAM (se realizó en un Mac de 128 GB), pero la inferencia solo necesita memoria suficiente para mapear el artefacto en disco.

Su relevancia ahora es doble: por un lado, permite ejecutar localmente en Mac y iPhone un modelo de razonamiento de 20B sin depender de la nube; por otro, documenta un fenómeno poco habitual en el ecosistema: un `.aimodel` no es una función pura de la receta, sino un artefacto de compilación que puede variar entre versiones del sistema operativo, lo que convierte los bundles precompilados y sus hashes en la única referencia reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) del modelo base `openai/gpt-oss-20b`; exportado a `.aimodel` para Core AI |
| Parametros totales | 20 000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark usa prefill de 512 a 4096 tokens) |
| Tipos de cuantizacion | MXFP4 (la que distribuye OpenAI, pasa sin cambios en la exportación) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundles `.aimodel` nativos de Core AI (`main.mlirb`), con `metadata.json`; librería `coreai` |
| Tamano del repositorio | 27.6 GB |
| Modelo base | `openai/gpt-oss-20b` |
| Plataformas e imputación | macOS 27 (dynamic bundle); iOS 27 requiere compilación AOT a `.aimodelc` |
| Fecha de creacion / actualizacion | 2026-06-11 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es la variante de 20B de `gpt-oss` de OpenAI, con arquitectura de mezcla de expertos. El repositorio no replica ni modifica los pesos: aplica la tubería `coreai.llm.export` de Apple sobre el checkpoint oficial (`uv run coreai.llm.export openai/gpt-oss-20b`), que "pasa" la cuantización MXFP4 sin reconvertirla y produce un programa MLIR compilado en ~3 minutos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO: esos datos corresponden a la model card de OpenAI y no se reproducen aquí.

La innovación técnica destacable del repositorio no está en el modelo sino en el flujo de exportación y su trazabilidad. La exportación se realizó con macOS 27.0 beta (build 26A5353q), Xcode 27.0 (27A5194q), `coreai-core 1.0.0b1` (el `metadata.json` del bundle ahora indica `1.0.0b2`), `coreai-torch 0.4.0`, `coreai-opt 0.2.0` y `torch 2.9.0`, usando `apple/coreai-models` en el commit `b1cb71b` (código de exportación idéntico al upstream `0c1055f`). El autor aporta un análisis forense que muestra que la misma orden de exportación puede generar programas distintos en macOS 26 y en la beta de macOS 27 (comprobado con Qwen3-0.6B), de ahí que se publiquen artefacto y hashes en lugar de confiar en la receta.

## Capacidades

- Generación de texto autoregresiva con decodificación voraz (greedy) validada en el benchmark oficial.
- Razonamiento y resolución de problemas heredados del modelo base `gpt-oss-20b`; el repositorio no publica evaluaciones específicas de código, matemáticas o tool calling.
- Ejecución local en dispositivo en GPU o Neural Engine de Apple Silicon, dentro de apps iOS 27 y macOS 27 mediante el runtime Core AI.
- Soporte de prefill por trozos configurable mediante `COREAI_CHUNK_THRESHOLD`, que permite ajustar el pico de memoria frente a la velocidad de prefill.
- Compilación anticipada (AOT) a `.aimodelc` para inferencia estática en iPhone (por ejemplo, `h18p` = iPhone 17 Pro) con cómputo preferente en Neural Engine.
- No se documentan capacidades multimodales, de visión, audio ni de agentes en la información disponible.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de razonamiento de 20B sin salida a internet mediante el `llm-runner` de `coreai-models` o la app CoreAIChatMac, adecuado por su decodificación de 78,1 tok/s en M4 Max con prefill de 1 252 tok/s.
- Chat integrado en aplicación de escritorio: el bundle dinámico de macOS se carga en 2,1 s en caliente, lo que permite cargarlo al abrir la app sin penalización perceptible en la primera interacción.
- Procesamiento por lotes en local con presupuesto de memoria limitado: ajustando `COREAI_CHUNK_THRESHOLD` a 128, el prefill de 4 096 tokens baja de 1 439 tok/s con 18 GB de huella sucia a 766 tok/s con 1,7 GB, lo que encaja en portátiles con menos RAM.
- Generación de texto en iPhone 17 Pro: tras compilar el bundle iOS a `.aimodelc` con `xcrun coreai-build compile` y fijar `metadata.json` → `assets.main`, el modelo puede ejecutarse con Neural Engine como dispositivo preferente.
- Prototipado de aplicaciones con IA en dispositivo: `coreai-samples` proporciona un cliente listo para apuntar a la carpeta descargada, útil para equipos que quieran validar la integración de Core AI antes de industrializar.
- Evaluación reproducible de inferencia: la publicación de hashes SHA-256 y del entorno exacto permite reproducir experimentos y auditar artefactos en entornos regulados donde no se aceptan binarios sin verificación.
- Catálogo ampliado de modelos on-device: forma parte del Core AI Model Zoo (75 modelos), por lo que sirve como comparación base frente a otros modelos nativos al medir rendimiento en Apple Silicon.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---:|---|
| Decode | 78,1 tok/s | `llm-benchmark` oficial de Apple, greedy |
| Prefill | 1 252 tok/s | 512 tokens de prompt / 1024 tokens generados |
| Carga en caliente | 2,1 s | M4 Max |
| RSS pico | 33,9 GB | M4 Max |
| Prefill 4096 tokens, sin trocear | 1 439 tok/s | 18 GB de huella sucia |
| Prefill 4096 tokens, chunk-128 | 766 tok/s | 1,7 GB de huella sucia |
| Referencia de runtime: Qwen3-8B 4 bits | 94 tok/s (Core AI) frente a 90 tok/s (MLX) | apple-silicon-llm-bench, M4 Max GPU, macOS 27 beta 26A5353q, 2026-06-11 |

No se han publicado en la información disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K para esta exportación. Las cifras anteriores corresponden al bundle medido en junio de 2026 en un M4 Max; el autor advierte de que los archivos de entonces difieren de los hashes actuales del repositorio.

## Requisitos de hardware

- La exportación del modelo (convirtir a `.aimodel`) requiere una máquina con RAM grande; el autor indica que se hizo en un Mac de 128 GB. La inferencia solo necesita memoria suficiente para mapear el artefacto.
- RSS pico medido en inferencia: 33,9 GB en M4 Max con el bundle `macos/`, lo que exige equipos con al menos 36 GB de RAM unificada para reproducir esas condiciones.
- GPU: Apple Silicon; la referencia medida es M4 Max. No hay datos para A100, H100 o RTX 4090, ni soporte de GPU NVIDIA documentado (Core AI es un runtime de Apple).
- Compilación AOT para iOS: se documenta el caso `--architecture h18p` (iPhone 17 Pro) con Neural Engine preferente; no se detalla la memoria requerida en dispositivo.
- Despliegue: CLI `swift run -c release llm-runner` y `llm-benchmark` desde un checkout de `coreai-models`, app CoreAIChatMac, o `xcrun coreai-build compile` para bundles iOS. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode 78,1 tok/s y prefill 1 252 tok/s con 512p/1024g en M4 Max; carga en caliente 2,1 s.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Rendimiento local | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `gpt-oss-20b` (formato original de OpenAI) | pesos PyTorch/HF, MXFP4 | 20B totales (activos no disponibles) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (`openai/gpt-oss-20b`) |
| `gpt-oss-20b-CoreAI-official` | `.aimodel` (Core AI) | 20B totales (activos no disponibles) | no disponible | 78,1 tok/s decode en M4 Max | Apache 2.0 | Hugging Face (`mlboydaisuke/gpt-oss-20b-CoreAI-official`) |
| Qwen3-8B 4 bits en Core AI | `.aimodel` (Core AI) | ~8B | no disponible | 94 tok/s decode en M4 Max | no disponible | referencia de runtime mencionada en la model card |
| Qwen3-8B 4 bits en MLX | pesos MLX | ~8B | no disponible | 90 tok/s decode en M4 Max | no disponible | referencia de runtime mencionada en la model card |

La comparación de calidad con modelos de tamaño similar no es posible: la información disponible no incluye benchmarks de evaluación para el modelo base ni para las referencias de Qwen3-8B.

## Limitaciones y advertencias

- La ficha no incluye datos de calidad: MMLU, HumanEval, GSM8K y evaluaciones multilingües no están disponibles. Cualquier afirmación sobre razonamiento se basa en el modelo base y no está verificada aquí.
- El tamaño del repositorio es de 27,6 GB y el RSS pico medido de 33,9 GB, lo que deja fuera a gran parte de los Mac con memoria unificada inferior a 36 GB.
- Los bundles iOS no funcionan tal cual: requieren compilación AOT a `.aimodelc` y edición de `metadata.json` (`assets.main`). Un despliegue descuidado produce ejecuciones fallidas sin mensaje claro.
- El artefacto es específico de versión: los `.aimodel` exportados en macOS 26 y en la beta de macOS 27 pueden diferir. Los hashes publicados corresponden al estado actual del repositorio, no a los archivos con los que se midieron las velocidades de junio de 2026.
- No hay datos disponibles sobre sesgos, riesgo de alucinación, idiomas soportados ni longitudes máximas de contexto, más allá de los 4 096 tokens probados en prefill.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base `openai/gpt-oss-20b` y las condiciones de distribución de Core AI de Apple.
- El repositorio tiene 41 descargas y 0 likes, y no figura en DeviceMark, por lo que no existen validaciones independientes de su comportamiento más allá de las del autor.
- La cuantización MXFP4 pasa sin cambios desde OpenAI; no hay una versión en precisión superior disponible en este bundle.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/gpt-oss-20b-CoreAI-official
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Receta oficial de exportación de Apple: https://github.com/apple/coreai-models
- Benchmark de Apple Silicon para LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Análisis forense del lowering de `coreai-export`: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- Aplicaciones de ejemplo Core AI: https://github.com/john-rocky/coreai-samples
- Core AI Model Zoo: https://github.com/john-rocky/coreai-model-zoo
- Colección en Hugging Face del Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ai-model-zoo-6a7ff330f753e8dcae04671a
- Peticiones de modelos on-device: https://github.com/john-rocky/on-device-requests
- Leaderboard on-device DeviceMark: https://devicemark.github.io/
