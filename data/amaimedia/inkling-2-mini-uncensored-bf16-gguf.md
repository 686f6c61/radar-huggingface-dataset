# AMAImedia/Inkling-2-Mini-Uncensored-BF16-GGUF

## Resumen

Inkling-2-Mini-Uncensored-BF16-GGUF es una cuantización GGUF del modelo multimodal Inkling 2 Mini, publicada por AMAImedia a partir de la variante "abliterated" (sin rechazo) `nokeepai/Inkling-2-Mini-Unbound`, que a su vez deriva del modelo original de Thinking Machines Lab. El modelo acepta entradas de texto e imagen y genera texto, y está orientado a desarrolladores que construyen aplicaciones con agentes, uso de herramientas, asistentes de código y sistemas RAG.

El original Inkling 2 Mini es un transformer autoregresivo con arquitectura de bucle ("looped transformer") y capas de mezcla de expertos (MoE) dispersa: 24 capas de decoder-only donde las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. Cada token se enruta a 8 de 128 expertos por capa, y la atención combina capas locales y globales. El checkpoint original se distribuye en unas 20 GB en precisiones mixtas NVFP4 y MXFP8, y la versión de AMAImedia ofrece pesos en BF16 y GGUF (incluyendo cuantización de 8 bits con modelopt).

Su relevancia actual radica en que es un modelo multimodal abierto con licencia Apache 2.0, pensado para ejecutarse en hardware local (una NVIDIA DGX Spark, Apple Silicon con 32 GB o GPU con 32 GB de VRAM) y con soporte amplio en frameworks de inferencia (vLLM, SGLang, llama.cpp, Ollama, Unsloth). La variante "uncensored/abliterated" elimina las capas de rechazo del modelo base, lo que la hace atractiva para investigación y para casos de uso donde los filtros del modelo original resultan restrictivos, a costa de asumir riesgos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de capas (looped transformer); atención híbrida local/global |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | No disponible (MoE con 8 de 128 expertos por token y capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, GGUF (incluye 8-bit con modelopt); el checkpoint original usa NVFP4 y MXFP8 mixtos |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo multimodal autoregresivo de tipo "looped transformer": 24 capas de decoder-only con capas feed-forward de mezcla de expertos (MoE) dispersa. Las 12 capas centrales se ejecutan tres veces compartiendo pesos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de parámetros. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es híbrida, combinando capas locales y globales. El modelo acepta texto e imagen como entrada y produce texto como salida.

El checkpoint original de Thinking Machines Lab se distribuye como un único archivo de aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8. La versión de AMAImedia es una cuantización/reedición de la variante "Unbound" de nokeepai (abliterated, sin rechazo), con pesos BF16 y GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con entradas de texto e imagen.
- Razonamiento y resolución de tareas de lenguaje natural e instrucciones.
- Generación y asistencia de código en múltiples lenguajes de programación.
- Soporte multilingüe general, con inglés como idioma principal.
- Diseñado para sistemas agénticos y uso de herramientas (tool calling / function calling), según la model card del modelo original.
- Integración en sistemas RAG y asistentes de código.
- Capacidad de visión: procesamiento de imágenes como entrada (pipeline image-text-to-text).
- Variante "abliterated/uncensored": el modelo base modificado elimina las capas de rechazo, permitiendo respuestas sin las restricciones del modelo original.
- Etiquetas think: la información disponible no confirma ni descarta un modo de razonamiento explícito; no disponible.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de revisión de código y generación de parches, aprovechando su soporte de tool calling y su entrenamiento en múltiples lenguajes de programación.
- Agentes autónomos con uso de herramientas: la arquitectura looped transformer y el diseño para sistemas agénticos permiten encadenar llamadas a funciones y razonamiento multi-paso en flujos de automatización.
- Sistemas RAG multimodales: al aceptar texto e imagen, puede responder preguntas sobre documentos con figuras, capturas de pantalla o diagramas dentro de una base de conocimiento recuperada.
- Atención al cliente automatizada: conversaciones multi-turno con contexto de texto e imagen (por ejemplo, capturas de error enviadas por el usuario), desplegable en local con vLLM o llama.cpp.
- Procesamiento de documentos técnicos con imágenes: extracción de información de manuales, planos o gráficos combinando OCR visual y razonamiento textual.
- Investigación en seguridad y alineamiento: la variante abliterated permite estudiar el comportamiento de modelos sin capas de rechazo, comparando respuestas frente al modelo original.
- Generación de contenido creativo sin filtros: guiones, narrativa o diálogo donde las restricciones del modelo base resultan limitantes, con la advertencia de los riesgos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint original: aproximadamente 20 GB en precisiones mixtas NVFP4/MXFP8; la versión BF16/GGUF de AMAImedia ocupa un repositorio de 59 GB (incluye múltiples cuantizaciones).
- VRAM recomendada: 32 GB o más según la model card del modelo original.
- Hardware soportado oficialmente por el modelo original: 1x NVIDIA DGX Spark; Apple Silicon con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio); otras GPU con 32 GB o más de VRAM.
- GPU de datacenter recomendadas: H200/Blackwell para cuantizaciones de mayor tamaño según las notas del autor de la cuantización; A100/H100 como alternativas con VRAM suficiente.
- GPU de consumo: el autor indica que su equipo local (RTX 3060 Laptop de 6 GB) sirve para trabajo imatrix y modelos de 0,6-35B en RAM, pero las cuantizaciones de 9B+ requieren GPU alquiladas; no se confirma que el modelo completo quepa en una GPU de consumo de gama media.
- Frameworks de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs (Apple Silicon).
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-BF16-GGUF (este) | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF/BF16) | Variante abliterated de Inkling 2 Mini |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | Apache 2.0 | Hugging Face, Tinker | Modelo original con filtros de seguridad |
| nokeepai/Inkling-2-Mini-Unbound | No disponible | No disponible | No disponible | Hugging Face | Base abliterated de esta cuantización |
| oracomputing/Inkling-2-Mini-Ora-GGUF | No disponible | No disponible | No disponible | Hugging Face | Cuantización GGUF alternativa del mismo modelo |

No se dispone de datos de rendimiento comparativo ni de modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La variante "uncensored/abliterated" elimina las capas de rechazo del modelo original, por lo que puede generar contenido dañino, ilegal o inapropiado; no es apta para despliegues orientados al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Idiomas: el modelo está orientado principalmente al inglés, con soporte multilingüe general no cuantificado.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en conversaciones o documentos muy largos.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos ni del repositorio (59 GB, que incluye varias cuantizaciones).
- Licencia Apache 2.0: permite uso comercial, pero la modificación abliterated puede conllevar responsabilidades legales y de seguridad para el desplegador.
- La cuantización GGUF introduce pérdida de precisión respecto al checkpoint original en NVFP4/MXFP8; el rendimiento exacto de cada cuantización no está documentado.
- La model card de esta cuantización incluye contenido promocional y de donaciones del autor; no constituye documentación técnica del modelo base.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/AMAImedia/Inkling-2-Mini-Uncensored-BF16-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound (base abliterated): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Cuantización GGUF alternativa: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Documentación de Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Tinker playground: https://tinker.thinkingmachines.ai/playground
- Documentación de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentación de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Sitio del autor de la cuantización: https://www.amaimedia.com
