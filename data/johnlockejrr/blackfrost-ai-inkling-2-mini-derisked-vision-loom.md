# johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-vision-loom

## Resumen

Blackfrost-AI-Inkling-2-Mini-Derisked-vision-loom es un paquete multimodal de vision publicado por johnlockejrr sobre el modelo base cuantizado johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF. El paquete esta empaquetado para la libreria Loom (hrx-loom 0.3.0), un runtime de inferencia orientado a GPU AMD Strix Halo, y combina los pesos de texto en cuantizacion UD-Q4_K_XL con un proyector multimodal compartido `mmproj-F16.gguf` para habilitar la entrada de imagenes.

El modelo resuelve el problema de ejecutar inferencia multimodal (texto e imagen) en hardware Strix Halo con un formato de paquete especifico de Loom, incluyendo decodificacion especulativa (dflash) y un pipeline de vision propio denominado inkling2v (ViT con CLS, pad-align, merge 2x2 de parches y proyector GELU-ERF). La relevancia actual radica en que permite procesar imagenes en local sobre APUs AMD Strix Halo con un servidor compatible con la API OpenAI (`loom-serve`), sin depender de GPUs NVIDIA ni de servicios en la nube.

La informacion disponible es escasa en cuanto a parametros, contexto y datos de entrenamiento: la model card se centra en el empaquetado y el procedimiento de despliegue, no en las especificaciones del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; modulo de vision inkling2v: ViT con CLS, pad-align, merge 2x2 de parches, proyector GELU-ERF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); proyector multimodal mmproj-F16.gguf |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (pesos de texto y mmproj); paquete Loom (model.json) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Inkling-2-Mini ni sobre sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card no documenta estos aspectos.

Lo que si se describe es la arquitectura del modulo de vision anadido: la ruta de imagen usa inkling2v, un ViT con token CLS, alineacion por relleno (pad-align), fusion 2x2 de parches externos compatible con `build_patch_merge_permute` de llama.cpp, y un proyector GELU-ERF. El chat emplea bloques `<|content_image|>` por parte segun el formato de Inkling, con inyeccion de esfuerzo de razonamiento (thinking-effort). El paquete tambien incorpora un drafter para decodificacion especulativa (dflash) y soporte de `loom-serve` con `--pool_backing=fixed` y `completion_spin_ns` configurable.

## Capacidades

- Generacion de texto con soporte de modo de razonamiento configurable mediante `chat_template_kwargs.reasoning_effort` (por ejemplo, `"none"` para respuestas breves).
- Entrada de imagenes en conversaciones: el servidor acepta peticiones OpenAI-style con partes `image_url`.
- Procesamiento multimodal texto-imagen mediante el proyector mmproj-F16.gguf.
- Decodificacion especulativa (dflash) para acelerar la generacion.
- Servidor compatible con la API `/v1/chat/completions` de OpenAI.
- Soporte de bloques de contenido de imagen por parte (`<|content_image|>`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local con imagenes en Strix Halo: desplegar `loom-serve` sobre una APU AMD Strix Halo y enviar peticiones con `image_url` para describir, resumir o responder preguntas sobre capturas y fotografias sin salir del equipo.
- Analisis de capturas de pantalla en flujos de soporte tecnico: el modelo puede recibir una captura y generar una explicacion del error o los pasos de resolucion, usando `reasoning_effort: "none"` para respuestas concisas.
- Extraccion de informacion de imagenes de documentos: procesar fotos de recibos, etiquetas o formularios y devolver texto estructurado mediante la API compatible con OpenAI.
- Prototipado de aplicaciones multimodales: integrar el endpoint `/v1/chat/completions` en una aplicacion existente que ya use el esquema OpenAI, cambiando solo la URL base al servidor local.
- Evaluacion de cuantizaciones GGUF en hardware AMD: comparar el rendimiento de UD-Q4_K_XL con y sin decodificacion especulativa dflash en Strix Halo para elegir configuracion de despliegue.
- Inferencia privada de vision en entornos sin GPU NVIDIA: usar el paquete Loom como alternativa a runtimes CUDA cuando el hardware disponible es una APU Strix Halo.
- Generacion de descripciones de imagenes para accesibilidad: producir texto alternativo a partir de imagenes en un pipeline local por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamano del modelo base, no documentado; la cuantizacion es UD-Q4_K_XL).
- GPU recomendadas: AMD Strix Halo (requisito explicito del paquete, con `--device=amdgpu://`).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta orientado a Loom sobre Strix Halo.
- Opciones de despliegue: `hrx-loom` (version >= 0.3.0) con `loom-fetch` y `loom-serve`; el modelo base esta en formato GGUF, por lo que en teoria es compatible con runtimes GGUF como llama.cpp, aunque la model card solo documenta el flujo Loom.
- Nota de despliegue: ejecutar un solo servidor ligado a GPU en Strix Halo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria ni de sus especificaciones.

## Limitaciones y advertencias

- La model card no documenta parametros, contexto, idiomas ni datos de entrenamiento del modelo base, lo que dificulta evaluar su idoneidad para produccion.
- El paquete esta disenado especificamente para hrx-loom 0.3.0 sobre AMD Strix Halo; no se garantiza su funcionamiento en otros runtimes o GPUs.
- El campo `inference: false` en los metadatos indica que el modelo no es ejecutable directamente mediante la inferencia gestionada de Hugging Face.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Inkling-2-Mini original, no documentadas aqui.
- Riesgo de alucinacion en tareas de vision: no hay evaluaciones publicadas que lo cuantifiquen.
- El modo de razonamiento puede alargar las respuestas; la model card recomienda `reasoning_effort: "none"` para respuestas breves.
- Solo debe ejecutarse un servidor ligado a GPU en Strix Halo para evitar conflictos de recursos.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-vision-loom
- Modelo base GGUF: https://huggingface.co/johnlockejrr/Blackfrost-AI-Inkling-2-Mini-Derisked-GGUF
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
