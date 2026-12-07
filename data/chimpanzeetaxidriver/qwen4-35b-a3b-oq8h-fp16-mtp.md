# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8h-fp16-mtp es una cuantización mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente chimpanzeetaxidriver. Se trata de un checkpoint convertido al formato MLX (Apple Silicon) mediante la herramienta oQ (oMLX v0.8.5), que aplica cuantización de precisión mixta: capas en 8 bits con grupos de 128 y 64, capas en FP16 y FP32, y una tabla de embeddings N-gram en 8 bits con grupo 32. El resultado es un checkpoint de 61,9 GB que mantiene 33.168 millones de parámetros lógicos con un promedio efectivo de 14,940 bits por peso.

El modelo base es un MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos (según la nomenclatura A3B), diseñado para tareas de image-text-to-text. Esta versión incorpora además una cabeza MTP (multi-token prediction) de 0,859B de parámetros, orientada a decodificación especulativa y generación acelerada. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones MLX publicadas para Qwen4 con soporte de visión y MTP, pensada para ejecución local en Macs con memoria unificada. No obstante, el repositorio tiene un volumen de descargas muy bajo (289) y un único like, y depende de código remoto de confianza, lo que exige precaución en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con cabeza MTP; formato MLX |
| Parametros totales | 33.167.571.603 (33,168B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 128, affine 8-bit grupo 64, FP16, FP32, U32, N-gram affine 8-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere Trust Remote Code |

Desglose de almacenamiento por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 11,382B | 36,201 GB / 33,715 GiB |
| Embedding N-gram | 20,480B | 23,041 GB / 21,458 GiB |
| Visión | 0,447B | 1,786 GB / 1,664 GiB |
| Cabeza MTP | 0,859B | 0,912 GB / 0,849 GiB |
| Total | 33,168B | 61,940 GB / 57,686 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a retener la capacidad de representación de un modelo mucho mayor. La variante aquí publicada añade una cabeza MTP (multi-token prediction) de 0,859B parámetros, una técnica que predice varios tokens futuros de forma paralela y se emplea habitualmente para decodificación especulativa, mejorando el throughput sin degradar la calidad de salida.

La cuantización oQ de oMLX v0.8.5 distribuye la precisión de forma no uniforme: el 61,748% de los pesos lógicos (la tabla de embeddings N-gram, 20,480B) se almacena en 8 bits con grupo 32; un 24,280% (8,053B) permanece en U32; un 11,037% se reparte entre 8-bit grupo 128 y 64; y un 2,934% se mantiene en FP16/FP32. El promedio efectivo es de 24,529 bits/peso excluyendo la tabla N-gram, o 14,940 bits/peso para el checkpoint completo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen4.
- Comprensión de imagen y texto (pipeline image-text-to-text), con torre de visión de 0,447B parámetros.
- Decodificación especulativa mediante cabeza MTP para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución nativa en Apple Silicon vía MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 61,9 GB cabe en equipos con 96 GB o más de memoria unificada (M2/M3 Max o Ultra), permitiendo ejecutar un MoE multimodal de 35B sin GPU dedicada.
- Análisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto a instrucciones textuales en flujos de extracción de información.
- Prototipado de asistentes multimodales: útil para validar pipelines de visión-lenguaje antes de migrar a despliegues en servidor con vLLM o TGI.
- Generación acelerada con MTP: la cabeza de predicción multi-token permite experimentar con decodificación especulativa en entornos MLX para reducir latencia en respuestas largas.
- Investigación sobre cuantización mixta: el checkpoint sirve como referencia para estudiar el impacto de distintas precisiones (8-bit, FP16, FP32) en la calidad de un MoE.
- Evaluación comparativa de formatos: permite contrastar el rendimiento de MLX frente a GGUF o safetensors estándar en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 61,9 GB en disco; para inferencia se necesita memoria unificada suficiente para cargar los pesos más el contexto y activaciones, en torno a 70-80 GB como mínimo.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 128 GB). No es compatible con CUDA de forma nativa al estar en formato MLX.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer convencionales; requiere hardware Apple de gama alta.
- Opciones de despliegue: MLX (librería mlx), con Trust Remote Code activado obligatoriamente para tokenizer y chat template. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-fp16-mtp | 33,168B (3B activos) | no disponible | Apache 2.0 | MLX safetensors | Hugging Face, 289 descargas |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache 2.0 | safetensors | Hugging Face oficial |
| Otras cuantizaciones MLX de Qwen4 | no disponible | no disponible | Apache 2.0 | MLX | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan código Python incluido en el repositorio, lo que supone un riesgo de seguridad si no se audita previamente.
- Cuantización agresiva en la tabla N-gram (8 bits, grupo 32) y presencia de pesos en U32 sin documentar su función exacta; puede haber degradación sutil respecto al modelo base.
- El autor es un particular (chimpanzeetaxidriver), no el equipo oficial de Qwen; no hay garantías de mantenimiento ni de validación exhaustiva.
- Volumen de descargas y likes muy bajo (289 descargas, 1 like), lo que reduce la señal de calidad comunitaria.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta cuantización.
- Compatibilidad limitada a Apple Silicon; no apto para despliegues en CUDA sin conversión adicional.
- Aunque la licencia Apache 2.0 permite uso comercial, la dependencia de código remoto de confianza debe revisarse antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8h-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
