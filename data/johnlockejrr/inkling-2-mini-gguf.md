# johnlockejrr/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo multimodal (image-text-to-text) de arquitectura MoE desarrollado por Thinking Machines, publicado originalmente en Hugging Face como `thinkingmachines/Inkling-2-Mini`. Esta ficha documenta la variante cuantizada en GGUF publicada por el usuario johnlockejrr bajo el identificador `johnlockejrr/Inkling-2-Mini-GGUF`, que reconstruye los pesos oficiales en formato GGUF alineados para el runtime AMD Loom sobre hardware Strix Halo. El modelo cuenta con 26.070.390.272 parametros totales (segun safetensors del modelo base) y una ventana de contexto no especificada en la informacion disponible.

La relevancia de esta publicacion es fundamentalmente practica: el autor indica que los GGUF de Unsloth para Inkling son un punto de partida valido para experimentacion, pero que la ruta de injerto de vision oficial sobre Loom no estaba lista para produccion. Este repositorio contiene el checkpoint oficial alineado que funciona correctamente con el stack de vision Inkling sobre Loom, e incluye un proyector de vision compartido (`mmproj-F16.gguf`) y un drafter de decodificacion especulativa (`dspark-Inkling-2-Mini-Q8_0.gguf`).

El repositorio ocupa 18,7 GB y esta pensado principalmente como acompanamiento del paquete Loom `johnlockejrr/Inkling-2-Mini-vision-loom`, que contiene las instrucciones de ejecucion y ejemplos de API. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con vision (image-text-to-text); detalles de capas y configuracion no disponibles |
| Parametros totales | 26.070.390.272 (~26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (UD layout), Q8_0 (drafter), F16 (proyector de vision) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto, drafter y proyector de vision); config.json de arquitectura upstream |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo base es un MoE con capacidades de vision (pipeline `image-text-to-text`), pero no detalla el numero de expertos, el numero de parametros activos por token, la profundidad de la red ni el mecanismo de atencion. El repositorio GGUF incluye tres artefactos diferenciados: el checkpoint de texto MoE en Q4_K_XL (~16,4 GiB), un drafter DFlash en Q8_0 (~384 MiB) para decodificacion especulativa y un proyector de vision compartido en F16 (~610 MiB). La presencia del drafter sugiere soporte de decodificacion especulativa en el runtime Loom, aunque no se especifican las tasas de aceptacion ni la aceleracion esperada.

El proceso de reconstruccion documentado por el autor es: conversion desde el checkpoint oficial `thinkingmachines/Inkling-2-Mini` mediante `convert_hf_to_gguf.py` de Strix, cuantizacion con layout UD compatible con las expectativas de Loom Inkling, y alineacion de nombres y layouts de tensores para que la plantilla de vision funcione correctamente. No se proporcionan datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. El tag `nvfp4` en los metadatos sugiere relacion con formatos de cuantizacion de baja precision, pero no se detalla su uso en este repositorio.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Vision integrada mediante proyector compartido (`mmproj-F16.gguf`).
- Decodificacion especulativa mediante drafter DFlash (`dspark-Inkling-2-Mini-Q8_0.gguf`).
- Arquitectura MoE, lo que implica activacion dispersa de expertos por token (numero de expertos activos no disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos con imagenes en local: el modelo puede recibir pares imagen-texto y generar descripciones o respuestas, adecuado para digitalizacion de facturas, tickets o formularios en hardware Strix Halo sin depender de la nube.
- Asistencia visual conversacional: integrable en aplicaciones de chat que requieran interpretar capturas de pantalla o fotografias y responder en ingles, gracias al pipeline image-text-to-text.
- Despliegue en estaciones de trabajo AMD Strix Halo: el formato GGUF alineado a Loom y el peso de ~16,4 GiB del checkpoint de texto permiten ejecucion en equipos con memoria unificada de 32 GB o superior, evitando GPUs dedicadas.
- Prototipado de pipelines multimodales: util para investigadores que necesiten un modelo MoE con vision en formato GGUF para experimentar con decodificacion especulativa usando el drafter incluido.
- Generacion aumentada por recuperacion (RAG) sobre corpus con imagenes: el modelo puede combinarse con un recuperador para responder preguntas sobre documentacion tecnica que incluya diagramas, siempre que el contexto lo permita (longitud no especificada).
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia limpia del checkpoint oficial reconstruido, util para medir degradacion de calidad entre Q4_K_XL y otras cuantizaciones sobre el mismo modelo base.
- Base para ajuste fino o destilacion: al estar bajo Apache 2.0 y en formato GGUF, puede servir como punto de partida para experimentos de adaptacion, aunque el reentrenamiento requeriria los pesos originales en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint de texto Q4_K_XL ocupa ~16,4 GiB; sumando el proyector de vision F16 (~610 MiB) y el drafter Q8_0 (~384 MiB), el total ronda los 17,4 GiB. Se recomienda al menos 20-24 GB de memoria disponible para margen de contexto y cache KV.
- Hardware objetivo declarado: AMD Strix Halo (memoria unificada), con runtime Loom sobre `amdgpu://`. No se mencionan GPUs NVIDIA en la documentacion del autor.
- GPU consumer: no se confirma compatibilidad con GPUs consumer NVIDIA (RTX 4090, etc.) en la informacion disponible; el diseno apunta a memoria unificada AMD.
- Opciones de despliegue: runtime Loom (`hrx-loom[hf]>=0.3.0`, comandos `loom-fetch` y `loom-serve`). No se confirma soporte de llama.cpp, Ollama, vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini (este repo, GGUF) | ~26,1 B (MoE) | no disponible | Si | Apache 2.0 | GGUF | Hugging Face |
| thinkingmachines/Inkling-2-Mini (original) | ~26,1 B (MoE) | no disponible | Si | Apache 2.0 | safetensors (presumible) | Hugging Face |
| Unsloth Inkling GGUF (mencionado por el autor) | no disponible | no disponible | Si (segun autor) | no disponible | GGUF | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no se declaran otros idiomas.
- No se especifica la longitud de contexto, lo que impide planificar cargas de trabajo con documentos largos.
- No se detalla el numero de parametros activos ni la configuracion de expertos, lo que limita la estimacion de coste computacional real por token.
- El repositorio esta disenado y probado para el runtime Loom sobre AMD Strix Halo; su uso en otros stacks (llama.cpp, vLLM, Ollama) no esta documentado ni garantizado.
- El autor advierte que los GGUF de Unsloth son el punto de partida para experimentacion y que la ruta oficial de vision sobre Loom no estaba lista para produccion; este repositorio es la alternativa alineada, pero depende del paquete companion `Inkling-2-Mini-vision-loom` para instrucciones de ejecucion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo generico de los modelos generativos.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El `config.json` incluido se copia del upstream unicamente por compatibilidad de metadatos y conteo de descargas, no como configuracion funcional del runtime.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentacion sobre sesgos exige validacion propia antes de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/johnlockejrr/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete companion Loom: https://huggingface.co/johnlockejrr/Inkling-2-Mini-vision-loom
- Apoyo al autor: https://ko-fi.com/johnlockejrr
