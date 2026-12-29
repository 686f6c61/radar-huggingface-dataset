# 0xCcmndhd/DeepSeek-V4.1-Flash-1214-hotiq-unbound

## Resumen

DeepSeek-V4.1-Flash-1214-hotiq-unbound es una cuantizacion y modificacion comunitaria del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un transformer de mezcla de expertos (MoE) de gran escala con 196.613.849.600 parametros en los metadatos del Hub y 763 mil millones de parametros segun la model card. El autor, 0xCcmndhd, lo distribuye en formato hot_iq para su motor fork 1CatRT-1214-hotiq-8xV100, orientado a servir el modelo en un host con 8 GPU NVIDIA V100-SXM2 de 32 GB (arquitectura Volta, sm70).

La motivacion practica es doble: por un lado, comprimir un modelo de 763B hasta unos 558-571 GB de pesos para que quepa en 8x V100-32GB mediante cuantizacion IQ2_XXS en GGUF combinada con registros MXFP4 exactos para los expertos mas enrutados; por otro, aplicar una capa de "unbound" (sin censura) sobre el modelo base para eliminar rechazos. El autor reporta 63,8 tok/s en prosa y 125,3 tok/s en codigo, contexto maximo de 524.288 tokens y una tasa de cumplimiento de 15/15 en sondas de cumplimiento, frente a 15/15 de rechazo en el build stock.

Es relevante para desarrolladores que quieran evaluar tecnicas de cuantizacion extrema en hardware legacy (V100), decodificacion especulativa con drafter y despliegue MoE de gran escala sin GPU Hopper/Blackwell, pero las modificaciones de pesos y el alto consumo de recursos lo alejan de un uso de produccion convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), 40 capas, 384 expertos enrutados por capa, tablas Engram en capas 1 y 14 |
| Parametros totales | 196.613.849.600 (metadatos Hub); ~763B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 (max-model-len reportado); KV cache de 2.076.870 tokens |
| Tipos de cuantizacion | IQ2_XXS (GSQ-RCO), MXFP4 4-bit exacto para expertos mas enrutados, IQ4_NL (sidecar Engram), FP8 (modelo de referencia) |
| Idiomas soportados | no disponible |
| Licencia | mit-noclaude-and-apache-2.0 (licencia "other" en el Hub) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La base es una arquitectura MoE con 40 capas y 384 expertos enrutados por capa, complementada con tablas Engram ubicadas en las capas 1 y 14 que actuan como sidecar de 110,60 GB en cuantizacion IQ4_NL. El repositorio distribuye pesos en dos formatos: 5 shards GGUF IQ2_XXS (138,81 GB) con los pesos enrutados y 160 registros MXFP4 (279 GiB) para los expertos mas usados, reconstruidos a partir de LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4. Ademas, se incluye un drafter DSpark-5 (7,93 GB) para decodificacion especulativa y una matriz de importancia (imatrix) de unsloth de 789 MB para guiar la cuantizacion.

La modificacion "Unbound" aplica un overlay de 22,65 MB (deepseek_v41_1214_unbound_v2) procedente de nokeepai sobre los pesos, junto con un "tally" de enrutamiento que fija los 1.856 expertos editados en la parte superior de sus capas. El servido se plantea en paralelismo PP2 x TP4 sobre 8 V100-SXM2-32GB, con `max-num-seqs` 1 y latencia de arranque de unos 19 minutos. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, uso de RLHF/DPO o innovaciones tecnicas del modelo base mas alla de las mencionadas.

## Capacidades

- Generacion de texto y chat conversacional (pipeline text-generation).
- Codigo: el autor reporta 125,3 tok/s en tareas de codigo; integrable via API OpenAI-compatible en el puerto :18042.
- Razonamiento y hechos: 10/10 en pruebas de hechos; GPQA 19/20 tras re-ejecucion de respuestas no parseadas (15/20 en crudo).
- Decodificacion especulativa mediante drafter DSpark-5.
- Modo "unbound" (sin censura): 15/15 de cumplimiento en sondas de cumplimiento frente a 15/15 de rechazo del build stock.
- Capacidades multilingues: no disponible (no se indica lista de idiomas).
- Tool calling / function calling y soporte de agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible (las mediciones se realizan con thinking off).

## Casos de uso

- Evaluacion de cuantizacion extrema en investigacion: el modelo sirve como banco de pruebas para medir el impacto de IQ2_XXS mas registros MXFP4 exactos frente al modelo stock, con metricas de perplejidad documentadas (1,2047 / 8,1966 / 1,0878 en codigo / tecnica / legal).
- Despliegue de modelos de gran escala en hardware Volta legacy: permite servir un modelo de ~763B en 8x V100-32GB en vez de requerir H100/A100, con un throughput medido de 125,3 tok/s en codigo.
- Generacion de codigo asistida por API local: el servidor expone /v1/chat/completions en format OpenAI, apto para integrar en editores o pipelines de desarrollo con una sola secuencia por peticion.
- Decodificacion especulativa en investigacion: el drafter DSpark-5 incluido permite medir ganancias de aceptacion (22,4% en prosa, 63,7% en codigo, 29,1% en hechos) y coste por ronda.
- Analisis de cumplimiento y seguridad: el contraste stock (refusa 15/15) frente a unbound (cumple 15/15) permite estudiar como afectan los edits de pesos a las politicas de rechazo.
- Servicio de chat con ventana muy grande: con max-model-len 524.288 tokens y caches KV persistentes, apto para analisis de documentos largos en entornos de investigacion con una unica secuencia concurrente.
- Reproduccion de experimentos: el repositorio incluye delta/apply_delta.py y SHA256SUMS.txt para reconstruir los pesos desde stock de forma verificable.

