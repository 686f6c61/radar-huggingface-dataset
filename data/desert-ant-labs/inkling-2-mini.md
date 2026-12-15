# desert-ant-labs/inkling-2-mini

## Resumen

Inkling-2-Mini es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado originalmente por Thinking Machines Lab y redistribuido por Desert Ant Labs como pesos convertidos en formato `.antk` para su SDK de inferencia local. El modelo está orientado a tareas de programación, matemáticas y razonamiento técnico ejecutándose en equipos de escritorio y portátiles con al menos 24 GB de memoria (16 GB en la edición Silver). El repositorio es una conversión cuantizada del checkpoint original `thinkingmachines/Inkling-2-Mini`, no un modelo entrenado por Desert Ant Labs.

La relevancia de esta publicación radica en su enfoque en inferencia on-device con cuantizaciones agresivas (4-bit estándar y sub-4-bit Silver con expertos en 2 y 3 bits) y un cabezal de predicción multi-token (DSpark MTP) que permite decodificación especulativa nativa, alcanzando hasta 370 tok/s en una RTX 5090 y 138 tok/s en un Apple M3 Ultra. La licencia Apache-2.0 de los pesos y el soporte multiplataforma (iOS, macOS, tvOS, visionOS, Linux; backends Metal, CUDA, Vulkan y CPU) lo convierten en una opción práctica para despliegues locales de asistencia de código y razonamiento técnico sin dependencia de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer; detalles de capas y dimensión no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (el modelo es MoE, pero no se publica el número de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit estándar (NVFP4 y NL4); sub-4-bit Silver (2-bit en proyecciones up de expertos MoE en capas 0-19, 3-bit en proyecciones down y capas 20-23, embeddings en 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); el SDK y runtime de Desert Ant usan Desert Ant Labs Source-Available License |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant); tokenizer en `tokenizer.json` |
| Tamaño de los pesos | 17.54 GB (Standard 4-bit) y 10.67 GB (Silver) |
| Cabezal de decodificación | DSpark multi-token prediction (MTP) embebido en el archivo de pesos Silver |
| Plataformas soportadas | iOS, macOS, tvOS, visionOS, Linux |
| Backends | Apple Metal, NVIDIA CUDA, Vulkan, CPU |
| Estado | Beta |
| Versión de pesos | v0.2.0 |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo MoE transformer cuya arquitectura interna (número de capas, expertos, dimensión de atención o contexto máximo) no se detalla en la información disponible. La model card indica que el modelo original fue entrenado por Thinking Machines Lab y que Desert Ant Labs únicamente realiza la conversión de pesos al formato `.antk`, preservando la estructura NVFP4 y NL4 del checkpoint upstream en la edición estándar. No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es el cabezal DSpark MTP, embebido dentro del archivo de pesos de la edición Silver, que habilita decodificación especulativa con paridad exacta greedy token a token respecto a la decodificación no especulativa (1024/1024 tokens en escritorio, 512/512 en iPhone). La cuantización Silver mantiene los embeddings en 8 bits y aplica 2 bits a las proyecciones up de los expertos enrutados en las capas 0-19 y 3 bits a las proyecciones down y a las capas 20-23, una estrategia mixta que reduce el peso a 10.67 GB. En CUDA la decodificación autorregresiva usa muestreo greedy; el muestreo no greedy solo está disponible en Metal, Vulkan o CPU.

## Capacidades

- Generación de texto orientada a código, matemáticas y razonamiento técnico.
- Modo de pensamiento (thinking mode) accesible desde el SDK, con etiquetas think en las sesiones multi-turno.
- Sesiones multi-turno con gestión de contexto mediante KV cache.
- Decodificación especulativa nativa mediante el cabezal DSpark MTP (solo en la edición Silver).
- Streaming de tokens en Swift mediante `llm.stream(...)`.
- Ejecución local en Apple Silicon, GPU NVIDIA CUDA, Vulkan y CPU.
- Benchmarking integrado desde CLI (`da bench inkling-2-mini --compare --share`).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling o function calling: no documentado en la información disponible.
- Capacidades de visión, audio o agentes autónomos: no documentadas.

## Casos de uso

- Asistente de programación en IDE local: el modelo puede integrarse en editores de escritorio mediante el SDK Swift o la CLI, generando y completando código con baja latencia (hasta 304 tok/s en RTX 5090) y sin enviar el código a servicios externos.
- Resolución de problemas matemáticos en portátiles: con la edición Silver (10.67 GB) puede ejecutarse en un MacBook con 16 GB o más de memoria unificada, resolviendo ejercicios y demostraciones paso a paso con modo de pensamiento.
- Automatización de tareas técnicas en pipelines de datos: el modelo puede generar scripts de transformación, expresiones regulares o consultas SQL en entornos Linux con backend CUDA o Vulkan, integrándose en flujos de trabajo locales.
- Chat interactivo en terminal: la CLI `da run inkling-2-mini` permite sesiones de preguntas y respuestas técnicas sobre documentación o código propio sin conexión a red.
- Evaluación comparativa de cuantizaciones: el comando `da bench --compare` permite medir tok/s y paridad de salida entre las ediciones Standard y Silver en el hardware del usuario antes de decidir el despliegue.
- Inferencia en dispositivos Apple (iOS, macOS, tvOS, visionOS): la compilación Metal permite ejecutar el modelo en un Apple M3 Ultra a 100 tok/s (138 con especulativa), útil para aplicaciones nativas de asistencia técnica en macOS o iPad Pro.
- Prototipado de agentes de razonamiento técnico: el modo de pensamiento y las sesiones multi-turno permiten construir asistentes que descomponen problemas de ingeniería en pasos, aunque sin tool calling documentado.

