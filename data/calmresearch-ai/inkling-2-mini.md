# calmresearch-ai/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab que acepta entradas de texto e imagen y genera texto. Se trata de un transformer autoregresivo "looped" (con bucles) de 24 capas con mezcla dispersa de expertos (MoE), que ejecuta las 12 capas centrales tres veces con pesos compartidos, lo que resulta en 48 aplicaciones de capa por token. Cuenta con 26.400 millones de parámetros totales y aproximadamente 5.400 millones de parámetros activos efectivos por token.

El modelo destaca por su ventana de contexto de hasta 1 millón de tokens y su naturaleza nativamente multimodal: las imágenes se codifican mediante un vision transformer y se proyectan junto con el texto a un espacio oculto compartido. Se distribuye con pesos abiertos bajo licencia Apache 2.0, lo que facilita su investigación, ajuste fino e integración en productos de terceros.

Su relevancia actual radica en combinar un tamaño contenido (checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8) con capacidades de contexto muy largo y multimodalidad, permitiendo su ejecución en hardware local como un NVIDIA DGX Spark o equipos Apple Silicon con 32 GB o más de memoria. Está orientado a sistemas agénticos, asistentes de código, chatbots y pipelines de generación aumentada por recuperación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador autoregresivo con bucles (looped) y MoE disperso |
| Parámetros totales | 26.400 millones (26,4B) |
| Parámetros activos | 3,4B base; 5,4B efectivos por token (tres pasadas por las capas en bucle) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantización | NVFP4 y MXFP8 (checkpoint distribuido); GGUF cuantizado vía Unsloth y llama.cpp; 8-bit (tag modelopt) |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF disponible mediante terceros |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer decodificador de 24 capas con capas feed-forward de mezcla dispersa de expertos. La innovación principal es su estructura en bucle: las 12 capas centrales se ejecutan tres veces con pesos compartidos, produciendo 48 aplicaciones de capa por token a partir de solo 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es un híbrido de capas locales y globales. El modelo es nativamente multimodal: un vision transformer codifica las imágenes y tanto imagen como texto se proyectan a un espacio oculto compartido que el decodificador procesa conjuntamente. El autor indica que cada pasada adicional por las capas en bucle añade aproximadamente 1.000 millones de parámetros activos efectivos, de ahí los 5,4B efectivos con tres pasadas.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios accesibles públicamente, generación interna y datos sintéticos o aumentados. La curación de datos incluye limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y avanzar en objetivos de seguridad. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general en tareas conversacionales e instrucciones.
- Comprensión de imágenes: entrada de imágenes de cualquier tipo basado en píxeles, con rendimiento óptimo entre 40 px y 4096 px por dimensión.
- Generación de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y de uso de herramientas (tool-use), según la orientación declarada del modelo.
- Conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1M tokens.
- Capacidades multilingües generales, con inglés como idioma principal.
- Integración en sistemas de generación aumentada por recuperación (RAG).
- Ajuste fino posterior (post-training) mediante plataformas como Miles y SkyRL.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y asistentes de IDE para generar, revisar y completar código en varios lenguajes, aprovechando su soporte de tool calling para consultar repositorios o ejecutar pruebas.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto extenso (hasta 1M tokens), lo que permite mantener historiales largos y documentación de referencia sin truncar.
- Análisis de documentos e imágenes: al aceptar entradas de imagen y texto conjuntamente, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos.
- Sistemas RAG sobre corpus grandes: su ventana de 1M tokens permite incluir muchos fragmentos recuperados en el contexto, reduciendo la pérdida de información en recuperaciones amplias.
- Agentes autónomos multi-paso: la orientación a tool-use y razonamiento multi-paso lo hace adecuado para orquestar llamadas a APIs y flujos de trabajo encadenados.
- Despliegue en hardware local: con un checkpoint de unos 20 GB puede ejecutarse en un DGX Spark o en Apple Silicon de 32 GB o más, habilitando prototipado y aplicaciones de privacidad en el borde.
- Investigación y ajuste fino: al publicarse con pesos abiertos y licencia Apache 2.0, sirve para experimentación académica y adaptación a dominios específicos mediante post-training.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones que compara Inkling 2 Mini con Gemma 4 31B, Muse Glimmer, Qwen3.8-27B y Nemotron 3.5 Super VL. Sin embargo, los datos numéricos de esa tabla no están disponibles en la información proporcionada (el contenido aparece truncado). Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Checkpoint distribuido de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- Ejecución soportada en 1x NVIDIA DGX Spark.
- Ejecución en dispositivos Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio).
- Otras GPU y plataformas son posibles, recomendándose 32 GB o más de VRAM.
- Frameworks de despliegue soportados: Hugging Face, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth (incluye GGUF cuantizado), llama.cpp (GGUF), Llama App, y en Apple Silicon Ollama y Exo Labs.
- Post-training soportado con Miles y SkyRL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card compara el modelo con las siguientes alternativas. Los datos de rendimiento no están disponibles en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4B totales / 5,4B activos efectivos | 1M tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Gemma 4 31B | 31B (según denominación) | no disponible | no disponible | no disponible |
| Muse Glimmer | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | 27B (según denominación) | no disponible | no disponible | no disponible |
| Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; al entrenarse con datos de internet y sintéticos, es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinación: no se cuantifica en la información disponible; como modelo generativo de texto, es susceptible de producir contenido incorrecto.
- Limitaciones de idioma: el soporte principal es el inglés, con soporte multilingüe general no detallado.
- Restricciones de licencia: la licencia es Apache 2.0, que permite uso comercial; no obstante, existe una Política de Uso Aceptable del modelo que conviene revisar antes de desplegarlo en producción.
- Rendimiento óptimo de imagen limitado al rango de 40 px a 4096 px por dimensión.
- La información sobre datos de entrenamiento (número de tokens, composición, RLHF/DPO) no está disponible, lo que dificulta evaluar su comportamiento en dominios específicos.
- El modelo está fechado en noviembre de 2026 y cuenta con muy pocas descargas (24) y ningún "like" en el momento de la consulta, lo que limita la evidencia comunitaria sobre su comportamiento en producción.

## Enlaces

- Hugging Face (ID consultado): https://huggingface.co/calmresearch-ai/Inkling-2-Mini
- Hugging Face (pesos del autor): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers (PyPI): https://pypi.org/project/tml-renderers/
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
