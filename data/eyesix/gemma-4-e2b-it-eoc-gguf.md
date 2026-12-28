# Eyesix/gemma-4-E2B-it-eoc-GGUF

## Resumen

`Eyesix/gemma-4-E2B-it-eoc-GGUF` es una cuantizacion GGUF del modelo instructivo `google/gemma-4-E2B-it`, publicada por el usuario Eyesix bajo la serie "EoC". Su objetivo declarado es reducir el huella de memoria del modelo base hasta un unico fichero de 1,88 GB, de modo que pueda ejecutarse en hardware de consumo cotidiano, como un sistema con 16 GB de memoria unificada, manteniendo las capacidades basicas del modelo original.

El repositorio contiene un unico archivo, `gemma-4-E2B-it-eoc.gguf`, orientado a `llama.cpp` y Ollama, con soporte explicito para `llama-cli` con offload completo a GPU (`-ngl 99`) y atencion Flash (`-fa on`). Los metadatos del Hub indican 4.628.569.635 parametros de pesos completos y un tamano de repositorio de 1,9 GB.

Es relevante porque demuestra una via practica de despliegue local de un modelo de la familia Gemma 4 en equipos sin GPU dedicada de gran VRAM, a costa de comprimir pesos. No obstante, la ficha del repositorio es muy escasa: no documenta el metodo de cuantizacion, la configuracion de contexto ni resultados de evaluacion, por lo que muchos datos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `google/gemma-4-E2B-it`; no se detalla en la model card) |
| Parametros totales | 4.628.569.635 (metadatos del Hub sobre pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el fichero es GGUF de 1,88 GB; no se especifica el esquema ni los bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (metadatos del Hub); la model card remite a la Gemma 4 License de Google |
| Formato de pesos | GGUF (`gemma-4-E2B-it-eoc.gguf`, 1,88 GB) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo. El repositorio es una redistribucion cuantizada en GGUF del modelo instructivo `google/gemma-4-E2B-it`; no documenta si el modelo base emplea transformer denso, mezcla de expertos u otra variante, ni el numero de capas, dimension de atencion o mecanismo de atencion concreto.

Tampoco se detallan datos de entrenamiento del modelo base en la informacion disponible: numero de tokens, composicion del corpus, fases de ajuste (SFT, RLHF, DPO) ni innovaciones tecnicas. La model card solo describe el proceso de empaquetado: conversion a GGUF con el objetivo de reducir el consumo de memoria para ejecucion en `llama.cpp` y Ollama. El unico dato de entrenamiento inferible es el caracter instructivo del modelo base, indicado por el sufijo `-it`.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y el tag `conversational` aparece en los metadatos.
- Ejecucion local mediante `llama.cpp` (`llama-cli -m ... -ngl 99 -fa on`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-E2B-it-eoc-GGUF`).
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a traves de infraestructura de inferencia compatible.
- Razonamiento, generacion de codigo, matematicas, vision, tool calling, uso de agentes, multilingueismo y modos especiales (por ejemplo, modo de razonamiento extendido): no disponible; la model card no documenta estas capacidades.

## Casos de uso

- Asistente conversacional local en un equipo de 16 GB de memoria unificada: el fichero GGUF de 1,88 GB permite cargar el modelo completo en memoria junto con el sistema operativo y otras aplicaciones, sin necesidad de GPU dedicada.
- Prototipado rapido con `llama.cpp`: un desarrollador puede lanzar `llama-cli` sobre el fichero para evaluar respuestas del modelo base antes de integrarlo en un pipeline mayor.
- Despliegue con Ollama en estaciones de trabajo: el comando `ollama run hf.co/Eyesix/gemma-4-E2B-it-eoc-GGUF` permite exponer el modelo como servicio local para pruebas de integracion.
- Generacion de texto en entornos con restricciones de memoria, como portatiles o mini-PC: al ser un unico fichero de 1,88 GB, encaja en imagenes de contenedor o unidades de almacenamiento limitadas.
- Experimentacion con cuantizacion y comparativa de calidad frente al modelo base: util para medir la degradacion introducida por la compresion EoC en tareas concretas del usuario.
- Uso educativo o de investigacion sobre despliegue de modelos abiertos: permite estudiar el flujo completo de descarga, carga y ejecucion de un GGUF derivado de un modelo instructivo sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero GGUF ocupa 1,88 GB, por lo que la memoria necesaria sera al menos esa cantidad mas el espacio de trabajo del contexto y de la cache KV.
- GPU recomendadas: no disponible; la model card no menciona modelos concretos.
- GPU de consumo: el objetivo declarado es un sistema con 16 GB de memoria unificada, lo que sugiere viabilidad en equipos tipo Apple Silicon de 16 GB o en GPU de consumo con al menos 2-4 GB de VRAM libre, aunque no se confirma.
- Opciones de despliegue: `llama.cpp` y Ollama son las documentadas; el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia estandar, pero no se detallan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-E2B-it-eoc-GGUF` | 4.628.569.635 (pesos completos) | no disponible | apache-2.0 segun Hub; Gemma 4 License segun model card | GGUF (1,88 GB) | Cuantizacion EoC de 1,88 GB |
| `Eyesix/gemma-4-E2B-it-eoc-min-GGUF` | no disponible | no disponible | no disponible | GGUF | Version de huella minima citada en la model card; no se aportan datos |
| `google/gemma-4-E2B-it` | no disponible | no disponible | Gemma 4 License | no disponible | Modelo base instructivo del que deriva el GGUF |
| Otras cuantizaciones GGUF de Gemma 4 E2B | no disponible | no disponible | no disponible | GGUF | No se dispone de datos para comparar |

## Limitaciones y advertencias

- La model card no documenta el esquema de cuantizacion (bits por peso ni metodo de compresion), por lo que no es posible estimar la perdida de calidad frente al modelo base.
- No se informa de la longitud de contexto soportada ni de si el GGUF preserva la ventana de contexto original.
- No se detallan los idiomas soportados; el multilingueismo del modelo base no se puede confirmar en esta ficha.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Licencia ambigua: los metadatos del Hub indican apache-2.0, mientras que la model card remite a la Gemma 4 License de Google. Antes de un uso comercial debe verificarse cual de las dos condiciones aplica realmente al modelo derivado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-28, por lo que carece de validacion de la comunidad.
- No hay informacion sobre compatibilidad con versiones concretas de `llama.cpp` u Ollama, ni sobre rendimiento medido.
- El listado de tags incluye `base_model:quantized:google/gemma-4-E2B-it`, lo que confirma el origen cuantizado, pero no se aporta informacion adicional sobre el proceso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-E2B-it-eoc-GGUF
- Repositorio de huella minima citado: https://huggingface.co/Eyesix/gemma-4-E2B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
