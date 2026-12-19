# Dr8g0nZ/gemma-3-4b-it-GGUF

## Resumen

`Dr8g0nZ/gemma-3-4b-it-GGUF` es una cuantización en formato GGUF del modelo `google/gemma-3-4b-it`, publicado por el usuario Dr8g0nZ y generado habitualmente con las herramientas de Unsloth. El modelo base es Gemma 3 4B instruct, desarrollado por Google DeepMind, un modelo multimodal de 3.880.263.168 parámetros que acepta texto e imágenes como entrada y produce texto como salida, con una ventana de contexto de 128.000 tokens.

La relevancia de esta ficha radica en que la versión GGUF permite ejecutar un modelo multimodal de última generación en hardware de consumo mediante llama.cpp, Ollama o LM Studio, sin necesidad de GPUs de datacenter. El modelo base está pensado para tareas de generación de texto, comprensión de imágenes, resumen, razonamiento y respuesta a preguntas, y su tamaño reducido lo hace apto para despliegues en portátiles, escritorios o infraestructura propia.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño total de 69,3 GB, lo que indica que contiene múltiples ficheros GGUF con distintos niveles de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), texto e imagen como entrada |
| Parametros totales | 3.880.263.168 (~3,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens de entrada; 8.192 tokens de salida |
| Tipos de cuantizacion | GGUF (varios niveles; el repo ocupa 69,3 GB en total, niveles concretos no disponibles) |
| Idiomas soportados | Mas de 140 idiomas segun la model card de Gemma 3; la etiqueta del repo indica `en` |
| Licencia | Gemma |
| Formato de pesos | GGUF (repo etiquetado tambien con `transformers`) |

## Arquitectura y entrenamiento

El modelo base Gemma 3 4B es un transformer multimodal de Google DeepMind construido con la misma tecnología que los modelos Gemini. Procesa texto e imágenes: las imágenes se normalizan a 896x896 píxeles y se codifican en 256 tokens cada una, con una ventana de entrada total de 128.000 tokens y una salida máxima de 8.192 tokens. La variante 4B fue entrenada con 4 billones (trillion) de tokens, según la model card de Gemma 3, sobre un dataset que incluye documentos web en más de 140 idiomas y código.

La model card del modelo base menciona datos de entrenamiento con web documents y código, pero no detalla en la información proporcionada si hubo RLHF, DPO u otras fases de alineación posteriores al preentrenamiento. Esta ficha es una cuantización GGUF de la versión instruct (`gemma-3-4b-it`), por lo que hereda las capacidades de instrucción del modelo original. No se dispone de detalles sobre innovaciones técnicas específicas de la cuantización (como decodificación especulativa o attention linear) en la información proporcionada.

## Capacidades

- Generación de texto en respuesta a preguntas, resúmenes, análisis y razonamiento.
- Comprensión de imágenes: entrada de imagen normalizada a 896x896 y codificada en 256 tokens, con salida de texto descriptivo o analítico.
- Capacidades multilingües: la model card de Gemma 3 declara soporte en más de 140 idiomas, aunque la etiqueta del repo indica únicamente `en`.
- Pipeline `image-text-to-text` y etiqueta `conversational`, lo que indica uso conversacional con imágenes.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de productos junto con texto y responder con una ventana de 128.000 tokens, lo que permite mantener conversaciones multi-turno con historial largo.
- Análisis de documentos con imágenes: extracción de información de facturas, tickets o formularios escaneados, ya que cada imagen se codifica en 256 tokens y cabe en el contexto junto con texto de apoyo.
- Generación de descripciones y alt-text: procesamiento por lotes de imágenes para generar texto alternativo accesible, aprovechando la salida de hasta 8.192 tokens.
- Asistente local en portátil o escritorio: al ser un GGUF de ~3,9B, puede ejecutarse con llama.cpp u Ollama en hardware de consumo sin conexión a la nube, útil para entornos con requisitos de privacidad.
- Resumen de documentación técnica: resumir manuales, informes o artículos largos gracias a la ventana de 128.000 tokens de entrada.
- Clasificación y moderación de contenido visual: etiquetado de imágenes con categorías definidas por prompt, integrable en pipelines de preprocesado.
- Prototipado de asistentes de visión por computador: base para fine-tuning con Unsloth y exportación posterior a GGUF, según los enlaces de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~3,9B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 2,5-3 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 6-8 GB o más, dado el tamaño del modelo, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y el ecosistema Unsloth (la model card enlaza guías de Unsloth para ejecutar Gemma 3 y exportar a GGUF, Ollama y llama.cpp).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 4B IT (este, GGUF) | ~3,9B | 128K | Texto e imagen | Gemma | Hugging Face (repo Dr8g0nZ) |
| Gemma 3 12B IT | 12B | 128K | Texto e imagen | Gemma | Colección Unsloth en Hugging Face |
| Gemma 3 27B IT | 27B | 128K | Texto e imagen | Gemma | Colección Unsloth en Hugging Face |
| Gemma 3 1B IT | 1B | 32K | Texto e imagen | Gemma | Colección Unsloth en Hugging Face |

La comparativa se limita a la propia familia Gemma 3 porque la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos de otras familias. Los datos de contexto y multimodalidad provienen de la model card de Gemma 3 incluida en el README.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información proporcionada; la model card de Gemma 3 remite al Responsible Generative AI Toolkit de Google.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de ~3,9B, debe validarse en producción.
- Limitaciones de contexto o idioma: la ventana de entrada es de 128.000 tokens y la de salida de 8.192 tokens; la etiqueta del repo indica solo `en` aunque la model card declara más de 140 idiomas, por lo que el soporte multilingüe real en esta cuantización no está verificado.
- Restricciones de licencia: licencia Gemma, con términos de uso propios de Google que deben revisarse antes de uso comercial.
- Caveat importante: el repo tiene 0 descargas y 0 likes y fue creado por un usuario individual (Dr8g0nZ), no por Google; se recomienda verificar la integridad de los ficheros GGUF y considerar las cuantizaciones oficiales de Unsloth o Google como alternativa.
- El tamaño del repo (69,3 GB) sugiere múltiples ficheros de cuantización; no se especifica qué niveles concretos están incluidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dr8g0nZ/gemma-3-4b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Página del modelo Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico de Gemma 3: https://goo.gle/Gemma3Report
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- Gemma en Kaggle: https://www.kaggle.com/models/google/gemma
- Gemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/gemma3
- Términos de uso: https://ai.google.dev/gemma/terms
- Colección Unsloth de Gemma 3: https://huggingface.co/collections/unsloth/gemma-3-67d12b7e8816ec6efa7e4e5b
- Guía de Unsloth para ejecutar Gemma 3: https://docs.unsloth.ai/basics/tutorial-how-to-run-gemma-3-effectively
- Blog de Unsloth sobre Gemma 3: https://unsloth.ai/blog/gemma3
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Notebooks de Unsloth: https://docs.unsloth.ai/get-started/unsloth-notebooks
- Discord de Unsloth: https://discord.gg/unsloth
