# gergei/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab que acepta entradas de texto e imagen y genera texto. Se trata de un transformer autoregresivo con arquitectura "looped" (recurrente en profundidad) y capas de mezcla de expertos (MoE) dispersa, con 26.400 millones de parámetros totales y 3.400 millones activos por token (5.400 millones efectivos por token dado que las 12 capas centrales se ejecutan tres veces con pesos compartidos). Con una ventana de contexto de hasta 1 millón de tokens, está pensado para aplicaciones agénticas, asistentes de código, chatbots y sistemas RAG.

El modelo se distribuye como un único checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que permite ejecutarlo en hardware de consumo como un DGX Spark o Macs con Apple Silicon de 32 GB o más. Se libera bajo licencia Apache 2.0 con pesos abiertos, lo que facilita su investigación, ajuste fino e integración en productos de terceros.

Su relevancia radica en combinar una arquitectura de bucle con MoE para maximizar la eficiencia paramétrica (muchos parámetros totales, pocos activos), contexto extremo de 1M tokens y multimodalidad nativa, todo en un tamaño que cabe en hardware local. El autor del repositorio en Hugging Face es el usuario `gergei`, mientras que el proveedor declarado del modelo es Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de profundidad (looped transformer) |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | 3.4B por token; 5.4B efectivos por token (3 pasadas sobre 12 capas centrales) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint nativo); GGUF cuantizado disponible via llama.cpp/Unsloth |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible por terceros |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos (MoE) dispersa. En cada capa, cada token se enruta a 8 de 128 expertos. La innovación principal es el bucle de profundidad: las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que resulta en 48 aplicaciones de capa por token a partir de 24 capas de pesos. Cada pasada adicional por las capas en bucle añade aproximadamente 1.000 millones de parámetros activos efectivos, de ahí los 5.4B efectivos por token. La atención es un híbrido de capas locales y globales.

El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decoder. Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas, terceros, generación interna y datos sintéticos, con procesos de limpieza, deduplicación y filtrado. La model card no detalla el número de tokens de entrenamiento ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Comprensión de imágenes (image-text-to-text): cualquier imagen basada en píxeles, con dimensiones óptimas entre 40px y 4096px por lado.
- Razonamiento y tareas de lenguaje natural de propósito general.
- Soporte de múltiples lenguajes de programación y asistentes de código.
- Capacidades agénticas y de uso de herramientas (tool use / function calling), según la model card orientada a sistemas agénticos.
- Soporte multilingüe general (inglés como idioma principal).
- Integración en sistemas RAG gracias a la ventana de contexto de hasta 1M tokens.
- Ajuste fino y post-entrenamiento soportado (Miles, SkyRL, Tinker).

## Casos de uso

- Asistentes de código en producción: el modelo soporta múltiples lenguajes de programación y puede integrarse en pipelines de desarrollo como asistente de autocompletado, revisión o generación de tests, aprovechando su contexto largo para analizar repositorios completos.
- Sistemas RAG sobre documentación extensa: con 1M tokens de contexto, puede ingerir grandes volúmenes de documentos y responder preguntas con trazabilidad, reduciendo la necesidad de fragmentación agresiva.
- Atención al cliente multimodal: puede procesar capturas de pantalla, fotos de productos o documentos escaneados junto con texto para resolver consultas multi-turno.
- Agentes autónomos con uso de herramientas: su soporte de tool calling y razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan acciones y planifican tareas.
- Análisis de documentos e imágenes: extracción de información de facturas, formularios o gráficos combinando el vision transformer con el decoder de texto.
- Despliegue en local para privacidad: al caber en un DGX Spark o Mac con 32 GB, permite inferencia en entornos con requisitos de confidencialidad sin depender de la nube.
- Fine-tuning especializado: con licencia Apache 2.0 y soporte de Tinker, Miles y SkyRL, se puede adaptar a dominios concretos (legal, médico, industrial) con datos propios.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los valores numéricos no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint nativo de ~20 GB en NVFP4/MXFP8; se recomienda 32 GB o más de VRAM/RAM unificada.
- 1x NVIDIA DGX Spark soportado oficialmente.
- Apple Silicon con 32 GB o más (MacBook, Mac mini, Mac Studio) soportado.
- Otras GPU con 32 GB o más de VRAM recomendadas (no se especifican modelos concretos como A100/H100/RTX 4090 en la información disponible).
- Opciones de despliegue: Hugging Face transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (GGUF cuantizado), llama.cpp (GGUF), Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B totales / 3.4B activos (5.4B efectivos) | 1M tokens | Apache 2.0 | Pesos abiertos en HF |
| Gemma 4 31B | 31B (no confirmado) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B (no confirmado) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables aparecen citados en la tabla de evaluaciones de la model card, pero no se dispone de sus especificaciones detalladas ni de los resultados numéricos de la comparación en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente en la model card; al entrenarse con datos de internet y sintéticos, es probable que herede sesgos de esas fuentes.
- Riesgo de alucinación: inherente a los modelos generativos; no se cuantifica en la información disponible.
- Limitaciones de idioma: el inglés es el idioma principal; el soporte multilingüe es "general" sin garantías por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existe una Model Acceptable Use Policy adicional de Thinking Machines Lab que puede imponer restricciones de uso.
- El checkpoint está en precisiones NVFP4/MXFP8; la calidad de la inferencia en otras precisiones o cuantizaciones GGUF puede degradarse.
- El repositorio de Hugging Face pertenece al usuario `gergei`, no a la organización oficial `thinkingmachines`; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- No se documentan los tokens de entrenamiento ni el proceso de alineación (RLHF/DPO), lo que dificulta evaluar su robustez en producción.

## Enlaces

- Hugging Face (repositorio consultado): https://huggingface.co/gergei/Inkling-2-Mini
- Hugging Face (repositorio oficial citado en la model card): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
