# Jonny5ive/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se trata de un transformer autoregresivo con arquitectura de bucle ("looped transformer") y capas de mezcla de expertos dispersa (MoE), con 26.400 millones de parámetros totales y 3.400 millones activos por capa, aunque el paso repetido por las capas centrales eleva el cómputo efectivo a unos 5.400 millones de parámetros activos por token.

El modelo destaca por combinar una ventana de contexto de hasta 1 millón de tokens con un tamaño de checkpoint reducido (unos 20 GB en precisiones mixtas NVFP4 y MXFP8), lo que permite ejecutarlo en hardware de consumo como un Apple Silicon con 32 GB de memoria o una única NVIDIA DGX Spark. Está pensado para aplicaciones agénticas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG).

Se publica bajo licencia Apache 2.0 con pesos abiertos, lo que facilita su investigación, ajuste fino e integración en productos de terceros. Su fecha de publicación es el 20 de noviembre de 2026 y está disponible tanto en Hugging Face como a través de la plataforma Tinker de ajuste fino e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con bucle (24 capas, 12 centrales ejecutadas 3 veces) y MoE dispersa |
| Parametros totales | 26.400 millones (26.388.646.440 según safetensors) |
| Parametros activos | 3.400 millones por capa; 5.400 millones efectivos por token (3 pasadas) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 nativos; versiones GGUF cuantizadas vía Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general; lenguajes de programación múltiples |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decodificador de 24 capas con capas de alimentación hacia delante de tipo MoE dispersa. La innovación principal es su naturaleza "looped": las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es híbrida, combinando capas locales y globales. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que el decodificador procesa conjuntamente.

Los datos de entrenamiento incluyen texto, imágenes y vídeo procedentes de fuentes públicas de internet, repositorios públicos, datos generados internamente y datos sintéticos o aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y avanzar en objetivos de seguridad. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, con soporte de instrucciones y conversación multi-turno.
- Comprensión de imágenes: entrada de cualquier imagen basada en píxeles, con dimensiones óptimas entre 40 px y 4096 px por lado.
- Generación de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling para sistemas agénticos.
- Razonamiento multi-paso y uso en pipelines de agentes.
- Capacidades multilingües generales, con inglés como idioma principal.
- Ventana de contexto de hasta 1 millón de tokens para documentos y conversaciones extensas.
- Integración con plataformas de ajuste fino (Tinker, Miles, SkyRL) e inferencia (vLLM, SGLang, llama.cpp, Ollama, NIM, Dynamo, TokenSpeed).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1 millón de tokens, manteniendo el hilo de incidencias complejas y consultando historiales extensos sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores en múltiples lenguajes.
- Sistemas RAG multimodales: combina la comprensión de imágenes con texto para responder preguntas sobre documentos escaneados, capturas de pantalla o diagramas, usando contexto largo para incluir muchos fragmentos recuperados.
- Asistentes agénticos: su capacidad de razonamiento multi-paso y function calling lo hace adecuado para agentes que planifican tareas, invocan herramientas y mantienen estado a lo largo de sesiones extensas.
- Análisis de documentación técnica: con 1 millón de tokens de contexto puede procesar manuales, especificaciones y bases de código completas para responder consultas precisas.
- Despliegue en el borde: al caber en un Apple Silicon de 32 GB o una DGX Spark, permite inferencia local de un modelo multimodal en entornos con requisitos de privacidad o sin conectividad.
- Ajuste fino especializado: mediante Tinker, Miles o SkyRL, los desarrolladores pueden adaptar el modelo a dominios concretos (legal, médico, financiero) con pesos abiertos y licencia permisiva.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, los datos numéricos de esa tabla no están disponibles en la información proporcionada (el contenido citado se trunca antes de mostrar los valores). Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint único de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- VRAM recomendada: 32 GB o más para inferencia cómoda.
- GPU recomendadas: 1x NVIDIA DGX Spark; otras GPU con 32 GB o más de VRAM.
- Apple Silicon: MacBooks, Mac minis y Studios con 32 GB o más de memoria unificada.
- Cabe en GPU de consumo: sí, en modelos con 32 GB de VRAM (por ejemplo, RTX 5090 o superiores) y en Apple Silicon de 32 GB.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (con GGUF cuantizado), llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Ajuste fino: Tinker, Miles y SkyRL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 5,4B activos efectivos | 1M tokens | Apache 2.0 | Hugging Face, Tinker |
| Gemma 4 31B | 31B (no confirmado) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B (no confirmado) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables citados en la model card (Gemma 4 31B, Muse Glimmer, Qwen3.8-27B, Nemotron 3.5 Super VL) aparecen solo como referencias de evaluación; no se dispone de sus especificaciones detalladas ni de los resultados numéricos de la comparación en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo se entrenó con datos de internet y datos sintéticos, lo que puede introducir sesgos no documentados.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado tasas específicas de alucinación.
- Limitaciones de idioma: el inglés es el idioma principal; el soporte multilingüe es general y no se detalla su cobertura ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo que puede imponer condiciones adicionales al despliegue.
- El contexto de 1 millón de tokens puede degradar la calidad en los extremos de la ventana; no se han publicado evaluaciones específicas de recuperación en contextos largos.
- La model card no detalla el número de tokens de entrenamiento ni las técnicas de alineación (RLHF/DPO), lo que limita la evaluación de su comportamiento en producción.
- El modelo está marcado como "8-bit" y "modelopt" en sus tags, lo que sugiere que el checkpoint distribuido es cuantizado; la fidelidad respecto a los pesos originales en precisión completa no está documentada.

## Enlaces

- Hugging Face (repositorio del autor): https://huggingface.co/Jonny5ive/Inkling-2-Mini
- Hugging Face (repositorio oficial de Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Receta de NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- Documentación de NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Documentación de Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF de Inkling 2 Mini: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Documentación de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentación de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
