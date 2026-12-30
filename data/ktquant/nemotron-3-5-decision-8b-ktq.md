# ktquant/nemotron-3.5-decision-8b-ktq

## Resumen

KTQ-v1 (Knapsack Trellis Quant) es una familia de tres cuantizaciones del modelo NVIDIA Nemotron 3.5 Decision 8B, publicado en BF16 por NVIDIA, realizada por el autor `ktquant` y distribuida en formato propietario `.rad` para el motor de inferencia Radiance (`radiance-ktq`, version 0.7.9+). El modelo base es un modelo de 8.000 millones de parametros orientado a decisiones y extraccion de caracteristicas (`pipeline_tag: feature-extraction`), no a generacion libre de texto.

La ficha tecnica del artefacto mira a la cuantizacion: los tres ficheros emplean codebooks de trellis hibridos `cub` + `mad` con asignacion de bits por capa de 0,125 bits, una cabeza de lectura de decisiones en orden natural `cub` + `hout`, y mantienen `embed_tokens` y capas de normalizacion en BF16. El tamano del repositorio (20,9 GB) cubre los tres tiers mas los ficheros auxiliares.

Es relevante porque permite ejecutar un modelo de 8B de decisiones con perdida practicamente nula (KL media de 0,000120 en `m662`) en una unica GPU AMD Radeon AI PRO R9700 (arquitectura RDNA4, `gfx1201`) con 5,60-7,17 GiB, frente a los 15,81 GiB del BF16, aun aumentando el throughput de prefill (de 3.915 a 4.252-4.529 tok/s). Su utilidad queda condicionada a la adopcion del stack Radiance, que no es compatible con GGUF ni con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cuantizacion de un transformer de 8B; el modelo base corresponde a Nemotron 3.5 Decision 8B) |
| Parametros totales | 8.000 millones (8B, segun el nombre del modelo base) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 32.768 tokens (`max-model-len` en la configuracion recomendada; verificado con checks YaRN de contexto largo de 28K) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant): codebooks de trellis hibridos `cub` + `mad`, asignacion por capa de 0,125 bits; tres tiers: `m662` (7,17 GiB), `m612` (6,71 GiB) y `m488` (5,60 GiB); `embed_tokens` y norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | `.rad` (nativo de Radiance); el modelo base esta en BF16 (safetensors, presumiblemente, pero no disponible en esta ficha) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, composicion del dataset, ni si hubo RLHF o DPO). Lo unico documentado en el artefacto es el esquema de cuantizacion: KTQ-v1 usa tres codebooks trellis hibridos (`cub` + `mad`) con asignacion de bits por capa de 0,125 bits, una cabeza de lectura de decisiones en orden natural (`cub` + `hout`) y conserva en BF16 las capas criticas de entrada (`embed_tokens`) y las normalizaciones.

El autor reporta evaluacion en 1 GPU AMD Radeon AI PRO R9700 (`gfx1201`, TP1) frente al modelo BF16 con prefill `RADIANCE_KTQ_PREFILL=i8g128`. Los tres tiers pasan las pruebas `decision_proxy` sobre `/v1/systemone` y `/v1/decisions` y los checks de contexto largo de 28K con YaRN sin errores en tiempo de ejecucion. Como innovacion practica del artefacto, los tiers con menor precision aumentan el throughput de prefill (mayor anchura efectiva en la R9700) sin degradar la coincidencia top-1 del resultado de decision.

## Capacidades

- Tarea principal: extraccion de caracteristicas y lectura de decisiones (`pipeline_tag: feature-extraction`, tags `decision`, `feature-extraction`), con cabezas de lectura expuestas por los endpoints `/v1/decisions` y `/v1/systemone` de Radiance.
- Evaluacion de decisiones: el autor mide divergencia KL entre las probabilidades de la cabeza de lectura y BF16, ademas de coincidencia top-1.
- Contexto largo: `max-model-len` de 32.768 tokens, verificado con YaRN a 28K.
- Inferencia en modelo unico en una GPU AMD de consumo profesional (RDNA4), con `tp: 1`.
- Prefill optimizado: soporte de `RADIANCE_KTQ_PREFILL=i8g128` para mayor throughput en lotes grandes, o prefill exacto en `f16` por defecto.
- Vaciado de embeddings a RAM (`embedding-placement: ram`) como opcion de ahorro de VRAM.
- No hay documentado en la ficha del artefacto soporte de tool calling, agentes, vision, audio, thinking mode ni bucles de razonamiento multi-paso.

## Casos de uso

- Enrutado y clasificacion de decisiones en backend: usar el modelo como cabecera de decision para puntuar o elegir una opcion sobre una entrada (por ejemplo, seleccionar la accion respuesta en un flujo de automatizacion), aprovechando la coincidencia top-1 del 100 % frente a BF16 en los tres tiers.
- Filtrado previo en pipelines de extraccion de caracteristicas: ejecutar la cuantizacion `m488` como primera pasada sobre documentos para descartar o priorizar antes de llamar a un modelo mayor, logrando 5,60 GiB de huella y prefill de 4.529 tok/s en una R9700.
- Despliegue en una estacion de trabajo AMD con varias cabezas co-residentes: el tier `m488` (5,60 GiB) esta pensado para convivir en una sola R9700 con Embed 8B y Rerank 8B de la misma familia Nemotron 3.5, lo que permite un servidor RAG local completo.
- Procesamiento de documentos legales o tecnicos con contexto largo: con 32.768 tokens de ventana y ejecucion verificada a 28K, el modelo puede leer expedientes o contratos completos y emitir decisiones puntuales sin trocear la entrada.
- Validacion de modulos de cuantizacion en produccion: servir `m612` y comparar sus probabilidades y decision frente a `m662` y BF16 en un flujo de evaluacion continua, usando las metricas KL y top-1 reportadas como referencia de regresion.
- Prototipado en RDNA4 sin infraestructura NVIDIA: investigadores con GPUs AMD pueden ejecutar el modelo base en cuantizacion de 6,71 GiB con la configuracion de Radiance (`tp: 1`, `no-prefix-cache: true`), cosa que el BF16 (15,81 GiB) no permite holgadamente en ese equipo.

