# Eyesix/gpt-oss-20b-eoc-GGUF

## Resumen

`Eyesix/gpt-oss-20b-eoc-GGUF` es una cuantizacion en formato GGUF del modelo `openai/gpt-oss-20b`, publicada por el usuario Eyesix dentro de la serie EoC. El objetivo declarado de esta serie es reducir el peso en memoria de modelos abiertos relativamente capaces para que resulten practicos en hardware de consumo, en concreto sistemas con 16 GB de memoria unificada, manteniendo el rendimiento funcional del modelo original.

Se distribuye en un unico archivo `gpt-oss-20b-eoc.gguf` de 8,70 GB (8.697,1 MB), lo que equivale a 3,327 bits por peso (bpw) y una reduccion del 79,2 % frente a una representacion de 16 bits. El modelo conserva los 20.914.757.184 parametros del modelo base y mantiene la licencia Apache-2.0 del original.

El paquete es relevante porque permite ejecutar un modelo de cerca de 21 000 millones de parametros con llama.cpp u Ollama en equipos que, con cuantizaciones de mayor precision o con los pesos MXFP4 originales, probablemente no lo soportarian. Es un derivado de cuantizacion, no un entrenamiento nuevo: su calidad depende directamente del modelo base y del procedimiento de cuantizacion aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion del derivado (heredada de `openai/gpt-oss-20b`) |
| Parametros totales | 20.914.757.184 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion del derivado |
| Tipos de cuantizacion | GGUF con asignacion mixta personalizada; 3,327 bits por peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `gpt-oss-20b-eoc.gguf`, 8,70 GB) |

## Arquitectura y entrenamiento

Este repositorio no aplica entrenamiento: es una cuantizacion del modelo `openai/gpt-oss-20b` de OpenAI. El autor parte de los pesos oficiales MXFP4 del modelo base, obtenidos a traves del repositorio `ggml-org/gpt-oss-20b-GGUF`, y los reprocesa con la version upstream de llama.cpp aplicando una asignacion mixta de precision y una cuantizacion calibrada para reducir el tamano total hasta 3,327 bpw.

La arquitectura concreta del modelo base (tipo de capas, atencion, numero de capas, dimensiones, datos de entrenamiento, uso de RLHF o DPO) no se detalla en la informacion disponible de este derivado; habria que consultar la model card de `openai/gpt-oss-20b`. La cuantizacion produce un modelo para inferencia en texto generativo conversacional, con soporte declarado para llama.cpp y Ollama.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline declarado: text-generation, tag `conversational`).
- Ejecucion local en llama.cpp y Ollama, con soporte de offload completo a GPU (`-ngl 99`) y Flash Attention (`-fa on`).
- Compatibilidad declarada con endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- Capacidades especificas del modelo base (razonamiento, codigo, matematicas, uso de herramientas, agentes, multilingue): no disponibles en la informacion proporcionada para este derivado.
- Tamano reducido (8,70 GB) orientado a equipos de consumo con 16 GB de memoria unificada.

## Casos de uso

- Asistente conversacional local en portatiles con 16 GB de memoria unificada: al ocupar 8,70 GB, deja margen para el sistema operativo y otros procesos, a diferencia de cuantizaciones de mayor precision.
- Prototipado de aplicaciones de texto generativo en estaciones de desarrollador sin GPU dedicada, usando llama.cpp con offload parcial o total.
- Despliegue rapido mediante Ollama (`ollama run hf.co/Eyesix/gpt-oss-20b-eoc-GGUF`), util para demos y pruebas de integracion en entornos personales.
- Evaluacion comparativa de calidad frente a otras cuantizaciones del mismo modelo base: sirve como punto de referencia para medir el impacto de bajar a 3,327 bpw.
- Integracion en entornos con memoria VRAM limitada (8-12 GB) donde una cuantizacion de 16 bits o incluso de 8 bits no entra completa en GPU.
- Experimentacion en investigacion sobre cuantizacion mixta y calibracion, ya que el autor documenta el esquema de asignacion de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8,7-9,5 GB para los pesos; con contexto y cache KV activa, prever aproximadamente 10-12 GB para ejecucion en GPU con offload completo.
- Cabe en GPU de consumo: RTX 4090 (24 GB) con holgura; RTX 3090/4080 (16-24 GB); tarjetas de 12 GB pueden ejecutar con offload parcial o contexto reducido.
- Equipos con memoria unificada de 16 GB (Apple Silicon, APUs) por diseno de la serie EoC.
- GPU de centro de datos: A100 (40/80 GB), H100 (80 GB) y L40S son suficientes con contexto amplio, aunque el modelo es pequeno para estas tarjetas.
- Opciones de despliegue: llama.cpp (`llama-cli -m gpt-oss-20b-eoc.gguf -ngl 99 -fa on`), Ollama, y cualquier runtime compatible con GGUF (por ejemplo llama-cpp-python o servidores basados en GGUF). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|
| Eyesix/gpt-oss-20b-eoc-GGUF | ~20,9 B | GGUF, 8,70 GB (3,327 bpw) | no disponible | Apache-2.0 | Derivado cuantizado de gpt-oss-20b, orientado a 16 GB |
| openai/gpt-oss-20b | ~20,9 B | original (MXFP4) | no disponible en esta informacion | Apache-2.0 | Modelo base oficial; mayor huella de memoria |
| ggml-org/gpt-oss-20b-GGUF | ~20,9 B | GGUF | no disponible en esta informacion | Apache-2.0 | Cuantizaciones de referencia del modelo base |
| Eyesix/gpt-oss-20b-eoc-min-GGUF | ~20,9 B | GGUF | no disponible | Apache-2.0 | Variante mas comprimida de la misma serie EoC |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al cuantizarse a 3,327 bpw, es esperable cierta perdida de calidad frente al modelo base y frente a cuantizaciones de 4-8 bits; no hay evaluaciones publicadas que cuantifiquen esta degradacion.
- Modelo muy reciente (creado el 31 de diciembre de 2026) y sin descargas registradas; no existe validacion de la comunidad.
- El autor de la cuantizacion es un usuario individual, no OpenAI ni el proyecto ggml; conviene verificar la integridad del archivo antes de usarlo en produccion.
- El aviso de la model card destaca que el objetivo es "mantener capacidad cotidiana", lo que implica renuncias frente a cargas de trabajo exigentes.
- No se documentan idiomas soportados, contexto ni capacidades especificas (tool calling, agentes) en esta ficha; hay que remitirse al modelo base para conocerlas.
- Licencia Apache-2.0: permite uso comercial y redistribucion con atribucion y aviso de cambios; aun asi, revisar la licencia del modelo base.
- Riesgo de alucinacion y sesgos: inherentes al modelo base; no hay evaluaciones especificas para este derivado.
- No se documenta soporte de prompt template ni de las etiquetas think del modelo base en la model card de este derivado.

## Enlaces

- Repositorio Hugging Face del derivado: https://huggingface.co/Eyesix/gpt-oss-20b-eoc-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Cuantizaciones de referencia del modelo base: https://huggingface.co/ggml-org/gpt-oss-20b-GGUF
- Variante companion de la serie: https://huggingface.co/Eyesix/gpt-oss-20b-eoc-min-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
