# AMAImedia/Inkling-2-Mini-BF16-GGUF

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab que acepta entradas de texto e imagen y genera texto. Se distribuye bajo licencia Apache 2.0 con pesos abiertos y está pensado para aplicaciones agénticas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). La versión aquí descrita es una cuantización GGUF en BF16 publicada por AMAImedia, derivada de la variante "abliterated/uncensored" de nokeepai y del modelo original de Thinking Machines.

Arquitectura destacable: transformer decoder-only de 24 capas con capas de feed-forward MoE dispersas. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que resulta en 48 aplicaciones de capa por token a partir de 24 capas de pesos. Cada token se enruta a 8 de 128 expertos por capa, y la atención combina capas locales y globales.

El modelo suma 26.388.646.440 parámetros totales según los safetensors del repositorio, con un tamaño de repo de 59 GB. Es relevante porque ofrece capacidades multimodales y MoE en un rango que puede ejecutarse en hardware local de gama alta (DGX Spark, Apple Silicon con 32 GB o más, GPUs con 32 GB de VRAM), y porque su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y bucle de capas (looped transformer multimodal autorregresivo) |
| Parámetros totales | 26.388.646.440 |
| Parámetros activos | no disponible (8 de 128 expertos por capa, sin cifra oficial de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (esta versión), GGUF, NVFP4/MXFP8 (checkpoint original), cuantizaciones de Unsloth y llama.cpp |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal de 24 capas con capas feed-forward de mezcla de expertos dispersa. Las 12 capas intermedias se reutilizan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa aunque solo existan 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atención es híbrida, combinando capas locales y globales. El checkpoint original se distribuye en precisiones mixtas NVFP4 y MXFP8 y ocupa aproximadamente 20 GB.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El modelo original puede ajustarse posteriormente con las plataformas Miles y SkyRL, y accederse vía API a través de Tinker. La variante aquí publicada es una cuantización BF16 en GGUF de una versión "abliterated/uncensored" (Unbound) del modelo base, lo que implica que se han eliminado o atenuado los mecanismos de rechazo del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno e instrucciones generales.
- Comprensión de imágenes combinada con texto (pipeline image-text-to-text).
- Razonamiento y tareas de lenguaje natural de propósito general.
- Soporte de múltiples lenguajes de programación según la model card del modelo original.
- Capacidades multilingües generales (inglés como idioma principal).
- Orientado a sistemas agénticos y de uso de herramientas (tool use) según la model card original.
- Adecuado para RAG y asistentes de código.
- Variante "uncensored/abliterated": menor tasa de rechazos ante peticiones que el modelo base rechazaría.
- No se especifican en la información disponible modos de razonamiento explícito, visión avanzada más allá de image-text-to-text, ni capacidades de audio.

## Casos de uso

- Asistentes conversacionales multi-turno: el modelo puede mantener diálogos con contexto textual e imágenes, adecuado para chatbots de atención al cliente que reciben capturas o documentos escaneados junto al texto.
- Generación y asistencia de código: la model card original lo orienta a asistentes de código y soporta varios lenguajes de programación, por lo que puede integrarse en editores o pipelines de revisión.
- Sistemas RAG: al aceptar contexto largo de texto y combinar comprensión de imágenes, sirve para responder preguntas sobre documentación técnica con figuras o diagramas.
- Automatización agéntica con uso de herramientas: la model card original lo describe para sistemas agénticos y tool-use, de modo que puede orquestar llamadas a APIs en flujos multi-paso.
- Procesamiento de documentos con imágenes: extracción y descripción de información contenida en capturas, gráficos o páginas escaneadas combinadas con instrucciones textuales.
- Investigación sobre alineación y censura: al ser una variante abliterated, es útil para estudiar el comportamiento del modelo sin mecanismos de rechazo y comparar con el modelo base.
- Despliegue local en estaciones de trabajo: con un checkpoint de ~20 GB en el original y cuantizaciones GGUF, puede ejecutarse en Apple Silicon de 32 GB o GPUs de 32 GB de VRAM para prototipos y pruebas sin depender de la nube.
- Doblaje y automatización multilingüe: el autor lo enmarca en su plataforma NOESIS de doblaje multilingüe, por lo que puede emplearse en tareas de transcripción, traducción y generación de guiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint original en NVFP4/MXFP8 ocupa unos 20 GB; la versión BF16 en GGUF es considerablemente mayor (repo de 59 GB), por lo que la inferencia en BF16 requiere del orden de 50 GB o más de memoria, mientras que las cuantizaciones GGUF de menor precisión reducen el requisito.
- GPU recomendadas: NVIDIA DGX Spark para el checkpoint original; GPUs con 32 GB o más de VRAM recomendadas por el autor; H200/Blackwell citadas por el cuantizador para trabajos de cuantización de modelos de 9B+.
- Consumer GPU: cabe en Apple Silicon con 32 GB o más (MacBook, Mac mini, Mac Studio) y en GPUs de 32 GB de VRAM; el cuantizador trabaja con una RTX 3060 Laptop de 6 GB para tareas de imatrix y modelos de 0,6–35B en RAM, pero no para inferencia completa de este modelo.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs (estos dos en Apple Silicon).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones completas de modelos comparables de la misma categoría, por lo que la comparación cuantitativa no está disponible. Como referencia estructural, el modelo base original (thinkingmachines/Inkling-2-Mini) comparte arquitectura y licencia Apache 2.0, mientras que la variante nokeepai/Inkling-2-Mini-Unbound es la versión abliterated de la que deriva esta cuantización; ambas mantienen el mismo tamaño y arquitectura, diferenciándose en el ajuste de alineación y en el formato de pesos.

## Limitaciones y advertencias

- Al ser una variante abliterated/uncensored, el modelo puede generar contenido que el modelo original rechazaría; requiere filtros y salvaguardas adicionales en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la información disponible.
- Longitud de contexto no documentada, lo que dificulta planificar cargas de contexto largo.
- Idiomas: inglés como principal, con soporte multilingüe general no cuantificado; el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el comportamiento del modelo modificado.
- El repositorio es una cuantización de terceros (AMAImedia) y no el release oficial de Thinking Machines Lab; conviene validar la integridad de los pesos antes de usarlos en producción.
- El tamaño del repo (59 GB) y el formato BF16 implican requisitos de almacenamiento y memoria elevados frente al checkpoint original.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Inkling-2-Mini-BF16-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- GGUF de oracomputing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- GitHub Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Playground Tinker: https://tinker.thinkingmachines.ai/playground
- Blog Hugging Face: https://hf.co/blog/inkling2mini
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- AMAImedia: https://www.amaimedia.com
