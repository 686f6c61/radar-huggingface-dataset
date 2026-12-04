# alirezakm10/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está orientado a aplicaciones de desarrollo: asistentes de código, sistemas agénticos con uso de herramientas, chatbots y pipelines de generación aumentada por recuperación (RAG). Su relevancia radica en combinar una arquitectura poco habitual (transformer con capas repetidas en bucle y mezcla de expertos dispersa) con un tamaño contenido que permite ejecución en hardware local de gama alta para consumidores.

El modelo cuenta con 26.400 millones de parámetros totales, de los cuales 3.400 millones están activos por token en una sola pasada; dado que las 12 capas centrales se ejecutan tres veces con pesos compartidos, el cómputo efectivo asciende a unos 5.400 millones de parámetros activos por token. Emplea 24 capas de decoder-only con capas de feed-forward de tipo MoE disperso, donde cada token se enruta a 8 de 128 expertos, y combina atención local con atención global.

La ventana de contexto alcanza 1 millón de tokens, una cifra notable para su tamaño. Se distribuye como un único checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que facilita su despliegue en un DGX Spark de NVIDIA o en equipos Apple Silicon con 32 GB o más de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y capas en bucle (looped transformer) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3,4B por pasada; 5,4B efectivos por token (tres pasadas sobre las 12 capas centrales) |
| Longitud de contexto | Hasta 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 y MXFP8 nativos; versiones GGUF cuantizadas disponibles (Unsloth, llama.cpp) |
| Idiomas soportados | Ingles y soporte multilingue general; multiples lenguajes de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint unico de ~20 GB en precision mixta NVFP4/MXFP8) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer autorregresivo multimodal con 24 capas de decoder-only. Las capas de feed-forward son de mezcla de expertos dispersa: cada token se enruta a 8 de 128 expertos por capa. La innovación estructural principal es el bucle de capas: las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 conjuntos de pesos. Cada pasada adicional por las capas en bucle añade aproximadamente 1.000 millones de parámetros activos efectivos. La atención es híbrida, combinando capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y tanto las representaciones de imagen como las de texto se proyectan a un espacio oculto compartido que procesa el decoder de forma conjunta.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios públicos, datos generados internamente y datos sintéticos o aumentados. El proceso de curación comprende limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y para objetivos de seguridad. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, con soporte de instrucciones y conversación multi-turno.
- Comprensión de imágenes: entrada de cualquier imagen basada en píxeles, con rendimiento óptimo cuando cada dimensión está entre 40 px y 4096 px.
- Generación de código en múltiples lenguajes de programación.
- Soporte de uso de herramientas y function calling, orientado a sistemas agénticos.
- Razonamiento multi-paso para agentes y pipelines de recuperación aumentada (RAG).
- Capacidades multilingües generales, con inglés como idioma principal.
- Contexto muy largo de hasta 1M tokens para documentos extensos o conversaciones prolongadas.
- Ajuste fino posterior mediante las plataformas Miles y SkyRL, y acceso a fine-tuning vía Tinker.

## Casos de uso

- Asistentes de código en producción: el modelo genera y revisa código en varios lenguajes y admite tool calling, por lo que puede integrarse en pipelines de CI/CD para sugerencias, corrección automática y explicación de errores.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente y documentación de producto en la misma ventana.
- Sistemas agénticos con herramientas: su soporte de function calling y razonamiento multi-paso lo hace adecuado para agentes que consultan APIs, bases de datos o servicios externos de forma encadenada.
- Análisis de documentos con imágenes: al aceptar entradas de imagen y texto conjuntamente, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos.
- RAG sobre corpus extensos: la ventana de 1M tokens permite incluir grandes volúmenes de contexto recuperado sin truncar, reduciendo la pérdida de información en la fase de generación.
- Despliegue en estación de trabajo local: con un checkpoint de ~20 GB y soporte para DGX Spark y Apple Silicon de 32 GB o más, es viable para prototipado y desarrollo en hardware de escritorio.
- Fine-tuning específico de dominio: mediante Tinker, Miles o SkyRL se puede adaptar el modelo a tareas concretas con pesos abiertos bajo Apache 2.0.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los datos numéricos de esa tabla no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint único de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- Ejecución soportada en 1x NVIDIA DGX Spark.
- Ejecución en dispositivos Apple Silicon con 32 GB o más de memoria unificada (MacBook, Mac mini, Mac Studio).
- En otras GPU se recomienda un mínimo de 32 GB de VRAM.
- Frameworks de inferencia soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp (GGUF), Llama App, y en Apple Silicon Ollama y Exo Labs.
- Entrenamiento posterior soportado con Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 5,4B activos efectivos | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face, Tinker, SGLang, vLLM, llama.cpp, Ollama |
| Gemma 4 31B | 31B (aproximado, segun nombre) | No disponible | No disponible | No disponible |
| Muse Glimmer | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-27B | 27B (aproximado, segun nombre) | No disponible | No disponible | No disponible |
| Nemotron 3.5 Super VL | No disponible | No disponible | No disponible | No disponible |

Los modelos comparables citados en la model card aparecen únicamente como referencias de evaluación; no se dispone de sus especificaciones detalladas ni de los resultados numéricos de la comparación en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado métricas de fidelidad factual.
- El idioma principal es el inglés; el soporte multilingüe se describe como "general" sin evaluación detallada por idioma.
- Aunque la licencia es Apache 2.0, existe una Política de Uso Aceptable del modelo que puede imponer restricciones adicionales al uso comercial; conviene revisarla antes de desplegar en producción.
- El contexto de 1M tokens no garantiza el mismo rendimiento en todo el rango; no se han publicado evaluaciones específicas de recuperación en ventanas largas.
- El checkpoint se distribuye en precisiones NVFP4 y MXFP8; el comportamiento en cuantizaciones GGUF de terceros puede degradar la calidad y no está avalado por el autor original.
- El repositorio de Hugging Face indicado en la información (alirezakm10/Inkling-2-Mini) registra 0 descargas y 0 likes, y la model card referencia el repositorio oficial thinkingmachines/Inkling-2-Mini; conviene verificar el origen de los pesos antes de usarlos.
- No se dispone de información sobre latencia, throughput ni coste computacional en producción.

## Enlaces

- Hugging Face (repositorio indicado): https://huggingface.co/alirezakm10/Inkling-2-Mini
- Hugging Face (repositorio oficial referenciado en la model card): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF en llama.cpp: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
