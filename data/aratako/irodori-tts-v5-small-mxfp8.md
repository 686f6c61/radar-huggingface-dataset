# Aratako/Irodori-TTS-v5-Small-MXFP8

## Resumen

Irodori-TTS-v5-Small-MXFP8 es la variante cuantizada en MXFP8 de Irodori-TTS-v5-Small, un sistema de sintesis de voz (text-to-speech) en japones desarrollado por Aratako. El paquete incluye tanto el modelo TTS como su codec de audio a 48 kHz (Semantic-DACVAE-Japanese-32dim, con encoder y decoder empaquetados), de modo que el repositorio es autocontenido para inferencia.

La cuantizacion MXFP8 (bloques de 32 valores con una escala compartida) reduce el checkpoint TTS de 4.528 MiB en FP32 a 1.260 MiB, un 72% menos, y esta calibrada para GPUs NVIDIA Blackwell (RTX y RTX PRO de arquitectura SM12x, como la RTX 5090). El modelo base tiene 1.223.156.817 parametros y soporta clonacion de voz a partir de audio de referencia, diseno de voz mediante caption, captions de estilo, etiquetas inline y continuacion de voz existente.

Su relevancia actual es practica: permite ejecutar un TTS japones de alta calidad en tarjetas Blackwell de consumo con requisitos de memoria notablemente reducidos, siempre que se disponga de kernels Triton/CuTe DSL compatibles con SM12x. La licencia es MIT, aunque el autor impone restricciones eticas adicionales sobre clonacion de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS generativo con codec de audio Neural DACVAE; detalles de arquitectura en la model card del modelo base) |
| Parametros totales | 1.223.156.817 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (weights y activaciones en capas soportadas; algunas operaciones mantienen mayor precision) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT (con restricciones eticas adicionales del modelo base) |
| Formato de pesos | safetensors (model.safetensors 1.260 MiB; codec.safetensors 154 MiB; tokenizer 6,4 MiB) |
| Frecuencia de audio | 48 kHz |
| Pipeline | text-to-speech |
| Hardware objetivo | NVIDIA Blackwell SM12x (RTX / RTX PRO), probado en RTX 5090 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo TTS (tipo de transformer, mecanismo de atencion, datos de entrenamiento o uso de RLHF/DPO); esos datos corresponden a la model card del modelo base Aratako/Irodori-TTS-v5-Small y al paper arXiv:2612.20156. Lo que si se especifica es que el modelo se acompania de un codec de audio de 48 kHz, Semantic-DACVAE-Japanese-32dim, con encoder y decoder empaquetados, y que el repositorio incluye un tokenizer de texto y captions.

La innovacion tecnica de esta release concreta es la cuantizacion MXFP8: cada bloque de 32 valores comparte una escala, y los kernels de inferencia aplican este formato tanto a pesos como a activaciones en las capas soportadas, mientras que determinadas operaciones conservan mayor precision para preservar la calidad del audio. El checkpoint ya viene calibrado. La inferencia requiere GPU SM12x y Triton; en Linux con CUDA 12.8 se puede usar `scaled_mm` de PyTorch para las proyecciones sin CuTe DSL, y la configuracion probada en RTX 5090 usa CUDA 13.2 con CuTe DSL (nvidia-cutlass-dsl 4.9.0). Se recomienda mantener las CUDA graphs y el cache K/V de contexto activados (valores por defecto).

## Capacidades

- Sintesis de voz en japones a partir de texto.
- Clonacion de voz a partir de audio de referencia.
- Diseno de voz mediante Voice caption (descripcion textual de la voz).
- Control de estilo mediante Style captions, por ejemplo `[calm, measured narration]`.
- Etiquetas inline dentro del texto de entrada.
- Continuacion de voz existente (extension de un audio previo).
- Generacion por lotes de varios clips, con consumo de VRAM dependiente de duracion y numero de clips simultaneos.
- Codec de audio de 48 kHz utilizable de forma independiente del modelo TTS.
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento multi-paso; es un modelo especializado exclusivamente en TTS.
- Uso de adaptadores LoRA: la model card indica que para aplicar un LoRA hay que cargar el checkpoint TTS original (el codec MXFP8 puede reutilizarse).

## Casos de uso

