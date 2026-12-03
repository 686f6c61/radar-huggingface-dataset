# AMAImedia/Inkling-2-Mini-Uncensored-BF16-GGUF

## Resumen

Inkling-2-Mini-Uncensored-BF16-GGUF es una redistribución en formato GGUF del modelo multimodal Inkling-2-Mini, publicado por AMAImedia a partir del trabajo original de Thinking Machines Lab y de la variante "Unbound" de nokeepai. Se trata de un modelo de imagen-a-texto (image-text-to-text) de arquitectura transformer con mezcla de expertos (MoE) y pesos compartidos entre capas, pensado para generación de texto, razonamiento, código y tareas agénticas con soporte de tool calling. El paquete incluye variantes cuantizadas y un checkpoint BF16 derivado de la versión abliterated/uncensored, lo que elimina las capas de rechazo del modelo base.

El modelo base Inkling-2-Mini fue publicado por Thinking Machines Lab el 20 de noviembre de 2026 bajo licencia Apache 2.0, con unos 26.400 millones de parámetros totales y un diseño de 24 capas de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, dando 48 aplicaciones de capa por token. Cada token se enruta a 8 de 128 expertos en cada capa, y la atención combina capas locales y globales. El checkpoint original se distribuye en precisiones mixtas NVFP4 y MXFP8 con un tamaño aproximado de 20 GB.

