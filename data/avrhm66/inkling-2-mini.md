# Avrhm66/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se publicó el 20 de noviembre de 2026 con licencia Apache 2.0 y pesos abiertos, y está pensado para desarrolladores que construyen aplicaciones con agentes, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su relevancia actual reside en combinar un tamaño contenido (26.400 millones de parámetros totales, 3.400 millones activos) con una ventana de contexto de hasta 1 millón de tokens y capacidades nativas de visión.

Arquitectura y entrenamiento: se trata de un transformer decodificador de 24 capas con capas de alimentación directa de tipo Mixture-of-Experts disperso (8 de 128 expertos por token) y una innovación estructural denominada "looped transformer": las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos. El modelo es nativamente multimodal, con un vision transformer que proyecta imágenes y texto a un espacio oculto compartido.

El checkpoint se distribuye en un único archivo de unos 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que permite ejecutarlo en hardware de consumo como un DGX Spark de NVIDIA o equipos Apple Silicon con 32 GB o más de memoria unificada. No obstante, la información pública disponible sobre el modelo es limitada: la model card está truncada y no se detallan composición del dataset, número de tokens de entrenamiento ni resultados completos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con MoE disperso y capas centrales en bucle (looped transformer), nativamente multimodal |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) nominales; 5.400 millones (5,4B) efectivos por token al ejecutarse tres pasadas por las capas en bucle |
| Longitud de contexto | Hasta 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 y MXFP8 en el checkpoint oficial; versiones GGUF cuantizadas disponibles vía Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general; lenguajes de programación múltiples |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint único de ~20 GB en precisiones mixtas NVFP4/MXFP8); GGUF disponible en repositorios derivados |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer autorregresivo decodificador de 24 capas con capas de alimentación directa de tipo Mixture-of-Experts disperso: cada token se enruta a 8 de 128 expertos por capa. La innovación principal es el esquema de capas en bucle: las 12 capas centrales se ejecutan tres veces compartiendo pesos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. Esto incrementa la capacidad efectiva sin aumentar el número de parámetros almacenados; según la model card, cada pasada adicional por las capas en bucle añade aproximadamente 1.000 millones de parámetros activos efectivos, resultando en 5.400 millones por token con las tres pasadas.

La atención es híbrida, combinando capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y tanto las representaciones visuales como las textuales se proyectan a un espacio oculto compartido que procesa el decodificador de forma conjunta. Respecto al entrenamiento, la model card indica que los datos incluyen texto, imágenes y vídeo, procedentes de fuentes públicas, terceros, generación interna y datos sintéticos, con procesos de limpieza, deduplicación y filtrado. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Comprensión de imágenes: entrada de cualquier imagen basada en píxeles, con rendimiento óptimo cuando cada dimensión está entre 40 y 4096 píxeles.
- Razonamiento y tareas de lenguaje natural de propósito general.
- Soporte de lenguajes de programación múltiples (asistentes de código).
- Capacidades de agente y uso de herramientas (tool calling / function calling), según el uso previsto declarado.
- Soporte multilingüe general, con inglés como idioma principal.
- Integración en sistemas RAG.
- Ventana de contexto de hasta 1 millón de tokens para documentos e historiales extensos.
- Ajuste fino disponible a través de la plataforma Tinker y de frameworks como Miles y SkyRL.

## Casos de uso

- Asistentes de código en producción: el modelo soporta múltiples lenguajes de programación y uso de herramientas, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y explicación de errores a partir de fragmentos de repositorio.
- Atención al cliente automatizada: con una ventana de 1M tokens puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar contexto.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto de forma conjunta, puede procesar facturas, capturas de pantalla o diagramas junto a texto explicativo en un mismo flujo.
- Sistemas RAG multimodales: la combinación de contexto largo y visión permite indexar y consultar corpus que mezclan texto e imágenes, devolviendo respuestas fundamentadas.
- Agentes autónomos con tool calling: su tamaño contenido (3,4B activos nominales) y su soporte de function calling lo hacen adecuado para bucles de agente con múltiples pasos donde el coste por token importa.
- Despliegue en local y en el borde: el checkpoint de ~20 GB en NVFP4/MXFP8 cabe en un DGX Spark o en un Mac con 32 GB de memoria unificada, lo que habilita asistentes privados sin conexión a la nube.
- Ajuste fino específico de dominio: mediante Tinker, Miles o SkyRL se puede especializar el modelo en tareas verticales (legal, médico, soporte interno) partiendo de los pesos abiertos.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero el contenido disponible está truncado y no permite extraer los valores numéricos de forma fiable. Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint oficial ocupa unos 20 GB en precisiones mixtas NVFP4/MXFP8; se recomiendan 32 GB o más de VRAM para inferencia.
- GPU recomendadas: 1x NVIDIA DGX Spark; otras GPU con 32 GB o más de VRAM son compatibles según la model card.
- Apple Silicon: equipos con 32 GB o más de memoria unificada (MacBook, Mac mini, Mac Studio).
- Cabe en GPU de consumo: sí, en configuraciones con 32 GB o más de VRAM o memoria unificada; las versiones GGUF cuantizadas de Unsloth y llama.cpp permiten ajustar aún más el consumo.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluye GGUF), llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Ajuste fino: Tinker (plataforma y playground), Miles y SkyRL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card menciona explícitamente los siguientes modelos como referencia de comparación, aunque los datos numéricos de la tabla están truncados y no se pueden reproducir con fiabilidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 3,4B activos (5,4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face, Tinker |
| Gemma 4 31B | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los datos de parámetros, contexto y licencia de los modelos comparables no figuran en la información proporcionada; solo se conocen sus nombres como referencias de la tabla de evaluaciones del autor.

## Limitaciones y advertencias

- La model card está truncada en la información disponible: faltan detalles sobre composición del dataset, número de tokens de entrenamiento y resultados completos de benchmarks, lo que dificulta una evaluación rigurosa previa a producción.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mecanismos específicos de mitigación en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse con datos de internet y sintéticos, es previsible que herede sesgos de esas fuentes.
- Idiomas: el inglés es el idioma principal; el soporte multilingüe se describe como "general" sin garantías por idioma.
- El modelo se distribuye en precisiones NVFP4/MXFP8; la conversión a otras precisiones o cuantizaciones puede alterar el comportamiento.
- Aunque la licencia es Apache 2.0, existe una Política de Uso Aceptable del modelo enlazada por el autor que conviene revisar antes de un despliegue comercial.
- El identificador de Hugging Face del autor de esta ficha (Avrhm66/Inkling-2-Mini) no coincide con el repositorio oficial citado en la model card (thinkingmachines/Inkling-2-Mini); verificar el origen de los pesos antes de usarlos en producción.
- El modelo tiene pocas descargas (21) y ningún "like" en el momento de la consulta, lo que sugiere una adopción muy temprana y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face (ficha consultada): https://huggingface.co/Avrhm66/Inkling-2-Mini
- Repositorio oficial citado en la model card: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers en PyPI: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF de llama.cpp: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
