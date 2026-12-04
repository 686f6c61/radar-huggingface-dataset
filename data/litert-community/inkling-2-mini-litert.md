# litert-community/inkling-2-mini-litert

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, publicado el 20 de noviembre de 2026 con pesos abiertos. Acepta entradas de texto e imagen y genera texto, y está orientado a desarrolladores que construyen asistentes de código, chatbots, sistemas agénticos con tool calling y pipelines de generación aumentada por recuperación (RAG). La versión aquí descrita es una conversión comunitaria a formato LiteRT publicada por litert-community, que parte del checkpoint original y de una variante GGUF de Unsloth.

Técnicamente se trata de un transformer decoder-only "looped" de 24 capas con capas feed-forward de mezcla de expertos (MoE) dispersa: las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. Enruta cada token a 8 de 128 expertos por capa y combina atención local y global. Declara 26.4B parámetros totales y 3.4B activos, con unos 5.4B activos efectivos por token al ejecutarse tres pasadas. Su ventana de contexto alcanza 1M tokens.

La relevancia actual radica en su tamaño contenido (checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8), que permite inferencia en hardware local como una DGX Spark o Apple Silicon con 32 GB o más, y en una licencia permisiva para uso comercial. La conversión a LiteRT amplía las opciones de despliegue en entornos con aceleradores ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas "looped" (24 capas, 12 centrales ejecutadas 3 veces) |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B (5.4B efectivos por token con las tres pasadas) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 en el checkpoint original; versiones GGUF cuantizadas vía Unsloth y llama.cpp |
| Idiomas soportados | Ingles y soporte multilingue general; la ficha de LiteRT lista en, tr, fr, de |
| Licencia | MIT en esta conversion; el modelo base se publica bajo Apache 2.0 |
| Formato de pesos | LiteRT (esta conversion); safetensors y GGUF en los repositorios de origen |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal con 24 capas de decoder y capas feed-forward de mezcla de expertos dispersa. Cada token se enruta a 8 de 128 expertos en cada capa, y la atención alterna capas locales y globales. Las 12 capas centrales se reutilizan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 conjuntos de pesos; según la model card, cada pasada adicional por las capas repetidas añade aproximadamente 1.0B de parámetros activos efectivos. La multimodalidad es nativa: un vision transformer codifica las imágenes y las proyecta junto al texto en un espacio oculto compartido que procesa el decoder.

El entrenamiento empleó datos de texto, imagen y vídeo de fuentes públicas de internet, repositorios accesibles, generación interna y datos sintéticos o aumentados, con etapas de limpieza, deduplicación y filtrado. La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa más allá del esquema de capas repetidas.

## Capacidades

- Generación de texto y razonamiento de propósito general, con soporte de instrucciones y conversación multi-turno.
- Procesamiento de imágenes: acepta entradas de píxeles con dimensiones óptimas entre 40 y 4096 px por lado.
- Generación de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling para sistemas agénticos.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingües, con soporte declarado de inglés y uso multilingüe general.
- Contexto largo de hasta 1M tokens para documentos extensos y RAG.
- Ajuste fino disponible a través de la plataforma Tinker y de frameworks como Miles y SkyRL.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y editores para autocompletar, revisar y refactorizar código, apoyándose en tool calling para invocar linters, compiladores o tests.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, manteniendo coherencia en sesiones largas.
- RAG sobre documentación corporativa: el contexto largo permite ingerir manuales y bases de conocimiento completas sin fragmentación agresiva, reduciendo pérdida de información.
- Análisis de documentos con imágenes: al ser multimodal, puede extraer información de capturas, diagramas y PDF escaneados junto al texto asociado.
- Agentes autónomos de tareas: el soporte de function calling y razonamiento multi-paso lo hace apto para orquestar herramientas y APIs en flujos de automatización.
- Despliegue en el borde y en local: la conversión LiteRT y las variantes GGUF permiten ejecución en Apple Silicon con 32 GB o en una DGX Spark, útil para prototipos y entornos con requisitos de privacidad.
- Generación asistida en investigación: pesos abiertos y plataforma de fine-tuning permiten adaptar el modelo a dominios científicos o técnicos específicos.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B y Muse Glimmer, pero el contenido proporcionado se interrumpe antes de mostrar las métricas y las columnas de resultados. No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint original de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- VRAM recomendada: 32 GB o más para GPUs y plataformas compatibles.
- Ejecución verificada en 1x NVIDIA DGX Spark y en Apple Silicon con 32 GB o más (MacBook, Mac mini, Mac Studio).
- Cabe en GPUs de consumo de gama alta con 32 GB o más de VRAM; las variantes GGUF cuantizadas reducen aún más el requisito.
- Frameworks de despliegue: Hugging Face, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp y Llama App; en Apple Silicon, Ollama y Exo Labs.
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26.4B totales / 3.4B activos | 1M tokens | Apache 2.0 (base); MIT (conversion LiteRT) | Pesos abiertos en Hugging Face, Tinker |
| Gemma 4 31B | 31B (no confirmado en detalle) | No disponible | No disponible | No disponible |
| Muse Glimmer | No disponible | No disponible | No disponible | No disponible |

Los datos de rendimiento comparado no están disponibles en la información proporcionada; la model card menciona ambos modelos como referencias de evaluación, pero sin cifras accesibles.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas factuales y con contexto muy largo.
- Sesgos potenciales derivados de datos de internet y de generación sintética; la model card no detalla evaluaciones de sesgo.
- Soporte idiomático declarado centrado en inglés; el rendimiento en otros idiomas puede degradarse.
- La licencia del modelo base es Apache 2.0, pero la conversión LiteRT se publica bajo MIT; conviene verificar la política de uso aceptable de Thinking Machines Lab antes de un despliegue comercial.
- El contexto de 1M tokens puede implicar costes de memoria y latencia elevados; no se documentan métricas de rendimiento a esa longitud.
- La información de benchmarks está incompleta en la documentación disponible, por lo que no deben asumirse niveles de calidad sin evaluación propia.
- Al ser una conversión comunitaria, puede haber diferencias de comportamiento respecto al checkpoint original; se recomienda validar la calidad antes de producción.

## Enlaces

- Hugging Face (conversión LiteRT): https://huggingface.co/litert-community/inkling-2-mini-litert
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Documentación de Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Documentación de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentación de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
