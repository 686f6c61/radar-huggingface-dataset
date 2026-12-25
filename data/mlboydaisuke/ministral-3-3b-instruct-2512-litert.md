# mlboydaisuke/Ministral-3-3B-Instruct-2512-LiteRT

## Resumen

Ministral-3-3B-Instruct-2512-LiteRT es una conversión al formato LiteRT-LM (`.litertlm`) del modelo mistralai/Ministral-3-3B-Instruct-2512, preparada por el usuario mlboydaisuke para ejecución en dispositivo (on-device) con el runtime LiteRT-LM de Google, el mismo motor que emplean los modelos oficiales de la comunidad `litert-community`. Se trata de una conversión solo de texto: conserva el decodificador de texto de Ministral-3 y descarta la torre de visión Pixtral del modelo base.

El paquete se distribuye como un único fichero `model.litertlm` de aproximadamente 2,3 GB, con pesos cuantizados a int4 por bloques (blockwise, bloque 32), con clipping OCTAV y embeddings externos para que cada sección quede por debajo de 2 GiB y pueda cargarse en iOS. La ventana de contexto de la caché KV está fijada en 4096 tokens y la computación es entera.

Su relevancia radica en que permite desplegar un modelo instruct de 3B parámetros de forma totalmente local en móviles Android, iPhone y equipos de sobremesa, con velocidades reportadas de unos 17,6 tok/s en un iPhone 17 Pro (backend Metal GPU, carga en 7,6 s) y unos 80 tok/s en un Mac M4 Max en decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto de Ministral-3; torre de visión Pixtral eliminada en la conversión) |
| Parametros totales | ~3B (modelo base Ministral-3-3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (caché KV configurada en LiteRT-LM) |
| Tipos de cuantizacion | int4 blockwise (bloque 32), simétrica, con clipping OCTAV; embedding/lm_head atados en INT8; computación entera |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); incluye tokenizer y plantilla de prompt en el propio bundle |

## Arquitectura y entrenamiento

El modelo es una cuantización y conversión del modelo base `mistralai/Ministral-3-3B-Instruct-2512`, un transformer decoder-only de aproximadamente 3B parámetros. La conversión a LiteRT-LM es solo de texto: se mantiene el decodificador de texto y se elimina la torre de visión Pixtral presente en el modelo base, por lo que este artefacto no conserva capacidades multimodales. Los pesos se cuantizan a int4 en bloques de 32 elementos, de forma simétrica y con clipping OCTAV, mientras que el embedding y la `lm_head` (atados) se mantienen en INT8. Los embeddings se externalizan para que cada sección del fichero quede por debajo de 2 GiB y sea cargable en iOS.

No se dispone de información detallada sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. El artefacto es un modelo instruct de respuesta directa, sin bloque de razonamiento (no usa etiquetas think en la plantilla), que termina limpiamente en el token de parada `</s>` y emplea el formato Mistral nativo `[INST] … [/INST]`. El bundle incluye el tokenizer y la plantilla de prompt, de modo que no se necesitan ficheros de tokenizer separados.

## Capacidades

- Generación de texto en modo conversacional instruct, con respuesta directa (sin bloque de razonamiento).
- Razonamiento y matemáticas básicas: el autor reporta paridad en GSM8K con la versión bf16 de referencia (89,0% en bf16; el dato de la versión cuantizada queda incompleto en la model card).
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona específicamente).
- Capacidades multilingües: no disponible (idiomas no especificados).
- Ejecución on-device en Android (Google AI Edge Gallery), iOS, macOS, Linux y Windows mediante LiteRT-LM.
- Servidor local compatible con API OpenAI mediante `litert-lm serve`.
- Integración en apps Android propias mediante la API Kotlin de LiteRT-LM (`com.google.ai.edge.litertlm:litertlm-android`).
- Visión, audio: no soportado (la torre de visión Pixtral se descarta en esta conversión).

## Casos de uso

- Asistente conversacional en móvil Android sin conexión: mediante Google AI Edge Gallery (v1.0.16+ permite importar modelos litert-lm directamente desde Hugging Face), el modelo atiende conversaciones multi-turno con 4096 tokens de contexto KV y decodifica a ~17,6 tok/s en iPhone 17 Pro, lo que permite respuestas interactivas sin red.
- Chat local de escritorio con API compatible con OpenAI: el CLI `litert-lm serve` expone el modelo como servidor local OpenAI-compatible, útil para prototipar aplicaciones que consumen la API de OpenAI sin enviar datos a la nube.
- Asistente embebido en apps Android propias: integrando el artefacto Gradle `com.google.ai.edge.litertlm:litertlm-android` y la API Kotlin, se puede añadir un asistente de texto on-device a una app sin depender de servicios externos.
- Procesamiento de texto sensible en dispositivo: al ejecutarse completamente local (backend GPU o CPU), es adecuado para tareas donde los datos no deben salir del dispositivo, como resúmenes o clasificación de texto en movilidad.
- Evaluación de cuantización y rendimiento en edge: el paquete sirve como referencia práctica para medir el impacto de la cuantización int4 blockwise frente a bf16 en tareas de razonamiento matemático (GSM8K) en hardware móvil.
- Prototipado de aplicaciones iOS/macOS: el formato `.litertlm` con secciones <2 GiB está diseñado para cargar en iOS, lo que permite experimentar con un modelo instruct de 3B en el ecosistema Apple usando el runtime LiteRT-LM.
- Inferencia en portátiles de sobremesa: en un Mac M4 Max alcanza ~80 tok/s en decodificación greedy, adecuado para generar texto de forma fluida en local sin GPU dedicada.

