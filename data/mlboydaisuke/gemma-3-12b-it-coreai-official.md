# mlboydaisuke/gemma-3-12b-it-CoreAI-official

## Resumen

`mlboydaisuke/gemma-3-12b-it-CoreAI-official` es una conversión precompilada del modelo Google Gemma 3 12B Instruct al formato `.aimodel` de Core AI, el runtime de inferencia en dispositivo (on-device) de Apple que sustituye a Core ML en iOS 27 y macOS 27. El artefacto se genera con la receta oficial y sin modificar de `apple/coreai-models` mediante `coreai.llm.export gemma3-12b-it`, y se publica con hashes SHA-256 verificables y mediciones de rendimiento del repositorio `apple-silicon-llm-bench`.

El modelo base es Gemma 3 12B IT, un transformer denso de ~12.000 millones de parámetros con ventana de contexto de 128.000 tokens y licencia Gemma. Esta exportación cuantiza los pesos a int4 con cómputo en bf16 y genera un bundle dinámico para macOS que corre sobre la GPU o el Neural Engine de Apple Silicon, sin necesidad de infraestructura cloud. Es relevante porque permite ejecutar un modelo de 12B completamente offline en un Mac, y porque los `.aimodel` no son funciones puras de la receta: la misma orden de exportación produce programas distintos según la versión de macOS, de ahí el valor de compartir artefactos alojados con su hash.

