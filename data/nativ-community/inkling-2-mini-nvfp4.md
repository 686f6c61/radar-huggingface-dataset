# nativ-community/Inkling-2-Mini-nvfp4

## Resumen

Inkling-2-Mini-nvfp4 es una conversión al formato MLX del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el colectivo nativ-community para su ejecución en Apple Silicon. El modelo original, desarrollado por Thinking Machines, acepta entradas de texto e imagen y genera texto, y emplea una arquitectura Mixture of Experts (MoE) con un bucle de tres pasadas sobre 24 capas físicas de decodificador. Esta conversión preserva la precisión mixta nativa del modelo fuente: pesos NVFP4 (4 bits, grupo de 16) en las 20 primeras capas MoE y MXFP8 (8 bits, grupo de 32) en las cuatro últimas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 26.388 millones de parámetros totales en hardware de consumo de Apple, algo imposible con los pesos originales en BF16. La conversión no recuantiza: el modelo fuente ya contenía expertos cuantizados, y esta versión solo reorganiza el layout para MLX, manteniendo las consultas FP32 protegidas, el sesgo de routing y las escalas externas. Los pesos suman 19,526 GB en cuatro shards, más 0,636 GB del borrador especulativo DSpark incluido, para un total de 20,162 GB.

La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su uso comercial. No obstante, la model card advierte que las validaciones realizadas son de integridad de conversión y pruebas de humo de inferencia, no benchmarks completos de calidad ni pruebas de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de tres pasadas (Inkling 2 loop) y torre de visión |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, grupo 16) en 20 capas MoE; MXFP8 (8 bits, grupo 32) en 4 capas MoE; BF16/FP32 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con borrador especulativo en mtp.safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 24 capas físicas de decodificador que se ejecutan en 48 visitas mediante un bucle intermedio de tres pasadas. La conversión conserva la precisión mixta del modelo fuente: las 20 primeras capas MoE mantienen expertos en NVFP4 y las cuatro últimas en MXFP8, mientras que el resto de parámetros, incluida la torre de visión, conservan BF16/FP32. Se preservan las consultas FP32, el sesgo de routing y las escalas externas. La configuración de cuantización contiene 60 proyecciones de expertos NVFP4 y 12 MXFP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo fuente incluye un borrador especulativo DSpark empaquetado como mtp.safetensors, que permite decodificación especulativa. La conversión fue validada el 30 de noviembre de 2026: los 1.271 tensores objetivo coinciden exactamente con la fuente tras la sanitización de MLX, con igualdad de forma, dtype y bytes, y la recarga estricta del checkpoint pasó con 48 entradas de caché.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen y generación de texto (image-text-to-text), con torre de visión en BF16/FP32.
- Razonamiento explícito: el modelo puede emitir razonamiento incluso con reasoning_effort="none"; los tokens de mensaje separan el razonamiento de la respuesta final.
- Decodificación especulativa mediante el borrador DSpark incluido.
- Capacidades matemáticas básicas verificadas en las pruebas de humo (17 × 19 = 323).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Audio: no soportado en esta implementación MLX.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imágenes y texto, por lo que puede emplearse para describir capturas, diagramas o fotografías en un flujo local sin conexión, aprovechando los 20,162 GB de pesos que caben en memoria unificada de Apple Silicon de gama alta.
- Razonamiento matemático asistido: con reasoning_effort configurable y verificación de aritmética básica, es adecuado para resolver operaciones paso a paso en entornos educativos o de validación rápida.
- Prototipado de pipelines VLM: al integrarse con MLX-VLM 0.8.1, sirve para desarrollar y depurar aplicaciones de visión-lenguaje en Apple Silicon antes de migrar a un runtime de referencia.
- Generación de texto con decodificación especulativa: el borrador DSpark incluido permite acelerar la generación en escenarios de baja latencia, como autocompletado o respuestas cortas en asistentes.
- Conversación multi-turno con contexto visual: útil para atención al cliente técnica donde el usuario adjunta capturas de pantalla y el modelo debe interpretarlas y responder.
- Investigación en eficiencia de cuantización: al preservar NVFP4 y MXFP8 nativos, sirve como banco de pruebas para estudiar el impacto de la precisión mixta en calidad y velocidad en hardware Apple.
- Evaluación de conversiones MLX: los ficheros conversion.json, validation.json y checksums.json permiten reproducir y auditar la conversión, útil para equipos que validan pipelines de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las pruebas realizadas son de integridad de conversión y de humo de inferencia (aritmética 17 × 19 = 323 e identificación de un círculo rojo en una imagen), no benchmarks completos de calidad ni pruebas de contexto largo. Tampoco se ha establecido paridad numérica completa con el runtime de referencia, ya que MLX-VLM usa activaciones en coma flotante en lugar de la cuantización de activaciones del runtime original.

## Requisitos de hardware

- Pesos totales: 20,162 GB (19,526 GB en cuatro shards más 0,636 GB del borrador DSpark).
- Memoria adicional necesaria para ejecución y cachés; la model card no especifica la cifra exacta.
- Hardware validado: Apple M5 Max con MLX 0.32.4, MLX-VLM 0.8.1 y Transformers 5.16.1.
- Requiere Apple Silicon y un runtime con soporte para Inkling 2 loop.
- No está pensado para GPU NVIDIA; el formato es MLX y no se distribuye en GGUF.
- Opciones de despliegue: MLX-VLM (instalación desde el commit 91b37cd5c5d02282d1101e6d1fcfd199636a912c del repositorio Neywa-Labs/mlx-vlm). Se conserva un wheel parcheado antiguo en runtime/ por compatibilidad.
- Latencia y throughput: no disponibles. La decodificación especulativa con el borrador DSpark está pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-nvfp4 (esta ficha) | 26.388.641.280 | no disponible | Apache 2.0 | safetensors MLX | Hugging Face |
| thinkingmachines/Inkling-2-Mini (fuente) | no disponible | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otros runtimes sin reconversión.
- La entrada de audio no está soportada en esta implementación MLX.
- No se ha establecido paridad numérica completa con el runtime de referencia, porque MLX-VLM usa activaciones en coma flotante en lugar de la cuantización de activaciones del original.
- Las validaciones son de integridad de conversión y pruebas de humo; no hay benchmarks de calidad ni pruebas de contexto largo.
- El modelo puede emitir razonamiento incluso cuando se solicita reasoning_effort="none"; si se eliminan todos los tokens especiales, el razonamiento y la respuesta final se concatenan.
- No se incluye el original en precisión completa en esta release; el modelo fuente ya contenía expertos cuantizados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Aunque la licencia es Apache 2.0, deben respetarse las condiciones del modelo fuente y conservar los ficheros de licencia y la model card upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Inkling-2-Mini-nvfp4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Repositorio MLX-VLM (fork Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
- Ficheros de validación de la conversión: conversion.json, validation.json y checksums.json en el repositorio del modelo.