## Benchmarks y rendimiento

El autor reporta una comparación de paridad en GSM8K (n=100, greedy, 0-shot con cadena de pensamiento pidiendo `#### <n>`, mismo prompt y extracción de respuesta para ambas filas):

| Configuracion | GSM8K |
|---|---|
| bf16 (referencia) | 89,0% |
| Este modelo (LiteRT-LM int4 blockwise) | dato incompleto en la model card |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

Rendimiento de decodificación reportado por el autor:

| Dispositivo | Backend | Velocidad | Carga |
|---|---|---|---|
| iPhone 17 Pro | Metal GPU | ~17,6 tok/s | 7,6 s |
| Mac M4 Max | greedy | ~80 tok/s | no disponible |

## Requisitos de hardware

- Tamaño del fichero `model.litertlm`: ~2,3 GB (modelo de ~3B parámetros en int4 blockwise).
- RAM en Android: el backend GPU requiere aproximadamente 2× el tamaño del modelo (pesos + caché de pesos de ML Drift GPU), por lo que GPU solo se ofrece en dispositivos de ~12 GB o más. En teléfonos de 8 GB (p. ej. Pixel 8a) solo está disponible CPU y hay que liberar RAM antes de cargar o la app sufre OOM.
- Para teléfonos más pequeños el autor recomienda modelos de 1–2B (p. ej. un Qwen3-1.7B `.litertlm`), que corren cómodamente y pueden usar GPU.
- Backends disponibles: GPU (Metal en Apple, ML Drift en Android) y CPU.
- Opciones de despliegue: LiteRT-LM CLI (`pip install litert-lm`; comandos `import`, `run`, `serve`), Google AI Edge Gallery en Android, API Kotlin de LiteRT-LM para apps Android propias.
- VRAM estimada en escritorio: no disponible de forma explícita; el fichero de pesos es de ~2,3 GB en int4 con embeddings en INT8.
- Latencia y throughput: ~17,6 tok/s en iPhone 17 Pro y ~80 tok/s en Mac M4 Max; latencia no disponible.
- Nota operativa: si `litert-lm run` falla con bus error (exit 138 en Mac) o con `too large for file size`, el fichero descargado puede estar incompleto; debe borrarse de `~/.litert-lm/cache/huggingface/mlboydaisuke/Ministral-3-3B-Instruct-2512-LiteRT/` y repetir el `import`. Asimismo, si se importó antes del 2026-09-21 (17:16 UTC), la copia importada corresponde al fichero anterior y debe eliminarse y reimportarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-LiteRT (este) | ~3B | 4096 | `.litertlm` (int4 blockwise) | Apache-2.0 | GSM8K bf16 referencia 89,0%; int4 dato incompleto; ~17,6 tok/s iPhone 17 Pro, ~80 tok/s Mac M4 Max | Hugging Face (138 descargas, 1 like) |
| Ministral-3-3B-Instruct-2512 (base) | ~3B | no disponible | safetensors (bf16, presumible) | Apache-2.0 | GSM8K 89,0% (bf16) | Hugging Face (mistralai) |
| Qwen3-1.7B `.litertlm` (mencionado por el autor como alternativa para móviles pequeños) | 1,7B | no disponible | `.litertlm` | no disponible | no disponible | no disponible |

La comparativa con otras alternativas de la misma categoría (modelos edge de 1–3B en formato LiteRT-LM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo instruct de 3B sin bloque de razonamiento, la verificación de salidas es responsabilidad del integrador.
- Contexto limitado a 4096 tokens en la caché KV configurada, insuficiente para documentos largos o conversaciones muy extensas.
- Idiomas soportados no especificados: no hay garantía documentada de cobertura multilingüe.
- Solo texto: la torre de visión Pixtral del modelo base se descarta, por lo que no hay capacidades de imagen.
- Licencia Apache-2.0 del modelo base y del artefacto; no se indican restricciones adicionales, pero conviene verificar los términos del runtime LiteRT-LM y de la app Gallery.
- En Android con 8 GB de RAM solo funciona en CPU y puede sufrir OOM; requiere liberar memoria antes de cargar.
- El proceso de `import` del CLI no verifica el tamaño del fichero descargado en versiones 0.14.0–0.19.2; descargas incompletas pueden provocar fallos silenciosos.
- Si se importó el fichero antes del 2026-09-21, la copia cacheada es la versión anterior (plantilla de chat antigua); es necesario borrarla y reimportar.
- El bundle incorpora tokenizer y plantilla de prompt; no usar ficheros de tokenizer externos.
- No se han publicado datos de benchmarks completos ni comparativas con modelos similares en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/Ministral-3-3B-Instruct-2512-LiteRT
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- LiteRT-LM (runtime, Google AI Edge): https://github.com/google-ai-edge/litert-lm
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Releases de Google AI Edge Gallery: https://github.com/google-ai-edge/gallery/releases
- Guía de importación de modelos locales de Gallery: https://github.com/google-ai-edge/gallery/wiki/6.-Importing-Local-Models-(optional)
- API Kotlin de LiteRT-LM (getting started): https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/api/kotlin/getting_started.md
