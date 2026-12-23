# AMAImedia/Inkling-2-Mini-BF16-GGUF

## Resumen

Inkling-2-Mini-BF16-GGUF es una cuantización en GGUF publicada por AMAImedia del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, en su variante "Unbound" (abliterated/uncensored) derivada de nokeepai/Inkling-2-Mini-Unbound. El modelo original es un transformer autoregresivo con arquitectura de bucle ("looped transformer") y capas de mezcla de expertos (MoE) dispersa, diseñado para entradas de texto e imagen y salidas de texto, orientado a desarrolladores que construyen aplicaciones de agentes, asistentes de código, chatbots y sistemas RAG.

La relevancia de esta ficha radica en que el checkpoint original se distribuye en precisiones mixtas NVFP4 y MXFP8 con un tamaño aproximado de 20 GB, lo que permite inferencia local en hardware de consumo elevado (DGX Spark, Apple Silicon con 32 GB o más, GPUs con 32 GB de VRAM recomendados). Esta publicación concreta ofrece pesos en BF16 y GGUF para su uso con llama.cpp, Ollama, Unsloth y otros entornos de inferencia cuantizada.

Conviene señalar que se trata de una variante "abliterated" y "uncensored", es decir, con las capas de rechazo modificadas para reducir negativas del modelo, lo que tiene implicaciones importantes de seguridad y cumplimiento en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de capas (looped transformer); atención híbrida local/global |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE: 8 de 128 expertos por token y capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (el modelo base se distribuye en NVFP4 y MXFP8 mixtos) |
| Idiomas soportados | Inglés y soporte multilingüe general (etiquetas: en, multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo multimodal de 24 capas con capas feed-forward de mezcla de expertos dispersa. La innovación principal es su naturaleza "looped": las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atención combina capas locales y globales. El modelo acepta texto e imagen como entrada y genera texto.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo original se publica con pesos abiertos bajo Apache 2.0 y se ofrece acceso vía la plataforma Tinker de Thinking Machines Lab, además de soporte de post-entrenamiento con Miles y SkyRL.

## Capacidades

- Generación de texto multimodal: acepta texto e imagen como entrada y produce texto.
- Razonamiento y conversación multi-turno de propósito general.
- Generación de código en múltiples lenguajes de programación.
- Soporte de sistemas agénticos y de uso de herramientas (tool use), según la model card del modelo original.
- Instrucciones y tareas de lenguaje natural y visuales de propósito general.
- Soporte multilingüe general, con inglés como idioma principal.
- Variante "abliterated/uncensored": capas de rechazo modificadas para reducir negativas del modelo.
- Compatible con endpoints y con los principales frameworks de inferencia (vLLM, SGLang, llama.cpp, Ollama, Unsloth).

## Casos de uso

- Asistentes de código en local: el modelo puede integrarse en entornos de desarrollo para autocompletado y generación de código en varios lenguajes, ejecutándose en una estación de trabajo con GPU de 32 GB o Apple Silicon de 32 GB o más.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con entrada de texto e imagen (por ejemplo, capturas de pantalla de incidencias), aprovechando su naturaleza multimodal y conversacional.
- Sistemas RAG con soporte visual: recuperación de documentos que incluyen figuras o tablas y generación de respuestas citando el contenido recuperado, usando el modelo como generador final.
- Automatización de doblaje y flujos de medios: la publicación forma parte de la plataforma NOESIS de automatización de doblaje multilingüe de AMAImedia, por lo que encaja en pipelines de transcripción, traducción y generación de guiones.
- Agentes de automatización con uso de herramientas: integración en flujos agénticos que requieren llamadas a funciones y razonamiento en varios pasos, con despliegue mediante vLLM o SGLang en un servidor con GPU.
- Procesamiento de documentos con imágenes: extracción y resumen de información de capturas, diagramas o documentos escaneados en entornos donde no se permite enviar datos a la nube.
- Investigación y fine-tuning: pesos abiertos bajo Apache 2.0 que permiten ajuste fino con Miles o SkyRL y experimentación académica sobre arquitecturas looped y MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Checkpoint original: aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8; el repositorio GGUF/BF16 ocupa 59 GB en disco.
- VRAM recomendada: 32 GB o más según la model card del modelo original.
- Hardware oficialmente soportado: 1x NVIDIA DGX Spark; dispositivos Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio).
- Otras GPUs: posibles con 32 GB o más de VRAM (por ejemplo, A100 40/80 GB, H100, RTX 6000 Ada, RTX 5090); no se confirma compatibilidad con GPUs de consumo de 24 GB o menos para el checkpoint completo, aunque las cuantizaciones GGUF reducidas podrían caber.
- Frameworks de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs (estos dos últimos en Apple Silicon).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-BF16-GGUF (esta ficha) | no disponible (MoE, 24 capas, 128 expertos) | no disponible | Sí (texto + imagen) | Apache 2.0 | Variante abliterated/uncensored en GGUF/BF16 |
| Inkling-2-Mini (original, Thinking Machines Lab) | no disponible | no disponible | Sí | Apache 2.0 | Checkpoint oficial en NVFP4/MXFP8, ~20 GB |
| Inkling-2-Mini-Unbound (nokeepai) | no disponible | no disponible | Sí | Apache 2.0 | Base de la variante uncensored |
| Inkling-2-Mini-Ora-GGUF (oracomputing) | no disponible | no disponible | Sí | Apache 2.0 | Cuantizaciones GGUF alternativas |

No se dispone de datos de benchmarks ni de especificaciones de parámetros y contexto para comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Variante "abliterated/uncensored": las capas de rechazo han sido modificadas, por lo que el modelo puede generar contenido que los modelos alineados rechazarían; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir información incorrecta, especialmente en tareas visuales o multilingües.
- Idiomas: el soporte multilingüe es general pero no se detallan los idiomas cubiertos ni su calidad; el inglés es el idioma principal.
- Longitud de contexto: no disponible, lo que impide garantizar el rendimiento en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado por una variante sin alineación de seguridad.
- Cuantizaciones GGUF: pueden degradar la calidad respecto al checkpoint original en BF16 o en precisiones mixtas; no se han publicado evaluaciones comparativas.
- Origen de la publicación: es una cuantización de terceros (AMAImedia) sobre una variante de terceros (nokeepai) del modelo original; conviene verificar la integridad de los pesos antes de usarlos en producción.
- El repositorio ocupa 59 GB, por lo que requiere espacio en disco considerable además de la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Inkling-2-Mini-BF16-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- GGUF de oracomputing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Documentación de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Tinker playground: https://tinker.thinkingmachines.ai/playground
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
