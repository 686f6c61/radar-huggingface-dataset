# lzty/Inkling-2-Mini-Basalt-Packs

## Resumen

Inkling 2 Mini es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Thinking Machines Lab, distribuido originalmente bajo licencia Apache 2.0. Este repositorio, publicado por el usuario lzty, no contiene el modelo original sino un conjunto de paquetes de pesos en formato `.basalt` para el motor de inferencia Basalt, derivados del checkpoint oficial `thinkingmachines/Inkling-2-Mini`. Cada paquete es autocontenido: incluye pesos, codificador de visión, tokenizador, plantilla de chat y un modelo drafter para decodificación especulativa.

El interés de esta publicación es fundamentalmente práctico: ofrece variantes cuantizadas (NVFP4, MXFP8, Q8_0, BF16 parcial) del mismo modelo base, con distintas combinaciones de precisión por capas y dos drafters alternativos (DSpark y DFlash 2). Esto permite comparar el impacto de cada esquema de cuantización en el rendimiento real sobre una GPU Radeon AI PRO R9700, algo poco habitual en el ecosistema. El repositorio ocupa 137 GB en total y acumula 3.380 descargas.

La relevancia actual radica en que facilita el despliegue de un MoE de gran tamaño en hardware de gama profesional mediante cuantización agresiva a 4 bits (NVFP4), manteniendo partes críticas en mayor precisión. No obstante, conviene subrayar que se trata de un repositorio de conversión, no del modelo canónico, y que muchos metadatos del modelo original no están disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención, convolución corta y proyector de visión; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | top 8 de 128 expertos enrutados por capa (24 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8, Q8_0, BF16, F32 (por componente); GGUF UD-Q4_K_XL en una variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquetes autocontenidos); una variante derivada de GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 24 capas, cada una con 128 expertos enrutados y selección top-8. Incorpora proyecciones de atención, compuertas (gate), convoluciones cortas y proyecciones de salida, además de un cabezal de salida y embeddings en BF16. Dispone de un codificador de visión (`vision/mmproj`) con torre BF16 y proyector `inkling2v`, lo que indica capacidades multimodales. También incluye mecanismos de control de bucle (`loop controllers`) y una sesgo de posición relativa (`attn_rel_bias`) de dimensiones `[1024, 16]`.

Los paquetes de este repositorio no reentrenan el modelo: son conversiones del checkpoint oficial mediante `tools/convert/convert.py --checkpoint`, salvo una variante construida desde el GGUF de unsloth con `--gguf`. Las diferencias entre paquetes afectan a la precisión de los expertos (NVFP4 o MXFP8 en capas 0-19 y 20-23), el tronco (Q8_0 o BF16) y el drafter (DSpark o DFlash 2). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base.
- Procesamiento de imágenes mediante codificador de visión y proyector integrados en cada paquete.
- Decodificación especulativa con drafter embebido (DSpark o DFlash 2), que acelera la generación en prosa y repetición.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal en una estación de trabajo con GPU profesional: los paquetes NVFP4 reducen el peso a 17,7-20,2 GB, lo que permite cargar el modelo completo en una Radeon AI PRO R9700 o GPU con 24 GB o más, sirviendo texto e imágenes desde un único fichero autocontenido.
- Evaluación comparativa de cuantizaciones: al existir variantes con distintas precisiones por capa (NVFP4 puro, MXFP8 en capas 20-23, Q8_0, tronco BF16), se puede medir el impacto de cada esquema en calidad y velocidad sobre el mismo hardware y los mismos prompts.
- Investigación en decodificación especulativa: los paquetes con DSpark y DFlash 2 permiten comparar ambos drafters en la misma carga de trabajo, útil para estudiar el trade-off entre ventana de borrador y tasa de aceptación en prosa y repetición.
- Servicio de inferencia con motor Basalt: al ser ficheros autocontenidos (pesos, tokenizador, plantilla de chat y drafter), un solo descarga basta para arrancar un endpoint de chat multimodal sin pasos de conversión adicionales.
- Comparación entre motores (Basalt frente a RAD): la variante `UD-Q4_K_XL` procede del GGUF de unsloth y permite ejecutar los mismos pesos en ambos motores para aislar diferencias de implementación.
- Reproducibilidad y auditoría de pesos: el repositorio incluye sumas SHA-256 por fichero, lo que facilita verificar la integridad de los paquetes en pipelines de despliegue automatizado.
- Ajuste fino o destilación sobre el modelo base: aunque estos paquetes son de inferencia, sirven como referencia de precisión para decidir qué capas mantener en BF16 en un futuro reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una medición de prefill sobre una Radeon AI PRO R9700: 8.849 tok/s con los softcaps correctos frente a 6.727 tok/s sin ellos (prompt de 15,4K tokens), lo que ilustra el impacto de los metadatos de runtime en el rendimiento y la corrección numérica.

