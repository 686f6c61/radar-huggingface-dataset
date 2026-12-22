# FlagRelease/Qwen3.5-35B-A3B-ascend-FlagOS

## Resumen

FlagRelease/Qwen3.5-35B-A3B-ascend-FlagOS es una redistribución de los pesos del modelo Qwen3.5-35B-A3B en formato compatible con el stack FlagOS, orientada a la ejecución sobre aceleradores Ascend. El modelo original, desarrollado por Qwen (Alibaba), es un modelo causal de lenguaje con codificador de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento) y con una arquitectura híbrida que combina Gated Delta Networks y Mixture-of-Experts disperso.

Con 35.951.822.704 parámetros totales y aproximadamente 3B activos por token, el modelo está diseñado para ofrecer un equilibrio entre capacidad y coste de inferencia. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000 tokens, y soporta 201 idiomas y dialectos según la documentación del autor original. La licencia es Apache 2.0.

La relevancia de esta ficha concreta radica en que es un espejo de pesos publicado por FlagRelease, con 0 descargas y 0 likes en el momento de la consulta, y con el pipeline declarado como image-text-to-text. El modelo base es Qwen/Qwen3.5-35B-A3B-Base, y el autor indica que existe una versión más reciente, Qwen/Qwen3.6-35B-A3B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida Gated DeltaNet + Gated Attention con Mixture-of-Experts |
| Parámetros totales | 35.951.822.704 (≈35B) |
| Parámetros activos | ≈3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | 201 idiomas y dialectos (según model card del autor original); no se detallan en los metadatos del Hub |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas con dimensión oculta 2048 y un layout de capas 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)). Las capas de Gated DeltaNet usan atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. Las capas de Gated Attention usan 16 cabezas para Q y 2 para KV, dimensión de cabeza 256 y RoPE de dimensión 64. El bloque Mixture-of-Experts tiene 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. El vocabulario y la salida LM tienen 248.320 entradas (con padding).

El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales (early fusion) para unificar visión y lenguaje. La model card menciona entrenamiento con MTP (multi-token prediction) en múltiples pasos, RL escalado en entornos de millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO de forma explícita, aunque sí se menciona escalado de RL.

## Capacidades

- Generación de texto y razonamiento en un modelo causal de lenguaje con codificador de visión.
- Comprensión visual y tareas image-text-to-text (pipeline declarado en el Hub).
- Razonamiento, código y agentes, según la model card del autor original.
- Soporte multilingüe amplio: 201 idiomas y dialectos declarados.
- Capacidad de contexto largo: 262.144 tokens nativos y extensión hasta 1.010.000 tokens.
- Compatibilidad declarada con transformers, vLLM, SGLang y KTransformers.
- MTP (multi-token prediction) entrenado en múltiples pasos, relevante para decodificación especulativa.
- No se detalla en la información disponible el soporte explícito de tool calling o function calling.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens nativos, lo que permite mantener historial extenso y documentación de referencia en la misma ventana.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, puede procesar informes, contratos o manuales que combinen texto y figuras, extrayendo información estructurada en una sola pasada.
- Generación y revisión de código en pipelines de CI/CD: su capacidad de razonamiento y código, junto con la compatibilidad con vLLM y SGLang, permite integrarlo como servicio de revisión o generación de parches.
- Agentes multi-paso: el entrenamiento con RL en entornos de agentes y el contexto extensible lo hacen adecuado para tareas que requieren planificación y ejecución de varios pasos con memoria de trabajo amplia.
- Despliegue multilingüe: con 201 idiomas y dialectos declarados, es apto para productos que atienden a usuarios en múltiples regiones sin modelos separados por idioma.
- Procesamiento de imágenes y texto en entornos Ascend: esta redistribución concreta está orientada a ejecución en aceleradores Ascend mediante el stack FlagOS, útil en infraestructuras que no usan GPU NVIDIA.
- Resumen y extracción sobre corpus largos: la extensión hasta 1.010.000 tokens permite resumir libros completos o bases de conocimiento extensas sin fragmentación agresiva.

