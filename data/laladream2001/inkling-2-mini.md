# laladream2001/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se trata de un transformer autorregresivo "looped" (con bucles) de 24 capas con capas de feed-forward de mezcla de expertos dispersa (MoE), donde las 12 capas centrales se ejecutan tres veces con pesos compartidos, dando lugar a 48 aplicaciones de capa por token. El modelo cuenta con 26.400 millones de parámetros totales y 3.400 millones activos, que ascienden a unos 5.400 millones efectivos por token debido a los tres pases por las capas en bucle.

La relevancia de este modelo radica en su ventana de contexto de hasta 1 millón de tokens, su naturaleza nativamente multimodal (las imágenes se codifican mediante un vision transformer y se proyectan a un espacio oculto compartido con el texto) y su licencia Apache 2.0, que permite uso comercial sin restricciones significativas. Se distribuye como un único checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que facilita su ejecución en hardware de consumo como Apple Silicon con 32 GB o más de memoria, o una NVIDIA DGX Spark.

El modelo está orientado a desarrolladores que construyen aplicaciones de IA, incluyendo sistemas agénticos y de uso de herramientas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su fecha de publicación es el 20 de noviembre de 2026 y se distribuye con pesos abiertos para investigación, ajuste fino e integración en productos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo "looped" multimodal con MoE dispersa (24 capas, 12 centrales ejecutadas 3 veces) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B); ~5.400 millones efectivos por token por los tres pases |
| Longitud de contexto | Hasta 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint nativo); versiones GGUF cuantizadas disponibles via Unsloth y llama.cpp |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas de feed-forward de mezcla de expertos dispersa. La innovación arquitectónica principal es el mecanismo de bucle: las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que resulta en 48 aplicaciones de capa por token a partir de solo 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es un híbrido de capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y tanto las entradas de imagen como de texto se proyectan a un espacio oculto compartido que el decoder procesa conjuntamente.

Los datos de entrenamiento incluyen una amplia variedad de tipos de contenido (texto, imágenes, vídeo), procedentes de fuentes públicas de internet, repositorios públicos, generación interna y generación o aumento sintético. El curado de datos incluye limpieza, procesamiento, deduplicación y filtrado para eliminar datos de baja calidad y avanzar en objetivos de seguridad. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Comprensión de imágenes: acepta cualquier imagen basada en píxeles, con dimensiones óptimas entre 40 px y 4096 px por dimensión.
- Razonamiento multimodal: procesa conjuntamente texto e imagen en un espacio oculto compartido.
- Soporte de múltiples lenguajes de programación y tareas de codificación.
- Capacidades multilingües generales (énfasis en inglés).
- Diseñado para sistemas agénticos y de uso de herramientas (tool calling / function calling).
- Adecuado para generación aumentada por recuperación (RAG) gracias a su contexto de 1M tokens.
- Modo de razonamiento multi-paso implícito en su diseño para agentes.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para autocompletar, revisar y generar código en múltiples lenguajes, aprovechando su soporte de tool calling para invocar linters, compiladores o APIs.
- Atención al cliente automatizada: puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el hilo de conversaciones extensas y consultando documentación recuperada vía RAG.
- Análisis de documentos con imágenes: procesa capturas, diagramas, facturas o formularios escaneados junto con texto para extraer información estructurada, gracias a su vision transformer integrado.
- Sistemas agénticos multi-paso: actúa como cerebro de agentes que planifican, invocan herramientas y razonan sobre resultados intermedios, con capacidad de mantener estado en contextos muy largos.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: su contexto de 1M tokens permite incluir grandes volúmenes de documentación recuperada sin truncamiento agresivo.
- Asistentes de investigación y análisis de literatura: puede resumir y relacionar artículos, figuras y tablas en un mismo contexto multimodal.
- Despliegue en local para prototipado: al caber en Apple Silicon con 32 GB o una DGX Spark, permite iterar en estaciones de trabajo sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los datos numéricos de dicha tabla no están completos en la información proporcionada (la tabla aparece truncada). Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint único de ~20 GB en precisiones mixtas NVFP4 y MXFP8.
- VRAM recomendada: 32 GB o más.
- Ejecutable en 1x NVIDIA DGX Spark.
- Ejecutable en Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio).
- Otras GPU y plataformas son posibles con 32 GB o más de VRAM.
- Frameworks de inferencia soportados: Hugging Face transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluye GGUF cuantizados), llama.cpp (GGUF), Llama App.
- En Apple Silicon: Ollama y Exo Labs.
- Post-entrenamiento soportado: Miles y SkyRL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card compara Inkling 2 Mini con los siguientes modelos, aunque los valores numéricos de rendimiento no están completos en la información disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B (3,4B activos) | 1M tokens | Apache 2.0 | Pesos abiertos en HF |
| Gemma 4 31B | 31B (no confirmado) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B (no confirmado) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo completos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; al entrenarse con datos de internet, es probable que herede sesgos de dichas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no se documentan tasas específicas.
- Limitaciones de idioma: el énfasis es el inglés, con soporte multilingüe general no cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo que debe consultarse.
- El checkpoint nativo usa precisiones NVFP4 y MXFP8, lo que puede limitar la fidelidad numérica en comparación con precisión completa; las versiones GGUF cuantizadas añaden degradación adicional.
- Aunque soporta 1M tokens de contexto, el rendimiento efectivo en contextos muy largos no está documentado.
- La tabla de evaluaciones de la model card está incompleta en la información disponible, por lo que no se puede verificar el rendimiento frente a competidores.
- El repositorio de Hugging Face indicado (laladream2001/Inkling-2-Mini) tiene 0 descargas y 0 likes, y la model card referencia el repositorio oficial thinkingmachines/Inkling-2-Mini; conviene verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face (repositorio indicado): https://huggingface.co/laladream2001/Inkling-2-Mini
- Hugging Face (repositorio oficial referenciado en la model card): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers (PyPI): https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF en Hugging Face: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de Uso Aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
