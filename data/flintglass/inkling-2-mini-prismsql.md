# flintglass/Inkling-2-Mini-PrismSQL

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está pensado para aplicaciones de agentes, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Esta ficha concreta corresponde a la variante PrismSQL, un derivado alojado por el usuario flintglass en Hugging Face, con el identificador `flintglass/Inkling-2-Mini-PrismSQL`.

El modelo emplea una arquitectura de transformer decodificador con mezcla de expertos (MoE) dispersa y un esquema de capas recurrentes ("looped"): 24 capas de pesos de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. Cuenta con 26.400 millones de parámetros totales y aproximadamente 3.400 millones de parámetros activos por paso, que ascienden a unos 5.400 millones efectivos por token al considerar las tres pasadas del bucle. Su ventana de contexto alcanza 1 millón de tokens.

Su relevancia actual radica en la combinación de un tamaño contenido (checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8) con capacidades multimodales y de contexto muy largo, lo que permite ejecutarlo en hardware local de gama alta para consumidores, como un DGX Spark o equipos Apple Silicon con 32 GB o más de memoria unificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con MoE dispersa y capas recurrentes (looped); atención híbrida local/global; visión mediante vision transformer |
| Parámetros totales | 26.388.641.280 (26,4 B) |
| Parámetros activos | 3,4 B por paso; ~5,4 B efectivos por token (tres pasadas del bucle) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantización | Pesos nativos en NVFP4 y MXFP8; versiones GGUF cuantizadas disponibles vía Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general; lenguajes de programación múltiples |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint único de ~20 GB en precisiones mixtas); GGUF disponible en el repositorio ggml-org/Inkling-2-Mini-GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer autorregresivo multimodal con 24 capas de pesos, de las cuales las 12 centrales se reutilizan en tres pasadas, generando 48 aplicaciones de capa por token. Cada capa enruta cada token a 8 de 128 expertos (MoE dispersa). La atención combina capas locales y globales, lo que resulta coherente con la ventana de contexto de hasta 1 millón de tokens. El modelo es nativamente multimodal: las imágenes se codifican con un vision transformer y las representaciones de imagen y texto se proyectan a un espacio oculto compartido que procesa el decodificador de forma conjunta. La entrada de imagen óptima se sitúa entre 40 px y 4096 px por dimensión.

Los datos de entrenamiento abarcan texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios accesibles públicamente, generación interna y datos sintéticos o aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y para objetivos de seguridad. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos no están disponibles. Tampoco se especifican innovaciones adicionales como decodificación especulativa más allá del esquema de capas recurrentes con pesos compartidos.

## Capacidades

- Generación de texto y razonamiento de propósito general, con instrucciones en inglés y soporte multilingüe general.
- Comprensión de imágenes (image-text-to-text): descripción, respuesta a preguntas visuales y tareas que combinan texto e imagen.
- Generación y asistencia de código en múltiples lenguajes de programación.
- Uso previsto en sistemas agénticos y de uso de herramientas (tool calling / function calling), según la model card.
- Integración en pipelines de RAG y chatbots conversacionales multi-turno.
- Contexto de hasta 1 millón de tokens, adecuado para documentos extensos y conversaciones largas.
- Capacidad de ajuste fino posterior (post-training) mediante las plataformas Miles y SkyRL, y ajuste fino vía Tinker.

## Casos de uso

- Asistencia de código en producción: el modelo puede integrarse en asistentes de IDE o pipelines de CI/CD para revisión de código, generación de tests y explicación de errores, aprovechando su soporte de múltiples lenguajes de programación y su uso previsto en asistentes de código.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con historial extenso gracias a la ventana de 1 millón de tokens, manteniendo coherencia en hilos largos de soporte.
- RAG sobre corpus documentales grandes: ingestión de manuales, contratos o documentación técnica de cientos de miles de tokens en una sola ventana, reduciendo la necesidad de fragmentación agresiva.
- Análisis de documentos con imágenes: extracción de información de facturas, informes escaneados o capturas, combinando la entrada visual con el razonamiento textual del decodificador.
- Agentes con uso de herramientas: orquestación de llamadas a funciones y APIs en flujos multi-paso, dado el enfoque declarado del modelo hacia sistemas agénticos y tool-use.
- Despliegue local y en el borde: inferencia en un DGX Spark o en equipos Apple Silicon con 32 GB o más de memoria, útil para prototipado y aplicaciones con requisitos de privacidad que impiden enviar datos a la nube.
- Ajuste fino específico de dominio: la variante PrismSQL sugiere especialización en tareas de SQL; el modelo base admite post-training con Miles y SkyRL para adaptarlo a dominios concretos.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero el contenido extraído está truncado y no incluye los valores numéricos de las métricas. Por tanto, no se han podido recuperar resultados de benchmarks concretos en la información disponible.

## Requisitos de hardware

- Checkpoint distribuido como un único archivo de unos 20 GB en precisiones mixtas NVFP4 y MXFP8.
- Ejecutable en 1x NVIDIA DGX Spark.
- Ejecutable en dispositivos Apple Silicon con 32 GB o más de memoria unificada (MacBook, Mac mini, Mac Studio).
- Otras GPU y plataformas son posibles; se recomienda un mínimo de 32 GB de VRAM.
- Frameworks de inferencia soportados: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluidas versiones GGUF cuantizadas), llama.cpp, Llama App, y en Apple Silicon Ollama y Exo Labs.
- Post-training soportado con Miles y SkyRL; ajuste fino y acceso por API mediante la plataforma Tinker.
- No se proporcionan datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

La model card cita como comparables los siguientes modelos, si bien los valores de rendimiento no están disponibles en el extracto:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4 B totales / 3,4 B activos (~5,4 B efectivos) | 1 M tokens | Apache 2.0 | Pesos abiertos en Hugging Face, Tinker |
| Gemma 4 31B | 31 B (según denominación) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27 B (según denominación) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos específicos; al entrenarse con datos de internet y sintéticos, es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas de error ni evaluaciones de fidelidad en la información disponible.
- El soporte multilingüe se describe como "general", sin lista cerrada de idiomas ni evaluaciones por idioma; el rendimiento fuera del inglés no está cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo enlazada por el proveedor que conviene revisar antes de desplegarlo en producción.
- La variante PrismSQL es un derivado alojado por un tercero (flintglass), no el checkpoint oficial; su comportamiento específico y su calidad no están documentados en la información disponible.
- El contexto de 1 millón de tokens no implica que el modelo mantenga la misma calidad en todo el rango; no hay evaluaciones publicadas de recuperación en contextos extremos.
- El uso de precisiones NVFP4 y MXFP8 puede requerir hardware con soporte específico; en plataformas sin él será necesario recurrir a cuantizaciones GGUF alternativas.
- No se especifican los datos de entrenamiento en cuanto a número de tokens ni composición exacta, lo que limita la evaluación de riesgos de contaminación de benchmarks.

## Enlaces

- Repositorio de la variante: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL
- Checkpoint oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta en SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta en vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta en TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF cuantizados: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
