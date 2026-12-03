# AMAImedia/Inkling-2-Mini-BF16-GGUF

## Resumen

Inkling-2-Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se distribuye con pesos abiertos bajo licencia Apache 2.0 y está pensado para desarrolladores que construyen aplicaciones basadas en IA, incluyendo sistemas agénticos con uso de herramientas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). La versión aquí documentada es una cuantización GGUF en BF16 publicada por AMAImedia, derivada de la variante "Unbound" (abliterated/uncensored) de nokeepai, que a su vez parte del modelo original de Thinking Machines.

El modelo emplea una arquitectura de transformer decodificador con capas de alimentación directa de tipo Mixture-of-Experts (MoE) disperso y un esquema de "looping" en el que las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que resulta en 48 aplicaciones de capa por token a partir de 24 capas de pesos. Cuenta con aproximadamente 26.400 millones de parámetros totales (según los safetensors del repositorio) y enruta cada token a 8 de 128 expertos por capa.

Su relevancia actual radica en que ofrece capacidades multimodales y agénticas en un tamaño que puede ejecutarse en hardware local de gama alta (una NVIDIA DGX Spark, equipos Apple Silicon con 32 GB o más, o GPUs con 32 GB o más de VRAM), con soporte en múltiples frameworks de inferencia como vLLM, SGLang, llama.cpp, Ollama y Unsloth. La variante aquí publicada añade además el componente "uncensored/abliterated", orientado a usos donde se busca reducir los rechazos del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador multimodal con MoE disperso y capas "looped" (24 capas, 12 centrales ejecutadas 3 veces = 48 aplicaciones por token) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | 8 de 128 expertos por capa (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta versión); el modelo original se distribuye en NVFP4 y MXFP8 mixtos; existen versiones GGUF cuantizadas |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (repo de 59,0 GB) |

## Arquitectura y entrenamiento

Inkling-2-Mini es un transformer autorregresivo multimodal con arquitectura de 24 capas decodificador-only. Las capas de alimentación directa emplean un esquema de Mixture-of-Experts disperso: cada token se enruta a 8 de 128 expertos por capa. La innovación estructural principal es el "looping": las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de solo 24 capas de pesos, lo que incrementa la profundidad efectiva sin aumentar el recuento de parámetros. La atención es un híbrido de capas locales y globales.

El modelo acepta entradas de texto e imagen y genera texto, y está diseñado para uso conversacional, seguimiento de instrucciones, tareas de código y flujos agénticos con uso de herramientas. El checkpoint original se distribuye en precisiones mixtas NVFP4 y MXFP8 con un tamaño aproximado de 20 GB. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La versión documentada aquí es una cuantización BF16 en formato GGUF realizada por AMAImedia sobre la variante "Unbound" (abliterated/uncensored) de nokeepai, que modifica el comportamiento de rechazo del modelo original.

## Capacidades

- Generación de texto y conversación multi-turno con seguimiento de instrucciones.
- Comprensión de imágenes (pipeline image-text-to-text): el modelo acepta entradas visuales junto con texto.
- Razonamiento y tareas de lenguaje natural de propósito general.
- Soporte de lenguajes de programación múltiples, orientado a asistentes de código.
- Capacidades agénticas y de uso de herramientas (tool calling / function calling), según la model card del modelo original.
- Soporte multilingüe general, con inglés como idioma principal.
- Adecuado para sistemas de generación aumentada por recuperación (RAG).
- Variante "uncensored/abliterated": reduce los rechazos del modelo original en respuestas a contenido sensible.
- Modo de pesos abiertos que permite fine-tuning e integración en productos de terceros.

## Casos de uso