## Benchmarks y rendimiento

La model card del autor original incluye una tabla de benchmarks de lenguaje parcialmente visible en la información proporcionada. Los datos disponibles son:

| Benchmark | GPT-5-mini 2025-08-07 | GPT-OSS-120B | Qwen3-235B-A22B | Qwen3.5-122B-A10B | Qwen3.5-27B | Qwen3.5-35B-A3B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 83.7 | 80.8 | 84.4 | 86.7 | 86.1 | no disponible en el extracto |

El resto de la tabla de benchmarks no está incluido en la información proporcionada, por lo que no se pueden reportar resultados adicionales de HumanEval, GSM8K u otras pruebas. No se han publicado en la información disponible resultados específicos de esta redistribución FlagRelease.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 35.951.822.704 parámetros totales, los pesos en precisión completa (por ejemplo, BF16) ocuparían del orden de 72 GB; el tamaño del repo es de 71.9 GB, coherente con pesos en precisión alta. La cuantización reduciría este requisito, pero no se detallan tipos de cuantización en la información disponible.
- GPU recomendadas: no se especifican en la información proporcionada. Por el tamaño de pesos, el despliegue en precisión completa requiere aceleradores con memoria agregada suficiente (por ejemplo, múltiples A100/H100 de 80 GB); no se confirma en la documentación disponible.
- Cabe en consumer GPU: no disponible. Con 35B parámetros totales, no cabría en GPUs de consumo en precisión completa; requeriría cuantización, cuyos detalles no se proporcionan.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers, según la model card. Esta redistribución está orientada a Ascend/FlagOS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-35B-A3B (este modelo) | 35B totales / 3B activos | 262.144 nativos, hasta 1.010.000 | apache-2.0 | Hugging Face (redistribución FlagRelease) |
| Qwen3.5-27B | 27B (denso, según nomenclatura) | no disponible | no disponible | Hugging Face (Qwen) |
| Qwen3-235B-A22B | 235B totales / 22B activos | no disponible | no disponible | Hugging Face (Qwen) |
| GPT-OSS-120B | 120B | no disponible | no disponible | no disponible en la información |

La comparativa se limita a los modelos citados en la tabla de benchmarks de la model card original. No se dispone de datos de parámetros, contexto ni licencia para las alternativas más allá de lo indicado. En MMLU-Pro, Qwen3.5-35B-A3B no tiene valor reportado en el extracto disponible; Qwen3.5-122B-A10B obtiene 86.7 y Qwen3.5-27B obtiene 86.1.

## Limitaciones y advertencias

- Es una redistribución de terceros (FlagRelease) con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad de los pesos frente al repositorio original de Qwen.
- La model card indica que existe una versión más reciente, Qwen/Qwen3.6-35B-A3B, por lo que este modelo puede quedar desactualizado.
- No se detallan sesgos conocidos en la información disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como modelo generativo de lenguaje, es un riesgo inherente que debe mitigarse en producción.
- Limitaciones de idioma: se declaran 201 idiomas y dialectos, pero no se especifica el rendimiento por idioma ni la cobertura real en los metadatos del Hub.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribución y aviso correspondientes; no se indican restricciones adicionales en la información disponible.
- El pipeline declarado es image-text-to-text, pero no se detallan capacidades de visión específicas ni benchmarks multimodales en el extracto disponible.
- No se especifican tipos de cuantización ni requisitos de hardware concretos para esta redistribución Ascend/FlagOS.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen3.5-35B-A3B-ascend-FlagOS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Versión más reciente: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Alibaba Cloud Model Studio: https://modelstudio.alibabacloud.com/
- Guía de usuario de Model Studio: https://www.alibabacloud.com/help/en/model-studio/text-generation