- Narracion y audiolibros en japones: el modelo genera voz a 48 kHz con control de estilo mediante captions (`[calm, measured narration]`), adecuado para contenido editorial largo producido por lotes.
- Doblaje y localizacion de videojuegos: la clonacion de voz a partir de audio de referencia permite mantener consistencia de personaje, y las etiquetas inline permiten ajustar la prosodia dentro de una misma linea.
- Asistentes de voz y agentes conversacionales en japones: la capacidad de continuar voz existente facilita la concatenacion de respuestas manteniendo coherencia tonal entre turnos.
- Prototipado rapido de personajes con diseno de voz: un Voice caption permite generar voces nuevas sin disponer de audio de referencia, util en demos y pruebas de concepto.
- Accesibilidad y lectura de contenido: conversion de articulos, documentacion o notificaciones a audio japones ejecutandose localmente en una RTX Blackwell, sin depender de APIs en la nube.
- Investigacion en TTS y cuantizacion: el repositorio incluye guia de calibracion MXFP8 para preparar pesos de otros checkpoints, lo que lo convierte en una referencia practica para estudiar cuantizacion de modelos de audio en SM12x.
- Generacion de material educativo y podcasts sinteticos: la salida a 48 kHz y el control de estilo permiten producir clips con calidad suficiente para publicacion directa o post-procesado ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante cuantizada. La model card indica que los benchmarks del modelo base (incluidos en la model card de Aratako/Irodori-TTS-v5-Small) cubren el modelo original, no la version MXFP8. Tampoco se informan mediciones de latencia o throughput en la informacion proporcionada.

## Requisitos de hardware

- GPU obligatoria de arquitectura NVIDIA Blackwell SM12x (RTX y RTX PRO); probado en GeForce RTX 5090. No hay soporte documentado para arquitecturas anteriores en esta variante.
- Los pesos MXFP8 deben permanecer en GPU: el modo de bajo consumo de VRAM no esta disponible.
- Tamanos de repositorio: 1,5 GB totales (model.safetensors 1.260 MiB, codec.safetensors 154 MiB, tokenizer 6,4 MiB); el consumo real de VRAM depende de la duracion y del numero de clips generados en paralelo.
- Entorno probado: CUDA 13.2 con CuTe DSL (`nvidia-cutlass-dsl[cu13]==4.9.0`, `apache-tvm-ffi`) y Triton; alternativa en Linux con CUDA 12.8 usando `scaled_mm` de PyTorch.
- Despliegue: aplicacion Gradio incluida (`gradio_app.py`) y CLI (`infer.py`) del repositorio GitHub; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Para otras arquitecturas de GPU, la model card remite al modelo base o a las variantes cuantizadas con torchao (Aratako/Irodori-TTS-v5-Small-Quantized).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-MXFP8 | 1.223.156.817 | no disponible | MIT | Hugging Face, repo propio | Solo SM12x; checkpoint TTS 1.260 MiB |
| Irodori-TTS-v5-Small (FP32) | no disponible | no disponible | MIT | Hugging Face | Checkpoint TTS 4.528 MiB; compatible con LoRA y otras GPU |
| Irodori-TTS-v5-Small-Quantized (torchao) | no disponible | no disponible | no disponible | Hugging Face | Alternativa para arquitecturas no Blackwell |

No se dispone en la informacion proporcionada de datos de otros sistemas TTS comparables (parametros, contexto o rendimiento) para ampliar la tabla.

## Limitaciones y advertencias

- Cobertura linguistica limitada al japones; no se declara soporte de otros idiomas.
- Dependencia estricta de GPU SM12x (Blackwell): no funciona en Ampere, Ada u otras arquitecturas sin recurrir al modelo base o a las variantes torchao.
- El modo de bajo consumo de VRAM no esta disponible porque los pesos MXFP8 deben residir en GPU.
- No se pueden aplicar adaptadores LoRA sobre este checkpoint; hay que cargar el checkpoint TTS original.
- Riesgo de alucinacion y artefactos en la sintesis: no se publican benchmarks de esta variante cuantizada que permitan cuantificar la perdida de calidad frente al modelo FP32.
- La cuantizacion mantiene mayor precision solo en algunas operaciones; la fidelidad final depende de la calibracion y del codec.
- Restricciones eticas del modelo base: obtener consentimiento explicito antes de clonar o suplantar voces, no usar voz sintetica para enganar o difundir desinformacion, y tener en cuenta que una voz generada solo desde texto o captions puede parecerse por casualidad a una persona real.
- Responsabilidad legal del usuario: el desarrollador no asume responsabilidad por uso indebido.
- El repositorio no registra descargas ni valoraciones en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MXFP8
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Variantes cuantizadas torchao: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-Quantized
- Codec: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Paper: https://arxiv.org/abs/2612.20156
- Repositorio de codigo: https://github.com/Aratako/Irodori-TTS
- Guia de inferencia: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- Guia de calibracion MXFP8: https://github.com/Aratako/Irodori-TTS/blob/main/irodori_tts/quantization/mx/README.md
- Pull request de implementacion MXFP8: https://github.com/Aratako/Irodori-TTS/pull/83
- Licencia MIT: https://choosealicense.com/licenses/mit/
- Restricciones eticas del modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small#ethical-restrictions