- Asistentes de código en producción: el modelo soporta múltiples lenguajes de programación y uso de herramientas, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y explicación de errores a partir de fragmentos de repositorio.
- Atención al cliente automatizada: puede gestionar conversaciones multi-turno con contexto conversacional, aunque la longitud exacta de contexto no está disponible y debe validarse antes de desplegar en producción.
- Sistemas agénticos con uso de herramientas: al soportar tool calling, puede orquestar llamadas a APIs, consultas a bases de datos y flujos de varios pasos en aplicaciones de automatización.
- RAG sobre documentación técnica: combinado con un recuperador, puede responder preguntas sobre manuales, bases de conocimiento internas o documentación de producto, citando el contexto recuperado.
- Análisis de imágenes con salida textual: al aceptar entradas image-text-to-text, puede describir capturas, extraer información de diagramas o asistir en tareas de accesibilidad (alt-text, descripciones).
- Fine-tuning especializado: al publicarse con pesos abiertos y licencia Apache 2.0, puede ajustarse con frameworks como Miles o SkyRL para dominios concretos (legal, médico, soporte interno) sin restricciones de licencia comercial.
- Doblaje y automatización multimedia: la organización publicadora enmarca el modelo dentro de una plataforma de doblaje multilingüe, por lo que puede emplearse en transcripción, traducción y generación de guiones en flujos de postproducción.
- Despliegue local en estaciones de trabajo: al caber en equipos Apple Silicon de 32 GB o más y en GPUs con 32 GB o más de VRAM, es viable para prototipado y procesamiento de datos sensibles sin salir a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint original se distribuye en unos 20 GB con precisiones mixtas NVFP4 y MXFP8; esta versión BF16 en GGUF ocupa un repositorio de 59,0 GB, por lo que la inferencia en BF16 requiere más memoria que el checkpoint original.
- Hardware oficialmente soportado para el modelo original: 1x NVIDIA DGX Spark; dispositivos Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio); otras GPUs con 32 GB o más de VRAM recomendados.
- En BF16, con 26.400 millones de parámetros, se estima que la inferencia requiere del orden de 50 GB o más de memoria, por lo que no cabe en GPUs de consumo de 24 GB en esta precisión; para GPUs de consumo (RTX 4090 de 24 GB, RTX 3090) sería necesario recurrir a cuantizaciones GGUF de menor precisión (Q4, Q5, Q8), disponibles en el ecosistema del modelo.
- Frameworks de despliegue soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs (estos dos últimos en Apple Silicon).
- Post-entrenamiento soportado con Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (esta ficha, BF16 GGUF) | 26,4 B (MoE, 8/128 expertos) | no disponible | Texto + imagen | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Inkling-2-Mini original (Thinking Machines) | 26,4 B (MoE) | no disponible | Texto + imagen | Apache 2.0 | Hugging Face, Tinker, SGLang, vLLM |
| Inkling-2-Mini-Unbound (nokeepai) | 26,4 B (MoE) | no disponible | Texto + imagen | Apache 2.0 (según repo base) | Hugging Face |
| Otros modelos MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento comparativo (benchmarks) frente a alternativas de la misma categoría, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La variante "uncensored/abliterated" modifica el comportamiento de rechazo del modelo original; esto puede aumentar el riesgo de generar contenido inapropiado, sesgado o dañino y reduce las salvaguardas de alineación. No es recomendable para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de código, RAG o atención al cliente deben añadirse verificaciones y citas de fuentes.
- La longitud de contexto no está documentada en la información disponible; debe validarse empíricamente antes de diseñar flujos con contexto largo.
- El soporte multilingüe es "general", con inglés como idioma principal; el rendimiento en castellano y otros idiomas no está cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero la model card de esta cuantización incluye enlaces de donación y texto promocional que no constituyen términos de licencia adicionales; conviene revisar la licencia del modelo base original.
- Esta versión es una cuantización BF16 en GGUF de 59 GB, más pesada que el checkpoint original de ~20 GB; en hardware limitado puede degradar la latencia o requerir cuantizaciones menores.
- El repositorio tiene muy pocas interacciones (1 like) y procede de un publicador independiente; conviene validar la fidelidad de la cuantización frente al modelo original antes de usarla en producción.
- No se dispone de información sobre sesgos específicos medidos, evaluación de seguridad ni datos de entrenamiento que permitan auditar el modelo.

## Enlaces

- Repositorio Hugging Face de esta versión: https://huggingface.co/AMAImedia/Inkling-2-Mini-BF16-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound (abliterated): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio GGUF de oracomputing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Documentación de Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Documentación de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentación de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Sitio de AMAImedia: https://www.amaimedia.com
- X (Twitter) de AMAImedia: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram de AMAImedia: https://t.me/AMAImediacom