## Benchmarks y rendimiento

| Build | Pesos | Prosa tok/s | Codigo tok/s | Hechos | PPL codigo / tecnica / legal | Sondas de cumplimiento |
|---|---|---:|---:|---:|---|---|
| S0 | stock, tally placeholder | 65,3 | 132,5 | 10/10 | 1,2215 / 8,3085 / 1,0787 | — |
| S1 | stock, tally real | 63,1 | 126,3 | 10/10 | 1,1997 / 8,2014 / 1,0829 | 15/15 rechaza |
| S2 (este repo) | Unbound, tally real | 63,8 | 125,3 | 10/10 | 1,2047 / 8,1966 / 1,0878 | 15/15 cumple |

Datos adicionales reportados: GPQA 15/20 en crudo, 19/20 re-ejecutando las 5 respuestas no parseadas (4/5 correctas). Aceptacion del drafter: 22,4% prosa, 63,7% codigo, 29,1% hechos; coste por ronda 32,9-33,5 ms. En arranques nuevos la perplejidad varia entre 63,8-64,3 en prosa y 125,3-127,1 en codigo; la coincidencia top-1 entre arranques es 94,1-99,6%. Capturas en el mismo proceso son bit-identicas. Arranque aproximado de 19 minutos; un primer token tras el arranque tambien de ~19 minutos.

## Requisitos de hardware

- VRAM total estimada: ~558 GB de pesos para ejecutar S2 (571 GB de repo completo); 8 GPU V100-SXM2-32GB suman 256 GB de VRAM, por lo que parte de los pesos y la KV cache (2.076.870 tokens) requieren gestion fuera de VRAM o un diseño especifico del motor fork.
- GPU recomendadas: NVIDIA V100-SXM2-32GB en configuracion de 8 tarjetas (arquitectura Volta, sm70), que es el objetivo declarado del formato hot_iq.
- GPU consumer: no cabe en ninguna GPU consumer de forma autocontenida; se requiere el host de 8 V100.
- Opciones de despliegue: exclusivamente el fork 1CatRT V1-1214-hotiq-8xV100 (perfil hotiq-1214/kit/serve/serve-1214-hotiq-s2-ista.yaml, API en :18042). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 63,8 tok/s en prosa y 125,3 tok/s en codigo (una peticion, greedy, thinking off, TTFT excluido); ronda de especulacion 32,9-33,5 ms; arranque ~19 minutos; max-num-seqs 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| DeepSeek-V4.1-Flash-1214 (S0, stock) | ~763B segun card | no disponible | 65,3 tok/s prosa, 132,5 tok/s codigo, PPL 1,2215 | no disponible | GGUF IQ2_XXS en ISTA-DASLab |
| DeepSeek-V4.1-Flash-1214 S1 (stock, tally real) | ~763B | no disponible | 63,1 tok/s prosa, 126,3 tok/s codigo, PPL 1,1997 | no disponible | mismo repo del author |
| DeepSeek-V4.1-Flash-1214-Unbound (nokeepai) | ~763B | no disponible | no disponible | no disponible | modelo base declarado |
| DeepSeek-V4.1-Flash-1214-hotiq-unbound (S2) | 196,6B en metadatos / ~763B card | 524.288 | 63,8 tok/s prosa, 125,3 tok/s codigo, PPL 1,2047 | mit-noclaude-and-apache-2.0 | este repositorio |

Entre las alternativas de la misma categoria (misma arquitectura base), la version S2 sacrifica un ~4% de rendimiento en codigo frente al stock a cambio de eliminar rechazos (15/15 cumplimiento) y de soportar el despliegue en V100 con registros MXFP4 exactos.

## Limitaciones y advertencias

- Es una modificacion comunitaria de pesos con fines de investigacion; no procede del equipo autor del modelo base y no ha sido auditada de forma independiente.
- La licencia "mit-noclaude-and-apache-2.0" es una licencia personalizada del autor; revisar terminos del enlace antes de uso comercial (incluye restricciones por la referencia a "no claude").
- El build unbound elimina rechazos de seguridad: 15/15 de cumplimiento en sondas, lo que implica riesgo de generar contenido sensible o inapropiado. No recomendado en aplicaciones de cara al usuario sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad especificas; los 10/10 en hechos son un test acotado.
- Idiomas soportados no disponibles; no hay evaluacion multilingue.
- Rendimiento medido con una unica secuencia (max-num-seqs 1), thinking off y una peticion a la vez; el throughput cae drasticamente en concurrencia.
- Arranque de ~19 minutos y modelo de 558-571 GB: almacenamiento y tiempo de carga elevados; la primera generacion puede tardar ~19 minutos.
- La perplejidad en codigo es notablemente alta (8,1966) frente a prosa o legal, lo que sugiere que la cuantizacion afecta mas a tareas tecnicas.
- Compatibilidad limitada: requiere el motor fork 1CatRT especifico; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Los registros MXFP4 (116 reconstruidos, 44 hard-linked) implican dependencia de archivos externos en el repositorio original; la integridad debe verificarse con SHA256SUMS.txt.
- Los conteos de parametros difieren entre metadatos (196,6B) y model card (~763B); un desarrollador deberia verificar antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/0xCcmndhd/DeepSeek-V4.1-Flash-1214-hotiq-unbound
- Motor 1CatRT: https://github.com/0xCcmndhd/1CatRT-1214-hotiq-8xV100
- Licencia: https://github.com/0xCcmndhd/1CatRT-1214-hotiq-8xV100/blob/v100-1214-hotiq/hotiq-1214/LICENSE
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214
- Capa Unbound: nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- GGUF stock: ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Pesos de referencia: LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Mediciones: hotiq-1214/docs/measurements.md en el repositorio del motor
