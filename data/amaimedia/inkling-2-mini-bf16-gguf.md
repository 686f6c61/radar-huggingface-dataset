# AMAImedia/Inkling-2-Mini-BF16-GGUF

## Resumen

Inkling-2-Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab que acepta entradas de texto e imagen y genera texto. Se distribuye como un transformer autoregresivo "looped" con capas MoE dispersas: 24 capas de decoder-only donde las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que produce 48 aplicaciones de capa por token a partir de 24 capas de pesos. Cada token se enruta a 8 de 128 expertos por capa, y la atención combina capas locales y globales.

La ficha que nos ocupa, AMAImedia/Inkling-2-Mini-BF16-GGUF, es una cuantización comunitaria en GGUF BF16 del modelo base, publicada por AMAImedia (Ilia Bolotnikov) el 21 de noviembre de 2026 como parte de su plataforma NOESIS de doblaje automatizado. Según los tags del repositorio, deriva de la variante "Unbound" de nokeepai, que a su vez es una versión abliterated/uncensored del Inkling-2-Mini original; el autor la etiqueta como "uncensored" y "abliterated".

El modelo es relevante porque ofrece capacidades multimodales y de razonamiento agéntico en un checkpoint de aproximadamente 26.400 millones de parámetros totales (con solo una fracción activa por token gracias al MoE), pensado para ejecutarse en hardware local de 32 GB o más, incluyendo Apple Silicon y una NVIDIA DGX Spark. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y capas "looped" (24 capas, 12 centrales repetidas 3 veces = 48 aplicaciones por token); atención híbrida local/global |
| Parámetros totales | 26.388.646.440 (dato de safetensors) |
| Parámetros activos | No disponible (8 de 128 expertos por capa y token; el número exacto de parámetros activos no se especifica) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (esta ficha); el ecosistema incluye GGUF cuantizado (llama.cpp, Unsloth) y el checkpoint original en NVFP4/MXFP8 mixto |
| Idiomas soportados | Inglés y soporte multilingüe general (según model card); lista concreta de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (BF16 en este repo); checkpoint original en NVFP4/MXFP8 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con capas feed-forward de tipo Mixture-of-Experts disperso. La innovación estructural principal es el esquema "looped": las 12 capas intermedias se reutilizan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa efectivas a partir de solo 24 conjuntos de pesos. En cada capa, el router asigna cada token a 8 de 128 expertos. La atención es híbrida, combinando capas de atención local con capas de atención global, lo que reduce el coste computacional en secuencias largas.

El checkpoint original se distribuye en precisiones mixtas NVFP4 y MXFP8 con un tamaño aproximado de 20 GB, lo que permite inferencia local en dispositivos de 32 GB o más. La model card menciona el uso de la plataforma Tinker para fine-tuning y acceso por API, así como soporte de post-entrenamiento con Miles y SkyRL, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Esta ficha concreta es una cuantización BF16 de la variante Unbound (abliterated), por lo que hereda el comportamiento del modelo base con las capas de rechazo modificadas.

## Capacidades

- Generación de texto conversacional e instrucciones de propósito general.
- Comprensión de imágenes (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y tareas multimodal texto-imagen.
- Razonamiento y codificación en múltiples lenguajes de programación (según la model card del modelo base).
- Soporte para sistemas agénticos y de uso de herramientas (tool calling / function calling), indicado explícitamente en la model card.
- Integración en asistentes de código y sistemas de generación aumentada por recuperación (RAG).
- Capacidades multilingües generales (inglés y otros idiomas).
- Variante "uncensored"/"abliterated": se han eliminado o atenuado los mecanismos de rechazo, lo que cambia el comportamiento en consultas sensibles.

## Casos de uso

- Asistentes conversacionales multi-turno: el modelo puede mantener diálogos con contexto e instrucciones complejas, adecuado para chatbots de atención al cliente donde se requiere seguir políticas y responder en varios idiomas.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, permite extraer información de capturas, formularios o gráficos y responder preguntas sobre ellos en un mismo flujo.
- Asistentes de código en pipelines de CI/CD: su soporte de tool calling y lenguajes de programación permite integrarlo en revisiones automáticas, generación de parches y explicación de errores.
- Sistemas RAG: puede actuar como generador final que sintetiza respuestas a partir de fragmentos recuperados, con capacidad de citar y estructurar la respuesta.
- Doblaje y localización automatizada: el autor lo publica dentro de su plataforma NOESIS de doblaje multilingüe, donde el modelo puede generar guiones adaptados y traducciones contextualizadas.
- Prototipado en hardware local: al caber en equipos de 32 GB (Apple Silicon, DGX Spark, GPUs con 32 GB de VRAM), sirve para experimentación y demos sin depender de la nube.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, es útil para estudiar el comportamiento de modelos sin capas de rechazo y comparar con el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint original ocupa unos 20 GB en NVFP4/MXFP8; esta versión BF16 en GGUF es considerablemente mayor (el repo pesa 59 GB), por lo que requiere aproximadamente 52-56 GB de memoria para cargar los pesos completos en BF16.
- GPU recomendadas: NVIDIA DGX Spark (soporte oficial del modelo base), GPUs con 32 GB o más de VRAM para el checkpoint original; para esta ficha BF16 se recomienda 64 GB de VRAM o más, o bien descargar variantes GGUF cuantizadas a 8 bits o menos.
- Consumer GPU: el modelo base cuantizado cabe en Apple Silicon con 32 GB o más (MacBook, Mac mini, Mac Studio) y en GPUs de 32 GB; la versión BF16 completa no cabe en GPUs de consumo de 24 GB sin cuantizar.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs (estos dos últimos en Apple Silicon).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (Thinking Machines) | ~26,4 B totales (MoE) | No disponible | Texto + imagen | Apache 2.0 | Pesos abiertos en HF, Tinker |
| Inkling-2-Mini-Unbound (nokeepai) | ~26,4 B totales (MoE) | No disponible | Texto + imagen | Apache 2.0 | GGUF/abliterated en HF |
| Esta ficha (AMAImedia BF16 GGUF) | ~26,4 B totales (MoE) | No disponible | Texto + imagen | Apache 2.0 | GGUF BF16 en HF |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Al ser una variante "uncensored"/"abliterated", se han atenuado los mecanismos de rechazo: puede generar contenido que el modelo original bloquearía, con implicaciones de seguridad y cumplimiento normativo.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de razonamiento visual y código.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar cargas con secuencias largas.
- La lista concreta de idiomas soportados no está disponible; el soporte multilingüe es general y puede degradarse fuera del inglés.
- El tamaño BF16 (59 GB de repo) limita su despliegue a hardware de gama alta o requiere cuantización adicional.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los modelos base y de la variante Unbound antes de uso comercial, así como las obligaciones de atribución.
- Es una cuantización comunitaria, no oficial de Thinking Machines Lab; la calidad puede diferir del checkpoint original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Inkling-2-Mini-BF16-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio GGUF de oracomputing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- AMAImedia: https://www.amaimedia.com