## Benchmarks y rendimiento

La model card publica rendimiento de inferencia (no benchmarks de calidad como MMLU o HumanEval). Velocidades de decodificación en single-stream (`B=1`) medidas sobre la edición Desert Ant Silver salvo indicación:

| Dispositivo (backend) | Plain (tok/s) | Speculative (tok/s) | Cabezal especulativo | Huella de memoria |
|---|---:|---:|---|---|
| NVIDIA RTX 5090 (CUDA) | 304.7 | 370.4 | DSpark MTP (media de 3 prompts) | 10.67 GB de pesos; Standard NL4: 266.8 tok/s plain, 18.74 GB VRAM |
| Apple M6 (Metal) | 51.2 | 72.4 | DSpark MTP | 10.67 GB mmap, 578 MB dirty RAM |
| Apple M3 Ultra (Metal) | 100.0 | 138.7 | DSpark MTP | 10.67 GB mmap, 827 MB dirty RAM |
| AMD Radeon 780M (Vulkan) | 23.9 | 29.8 | DSpark MTP | 10.67 GB mmap |

Paridad greedy token a token entre decodificación especulativa y no especulativa: 1024/1024 en escritorio, 512/512 en iPhone. Medianas limpias sobre 4 prompts y 3 ejecuciones en hardware inactivo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima: 24 GB para la edición Standard 4-bit (17.54 GB de pesos); 16 GB o más para la edición Silver (10.67 GB de pesos).
- GPU recomendadas: NVIDIA RTX 5090 (304.7 tok/s plain, 370.4 tok/s especulativa), Apple M3 Ultra (100/138.7 tok/s), Apple M6 (51.2/72.4 tok/s), AMD Radeon 780M (23.9/29.8 tok/s).
- No cabe en GPUs consumer de gama baja ni en teléfonos: la model card indica explícitamente que el modelo no está orientado a smartphones.
- Opciones de despliegue: Desert Ant SDK 7.0 (Swift package, CLI `da`), con backends Metal, CUDA, Vulkan y CPU. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks. En CUDA el muestreo es greedy; el muestreo no greedy requiere Metal, Vulkan o CPU.
- Memoria en Apple Silicon: mmap de 10.67 GB con 578-827 MB de RAM sucia, lo que permite cargar el modelo sin residente completo en memoria.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (MoE on-device para código y matemáticas). La información proporcionada no incluye parámetros totales ni activos del modelo, ni benchmarks de calidad frente a otros modelos, por lo que cualquier comparación numérica sería especulativa. Como referencia estructural, el modelo base es `thinkingmachines/Inkling-2-Mini` (Apache-2.0), del cual esta publicación es una conversión cuantizada; la comparación directa entre ambas ediciones (Standard 4-bit y Silver sub-4-bit) sí está documentada en la tabla de rendimiento anterior.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini (Desert Ant, Standard 4-bit) | no disponible | no disponible | Apache-2.0 (pesos) | `.antk`, 17.54 GB |
| Inkling-2-Mini (Desert Ant, Silver) | no disponible | no disponible | Apache-2.0 (pesos) | `.antk`, 10.67 GB |
| Inkling-2-Mini (upstream, Thinking Machines) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones 4-bit y sub-4-bit (especialmente Silver, con proyecciones up de expertos en 2 bits en capas 0-19) son lossy respecto al checkpoint upstream; la precisión puede degradarse en tareas sensibles.
- Los límites de capacidad, la exactitud factual y el comportamiento de seguridad heredan los del modelo upstream `thinkingmachines/Inkling-2-Mini`; no se documentan sesgos específicos.
- Requiere memoria de clase escritorio (24 GB mínimo en Standard, 16 GB+ en Silver); no está orientado a teléfonos.
- En CUDA la decodificación autorregresiva usa muestreo greedy; el muestreo no greedy solo está disponible en Metal, Vulkan o CPU.
- El estado es Beta y la versión de pesos es v0.2.0; pueden producirse cambios incompatibles.
- La licencia Apache-2.0 cubre los pesos, pero el SDK y runtime de Desert Ant se distribuyen bajo Desert Ant Labs Source-Available License, con términos distintos para uso comercial del runtime.
- No se documentan capacidades multilingües, tool calling ni agentes; no asumir su disponibilidad en producción.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/inkling-2-mini
- Modelo base upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos v0.2.0: https://huggingface.co/desert-ant-labs/inkling-2-mini/tree/v0.2.0
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Guía del LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Licencia del SDK: https://license.desertant.com/
- Avisos de terceros: https://huggingface.co/desert-ant-labs/inkling-2-mini/blob/main/THIRD_PARTY_NOTICES.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://desertant.com
- Contacto de licencias: licensing@desertant.com
