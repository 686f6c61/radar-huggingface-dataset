# kingjones777/Summerwise-27B-SuperRoc-GGUF

## Resumen

Summerwise-27B-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo multimodal Pleochroic-Ltd/Summerwise-27B, publicada por el usuario kingjones777. Su propósito no es entrenar un modelo nuevo, sino ofrecer una build optimizada para el motor de inferencia local Super Roc sobre hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), con el objetivo de maximizar el rendimiento en prompt processing y generación de tokens en GPUs integradas de AMD.

El repositorio incluye dos ficheros: el modelo principal en cuantización Q4_0 con formato ROCm-FP4 y un proyector multimodal (mmproj) en BF16, lo que confirma que el modelo base es image-text-to-text. La build emplea decodificación especulativa mediante MTP (multi-token prediction) y una caché de prompt que, según el autor, permite procesar alrededor de 587 tok/s en prompt y 26 tok/s en generación sobre un Ryzen AI Max+ 395 con 128 GB de memoria unificada.

Su relevancia actual radica en que facilita ejecutar un modelo de 27B con capacidad de visión en hardware consumer de AMD sin GPU dedicada, algo poco habitual en el ecosistema GGUF, tradicionalmente centrado en CUDA. La licencia Apache 2.0 del modelo base permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal image-text-to-text; detalles no publicados en la información disponible) |
| Parametros totales | 27B (según denominación del modelo base; no verificado en el recuento de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medición del autor) |
| Tipos de cuantizacion | Q4_0 en formato ROCm-FP4 (modelo principal); BF16 para el proyector multimodal (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con extensión ROCm-FP4) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Pleochroic-Ltd/Summerwise-27B en la documentación proporcionada. La model card del repositorio cuantizado no describe capas, mecanismos de atención ni datos de entrenamiento (número de tokens, composición del dataset, RLHF o DPO). El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta imágenes y texto como entrada y genera texto; el fichero mmproj en BF16 actúa como codificador visual que proyecta las representaciones de imagen al espacio del modelo de lenguaje.

La innovación técnica destacable de esta build es el uso de ROCm-FP4, un formato de cuantización de 4 bits desarrollado por el equipo ROCmFPX y adaptado para GPUs AMD, junto con decodificación especulativa MTP (multi-token prediction) y prompt lookup. Estas técnicas se integran en el motor Super Roc, construido sobre llama.cpp/ggml. El autor reporta una perplejidad de 5,29 en un documento técnico en inglés de 11.000 tokens con contexto de 4096, frente a 5,25 de un Q4_K_M estándar del mismo modelo, lo que sugiere una pérdida de calidad mínima respecto a la cuantización convencional.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el proyector multimodal BF16.
- Generación de código, con un rendimiento medido de 32,7 tok/s en dos prompts de código.
- Soporte de tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo automático.
- Modo de razonamiento opcional ("thinking") activable por petición mediante `chat_template_kwargs.enable_thinking`; desactivado por defecto en el comando de ejemplo.
- Decodificación especulativa MTP y prompt lookup para acelerar la inferencia.
- Caché de prompt: en la segunda vuelta de una conversación se reutilizaron 6961 de 6986 tokens de prompt.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local con visión en equipos Strix Halo: el modelo puede analizar capturas de pantalla, diagramas o documentos escaneados y responder preguntas sobre ellos, aprovechando el proyector BF16 y los 131.072 tokens de contexto para incluir varias imágenes y texto extenso en una misma conversación.
- Generación de código en estación de trabajo AMD: con 32,7 tok/s en prompts de código y soporte de tool calling, es adecuado para asistentes de programación locales que invocan herramientas (ejecución de tests, lectura de ficheros) sin depender de la nube.
- Automatización de agentes multi-paso: el soporte de function calling (7/8 en las pruebas del autor) y el modo thinking opcional permiten construir agentes que planifican y ejecutan acciones encadenadas en local.
- Procesamiento de documentos técnicos largos: la ventana de 131.072 tokens y la caché de prompt (reutilización de casi 7000 tokens en la segunda vuelta) lo hacen apto para resumir o consultar manuales y especificaciones extensas.
- Chat de atención al cliente offline: conversaciones multi-turno con contexto largo y baja latencia de prompt (587 tok/s) para entornos con requisitos de privacidad donde no se puede enviar datos a servicios externos.
- Prototipado de aplicaciones multimodales en Lemonade: el flujo `lemonade pull` / `lemonade chat` permite integrar el modelo en una interfaz de chat local para pruebas rápidas de aplicaciones image-text-to-text.
- Inferencia en hardware sin GPU dedicada: al ejecutarse en memoria unificada de 128 GB, permite desplegar un modelo de 27B en un mini-PC o portátil con Ryzen AI Max+ 395, escenario inviable con GPUs consumer de 16-24 GB.

