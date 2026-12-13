# KanakMalpani/sys1-qwen35-9b-3way

## Resumen

sys1-qwen35-9b-3way es un ajuste fino (fine-tune) del modelo Qwen3.5-9B desarrollado por KanakMalpani como participacion en la System One Extraction Challenge, un certamen organizado por Lossfunk, Interfaze, Modal y Google DeepMind en Bengaluru el 13 de diciembre de 2026. El modelo esta especializado en extraccion estructurada de informacion y generacion de JSON, tareas que requieren transformar entradas no estructuradas (texto, imagenes, audio) en salidas con esquema fijo y validable.

Tecnicamente se trata de un transformer decoder-only de la familia Qwen3.5, con 8.953.803.264 parametros (justo por debajo del limite de 9B impuesto por el certamen), pesos en bf16 y una longitud maxima de 262.144 posiciones de contexto. La receta de entrenamiento es un model soup de tres componentes ponderado al 40/40/20: Prarabdha, p9b_arith_v3_replay y p9b_rft_v2_pidora.

Su relevancia practica radica en el contexto del reto: obtener el maximo rendimiento en extraccion estructurada multimodal con restricciones estrictas de tamano y latencia. El modelo reporta 0,7475 en el conjunto holdout25 y 0,8391 en synthval300, con un tiempo end-to-end de 1,07 segundos, lo que lo situa como una opcion orientada a pipelines de extraccion en produccion mas que a conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only, text-only) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo de transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3_5ForCausalLM, un transformer decoder-only de tipo denso (no MoE) con 8,95 mil millones de parametros en precision bf16 y soporte de hasta 262.144 posiciones de contexto. La variante es text-only segun la model card, aunque el sistema de evaluacion del reto incluye tareas de imagen y audio, lo que sugiere que la extraccion multimodal se resuelve en el pipeline externo (preprocesado a texto) y no dentro del modelo.

El entrenamiento sigue una receta de model soup con tres componentes ponderados: 40% Prarabdha, 40% p9b_arith_v3_replay y 20% p9b_rft_v2_pidora, identificada como la submission #4. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO mas alla de la posible presencia de datos de rejection fine-tuning (rft) en uno de los componentes. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativa.

## Capacidades

- Extraccion estructurada de informacion: generacion de JSON conforme a esquemas predefinidos a partir de entradas de texto.
- Generacion de texto condicionada a tareas de extraccion, con salida validable.
- Procesamiento de contexto largo: hasta 262.144 posiciones, adecuado para documentos extensos.
- Razonamiento aritmetico basico, inferido del componente de entrenamiento p9b_arith_v3_replay.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en el modelo; la evaluacion del reto incluye imagen y audio, pero el modelo se declara text-only.

## Casos de uso

- Extraccion de campos en facturas y albaranes: el modelo recibe el texto OCR de un documento y devuelve un JSON con importes, fechas y proveedores, aprovechando su especializacion en structured extraction y su contexto de 262.144 tokens para documentos largos.
- Normalizacion de datos de formularios: conversion de respuestas libres de usuarios en registros estructurados con esquema fijo, util en backends que necesitan validacion estricta antes de persistir en base de datos.
- Procesamiento de curriculums: extraccion de experiencia, formacion y habilidades a partir de texto libre, con salida JSON lista para indexar en un ATS.
- Enriquecimiento de tickets de soporte: transformar descripciones de incidencias en campos categorizados (producto, severidad, pasos de reproduccion) para enrutado automatico.
- Extraccion de entidades en contratos: identificacion de partes, fechas de vigencia y clausulas a partir de textos legales largos, beneficiandose de la ventana de contexto extendida.
- Generacion de datasets sinteticos etiquetados: uso del modelo para producir pares entrada-JSON que alimenten pipelines de entrenamiento o validacion de otros extractores.
- Preprocesado en pipelines RAG: conversion de fragmentos recuperados en estructuras intermedias antes de la sintesis final, reduciendo errores de formato en la respuesta al usuario.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre los conjuntos de validacion del reto, con pesos en crudo y el scorer SOB:

| Conjunto | Puntuacion | Texto | Imagen | Audio | E2E |
|---|---|---|---|---|---|
| holdout25 | 0,7475 | 0,923 | 0,734 | 0,482 | 1,07 s |
| synthval300 | 0,8391 | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contextos moderados.
- En cuantizacion de 8 bits: alrededor de 9-10 GB de pesos; en 4 bits: alrededor de 5-6 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para contextos largos y throughput alto; RTX 4090 (24 GB) viable en bf16 con contextos moderados o en cuantizacion para contextos mayores.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: el unico dato disponible es un tiempo end-to-end de 1,07 s en la evaluacion del reto; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-qwen35-9b-3way | ~8,95B | 262.144 | Extraccion estructurada / JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | 262.144 | Proposito general | no disponible | Hugging Face |
| Alternativas de extraccion estructurada de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite identificar con rigor otros modelos comparables de la misma categoria; solo se confirma el modelo base Qwen3.5-9B, del que este fine-tune hereda arquitectura y contexto.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en tareas de audio (0,482) frente a texto (0,923) e imagen (0,734) en holdout25, lo que desaconseja su uso directo en extraccion sobre audio sin un pipeline de transcripcion previo.
- Modelo declarado text-only: no procesa imagenes ni audio de forma nativa; las puntuaciones multimodales del reto dependen del sistema de evaluacion, no de capacidades internas del modelo.
- Riesgo de alucinacion en campos no presentes en la entrada: al estar entrenado para producir JSON, puede rellenar campos ausentes con valores plausibles en lugar de indicar null o error.
- Idiomas soportados no documentados; no hay garantia de calidad fuera del ingles o de los idiomas presentes en los datos de entrenamiento, que tampoco se detallan.
- Sin descargas ni likes en el momento de la consulta y creado el 13 de diciembre de 2026: se trata de un artefacto de competicion sin validacion independiente ni mantenimiento conocido.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- No se documentan cuantizaciones oficiales ni formatos GGUF, lo que limita el despliegue en entornos de bajo consumo sin trabajo adicional de conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KanakMalpani/sys1-qwen35-9b-3way
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- System One Extraction Challenge (Lossfunk, Interfaze, Modal, Google DeepMind): no disponible enlace directo en la informacion proporcionada.
