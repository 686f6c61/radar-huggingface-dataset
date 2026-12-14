# flintglass/PrismRegex-9B-GGUF

## Resumen

PrismRegex-9B-GGUF es la distribucion en formato GGUF del modelo PrismRegex-9B, desarrollado por Flintglass Labs. Se trata de un modelo de lenguaje de 8.953.803.264 parametros especializado en la sintesis de expresiones regulares seguras frente a ReDoS (Regular Expression Denial of Service), es decir, patrones que no sufren retroceso catastrofico ante entradas adversariales. El modelo base se ha afinado sobre el corpus propietario PrismRegex-Hard-Corpus y esta pensado para su uso local en llama.cpp, Ollama y agentes integrados en IDE.

La relevancia de esta publicacion reside en su enfoque vertical: en lugar de competir como modelo generalista, optimiza una tarea concreta (generacion de regex correctas y seguras) y reporta mejoras medibles frente a una base no afinada de tamano similar (Qwen3.5-9B), con un incremento de 18 puntos en la metrica All-12 Safe Pass@1. El empaquetado GGUF facilita el despliegue en hardware de consumo sin necesidad de GPUs de datacenter.

La informacion disponible sobre arquitectura interna, datos de entrenamiento y proceso de alineacion es limitada: la model card solo indica el modelo base, el dataset y los resultados de evaluacion. Los detalles no documentados se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base flintglass/PrismRegex-9B; presumiblemente transformer, sin confirmar) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original no se detalla en formato |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base PrismRegex-9B. Los metadatos indican un total de 8.953.803.264 parametros y un proceso de afinamiento sobre el dataset flintglass/PrismRegex-Hard-Corpus, orientado a la generacion de expresiones regulares seguras frente a ReDoS. La model card no especifica si el entrenamiento empleo RLHF, DPO u otra tecnica de alineacion, ni el numero de tokens de entrenamiento.

La innovacion tecnica declarada es el objetivo de la tarea: sintesis de regex que eviten retroceso catastrofico, evaluada con una metrica especifica (All-12 Safe Pass@1) sobre 500 tareas y 6.000 cadenas de prueba. Las cuantizaciones GGUF se probaron con llama-cli (smoke test), mientras que las metricas del benchmark se midieron sobre el modelo BF16 fusionado (LoRA), no sobre las versiones cuantizadas.

## Capacidades

- Generacion de expresiones regulares a partir de descripciones en lenguaje natural, con enfasis en patrones seguros frente a ReDoS.
- Razonamiento orientado a la tarea de sintesis de regex (validacion implicita de patrones).
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp y Ollama.
- Uso en agentes de IDE para asistencia en la construccion de patrones.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Validacion de formularios en backend: el modelo genera patrones de regex seguros para validar emails, telefonos o identificadores, reduciendo el riesgo de ReDoS en produccion.
- Revision de seguridad en pipelines CI/CD: integrado como paso de analisis que propone alternativas seguras a regex vulnerables detectadas en el codigo.
- Asistencia en IDE: un agente local sugiere y corrige expresiones regulares mientras el desarrollador escribe, usando la cuantizacion Q4_K_M para baja latencia en portatil.
- Migracion de reglas legacy: conversion de patrones antiguos con retroceso catastrofico a versiones equivalentes seguras, con validacion sobre el corpus de pruebas.
- Generacion de parsers ligeros: construccion de regex para extraccion de campos en logs y ficheros de texto, donde el coste de un patron mal disenado es alto.
- Despliegue en entornos air-gapped: al distribuirse en GGUF y ejecutarse en llama.cpp u Ollama, puede operar sin conexion en equipos con GPU de consumo.
- Formacion y auditoria: generacion de ejemplos de regex seguras e inseguras para material didactico o revision de codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismRegex-Hard (n = 500 tareas / 6.000 cadenas de prueba, evaluacion en BF16):

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Tasa de regex validas | Tokens medios |
|---|---:|---:|---:|---:|
| PrismRegex-9B (BF16) | 57,80 % (+18,00 pts) | 70,20 % | 95,60 % | 48,4 (-10,2 %) |
| Qwen/Qwen3.5-9B (base sin afinar) | 39,80 % | 48,00 % | 86,00 % | 53,9 |

Nota: las metricas corresponden al modelo BF16 fusionado (LoRA); las cuantizaciones GGUF solo se sometieron a smoke test con llama-cli, por lo que no hay resultados de benchmark especificos para Q4_K_M, Q5_K_M ni Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para Q4_K_M, 6,1 GB para Q5_K_M y 8,9 GB para Q8_0, mas overhead de contexto y cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para las cuantizaciones menores; A100 o H100 solo si se requiere mayor contexto o throughput agregado.
- Cabe en GPU de consumo: si, desde GPUs con 8 GB para Q4_K_M (con contexto moderado) y 12 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; el modelo base BF16 requeriria vLLM o TGI.
- Latencia y throughput: no disponibles; la model card solo indica smoke test con llama-cli.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Safe Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRegex-9B (BF16) | 8,95 B | no disponible | 57,80 % | Apache-2.0 | Hugging Face |
| PrismRegex-9B-GGUF | 8,95 B | no disponible | no medido en GGUF | Apache-2.0 | Hugging Face (este repo) |
| Qwen/Qwen3.5-9B (base sin afinar) | ~9 B | no disponible | 39,80 % | no disponible en esta ficha | Hugging Face |

No se dispone de comparativas con otros modelos especializados en generacion de regex dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado unicamente en ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: puede generar patrones sintacticamente validos pero semanticamente incorrectos; la tasa de regex validas es del 95,60 %, no del 100 %.
- Las metricas publicadas corresponden al modelo BF16; las cuantizaciones GGUF no han sido evaluadas con el benchmark completo, por lo que puede haber degradacion no cuantificada.
- No se documentan sesgos especificos, pero al ser un modelo de lenguaje puede heredar sesgos del corpus base.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la seguridad de los patrones generados; se recomienda validacion adicional en produccion.
- Longitud de contexto no documentada: no se debe asumir una ventana amplia para tareas con muchas cadenas de prueba.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismRegex-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismRegex-9B
- Dataset: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