## Benchmarks y rendimiento

Resultados reportados por el autor en 1 AMD Radeon AI PRO R9700 (`gfx1201`, TP1) frente a BF16, con `RADIANCE_KTQ_PREFILL=i8g128`:

| Tier | Fichero | Tamano | KL media | KL p99 | Coincidencia top-1 | Prefill |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BF16 | Referencia | 15,81 GiB | 0,000000 | 0,000000 | 100,0 % | 3.915 tok/s |
| `m662` | `nemotron-3.5-decision-8b-ktq-v1-m662.rad` | 7,17 GiB | 0,000120 | 0,001646 | 100,0 % | 4.252 tok/s |
| `m612` | `nemotron-3.5-decision-8b-ktq-v1-m612.rad` | 6,71 GiB | 0,000157 | 0,001899 | 100,0 % | 4.338 tok/s |
| `m488` | `nemotron-3.5-decision-8b-ktq-v1-m488.rad` | 5,60 GiB | 0,001105 | 0,016790 | 100,0 % | 4.529 tok/s |

Definiciones segun la model card: KL media y KL p99 son la divergencia KL media y del percentil 99 de las probabilidades de lectura de decision frente a BF16; coincidencia top-1 es el porcentaje de casos de evaluacion en los que se elige exactamente el mismo resultado de decision que BF16.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM para inferencia: 5,60 GiB (`m488`), 6,71 GiB (`m612`) y 7,17 GiB (`m662`) solo en pesos; a anadir cache KV y buffers para 32.768 tokens de contexto. El BF16 de referencia ocupa 15,81 GiB.
- GPU evaluada por el autor: 1 AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`, `tp: 1`). No hay datos para NVIDIA, ROCm fuera de RDNA4 u otras tarjetas.
- Consumo en GPU de usuario: el tier `m488` (5,60 GiB) cabe en tarjetas con 8 GiB de VRAM o mas, aunque la documentacion solo certifica RDNA4 con el stack Radiance; las pruebas con tarjetas de otros fabricantes no son datos disponibles.
- Ahorro adicional de VRAM: `embedding-placement: ram` mueve los embeddings a memoria del sistema.
- Despliegue: exclusivamente Radiance 2.13.0+ (o 2.14.0+) con plugins `radiance-ktq` r0.7.9+; con `r0.7.16+` el prefill `f16` exacto es el comportamiento por defecto. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible (no soportan el formato `.rad`).
- Latencia y throughput: prefill de 4.252-4.529 tok/s segun tier frente a 3.915 tok/s en BF16 en la R9700. La velocidad de generacion por token no se reporta.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. La unica referencia directa es el propio modelo base en BF16:

| Version | Tamano | KL media | Coincidencia top-1 | Prefill (R9700) | Licencia |
| --- | ---: | ---: | ---: | ---: | --- |
| Nemotron 3.5 Decision 8B BF16 | 15,81 GiB | 0,000000 | 100,0 % | 3.915 tok/s | openmdw-1.1 (segun el artefacto derivado) |
| KTQ-v1 `m662` | 7,17 GiB | 0,000120 | 100,0 % | 4.252 tok/s | openmdw-1.1 |
| KTQ-v1 `m612` | 6,71 GiB | 0,000157 | 100,0 % | 4.338 tok/s | openmdw-1.1 |
| KTQ-v1 `m488` | 5,60 GiB | 0,001105 | 100,0 % | 4.529 tok/s | openmdw-1.1 |

## Limitaciones y advertencias

- Formato propietario `.rad`: el modelo solo se ejecuta con Radiance y los plugins `radiance-ktq`, lo que excluye los ecosistemas habituales de cuantizacion (GGUF, AWQ, GPTQ) y obliga a mantener un contenedor y una version de plugin concretos (`r0.7.9+`).
- Validez acotada al caso de uso: las metricas KL y top-1 se han medido sobre probabilidades de la cabeza de lectura de decisiones; no hay evaluacion de generacion libre de texto, codigo o matematicas.
- Sin datos de idiomas: la ficha no declara idiomas soportados; no debe asumirse buen rendimiento en castellano.
- Riesgo de alucinacion: no evaluado en la informacion disponible. Al ser un modelo de decision, un fallo se manifiesta como una eleccion incorrecta y silenciosa mas que como texto visible.
- Dependencia de la GPU objetivo: las medidas y la recomendacion de tiers se hicieron solo en RDNA4 (`gfx1201`); el rendimiento en otras arquitecturas AMD o en NVIDIA no esta documentado.
- Versiones de Radiance anteriores a `r0.7.16` requieren fijar `RADIANCE_KTQ_PREFILL=off` para obtener el prefill exacto `f16`; ignorarlo altera la calidad de prefill.
- Cabeza de decisiones efimera y de bajo uso: 25 descargas y 1 like en el momento de redactar; validacion comunitaria escasa.
- Licencia openmdw-1.1: conviene revisar sus condiciones antes de uso comercial, ya que no es una licencia permisiva tipo Apache-2.0 o MIT.
- Sesgos: no hay informacion disponible sobre sesgos del modelo base ni del proceso de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/ktquant/nemotron-3.5-decision-8b-ktq
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Repositorio de Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugins radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
- Contacto del autor: mail@ktquant.org (usuarios `@keptn42` y `@Hero422`)
