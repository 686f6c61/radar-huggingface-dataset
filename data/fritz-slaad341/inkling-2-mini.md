# Fritz-slaad341/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera texto. Se trata de un transformer autorregresivo con arquitectura "looped" (recurrente por capas compartidas) y capas de mezcla de expertos (MoE) dispersa, con 26.400 millones de parámetros totales y 3.400 millones activos (5.400 millones efectivos por token debido a las tres pasadas por las capas centrales). Está pensado para aplicaciones agénticas, asistentes de código, chatbots y sistemas RAG.

El modelo se distribuye como un único checkpoint de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8, lo que permite ejecutarlo en hardware de consumo como un DGX Spark o equipos Apple Silicon con 32 GB o más de memoria unificada. Soporta una ventana de contexto de hasta 1 millón de tokens y fue publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0, lo que facilita su uso comercial, ajuste fino e integración en productos de terceros.

Su relevancia actual radica en combinar una arquitectura eficiente en parámetros activos con capacidades multimodales nativas y contexto extremadamente largo, todo ello con pesos abiertos y compatibilidad con los principales frameworks de inferencia (vLLM, SGLang, llama.cpp, Ollama, NIM, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo multimodal con capas "looped" y MoE dispersa (24 capas, 12 centrales ejecutadas 3 veces) |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3,4B (5,4B efectivos por token con las tres pasadas) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint oficial); GGUF cuantizado disponible via Unsloth y llama.cpp; tag 8-bit |
| Idiomas soportados | Ingles y soporte multilingue general; multiples lenguajes de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint mixto NVFP4/MXFP8); GGUF disponible |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos dispersa: cada token se enruta a 8 de 128 expertos por capa. La innovación principal es el esquema "looped": las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. La atención es híbrida, combinando capas locales y globales. El modelo es multimodal nativo: las imágenes se codifican mediante un vision transformer y se proyectan junto con el texto a un espacio oculto compartido que procesa el decoder de forma conjunta.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios accesibles, generación interna y datos sintéticos o aumentados. El proceso de curación contempla limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y reforzar objetivos de seguridad. La model card no detalla el número exacto de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Comprensión de imágenes (image-text-to-text) con resolución óptima entre 40 y 4096 píxeles por dimensión.
- Razonamiento y resolución de tareas de lenguaje natural.
- Generación de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y de uso de herramientas (tool-use), según la orientación declarada del modelo.
- Integración en sistemas RAG.
- Capacidades multilingües generales, con inglés como idioma principal.
- Contexto de hasta 1M tokens para documentos y conversaciones extensas.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para autocompletar, revisar y generar código en varios lenguajes, aprovechando su soporte de tool calling y su contexto largo para analizar repositorios completos.
- Sistemas RAG sobre documentación extensa: con 1M tokens de contexto, puede ingerir manuales, bases de conocimiento o contratos completos y responder preguntas con trazabilidad sobre el material original.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con historial prolongado y puede procesar capturas o imágenes enviadas por el usuario gracias a su entrada multimodal.
- Análisis de documentos con imágenes: extracción y razonamiento sobre facturas, informes escaneados o gráficos, combinando la comprensión visual con la generación de texto estructurado.
- Agentes autónomos multi-paso: su orientación a tool-use y razonamiento encadenado permite construir agentes que consultan APIs, ejecutan acciones y sintetizan resultados.
- Despliegue en local para prototipado: al caber en un DGX Spark o en Apple Silicon con 32 GB, es adecuado para investigación y desarrollo en estaciones de trabajo sin infraestructura de centro de datos.
- Ajuste fino específico de dominio: la licencia Apache 2.0 y el soporte de plataformas como Tinker, Miles y SkyRL permiten post-entrenamiento para tareas verticales.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL, pero los valores numéricos no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint oficial de aproximadamente 20 GB en NVFP4/MXFP8, ejecutable en local.
- 1x NVIDIA DGX Spark soportado oficialmente.
- Dispositivos Apple Silicon con 32 GB o más de memoria unificada (MacBook, Mac mini, Mac Studio).
- Otras GPU con 32 GB o más de VRAM recomendadas.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluye GGUF cuantizado), llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Post-entrenamiento soportado con Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 3,4B activos | 1M tokens | Apache 2.0 | Pesos abiertos en HF, Tinker |
| Gemma 4 31B | 31B (no confirmado) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B (no confirmado) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada. La comparativa se limita a los nombres de modelos citados en la model card como referencias de evaluación.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; al entrenarse con datos de internet, es previsible que herede sesgos presentes en esas fuentes.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación más allá del filtrado de datos.
- El idioma principal es el inglés; el soporte multilingüe es general pero no se especifican niveles de calidad por idioma.
- Aunque la licencia es Apache 2.0, existe una Política de Uso Aceptable del modelo que puede imponer restricciones adicionales al uso.
- El contexto de 1M tokens puede degradar la calidad en los extremos de la ventana; no se documentan evaluaciones específicas de recuperación en contextos largos.
- El checkpoint se distribuye en precisiones NVFP4/MXFP8, lo que puede requerir hardware o frameworks con soporte para estos formatos; las versiones GGUF cuantizadas pueden introducir pérdida de calidad.
- No se especifican el número de tokens de entrenamiento ni las técnicas de alineación (RLHF/DPO), lo que limita la evaluación de su comportamiento en producción.
- Modelo con 0 descargas y 0 likes en Hugging Face en el momento de la consulta; la madurez de su ecosistema y comunidad aún no puede validarse.

## Enlaces

- Hugging Face (ID consultado): https://huggingface.co/Fritz-slaad341/Inkling-2-Mini
- Hugging Face (oficial del autor): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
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
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
