# desert-ant-labs/qwen4-35b-a3b

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen de Alibaba Cloud, con 35.000 millones de parámetros totales y 3.000 millones activos por token. Este repositorio de `desert-ant-labs` no contiene los pesos originales, sino una conversión cuantizada al formato `.antk` del Desert Ant SDK, orientada a ejecución local en macOS, Linux y Windows sobre Apple Silicon (Metal), GPUs NVIDIA (CUDA), Vulkan y CPU.

El modelo acepta texto e imágenes como entrada (pipeline `image-text-to-text`) y está diseñado para tareas de programación compleja, redacción, razonamiento multi-paso y preguntas sobre imágenes en equipos de escritorio con 32 GB de memoria o más. La relevancia inmediata de esta conversión radica en que incluye decodificación especulativa nativa mediante MTP (multi-token prediction) embebido, un codificador de visión Q8 incluido en los propios pesos y dos ediciones cuantizadas (Silver sub-4-bit de 24,72 GB y Standard 4-bit MXFP4/NL4 de 27,89 GB) que permiten ejecutar un modelo de 35B en un Mac mini de 32 GB a 105 tokens/s.

El estado de la publicación es Beta, la licencia es Apache-2.0 y las descargas registradas en el momento de la consulta son 19.746, con 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, 40 capas, con MTP nativo embebido y codificador de vision Q8 |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Desert Ant Silver (sub-4-bit: expertos MoE enrutados a 3-bit NL3 en `gate_up` y 4-bit NL4 en `down_proj`, capas densas a 4-bit, embeddings a 8-bit); Standard 4-bit (MXFP4/NL4); codificador de vision Q8 en ambas |
| Idiomas soportados | Ingles (etiqueta `en`; no se detallan otros idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (Desert Ant SDK); tokenizer en `tokenizer.json` |
| Tamano de pesos | 24,72 GB (Silver) / 27,89 GB (Standard 4-bit); repo total 273,5 GB |
| Plataformas | macOS, Linux, Windows (Metal, CUDA, Vulkan, CPU) |
| Edicion | Beta, anclada a v0.2.4 |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 40 capas, 35.000 millones de parámetros totales y 3.000 millones activos por token. El repositorio de Desert Ant Labs solo contiene la conversión de pesos al formato `.antk`; no se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) del modelo base, por lo que deben consultarse en la model card de Qwen/Qwen4-35B-A3B.

La innovación aplicada en esta conversión es doble. Por un lado, la cuantización mixta por tipo de capa: los expertos enrutados usan 3-bit en las proyecciones up (`gate_up`) y 4-bit en las down (`down_proj`), mientras que las capas densas se mantienen en 4-bit y los embeddings en 8-bit, lo que permite bajar de 35B a 24,72 GB sin cuantizar homogéneamente todo. Por otro, el repositorio embebe el MTP nativo del modelo, que actúa como borrador para decodificación especulativa: según las mediciones del autor, sin drafting el modelo decodifica a 494 tokens/s en una RTX 5090, frente a 688 tokens/s con el drafting por defecto del SDK. El codificador de visión Q8 (484 MB) va incrustado en ambos ficheros y se carga de forma perezosa en el primer uso de imagen en Metal y Vulkan.

## Capacidades

- Generación de texto conversacional multi-turno mediante sesiones del SDK (`llm.session()`).
- Razonamiento multi-paso y modo de pensamiento (*thinking mode*), según la guía del SDK.
- Entrada de imágenes junto a texto (image-text-to-text) en Apple Silicon, CUDA, Vulkan y CPU.
- Programación: el autor indica el modelo para "complex coding", sin benchmarks públicos en la información disponible.
- Redacción de texto y respuestas a preguntas sobre imágenes.
- Cuantización integrada con decodificación especulativa MTP para acelerar la inferencia.
- Soporte de streaming de tokens en la API Swift (`llm.stream(...)`).
- Capacidad multiidioma: solo se etiqueta inglés (`en`); no se detalla soporte de otros idiomas en la información disponible.
- No se menciona soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- **Chat local en escritorio con Mac de 32 GB**: `LLM.load(.qwen4_35B_A3B)` en un Mac mini M6 ejecuta el modelo a 105 tokens/s (157 tokens/s en un MacBook Pro M4 Max de 36 GB), lo que permite un asistente conversacional interactivo sin conexión a la nube.
- **Asistencia de programación offline**: el modelo está orientado por el autor a programación compleja y puede integrarse en un editor o CLI local vía `da run qwen4-35b-a3b`, evitando el envío de código a servicios externos.
- **Análisis de imágenes en local**: con el codificador Q8 embebido se pueden hacer preguntas sobre capturas o documentos escaneados; el primer token en una imagen de 1 MP tarda 4,18 s en RTX 5090 y 10,5 s en un Mac Studio M3 Ultra (23,2 s en MacBook Pro M1 Max según la tabla truncada).
- **Procesamiento por lotes en estación de trabajo**: en una RTX 5090 (32 GB) con CUDA el modelo alcanza 688 tokens/s con drafting, adecuado para generación masiva de resúmenes o pruebas unitarias en pipelines locales.
- **Razonamiento de varios pasos con modo de pensamiento**: tareas como descomposición de problemas matemáticos o depuración de código, activando el thinking mode documentado en la guía `docs/llm.md`.
- **Aplicaciones Swift nativas en macOS**: la API `LLM` del paquete `desert-ant-core` permite incrustar el modelo en apps de escritorio para Mac con Metal, usando imágenes vía `LLMImage`.
- **Despliegue en hardware modesto**: en una GPU AMD Radeon 780M (30 GB) vía Vulkan el modelo funciona a 25,5 tokens/s, suficiente para asistentes de texto de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Sí hay mediciones de velocidad de decodificación del autor (tokens/s, SDK Desert Ant 7.1.0, 256 tokens generados tras cada uno de cuatro prompts, greedy, mediana de 5 ejecuciones):

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 688 | 404 | no disponible |
| Mac Studio M3 Ultra (96 GB) | 204 | 124 | 66,1 |
| MacBook Pro M4 Max (36 GB) | 157 | no disponible | no disponible |
| Mac mini M6 (32 GB) | 105 | 79,0 | no disponible |
| MacBook Pro M1 Max (32 GB) | 84,2 | no disponible | no disponible |
| AMD Radeon 780M (30 GB, Vulkan) | 25,5 | no disponible | no disponible |