Esta ficha cubre la versión GGUF redistribuida por AMAImedia, que añade cuantizaciones de 8 bits y BF16 orientadas a inferencia local en llama.cpp, Ollama y Unsloth, además de mantener compatibilidad con los endpoints estándar de transformers. Es relevante para desarrolladores que necesitan un modelo multimodal con ventana de contexto amplia y comportamiento sin filtros de rechazo, ejecutable en hardware de consumo de gama alta o en una sola GPU profesional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y capas recurrentes de pesos compartidos (looped transformer) |
| Parámetros totales | 26.388.646.440 (~26,4 mil millones) |
| Parámetros activos | 8 de 128 expertos por capa y token (total de activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, 8-bit (modelopt), GGUF (varias cuantizaciones; lista exacta no disponible) |
| Idiomas soportados | Inglés y soporte multilingüe general (etiqueta principal: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Capas | 24 capas de pesos, 48 aplicaciones por token (12 capas centrales repetidas 3 veces) |
| Atención | Híbrida local/global |
| Entrada/salida | Texto e imagen de entrada, texto de salida |
| Tamaño del repo | 59,0 GB |

## Arquitectura y entrenamiento

Inkling-2-Mini es un transformer autorregresivo multimodal con capas de alimentación hacia delante de tipo Mixture-of-Experts disperso. El diseño tiene 24 capas de pesos, pero las 12 capas centrales se aplican tres veces con pesos compartidos, lo que resulta en 48 aplicaciones de capa por token procesado. En cada capa, el router asigna cada token a 8 de 128 expertos. La atención es híbrida, combinando capas de atención local con capas de atención global, lo que permite manejar dependencias de corto y largo alcance de forma eficiente en cómputo.

El modelo acepta entradas de texto e imagen y produce texto, por lo que integra un codificador visual (detalles no disponibles en la información proporcionada). El checkpoint original se distribuye en precisiones mixtas NVFP4 y MXFP8 con un tamaño de unos 20 GB, lo que sugiere un proceso de cuantización consciente del hardware (modelopt) durante el empaquetado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en la información proporcionada. La variante "Unbound" de nokeepai, sobre la que se construye esta redistribución, aplica técnicas de abliteration para eliminar el comportamiento de rechazo, y AMAImedia la reempaqueta en BF16 y GGUF.

## Capacidades

- Generación de texto conversacional multi-turno con instrucciones en inglés y otros idiomas.
- Comprensión de imágenes y respuesta en texto (image-text-to-text), incluyendo descripción, razonamiento visual y respuesta a preguntas sobre imágenes.
- Razonamiento multi-paso y resolución de problemas.
- Generación y asistencia de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling para sistemas agénticos.
- Capacidades multilingües generales, aunque el idioma principal declarado es el inglés.
- Comportamiento sin filtros de rechazo (uncensored/abliterated), orientado a investigación y casos donde las capas de seguridad del modelo base resultan restrictivas.
- Compatibilidad con endpoints estándar de transformers y con el ecosistema GGUF (llama.cpp, Ollama, Unsloth).

## Casos de uso

- Asistentes de atención al cliente: el modelo puede gestionar conversaciones multi-turno con entradas de texto e imagen (por ejemplo, capturas de pantalla o fotos de productos enviadas por el usuario) y responder de forma contextualizada, gracias a su naturaleza multimodal y a su ventana de contexto (longitud exacta no disponible).
- Generación de código en producción: con soporte de tool calling, puede integrarse en pipelines de CI/CD como agente que consulta APIs, ejecuta comandos y propone parches, o como asistente dentro del IDE.
- Análisis de documentos e imágenes técnicas: extracción de información de diagramas, capturas y figuras, útil en herramientas de soporte técnico o auditoría.
- Investigación en alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento del modelo sin capas de rechazo, comparar respuestas frente al modelo base y evaluar riesgos de desalineación.
- Agentes autónomos multi-paso: el modelo puede orquestar llamadas a herramientas y razonamiento encadenado en flujos de automatización de tareas, como recopilación de datos o resumen de fuentes.
- Despliegue local en hardware de consumo: con cuantizaciones GGUF y un checkpoint BF16, puede ejecutarse en una RTX 4090, en Apple Silicon con 32 GB o más, o en una NVIDIA DGX Spark, lo que facilita prototipado sin depender de la nube.
- Fine-tuning y adaptación: al publicarse con pesos abiertos y licencia Apache 2.0, puede ajustarse con Miles o SkyRL para dominios específicos, como atención médica o legal, siempre que se asuma la ausencia de filtros de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint original en NVFP4/MXFP8 ocupa unos 20 GB, por lo que se recomiendan 32 GB o más de VRAM para el modelo sin cuantizar en BF16 (26,4 mil millones de parámetros a 16 bits requieren aproximadamente 53 GB solo para pesos, más memoria para KV cache y activaciones).
- GPU recomendadas: NVIDIA DGX Spark (soporte oficial), GPUs con 32 GB o más de VRAM (A100 40 GB, H100, RTX 4090 24 GB con cuantización GGUF agresiva), y Apple Silicon con 32 GB o más de memoria unificada.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF de 8 bits o inferiores en tarjetas de 24 GB como la RTX 4090; en 16 GB o menos probablemente no quepa el modelo completo sin cuantización muy agresiva (no confirmado).
- Opciones de despliegue: transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs (estos dos últimos en Apple Silicon).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-BF16-GGUF | ~26,4 mil millones (MoE) | no disponible | Apache 2.0 | Hugging Face, GGUF | Variante abliterated multimodal |
| Inkling-2-Mini (base) | ~26,4 mil millones (MoE) | no disponible | Apache 2.0 | Hugging Face, Tinker | Modelo original con filtros de seguridad |
| Inkling-2-Mini-Unbound | ~26,4 mil millones (MoE) | no disponible | no disponible | Hugging Face | Variante abliterated de nokeepai |
| Inkling-2-Mini-Ora-GGUF | ~26,4 mil millones (MoE) | no disponible | no disponible | Hugging Face | Cuantizaciones GGUF de oracomputing |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated/uncensored, el modelo carece de las capas de rechazo del modelo base, por lo que puede generar contenido dañino, sesgado o inapropiado sin advertencia; no es recomendable para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- El idioma principal declarado es el inglés; el soporte multilingüe es general y no está garantizado para todos los idiomas.
- La longitud de contexto no está especificada, lo que dificulta planificar casos de uso con documentos extensos.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la redistribución no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en sectores regulados.
- El repositorio tiene 59 GB y solo 1 like, con 7.870 descargas; es una redistribución de terceros, no el repositorio oficial de Thinking Machines Lab, por lo que la trazabilidad y el soporte son limitados.
- No se dispone de información sobre sesgos específicos medidos, ni sobre el proceso exacto de abliteration aplicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Inkling-2-Mini-Uncensored-BF16-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Cuantizaciones GGUF de oracomputing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- GitHub de Thinking Machines (Tinker Cookbook): https://github.com/thinking-machines-lab/tinker-cookbook
- Blog de Hugging Face sobre Inkling 2 Mini: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Documentación de Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Documentación de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentación de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Paquete tml-renderers en PyPI: https://pypi.org/project/tml-renderers/
- Llama App: https://llama.app/
- Sitio web de AMAImedia: https://www.amaimedia.com