El repositorio ocupa 13,3 GB, tiene 71 descargas y 0 likes, y la única variante publicada es la de macOS. No hay datos publicados sobre el pipeline ni sobre idiomas soportados específicos de esta conversión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3), exportado a formato `.aimodel` de Apple Core AI |
| Parametros totales | ~12.000 millones (heredados de `google/gemma-3-12b-it`; la cifra exacta no se publica en la card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la card; el modelo base Gemma 3 12B IT soporta 128.000 tokens |
| Tipos de cuantizacion | int4 con cómputo bf16 |
| Idiomas soportados | no disponible en la card; el modelo base Gemma 3 cubre más de 140 idiomas según la documentación de Google |
| Licencia | gemma |
| Formato de pesos | `.aimodel` (bundle de Core AI, archivo `main.mlirb`); no se ofrecen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 12B Instruct, un transformer denso con atención multimodal de la familia Gemma 3 de Google DeepMind, instruido mediante las etapas de ajuste y alineación que Google aplica a la serie IT. Esta ficha describe la conversión, no el entrenamiento: no hay datos en la card sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación técnica relevante está en el pipeline de exportación. Los modelos se escriben en PyTorch y se exportan con `coreai-torch` (para LLMs, `coreai.llm.export`) a bundles `.aimodel` que se ejecutan en la GPU o el Neural Engine mediante el runtime Core AI de iOS 27 y macOS 27. El entorno documentado por el autor es macOS 27.0 beta (build 26A5353q), Xcode 27.0 (27A5194q), `coreai-core 1.0.0b1` (el `metadata.json` interno del bundle ya indica `1.0.0b2`), `coreai-torch 0.4.0`, `coreai-opt 0.2.0`, `torch 2.9.0` y `apple/coreai-models` en el commit `b1cb71b`, con código de exportación idéntico a `0c1055f`. El autor advierte que la conversión requiere un Mac con mucha RAM (la del modelo de 20B se hizo en un equipo de 128 GB), mientras que la ejecución solo necesita RAM suficiente para mapear el artefacto.

Integridad del artefacto publicado:

| Bundle | Contenido | SHA-256 (`main.mlirb`) |
|---|---|---|
| `macos/` | Dinámico para macOS, int4 (cómputo bf16) | `8c33bbcb4ecd89f89531191082e53243beee4281db753b3112260d371d6f1945` |

## Capacidades

- Generación de texto conversacional multi-turno mediante `ChatSession`, que mantiene el historial entre llamadas a `respond(to:)`.
- Streaming de tokens con `streamResponse(to:)`.
- Ejecución completamente en dispositivo (offline) sobre Apple Silicon: GPU o Neural Engine.
- Operaciones de kit listas para usar en una línea, como `CoreAI.summarize(text, options: .model("gemma-3-12b-it"))` mediante `CoreAIOps` (resúmenes y tareas similares según el catálogo de operaciones del kit).
- Integración en agentes y uso headless por CLI: `swift run -c release chat-cli --model gemma-3-12b-it --prompt "..."`.
- Capacidades del modelo base (razonamiento, código, matemáticas, multilingüismo) heredadas de Gemma 3 12B IT, aunque no se detallan en esta card.
- No se documentan en la card: soporte de tool calling, function calling, visión, audio ni modo de razonamiento con etiquetas think. Cualquier afirmación al respecto debe verificarse contra la documentación de Gemma 3 y contra el formato `.aimodel`.

## Casos de uso

- Asistente offline en macOS: con el `ChatSession` de CoreAIKit 0.8.0 se mantiene historial multi-turno y se genera la respuesta íntegramente en el dispositivo, útil para entornos sin conectividad o con requisitos de privacidad, como equipos sanitarios, jurídicos o de campo.
- Resumen de documentos local: la operación `CoreAI.summarize` permite resumir texto sin enviar datos a la nube; el modelo base de 12B ofrece más calidad que los modelos de 0,6B-4B, lo que lo hace adecuado para informes largos.
- Automatización por CLI en scripts y flujos headless: `chat-cli --model gemma-3-12b-it --prompt "..."` encaja en tareas por lotes (clasificación, extracción, generación de borradores) que se ejecutan en lotes nocturnos en un Mac o en un Mac mini.
- Prototipado de aplicaciones iOS/macOS con IA local: al integrarse como paquete SPM (`CoreAIKit` 0.8.0) sin entitlements ni Info.plist adicionales, sirve para validar productos de agentes de escritorio antes de mover cargas a servidores.
- Demos y pruebas comparativas de runtime: el artefacto incluye hashes y mediciones oficiales con `llm-benchmark` de Apple, por lo que es una referencia reproducible para comparar Core AI frente a MLX o llama.cpp en el mismo Mac.
- Sustitución de una llamada a API en herramientas internas: un `ChatSession` expuesto como servicio local (por ejemplo, tras un proceso Swift) permite delegar generaciones de texto de 12B sin coste por token ni latencia de red.
- Evaluación de cuantización int4 en producción: el par int4/bf16 y la medición de pico de RSS (13,4 GB) permiten verificar si el modelo cabe en el presupuesto de memoria del equipo objetivo antes de comprometer un producto.

## Benchmarks y rendimiento

Medición oficial con `llm-benchmark` de Apple en modo greedy, protocolo de 512 tokens de prompt y 1024 de generación:

| Bundle | Hardware | Protocolo | Decode (tok/s) | Prefill (tok/s) | Carga en caliente | Pico de RSS |
|---|---|---|---:|---:|---:|---:|
| `macos/` | M4 Max | 512p/1024g | 55,0 | 578 | 5,4–7,7 s | 13,4 GB |

Referencia del autor en el mismo protocolo para otro modelo del ecosistema: Qwen3-8B en 4 bits decodifica a 94 tok/s en la GPU de un M4 Max, frente a 90 tok/s en MLX (macOS 27 beta 26A5353q, 11 de junio de 2026). El autor advierte que la tabla de velocidad corresponde a junio de 2026 y se midió sobre archivos anteriores; los SHA-256 publicados corresponden a los archivos actuales. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: el bundle de macOS ocupa ~6,66 GB de descarga según la card (13,3 GB para el repositorio completo) y la inferencia requiere memoria suficiente para mapear el artefacto; el pico de RSS medido es de 13,4 GB en M4 Max.
- GPU recomendadas: Apple Silicon con Core AI (M4 Max medido). No se documentan resultados para H100, A100 ni RTX 4090: el bundle dinámico de macOS no corre en CUDA.
- Equipos con ≥16 GB de memoria unificada son el mínimo práctico dado el pico de RSS; 24 GB o más deja margen para el sistema y otras aplicaciones.
- Opciones de despliegue: runtime Core AI en macOS 27 / iOS 27, vía `swift run -c release llm-runner --model <bundle-dir>` desde un checkout de `apple/coreai-models`, o integrado con CoreAIKit 0.8.0 (SPM, exactamente la versión 0.8.0) y su ejemplo ChatDemo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Entorno requerido: Xcode 27.0 (build 27A266a fijado en el `.xcode-pin` del release, 27A5194q para la exportación), macOS 27.0 beta 26A5353q.
- Latencia y throughput: 55,0 tok/s de decodificación, 578 tok/s de prefill, carga en caliente de 5,4–7,7 s en M4 Max. El autor advierte que compilar en Debug es ~3 veces más lento por el trabajo de host por token; medir en Release.
- No cabe en GPUs de consumo x86 (NVIDIA/AMD) ni en Apple Silicon con versiones de macOS anteriores a 27, dado que Core AI no existe en esas plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Runtime/formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-12b-it-CoreAI-official | ~12B denso | no disponible en la card (128k en el base) | Core AI `.aimodel`, int4/bf16 | gemma | HF, 71 descargas, solo bundle macOS |
| google/gemma-3-12b-it | ~12B denso | 128.000 tokens | Safetensors, PyTorch | gemma | HF oficial de Google, ampliamente descargado |
| Qwen3-8B (4 bits, Runtime Core AI) | ~8B | no disponible | Core AI `.aimodel` | no disponible en esta ficha | Citado como referencia de rendimiento: 94 tok/s en M4 Max GPU |
| gemma-3-12b-it en MLX (no publicado en esta búsqueda) | ~12B | 128.000 tokens | MLX (formato propio) | gemma | Referencia de 90 tok/s para Qwen3-8B en MLX según el mismo benchmark |

No se dispone de una comparativa oficial de calidad (benchmarks de razonamiento o código) en la información proporcionada; las diferencias de rendimiento arriba son de throughput de decodificación bajo el mismo protocolo de prueba.

## Limitaciones y advertencias

- El bundle está publicado exclusivamente para macOS dinámico; no hay artefactos para iOS, ni para el Neural Engine con una configuración documentada distinta. Usarlo en iOS 27 exigiría exportar por cuenta propia.
- Requiere macOS 27.0 beta y Xcode 27; en versiones anteriores de macOS Core AI no está disponible.
- La conversión de 12B a `.aimodel` no se puede reproducir en un Mac con poca RAM: el propio autor indica que la exportación necesita un equipo de gran memoria (128 GB para el 20B). El artefacto alojado con su hash es la fuente de verdad.
- El mismo comando de exportación genera programas distintos según la versión de macOS (evidencia con Qwen3-0.6B: distinto programa en macOS 26 y en la beta de macOS 27). No asumir reproducibilidad bit a bit entre máquinas.
- Las cifras de velocidad son de junio de 2026 y se midieron sobre archivos anteriores a los hashes actuales.
- La cuantización int4 introduce degradación de calidad frente a bf16/fp16, no cuantificada en la card; en producción conviene validar con un conjunto propio.
- Riesgo de alucinación inherente a los LLM de 12B, agravado en idiomas distintos del inglés; la card no informa de idiomas soportados en esta conversión.
- Licencia `gemma`: el uso comercial está sujeto a los términos de la licencia de Gemma de Google, con las restricciones de uso prohibido que establece; revisar el texto antes de desplegar.
- No hay datos sobre soporte de tool calling, visión o formato de conversación específico en el bundle; conviene probarlo con ChatDemo antes de integrarlo en pipelines de agentes.
- No se documenta cuántos tokens de contexto admite realmente la exportación int4 frente a los 128.000 del base.
- El repositorio tiene 71 descargas y 0 likes; no existe validación de terceros publicada.
- El pico de RSS de 13,4 GB deja poco margen en equipos de 16 GB con el sistema operativo y otras aplicaciones abiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/gemma-3-12b-it-CoreAI-official
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Repositorio de exportación oficial de Apple: https://github.com/apple/coreai-models
- Benchmark de Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Metodología de exportación Core AI (forense): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/methodology/coreai-export-lowering.md
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit#readme
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- QuickStart.swift: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ChatDemo/Sources/QuickStart.swift
- Leaderboard DeviceMark: https://devicemark.github.io/
