# forkjoin-ai/lfm2.5-24b-a2b-moe-nf4-v2

## Resumen

LFM2.5-24B-A2B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por forkjoin-ai, con 24 mil millones de parametros totales y 2 mil millones de parametros activos por token (de ahi el sufijo A2B). El repositorio que nos ocupa, `lfm2.5-24b-a2b-moe-nf4-v2`, no es un modelo entrenado desde cero ni un checkpoint oficial, sino una publicacion de pesos cuantizados: los expertos del modelo han sido convertidos a formato NF4 (NormalFloat4) de bitsandbytes, capa por capa, generando 38 shards safetensors mas un tensor de pesos no-experto de 1,90 GiB.

La relevancia de esta version concreta es acotada y de caracter tecnico. Segun la propia model card, se trata de una correccion de un bug previo de ordenacion de expertos (el llamado "lexicographic-arrival bug"), de modo que esta v2 sustituye a una version anterior invalida. Sin embargo, el propio autor la declara obsoleta (superseded) frente a un payload empaquetado en int4 (`lfm2.5-24b-a2b-moe-int4pack`), que se recarga sin necesidad de bitsandbytes.

Conviene subrayar que esta publicacion no documenta el modelo base: no se detalla el dataset de entrenamiento, la longitud de contexto, los idiomas soportados ni resultados de benchmarks. La ficha, por tanto, se limita a describir lo que la model card y los metadatos de Hugging Face permiten afirmar, marcando como "no disponible" todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; pesos de expertos cuantizados en NF4 |
| Parametros totales | 24B (24000 millones) |
| Parametros activos | 2B (2000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (NormalFloat4, bitsandbytes) sobre los expertos; pesos no-experto en safetensors de 1,90 GiB |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (campo `license: other` en la ficha de HF) |
| Formato de pesos | safetensors (38 shards `moe_nf4/L*.safetensors` + `non_expert.safetensors`) |
| Tamano del repositorio | 25,7 GB |
| Libreria | transformers |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura de base es un transformer con capas de tipo Mixture of Experts: de los 24B parametros totales, solo 2B se activan por token, lo que en teoria reduce el coste computacional de inferencia a un orden similar al de un modelo denso de 2B, manteniendo la capacidad de representacion de un modelo mucho mayor. El repositorio distribuye los expertos en 38 shards NF4, uno por capa, mas un tensor `non_expert.safetensors` de 1,90 GiB que presumiblemente contiene embeddings, atencion y capas densas compartidas.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Lo unico documentado es el proceso de cuantizacion: conversion a NF4 de bitsandbytes, con una medicion de error relativo del 15,55 % sobre pesos reales. El autor advierte de que esta version necesita reconstruir el `QuantState` de bitsandbytes para recargar, algo que este repositorio no incluye, y que por ello debe preferirse el payload empaquetado en int4.

## Capacidades

- Generacion de texto y razonamiento: capacidades inferidas de la arquitectura MoE de 24B, aunque no verificadas ni documentadas en la model card.
- Codigo y matematicas: no disponible (sin datos de benchmarks ni evaluaciones).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (campo de idiomas vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Recarga de pesos: requiere bitsandbytes y reconstruccion manual del `QuantState`, lo que limita su uso directo con `transformers`.

## Casos de uso

- Medicion de error de cuantizacion: el propio autor conserva el repositorio para las mediciones de error NF4 (15,55 % relativo sobre pesos reales), por lo que sirve como referencia para comparar tecnicas de cuantizacion.
- Investigacion sobre MoE con parametros activos reducidos: permite estudiar el comportamiento de un modelo 24B/A2B en entornos con presupuesto de VRAM ajustado, aunque con las reservas de recarga mencionadas.
- Reproduccion de experimentos de cuantizacion: util para validar pipelines de conversion NF4 frente al empaquetado int4 del repositorio sucesor.
- Analisis de bugs de ordenacion de expertos: la v2 documenta la correccion del "lexicographic-arrival bug", lo que la hace util como caso de estudio de integridad de checkpoints.
- Despliegue en produccion: no recomendado; el autor indica explicitamente que debe usarse el payload int4 empaquetado en su lugar.
- Fine-tuning o evaluacion comparativa: desaconsejado por la falta de documentacion del modelo base y por el estado obsoleto de esta publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico es el error relativo de cuantizacion NF4: 15,55 % sobre pesos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 25,7 GB, por lo que se necesita al menos esa cantidad de VRAM (o descarga a disco con offloading) para cargar los pesos completos.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB con offloading parcial (RTX 3090/4090) para los pesos no-experto y carga progresiva de shards.
- Cabe en GPU consumer: parcialmente; los 25,7 GB exceden los 24 GB de una RTX 4090, por lo que requiere offloading a CPU o memoria unificada.
- Opciones de despliegue: transformers con bitsandbytes (obligatorio para reconstruir el `QuantState`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Estado |
|---|---|---|---|---|
| lfm2.5-24b-a2b-moe-nf4-v2 (este) | 24B / 2B | no disponible | MPL-2.0 | Obsoleto, sustituido por int4pack |
| lfm2.5-24b-a2b-moe-int4pack | 24B / 2B | no disponible | MPL-2.0 | Version recomendada por el autor |
| lfm2.5-24b-a2b-moe-nf4 (sin -v2) | 24B / 2B | no disponible | MPL-2.0 | Invalido segun el autor |

No se dispone de datos de rendimiento ni de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Version obsoleta: el autor indica que debe usarse `lfm2.5-24b-a2b-moe-int4pack` en su lugar.
- Recarga fragil: NF4 requiere reconstruir el `QuantState` de bitsandbytes, que este repositorio no incluye.
- Calidad 4-bit: se aplican las mismas advertencias de calidad que en cualquier cuantizacion a 4 bits, con un error relativo medido del 15,55 %.
- Riesgo de confusion: no debe confundirse con `lfm2.5-24b-a2b-moe-nf4` (sin `-v2`), que el autor califica de invalido.
- Documentacion insuficiente: sin datos de entrenamiento, contexto, idiomas ni benchmarks; dificil de evaluar para produccion.
- Licencia: MPL-2.0, permisiva para uso comercial con obligaciones de compartir modificaciones del codigo licenciado; conviene revisar el fichero LICENSE del monorepo del autor.
- Sesgos y alucinaciones: no documentados, pero aplicables por tratarse de un modelo de lenguaje sin evaluaciones publicadas.
- Sin descargas ni validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-nf4-v2
- Licencia (monorepo del autor): https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
- Repositorio sucesor recomendado: `lfm2.5-24b-a2b-moe-int4pack` (referenciado en la model card; URL no disponible en la informacion proporcionada)
- Documentacion interna citada: `open-source/gnosis/gnosis-ken/CORTEX.md` §5ep–§5ex (no disponible como enlace publico)