Sin decodificación especulativa, Desert Ant decodifica a 494 tokens/s en RTX 5090, 157 tokens/s en Mac Studio M3 Ultra, 121 en MacBook Pro M4 Max, 65,1 en Mac mini M6, 72,9 en MacBook Pro M1 Max y 25,5 en AMD Radeon 780M.

## Requisitos de hardware

- **Memoria**: el autor recomienda equipos con 32 GB de memoria o más; los pesos pesan 24,72 GB (Silver) o 27,89 GB (Standard 4-bit), más la carga de la KV cache y el codificador de visión (484 MB adicionales cargados de forma perezosa).
- **Consumer GPU**: cabe en Mac mini M6 de 32 GB, MacBook Pro M1 Max de 32 GB y M4 Max de 36 GB, así como en una RTX 5090 de 32 GB. No es viable en GPUs de 16 GB o menos con estas ediciones.
- **GPUs recomendadas**: NVIDIA RTX 5090 (32 GB) para máximo rendimiento (688 tokens/s); Mac Studio M3 Ultra de 96 GB (204 tokens/s); GPU AMD vía Vulkan (Radeon 780M a 25,5 tokens/s).
- **Opciones de despliegue**: Desert Ant CLI (`da run qwen4-35b-a3b`, `da bench qwen4-35b-a3b`), SDK Swift (`desert-ant-core` >= 7.1.1), y comparativas del autor con llama.cpp y MLX, que también pueden ejecutar el modelo base.
- **Latencia**: tiempo al primer token de 4,18 s en RTX 5090 para una imagen de 1 MP (0,15 s en seguimiento de texto), 10,5 s en Mac Studio M3 Ultra (0,65 s de seguimiento), 18,4 s en Radeon 780M y 23,2 s en MacBook Pro M1 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Rendimiento en RTX 5090 / Mac Studio M3 Ultra |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B (Desert Ant Silver) | 35B | 3B | no disponible | Apache-2.0 | 688 / 204 tokens/s |
| Qwen4-35B-A3B con llama.cpp | 35B | 3B | no disponible | Apache-2.0 | 404 / 124 tokens/s |
| Qwen4-35B-A3B con MLX | 35B | 3B | no disponible | Apache-2.0 | no disponible / 66,1 tokens/s |

No hay en la información disponible datos de otros modelos de la misma categoría (por ejemplo, otros MoE de 30-40B con 3B activos) para una comparación de calidad; los únicos datos comparativos son de motores de inferencia sobre el mismo modelo.

## Limitaciones y advertencias

- **Estado beta**: el repositorio se etiqueta como Beta y anclado a la versión v0.2.4 del SDK; pueden producirse cambios incompatibles.
- **Idioma**: solo se etiqueta inglés (`en`); no hay información sobre calidad en castellano u otros idiomas.
- **Contexto**: la longitud de contexto no está documentada en la información disponible.
- **Conversión de terceros**: los pesos han sido cuantizados por Desert Ant Labs, no por el equipo Qwen; la cuantización sub-4-bit (3-bit en `gate_up`) puede degradar calidad en tareas sensibles frente a los pesos originales, aunque no hay benchmarks de calidad publicados que lo cuantifiquen.
- **Alucinación y sesgos**: no hay información publicada en la model card sobre evaluación de sesgos o tasas de alucinación del modelo base.
- **Licencia**: Apache-2.0 permite uso comercial, pero la responsabilidad sobre el modelo base y su comportamiento recae en el usuario final.
- **Dependencia del SDK**: aunque hay comparativas con llama.cpp y MLX, las ediciones `.antk` requieren el Desert Ant SDK; no se indica compatibilidad de estos ficheros con otros motores.
- **Memoria**: los 32 GB de RAM recomendados dejan poco margen con la edición Standard (27,89 GB) si se usan contextos largos o imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/qwen4-35b-a3b
- Pesos v0.2.4: https://huggingface.co/desert-ant-labs/qwen4-35b-a3b/tree/v0.2.4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Núcleo del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Guía del LLM del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Instalador macOS/Linux: https://desertant.com/install.sh
- Instalador Windows: https://desertant.com/install.ps1
- Gráfica de velocidad: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/qwen4-35b-a3b/speed-sdk-7.1.0.png
