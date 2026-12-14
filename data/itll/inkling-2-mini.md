# ITLL/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se trata de un transformer autoregresivo con arquitectura "looped" (con bucles) y capas de mezcla de expertos (MoE), disenado para aplicaciones de desarrollo que incluyen sistemas agénticos, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG).

El modelo se distribuye con pesos abiertos bajo licencia Apache 2.0 y fue publicado el 20 de noviembre de 2026. Su principal atractivo reside en su tamano contenido (26.4B parámetros totales, 3.4B activos) combinado con una ventana de contexto de hasta 1M tokens y capacidades multimodales nativas, lo que lo hace apto para ejecución en hardware local de consumo.

La arquitectura "looped" es la innovación más destacable: las 12 capas centrales se ejecutan tres veces con pesos compartidos, generando 48 aplicaciones de capa por token a partir de 24 capas de pesos. Esto eleva los parámetros activos efectivos a 5.4B por token, ofreciendo una relación capacidad/coste computacional poco habitual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y bucle de capas (looped transformer) |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B base; 5.4B efectivos por token (tres pasadas por las capas centrales) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint oficial); GGUF cuantizado disponible via Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de ~20 GB en precision mixta NVFP4/MXFP8) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos dispersa. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es híbrida, combinando capas locales y globales. La innovación principal es el bucle: las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que el modelo aplica 48 capas por token a partir de 24 capas de pesos. Cada pasada adicional por las capas en bucle anade aproximadamente 1.0B de parámetros activos efectivos, resultando en 5.4B efectivos por token con las tres pasadas.

El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que el decoder procesa conjuntamente. Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios públicos, generación interna y datos sintéticos o aumentados. El curation de datos incluye deduplicación, filtrado de calidad y pasos orientados a seguridad. No se especifican el número de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general en inglés y otros idiomas.
- Comprensión de imágenes: acepta cualquier imagen basada en píxeles, con rendimiento óptimo entre 40px y 4096px por dimensión.
- Generación de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling para sistemas agenticos.
- Razonamiento multi-paso y uso en pipelines agenticos.
- Capacidades conversacionales multi-turno con contexto de hasta 1M tokens.
- Apto para sistemas RAG (generación aumentada por recuperación).
- Seguimiento de instrucciones y tareas de lenguaje natural y visuales.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el hilo de interacciones extensas sin perder información relevante.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revisión de código y generación de tests, con pesos abiertos que permiten despliegue on-premise.
- Sistemas RAG sobre documentación extensa: la ventana de 1M tokens permite ingerir grandes volúmenes de documentos y mantener coherencia en la recuperación y síntesis de información.
- Asistentes multimodales: al aceptar imágenes y texto, puede emplearse en aplicaciones de análisis de capturas, diagramas o documentos escaneados combinados con consultas textuales.
- Agentes autónomos con razonamiento multi-paso: su soporte de tool calling y su capacidad de razonamiento lo hacen adecuado para orquestar flujos de trabajo que requieren múltiples llamadas a herramientas.
- Fine-tuning en dominio específico: al distribuirse con pesos abiertos y licencia Apache 2.0, los desarrolladores pueden ajustar el modelo con la plataforma Tinker o frameworks como Miles y SkyRL para tareas verticales.
- Despliegue en hardware local: su tamano de ~20 GB permite ejecución en un DGX Spark, Apple Silicon con 32 GB o GPUs con 32 GB de VRAM, habilitando prototipado e inferencia en estaciones de trabajo.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los datos numéricos de dicha tabla no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint oficial de ~20 GB en precision mixta NVFP4/MXFP8.
- VRAM recomendada: 32 GB o más.
- Ejecución verificada en 1x NVIDIA DGX Spark.
- Ejecución en Apple Silicon con 32 GB o más de memoria unificada (MacBook, Mac mini, Mac Studio).
- Otras GPUs y plataformas posibles con 32 GB o más de VRAM.
- Frameworks de inferencia soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth (incluye GGUF cuantizado), llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento soportado con Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B (3.4B activos, 5.4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en HF, Tinker |
| Gemma 4 31B | 31B | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables citados en la model card no incluyen especificaciones detalladas en la información proporcionada, por lo que la comparación se limita a los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el entrenamiento con datos de internet y sintéticos puede introducir sesgos no cuantificados.
- Riesgo de alucinación: no se cuantifica en la model card; como todo modelo generativo, puede producir información incorrecta con aparente confianza.
- Idiomas: el soporte principal es el inglés, con soporte multilingüe general no detallado; el rendimiento en otros idiomas puede ser inferior.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a su Model Acceptable Use Policy, que puede imponer restricciones adicionales de uso.
- La ventana de 1M tokens puede implicar costes computacionales elevados en atención global; el rendimiento práctico en contextos muy largos no está cuantificado.
- El checkpoint oficial usa precisiones NVFP4/MXFP8; la calidad puede variar según la cuantización empleada en el despliegue.
- No se especifican el número de tokens de entrenamiento ni detalles de alineación (RLHF/DPO), lo que limita la evaluación de su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Inkling-2-Mini
- Hugging Face (autor): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Tinker Playground: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- SGLang Cookbook: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- vLLM Recipes: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