## Requisitos de hardware

- VRAM estimada: entre 17,7 GB (variante NVFP4 pura) y 20,2 GB (variante con tronco BF16) solo para los pesos; hay que añadir caché KV y overhead del motor.
- GPU recomendadas: Radeon AI PRO R9700 (hardware usado por el autor para las mediciones); en el lado NVIDIA, GPU con 24 GB o más, como RTX 4090, L40S, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM (RTX 3090, RTX 4090) para las variantes más pequeñas, siempre que el motor Basalt soporte el formato y se ajuste la caché KV.
- Opciones de despliegue: motor Basalt (formato nativo); la variante `UD-Q4_K_XL` está pensada para RAD; el GGUF de origen es compatible con llama.cpp y derivados, aunque los `.basalt` no.
- Latencia y throughput: solo se conoce el dato de prefill citado (8.849 tok/s en R9700 con prompt de 15,4K); no hay cifras de decodificación publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini (estos paquetes) | no disponible (MoE, 128 expertos top-8, 24 capas) | no disponible | NVFP4, MXFP8, Q8_0, BF16 | Apache 2.0 | Hugging Face, formato `.basalt` |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | checkpoint original | Apache 2.0 | Hugging Face |
| jesdga/Inkling-2-Mini-Basalt | idéntico | idéntico | NVFP4-MX8 | Apache 2.0 | Hugging Face |
| unsloth Inkling-2-Mini UD-Q4_K_XL (GGUF) | idéntico | idéntico | GGUF Q4_K_XL | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otras familias, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Este repositorio no es el modelo canónico: es una conversión de terceros; para producción conviene partir del checkpoint oficial o verificar la integridad con las sumas SHA-256 incluidas.
- Los paquetes `.basalt` solo funcionan con el motor Basalt; no son directamente utilizables en vLLM, TGI, llama.cpp u Ollama.
- La variante `UD-Q4_K_XL` requiere tres claves de runtime (`inkling2.expert_gate_softcap` 4.0, `inkling2.expert_up_softcap` 25.0, `inkling2.image_token_id` 200054); sin ellas el motor ejecuta una ruta MoE sin límite, produce respuestas numéricamente incorrectas y baja el prefill de 8.849 a 6.727 tok/s, sin que el fallo sea evidente en la salida.
- La cuantización NVFP4 en los expertos puede degradar la calidad frente al checkpoint original; no se han publicado evaluaciones de calidad por variante.
- El sesgo de posición relativa (`attn_rel_bias`) debe transponerse de `[16, 1024]` a `[1024, 16]` al convertir desde GGUF; hacerlo mal genera texto fluido pero incorrecto.
- No hay información sobre sesgos, tasas de alucinación, cobertura idiomática ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El autor solo ha medido en una Radeon AI PRO R9700; el rendimiento en otras GPU no está verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lzty/Inkling-2-Mini-Basalt-Packs
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete oficial de referencia: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Drafter DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