## Benchmarks y rendimiento

Datos medidos por el autor en Ryzen AI Max+ 395 (128 GB), Super Roc 0.20.1, una petición a la vez, el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 14 s |
| Prompt tok/s (p1k) | 587,6 |
| Prompt tok/s (p8k) | 611,9 |
| Generación tok/s (p1k) | 26,12 |
| Generación tok/s (p8k) | 50,98 |
| Generación de código tok/s | 32,7 (media de 2 prompts) |
| Tool calls (requeridas / automáticas) | 7/8 / 7/8 |
| Caché de prompt, turno 2 (cacheado / total) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter | mtp |
| Perplejidad (documento técnico inglés de 11K tokens, contexto 4096) | 5,29 (Q4_K_M estándar del mismo modelo: 5,25) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero principal ocupa 15,3 GB y el mmproj 0,93 GB, por lo que se necesita aproximadamente 16,2 GB de memoria para los pesos, más la memoria para el contexto (131.072 tokens cargados en las pruebas del autor). El tamaño del repo es de 16,2 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, donde se midieron los rendimientos indicados.
- Otras GPUs AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1 de Super Roc; sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener algunas capas en memoria del sistema a menor velocidad.
- No cabe en GPUs consumer NVIDIA de 16 GB o menos sin offload a RAM, y no se documenta soporte CUDA para esta build.
- Opciones de despliegue: motor Super Roc (comando `superroc serve` con `--speculative mtp` y `--prompt-lookup`), integración con Lemonade (`lemonade pull` / `lemonade chat`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (carga en 14 s, prompt 587-612 tok/s, generación 26-51 tok/s según longitud de prompt).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Summerwise-27B-SuperRoc-GGUF (esta build) | 27B (según nombre) | 131.072 tokens | 26-51 tok/s generación, 587-612 tok/s prompt en Strix Halo | Apache 2.0 | GGUF para Super Roc / Lemonade |
| Pleochroic-Ltd/Summerwise-27B (base) | 27B (según nombre) | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Q4_K_M estándar del mismo modelo | 27B (según nombre) | no disponible | Perplejidad 5,25 (vs 5,29 de esta build) | Apache 2.0 | GGUF convencional |
| AMD Preview 1 de Super Roc | — | — | Sin velocidades publicadas en RDNA 3/3.5/4 | — | Build preview en GitHub |

No se dispone de datos de benchmarks comparativos con otros modelos de 27B de la misma categoría (multimodales o GGUF) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para el motor Super Roc y GPUs AMD; no se documenta compatibilidad con llama.cpp estándar, Ollama, vLLM o CUDA.
- Las velocidades publicadas corresponden a una única configuración (Ryzen AI Max+ 395, 128 GB, una petición a la vez) y no garantizan el mismo rendimiento en otros chips; el soporte para RDNA 3/3.5/4 es preview y sin mediciones.
- El recuento de parámetros de 27B no está verificado en la información disponible; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La perplejidad ligeramente superior (5,29 frente a 5,25 del Q4_K_M) indica una pequeña pérdida de calidad por la cuantización ROCm-FP4.
- El modo thinking está desactivado por defecto en el comando de ejemplo; debe activarse por petición.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de la build preview para otras GPUs AMD no están detalladas.
- El repositorio no tiene likes ni documentación ampliada más allá de la model card; el soporte comunitario es limitado (942 descargas).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Summerwise-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Pleochroic-Ltd/Summerwise-27B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de resultados en otras GPUs: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
