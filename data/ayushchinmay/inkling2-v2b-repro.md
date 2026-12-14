# ayushchinmay/inkling2-v2b-repro

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera salidas de texto. Se trata de un transformer decoder-only con capas de mezcla de expertos (MoE) dispersa y una innovación arquitectónica denominada "looped transformer": 24 capas de pesos de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, produciendo 48 aplicaciones de capa por token. El modelo tiene 26.4B parámetros totales con 3.4B activos, y cada pasada adicional por las capas en bucle añade aproximadamente 1.0B de parámetros activos efectivos, resultando en 5.4B activos efectivos por token.

El modelo se publica con pesos abiertos bajo licencia Apache 2.0 y está diseñado para desarrolladores que construyen aplicaciones de IA: sistemas agénticos, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su ventana de contexto alcanza 1 millón de tokens, lo que lo sitúa en una categoría poco habitual para un modelo de este tamaño. La fecha de lanzamiento indicada es el 20 de noviembre de 2026.

La relevancia actual del modelo reside en su combinación de tamaño reducido (checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8), capacidad multimodal nativa y contexto extremadamente largo, lo que permite ejecución en hardware local como un NVIDIA DGX Spark o equipos Apple Silicon con 32 GB o más de memoria unificada. El repositorio de Hugging Face consultado (ayushchinmay/inkling2-v2b-repro) es una reproducción de terceros del modelo original publicado por Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de capas (looped transformer), multimodal nativo con vision transformer |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B (5.4B activos efectivos por token con tres pasadas) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint oficial); GGUF cuantizado disponible via Unsloth y llama.cpp |
| Idiomas soportados | Ingles y soporte multilingue general; lenguajes de programacion multiples |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF para versiones cuantizadas |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos dispersa. En cada capa, cada token se enruta a 8 de 128 expertos. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que el modelo realiza 48 aplicaciones de capa por token a partir de 24 capas de pesos. La atención es un híbrido de capas locales y globales. El modelo es multimodal nativo: las imágenes se codifican mediante un vision transformer y las entradas de imagen y texto se proyectan a un espacio oculto compartido que el decoder procesa conjuntamente. Para un rendimiento óptimo, cada dimensión de imagen debe estar entre 40 px y 4096 px.

Los datos de entrenamiento incluyen una variedad amplia de tipos de contenido: texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios públicos, generación interna y datos sintéticos o aumentados. La curación de datos incluye limpieza, procesamiento, deduplicación y filtrado para eliminar contenido de baja calidad y avanzar objetivos de seguridad. La model card no especifica el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El modelo soporta numéricamente NVFP4 y MXFP8, lo que facilita su despliegue en hardware con soporte para formatos de coma flotante de baja precisión.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Procesamiento conjunto de texto e imagen (image-text-to-text) con codificación mediante vision transformer.
- Razonamiento y resolución de tareas de lenguaje natural.
- Generación de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling para sistemas agénticos.
- Capacidad de razonamiento multi-paso para agentes.
- Soporte multilingüe general, con inglés como idioma principal.
- Ventana de contexto de hasta 1M tokens para documentos y conversaciones extensas.
- Capacidades de recuperación aumentada (RAG) por su contexto largo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el hilo de la conversación y el historial de interacciones sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar y generar pruebas, con soporte de múltiples lenguajes de programación.
- Análisis de documentos extensos con imágenes: al aceptar entradas de imagen y texto con contexto de 1M tokens, puede procesar informes, contratos o manuales que combinan texto y figuras en una sola pasada.
- Sistemas RAG: su contexto largo permite inyectar grandes volúmenes de documentos recuperados sin necesidad de técnicas de compresión agresivas, mejorando la fidelidad de las respuestas.
- Asistentes agénticos multi-paso: la combinación de tool calling y razonamiento multi-paso lo hace adecuado para agentes que planifican y ejecutan tareas con llamadas a herramientas externas.
- Despliegue en local para prototipado: con un checkpoint de aproximadamente 20 GB y soporte para DGX Spark y Apple Silicon de 32 GB o más, permite a desarrolladores individuales ejecutar inferencia sin infraestructura en la nube.
- Fine-tuning con Tinker: la plataforma Tinker y el Tinker Cookbook permiten ajustar el modelo para dominios específicos, con soporte de post-entrenamiento mediante Miles y SkyRL.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, el contenido de la tabla proporcionado en la información disponible está truncado y no incluye los valores numéricos de los benchmarks. No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint oficial de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- VRAM recomendada: 32 GB o más para inferencia.
- GPU recomendadas: 1x NVIDIA DGX Spark; otras GPU y plataformas con 32 GB o más de VRAM.
- Apple Silicon: dispositivos con 32 GB o más de memoria unificada (MacBook, Mac mini, Mac Studio).
- Cabe en GPU de consumo con 32 GB o más de VRAM; no se especifica soporte para GPU con menos memoria.
- Opciones de despliegue: Hugging Face transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluye GGUF cuantizado), llama.cpp (GGUF), Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B (3.4B activos) | 1M tokens | Apache 2.0 | Pesos abiertos en HF, Tinker |
| Gemma 4 31B | 31B | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables citados en la model card aparecen únicamente como referencias de evaluación; no se dispone de sus especificaciones detalladas ni de los resultados numéricos de la comparación en la información proporcionada.

## Limitaciones y advertencias

- El repositorio consultado (ayushchinmay/inkling2-v2b-repro) es una reproducción de terceros, no la publicación oficial de Thinking Machines Lab; conviene verificar la integridad de los pesos antes de usarlos en producción.
- La model card no especifica el número de tokens de entrenamiento ni los detalles de alineación (RLHF/DPO), lo que limita la evaluación de su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación en la información disponible.
- El soporte multilingüe se describe de forma genérica ("general multilingual support") sin lista de idiomas ni evaluaciones por idioma; el inglés es el idioma principal.
- La licencia Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo que los usuarios deben respetar.
- El contexto de 1M tokens puede degradar la calidad en tareas de recuperación de información en posiciones intermedias; no se documentan evaluaciones específicas de contexto largo.
- El checkpoint oficial usa precisiones NVFP4 y MXFP8, lo que requiere hardware con soporte para estos formatos; las versiones GGUF de terceros pueden degradar la calidad.
- Los datos de benchmarks están truncados en la información disponible, por lo que no es posible verificar el rendimiento relativo frente a los modelos comparables.

## Enlaces

- Repositorio de Hugging Face (reproducción): https://huggingface.co/ayushchinmay/inkling2-v2b-repro
- Modelo oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF cuantizado: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
