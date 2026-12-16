# Jeandl/Cathy-AMDEC-12B-v2

## Resumen

Cathy-AMDEC-12B-v2 es un modelo de lenguaje de 12.247.782.400 parametros publicado por el usuario Jeandl en Hugging Face, obtenido mediante ajuste fino (fine-tuning) del modelo base mistralai/Mistral-Nemo-Instruct-2407. Su nombre y sus etiquetas (amdec, fmeca) indican que esta especializado en analisis de modos de fallo, efectos y criticidad (AMDEC, del frances "Analyse des Modes de Defaillance, de leurs Effets et de leur Criticite") y en FMECA (Failure Mode, Effects and Criticality Analysis), metodologias de ingenieria de fiabilidad.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 24,5 GB, y esta orientado a generacion de texto conversacional en frances (idioma declarado en la model card). Su relevancia radica en ser un ajuste de dominio muy especifico sobre un modelo instructivo moderno de 12B, lo que permite abordar tareas de analisis de riesgos y fiabilidad con un modelo abierto y desplegable en infraestructura propia. El modelo cuenta con 94 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-Nemo-Instruct-2407 soporta hasta 128.000 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | frances (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Mistral-Nemo-Instruct-2407, un transformer decoder-only de 12.247.782.400 parametros. No se dispone de informacion en la model card sobre el proceso de ajuste fino: no se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT supervisado. Tampoco se documentan innovaciones tecnicas especificas del ajuste.

Las etiquetas del repositorio (amdec, fmeca, mistral-nemo) y el nombre del modelo sugieren que el ajuste se realizo sobre datos de dominio de analisis de fallos y criticidad, pero se trata de una inferencia a partir de los metadatos, no de un dato confirmado por el autor. No hay informacion sobre el regimen de entrenamiento, hiperparametros ni evaluacion intermedia.

## Capacidades

- Generacion de texto conversacional en frances, orientada a tareas de analisis de modos de fallo y criticidad (AMDEC/FMECA) segun las etiquetas del repositorio.
- Hereda las capacidades generales del modelo base Mistral-Nemo-Instruct-2407 (razonamiento, codigo, matematicas, instrucciones), aunque no hay evaluacion publicada que confirme su preservacion tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara frances; el modelo base es multilingue, pero no se confirma para este ajuste.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Analisis AMDEC/FMECA asistido: el modelo puede generar borradores de tablas de modos de fallo, efectos, causas, criticidad y acciones correctoras a partir de la descripcion de un sistema o proceso, aprovechando su ajuste de dominio.
- Documentacion de ingenieria de fiabilidad en frances: redaccion de informes y fichas de analisis de riesgos para equipos industriales, con terminologia especifica del sector.
- Asistencia en revision de planes de mantenimiento: el modelo puede proponer modos de fallo candidatos y preguntas de verificacion para que un ingeniero los valide.
- Formacion interna: generacion de ejercicios y explicaciones sobre metodologia AMDEC para personal tecnico, en frances.
- Apoyo a la cumplimentacion de formularios de criticidad: el modelo puede estructurar respuestas a partir de datos de entrada en texto libre.
- Prototipado de asistentes conversacionales de dominio: integracion via transformers o text-generation-inference para pruebas internas de un asistente de fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 24-25 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 32 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 12-13 GB; en 4 bits: aproximadamente 7-8 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado; GPUs consumer de 16 GB o menos requeririan cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en fp16 con contexto limitado, o en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (la model card incluye la etiqueta text-generation-inference y endpoints_compatible); no se publican versiones GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cathy-AMDEC-12B-v2 | 12,25B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (94 descargas) |
| mistralai/Mistral-Nemo-Instruct-2407 | 12,25B | 128.000 tokens | benchmarks publicados por Mistral | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32.000 tokens | benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct | 14,7B | 128.000 tokens | benchmarks publicados | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano y licencia similares; no se dispone de benchmarks del modelo ajustado que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluacion de sesgos publicada.
- Riesgo de alucinacion: no cuantificado; en tareas de analisis de fallos, cualquier salida debe ser revisada por un ingeniero cualificado antes de su uso.
- Limitaciones de contexto o idioma: solo se declara frances; no se confirma la longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Mistral-Nemo-Instruct-2407.
- Caveats para produccion: el modelo tiene 94 descargas y 0 likes, sin benchmarks ni evaluacion independiente; no se publican versiones cuantizadas ni documentacion del proceso de entrenamiento; el autor no detalla el dataset, lo que impide evaluar riesgos de contaminacion o sesgo de dominio.
- Al ser un ajuste de dominio muy especifico, es probable que degrade capacidades generales del modelo base; no hay datos que lo confirmen o desmientan.

## Enlaces

- Hugging Face: https://huggingface.co/Jeandl/Cathy-AMDEC-12B-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
