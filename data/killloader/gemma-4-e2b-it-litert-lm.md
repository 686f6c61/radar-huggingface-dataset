# KillLoader/gemma-4-E2B-it-litert-lm

## Resumen

Gemma 4 E2B es un modelo de lenguaje ligero de Google, distribuido en Hugging Face como conversión cuantizada al formato `.litertlm` para su despliegue en dispositivos (Android, iOS, escritorio, IoT y web). Esta ficha corresponde a la réplica publicada por el usuario KillLoader (`KillLoader/gemma-4-E2B-it-litert-lm`), que replica la model card de `litert-community/gemma-4-E2B-it-litert-lm` y declara `google/gemma-4-E2B-it` como modelo base cuantizado.

El interés del modelo reside en su huella de memoria: el esquema de cuantización móvil de Gemma 4 combina pesos de 2, 4 y 8 bits, de modo que en uso solo texto el peso en memoria puede bajar a 0,8 GB, con 1,12 GB de parámetros de embeddings gestionados mediante *memory mapping*. Los módulos de visión y audio se cargan bajo demanda, lo que reduce aún más el consumo en el dispositivo.

LiteRT-LM actúa como capa de orquestación sobre LiteRT (XNNPack para CPU y ML Drift para GPU) y aporta gestión de caché KV, plantillas de prompt y *function calling*. Es la misma pila técnica que utiliza la aplicación Google AI Edge Gallery, lo que facilita la integración en productos de IA generativa en el dispositivo sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible (el sufijo E2B indica aproximadamente 2B, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens en los benchmarks publicados; el README indica que el modelo puede soportar mas, pero el dato no esta disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mixta 2, 4 y 8 bits (esquema de cuantizacion movil de Gemma 4, con QAT) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (según los metadatos de esta réplica; el modelo base declara licencia propia de Gemma) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La informacion proporcionada describe a Gemma 4 como una familia de modelos abiertos ligeros de Google, construida con la misma tecnología de investigación que los modelos Gemini. De esta variante E2B no se detallan en la documentación disponible el número exacto de capas, cabezas de atención ni el número de parámetros totales.

El aspecto técnico destacado es la cuantización: LiteRT-LM emplea un esquema de cuantización móvil de Gemma 4 que mezcla pesos de 2, 4 y 8 bits, descrito por Google en su blog como entrenamiento con cuantización (*quantization-aware training*). Según la model card, el peso en memoria para solo texto puede reducirse hasta 0,8 GB, mientras los 1,12 GB de embeddings se sirven mediante *memory mapping*; los módulos de visión y audio se cargan bajo demanda. No se detallan en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto en el dispositivo con contexto de al menos 2048 tokens según los benchmarks publicados.
- Soporte multimodal: el modelo tiene módulos de visión y audio que LiteRT-LM carga bajo demanda.
- *Function calling* / *tool calling* gestionado por la capa de LiteRT-LM (gestión de caché KV y plantillas de prompt incluidas en el runtime).
- Ejecución completamente local, sin necesidad de conexión a internet, orientada a privacidad.
- Despliegue multiplataforma en Android, iOS, escritorio, IoT y web mediante LiteRT-LM.
- Capacidades multilingües: no detalladas en la información disponible.
- Modo de razonamiento extenso (*thinking*): no disponible en la información proporcionada.

## Casos de uso

- Asistentes locales en aplicaciones móviles: integración vía LiteRT-LM en Android e iOS con pesos de 2/4/8 bits y huella de ~0,8 GB en memoria, lo que permite ejecutar generación de texto sin conexión dentro de los límites de memoria de un *smartphone* actual. Es la ruta soportada oficialmente por Google AI Edge Gallery.
- Privacidad en el procesamiento de datos sensibles: al ejecutarse íntegramente en el dispositivo, el modelo procesa notas, mensajes o documentos sin enviarlos a un servidor, lo que es adecuado para aplicaciones sanitarias, legales o de mensajería personal.
- Automatización con herramientas en aplicaciones de escritorio: LiteRT-LM incluye *function calling* y plantillas de prompt; puede usarse para invocar APIs locales (calendario, ficheros) en una CLI de escritorio.
- Asistencia multimodal en dispositivos IoT y web: los módulos de visión y audio se cargan bajo demanda, de modo que un dispositivo con cámara o micrófono puede activar únicamente el módulo necesario y ahorrar memoria en el resto del tiempo.
- Resumen y clasificación de texto en el borde: el contexto de 2048 tokens de los benchmarks permite tareas de resumen, etiquetado o extracción de entidades sobre entradas cortas, ejecutando el modelo en CPU con XNNPack.
- Prototipado rápido en web: el README enlaza un Space de Hugging Face que ejecuta Gemma 4 E2B en el navegador, útil para demos y validación de casos de uso antes de integrar LiteRT-LM en una aplicación nativa.

## Benchmarks y rendimiento

La model card indica que las pruebas se realizaron con 1024 tokens de *prefill* y 256 de *decode*, con contexto de 2048 tokens mediante LiteRT-LM, pero los resultados numéricos no están presentes en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia (solo texto): hasta ~0,8 GB de pesos en memoria, más 1,12 GB de embeddings servidos por *memory mapping* según la model card; los módulos de visión y audio se cargan aparte bajo demanda.
- GPU: no se especifican modelos concretos en la información disponible; LiteRT emplea ML Drift para aceleración GPU y XNNPack para CPU.
- En GPU de consumo (RTX 4090, etc.): no disponible; este formato está orientado a dispositivos con LiteRT-LM, no a pipelines de servidor.
- Opciones de despliegue: LiteRT-LM (Android, iOS, escritorio, IoT y web), CLI de LiteRT-LM, y Google AI Edge Gallery. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 E2B (.litertlm, esta ficha) | ~2B (no confirmado) | 2048 en benchmarks | `.litertlm` | apache-2.0 en esta réplica | Cuantización 2/4/8 bits, despliegue en el dispositivo |
| `google/gemma-4-E2B-it` | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo base original |
| `litert-community/gemma-4-E2B-it-litert-lm` | ~2B (no confirmado) | 2048 en benchmarks | `.litertlm` | no disponible | Réplica original de la que procede esta copia |

No se conocen en la información proporcionada otros modelos comparables de la misma categoría; no disponible.

## Limitaciones y advertencias

- Esta réplica (`KillLoader/gemma-4-E2B-it-litert-lm`) registra 0 descargas y 0 likes, y su model card reproduce la de `litert-community/gemma-4-E2B-it-litert-lm`; conviene verificar el uso legítimo de la licencia Gemma del modelo base antes de producción.
- La licencia declarada es apache-2.0, pero el modelo base `google/gemma-4-E2B-it` suele tener su propia licencia de uso de Gemma; no disponible el detalle de la licencia del modelo base en la información proporcionada.
- Se trata de un modelo de ~2B parámetros con cuantización de 2/4/8 bits, por lo que la calidad de generación y el razonamiento serán menores que en modelos de mayor tamaño; riesgo de alucinación más alto.
- Contexto de 2048 tokens en los benchmarks publicados; para entradas más largas no hay datos verificados.
- No se detallan idiomas soportados ni sesgos conocidos en la información disponible.
- Limitaciones para *function calling* y agentes: el soporte existe en LiteRT-LM, pero no hay datos sobre precisión de invocación de herramientas ni sobre cadenas multi-paso.
- El tamaño del repositorio es de 33,2 GB, muy superior a la huella de inferencia de 0,8 GB; los artefactos incluidos (versiones completas, módulos, etc.) no se detallan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KillLoader/gemma-4-E2B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Google AI Edge Gallery (iOS): https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- LiteRT-LM CLI: https://ai.google.dev/edge/litert-lm/cli
- LiteRT-LM overview: https://ai.google.dev/edge/litert-lm/overview
- Demo web (Hugging Face Space): https://huggingface.co/spaces/tylermullen/Gemma4
- Blog de cuantización de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
