# AMAImedia/Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF

## Resumen

Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF es una cuantización GGUF publicada por AMAImedia sobre el modelo base Inkling-2-Mini de Thinking Machines Lab, en su variante "Unbound" (abliterated/uncensored) de nokeepai. El original es un transformer autoregresivo multimodal con arquitectura "looped": 24 capas de las cuales las 12 centrales se aplican tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token, con capas feed-forward de mezcla dispersa de expertos (MoE) que enrutan cada token a 8 de 128 expertos. Acepta entradas de texto e imagen y genera texto.

El modelo está pensado para desarrolladores que construyen aplicaciones de IA: asistentes de código, agentes con uso de herramientas, chatbots y sistemas RAG, además de conversación general. Su relevancia radica en que combina capacidades multimodales y MoE en un checkpoint pequeño (unos 20 GB en el original en NVFP4/MXFP8) que puede ejecutarse en hardware local, y esta variante GGUF facilita el despliegue en llama.cpp, Ollama y similares.

La ficha describe la cuantización de AMAImedia; los datos de arquitectura y entrenamiento provienen de la model card del modelo base. La información sobre el proceso de abliteration y los detalles específicos de esta cuantización es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo con bucle (looped), MoE disperso y atención híbrida local/global |
| Parametros totales | 26,4B (según el nombre del repositorio; datos no verificados) |
| Parametros activos | 3,4B (según el nombre del repositorio; datos no verificados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF BF16 (esta release); el modelo original en NVFP4 y MXFP8; existen versiones GGUF cuantizadas adicionales de terceros |
| Idiomas soportados | Inglés y soporte multilingüe general; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 59,0 GB); el original en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con capas feed-forward MoE dispersas: cada token se enruta a 8 de 128 expertos por capa. La innovación principal es el bucle de capas: las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que produce 48 aplicaciones de capa por token a partir de solo 24 capas de pesos. La atención es híbrida, combinando capas locales y globales. El pipeline es image-text-to-text, con entrada de texto e imagen y salida de texto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La variante "Unbound" de nokeepai es una versión abliterated/uncensored del modelo original, lo que implica una modificación de los pesos para reducir los mecanismos de rechazo; los detalles concretos del procedimiento de abliteration no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en inglés y otros idiomas.
- Comprensión de imágenes (entrada image-text-to-text).
- Generación de código en múltiples lenguajes de programación.
- Conversación multi-turno e instrucciones generales.
- Uso en sistemas agénticos y de uso de herramientas (tool calling), según la model card del modelo base.
- Integración en sistemas RAG y asistentes de código.
- Variante "uncensored": menor tendencia a rechazar peticiones, orientada a usos sin filtros de contenido.
- Capacidades multilingües generales.

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de desarrollo para autocompletado, generación de tests y revisión de código, aprovechando su soporte multilingüe de lenguajes de programación y su capacidad de tool calling en entornos agénticos.
- Atención al cliente automatizada: adecuado para conversaciones multi-turno e instrucciones generales; su naturaleza multimodal permite atender consultas que incluyan capturas o imágenes adjuntas.
- Sistemas RAG documentales: puede actuar como generador final sobre contexto recuperado, combinando texto e imágenes de documentos; su tamaño compacto permite despliegue local con baja latencia.
- Agentes de automatización con herramientas: la model card del original lo orienta a sistemas agénticos y tool-use, por lo que sirve para orquestar llamadas a APIs y flujos multi-paso.
- Análisis de imágenes con descripción textual: clasificación, extracción de información y resumen de contenido visual en aplicaciones de accesibilidad o catalogación.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, útil para investigación en evaluación de riesgos.
- Despliegue local en estaciones de trabajo: al ser un GGUF de un modelo MoE de ~3,4B activos, puede ejecutarse en equipos con 32 GB de RAM/VRAM (Mac con Apple Silicon o GPU con 32 GB), lo que facilita prototipado sin infraestructura cloud.
- Doblaje y automatización multimedia: el autor lo publica en el marco de una plataforma de doblaje multilingüe, por lo que puede usarse en pipelines de transcripción y generación de guiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo original ocupa unos 20 GB en NVFP4/MXFP8; esta release GGUF BF16 tiene un repositorio de 59,0 GB (incluye múltiples archivos/cuantizaciones). Se recomienda un mínimo de 32 GB de VRAM o memoria unificada para el checkpoint original.
- GPU recomendadas: NVIDIA DGX Spark (soporte oficial del original); GPUs con 32 GB o más de VRAM (A100, H100, RTX 5090/A6000, etc.) para la versión BF16 completa.
- Compatibilidad con GPU de consumo: el modelo original está soportado en Apple Silicon con 32 GB o más (MacBook, Mac mini, Mac Studio). En GPU de consumo, las versiones GGUF cuantizadas de terceros pueden caber en tarjetas de 16-24 GB, aunque no hay datos oficiales de esta release concreta.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM, SGLang, TokenSpeed, NVIDIA Dynamo, Unsloth y Llama App para el modelo original; Exo Labs en Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling2-Mini (esta release, GGUF BF16) | 26,4B totales / 3,4B activos (no verificado) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini original (Thinking Machines) | 26,4B totales / 3,4B activos (no verificado) | No disponible | Apache 2.0 | Safetensors en Hugging Face, Tinker API |
| Inkling-2-Mini-Ora-GGUF (oracomputing) | Mismos parámetros del base | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini-Unbound (nokeepai) | Mismos parámetros del base, abliterated | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otras familias.

## Limitaciones y advertencias

- Alucinación: como todo modelo generativo, puede producir información falsa o inventada; no hay datos de benchmarks que permitan cuantificar su tasa de error.
- Variante uncensored: al ser una versión abliterated, el modelo puede generar contenido sensible o inapropiado sin las salvaguardas del original; requiere filtros adicionales en producción.
- Idiomas: el soporte multilingüe es general, pero el entrenamiento está orientado principalmente al inglés; el rendimiento en español u otros idiomas no está documentado.
- Contexto: la longitud de contexto no está disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero la modificación abliterated puede plantear cuestiones de responsabilidad sobre el contenido generado.
- Datos no verificados: los parámetros del nombre del repositorio (26,4B totales, 3,4B activos) no están verificados por el autor de la ficha; no deben usarse para estimar VRAM sin comprobación.
- Repositorio de 59,0 GB: el tamaño incluye varios archivos; verificar qué cuantizaciones concretas contiene antes de descargar.
- Procedencia: la cuantización la publica AMAImedia, no Thinking Machines Lab; la calidad de la conversión no está avalada por el desarrollador original.

## Enlaces

- Repositorio de esta release: https://huggingface.co/AMAImedia/Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- GGUF de oracomputing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Documentación de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Autor de la cuantización: https://www.amaimedia.com
