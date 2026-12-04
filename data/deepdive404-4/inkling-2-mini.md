# DeepDive404-4/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera texto. Se trata de un transformer autoregresivo con arquitectura de bucle (*looped transformer*) y capas de mezcla de expertos (MoE) dispersa, con 26.400 millones de parámetros totales y aproximadamente 5.400 millones de parámetros activos efectivos por token. El modelo fue publicado el 20 de noviembre de 2026 con pesos abiertos bajo licencia Apache 2.0.

La innovación arquitectónica principal es el bucle de capas: de las 24 capas del decoder, las 12 centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de solo 24 capas de pesos. Esto reduce el coste de almacenamiento manteniendo una profundidad efectiva alta. Además, el modelo es nativamente multimodal, con un vision transformer que proyecta imágenes y texto a un espacio oculto compartido que el decoder procesa conjuntamente.

Su relevancia actual radica en que combina una ventana de contexto de hasta 1 millón de tokens con un tamaño que cabe en hardware de consumo (32 GB de memoria unificada en Apple Silicon o una DGX Spark), lo que lo posiciona como una opción práctica para aplicaciones agénticas, asistentes de código y sistemas RAG en entornos locales o de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bucle de capas y MoE dispersa; vision transformer para imágenes |
| Parametros totales | 26.4B (26.388.646.440 según safetensors) |
| Parametros activos | 3.4B por pasada; 5.4B efectivos por token (tres pasadas por las capas en bucle) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | Pesos nativos en NVFP4 y MXFP8; versiones GGUF cuantizadas disponibles vía Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint único de ~20 GB en precisión mixta NVFP4/MXFP8); GGUF para versiones cuantizadas |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos dispersa: cada token se enruta a 8 de 128 expertos por capa. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa. La atención es híbrida, combinando capas locales y globales. La multimodalidad es nativa: un vision transformer codifica las imágenes y tanto estas como el texto se proyectan a un espacio oculto compartido que el decoder procesa de forma conjunta. La entrada de imagen admite cualquier imagen basada en píxeles, con un rango óptimo de 40 a 4096 píxeles por dimensión.

Los datos de entrenamiento incluyen texto, imágenes y vídeo procedentes de fuentes públicas de internet, repositorios accesibles públicamente, datos generados internamente y datos sintéticos o aumentados. El proceso de curación incluye limpieza, deduplicación y filtrado para eliminar datos de baja calidad y para objetivos de seguridad. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal más allá del bucle de capas y la atención híbrida.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Razonamiento y tareas de lenguaje natural de propósito general.
- Comprensión de imágenes y respuesta sobre contenido visual (image-text-to-text).
- Generación y asistencia de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y de uso de herramientas (*tool use*), según la model card.
- Integración en sistemas RAG gracias a la ventana de contexto de hasta 1M tokens.
- Soporte multilingüe general, con inglés como idioma principal.
- Capacidad de ajuste fino posterior (post-training) mediante Miles y SkyRL.

## Casos de uso

- **Atención al cliente automatizada:** el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1M tokens, manteniendo el contexto de interacciones previas sin truncamiento agresivo.
- **Asistentes de código en producción:** su soporte de tool calling y su conocimiento de múltiples lenguajes de programación permiten integrarlo en pipelines de CI/CD para revisión de código, generación de parches y explicación de errores.
- **Sistemas RAG sobre documentación extensa:** con 1M tokens de contexto puede ingerir manuales, contratos o bases de conocimiento completas y responder preguntas con referencia al documento, reduciendo la dependencia de recuperación fragmentada.
- **Análisis de documentos con imágenes:** al aceptar entradas de imagen y texto conjuntamente, puede procesar facturas, capturas de pantalla, diagramas o formularios escaneados y extraer información estructurada.
- **Agentes autónomos multi-paso:** la combinación de razonamiento, tool use y contexto largo lo hace adecuado para agentes que planifican tareas, consultan APIs y mantienen estado a lo largo de muchas iteraciones.
- **Despliegue en el borde o local:** con ~20 GB de checkpoint en NVFP4/MXFP8 cabe en una DGX Spark o en Apple Silicon con 32 GB o más, lo que permite asistentes privados sin enviar datos a la nube.
- **Fine-tuning específico de dominio:** al ser Apache 2.0 y estar soportado por plataformas como Tinker, Miles y SkyRL, puede ajustarse para dominios verticales (legal, sanitario, financiero) sin restricciones de licencia.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los datos numéricos de esa tabla no están disponibles en la información proporcionada (el contenido citado se trunca antes de los valores). No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** el checkpoint nativo ocupa ~20 GB en NVFP4/MXFP8. Se recomienda un mínimo de 32 GB de VRAM o memoria unificada para inferencia.
- **GPU recomendadas:** NVIDIA DGX Spark (soportada oficialmente); otras GPU con 32 GB o más de VRAM. Para despliegues de mayor escala, A100/H100 con las recetas de vLLM, SGLang o NIM.
- **Consumer GPU:** cabe en Apple Silicon con 32 GB o más (MacBook, Mac mini, Mac Studio). En GPU de consumo con 24 GB sería necesario recurrir a cuantizaciones GGUF más agresivas.
- **Opciones de despliegue:** Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluye GGUF), llama.cpp (GGUF), Llama App, Ollama y Exo Labs en Apple Silicon.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B totales / 5.4B activos | 1M tokens | Apache 2.0 | Pesos abiertos en HF |
| Gemma 4 31B | 31B (según nombre) | No disponible | No disponible | No disponible |
| Qwen3.8-27B | 27B (según nombre) | No disponible | No disponible | No disponible |
| Nemotron 3.5 Super VL | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer | No disponible | No disponible | No disponible | No disponible |

Los modelos comparables aparecen citados en la tabla de evaluaciones de la model card, pero no se dispone de sus especificaciones detalladas ni de los resultados numéricos de la comparación en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos:** el modelo se entrena con datos de internet y datos sintéticos; no se documentan mitigaciones específicas de sesgo más allá del filtrado de calidad y seguridad.
- **Alucinación:** como todo modelo generativo, puede producir información incorrecta con aparente seguridad; no se han publicado tasas de alucinación.
- **Contexto e idioma:** aunque soporta hasta 1M tokens, el rendimiento en contextos muy largos no está documentado. El idioma principal es el inglés; el soporte multilingüe es "general" sin garantías por idioma.
- **Licencia:** Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo que los desarrolladores deben respetar.
- **Precisión numérica:** los pesos nativos en NVFP4/MXFP8 pueden degradar ligeramente la calidad frente a precisión completa; para máxima fidelidad habría que evaluar variantes cuantizadas.
- **Madurez:** el modelo tiene muy pocas descargas (19) y ningún *like* en el repositorio de Hugging Face, lo que sugiere una adopción temprana y escasa validación comunitaria.
- **Producción:** no se han publicado datos de latencia, throughput ni estabilidad en cargas reales; conviene realizar evaluaciones propias antes de desplegarlo.

## Enlaces

- Hugging Face (repositorio citado en la ficha): https://huggingface.co/DeepDive404-4/Inkling-2-Mini
- Hugging Face (repositorio oficial del autor): https://huggingface.co/thinkingmachines/Inkling-2-Mini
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
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
