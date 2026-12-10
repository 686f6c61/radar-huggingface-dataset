# MyBrainz/Qwen4-35B-A3B-AWQ-W4A16

## Resumen

MyBrainz/Qwen4-35B-A3B-AWQ-W4A16 es una cuantizacion selectiva AWQ W4A16 del modelo Qwen/Qwen4-35B-A3B, desarrollada por el usuario MyBrainz. El objetivo es desplegar un modelo MoE de gran tamano en una unica GPU A100 de 40 GB para cargas de trabajo de generacion de texto centradas en coreano. La cuantizacion no cubre todo el modelo: solo se empaquetan 30.720 proyecciones de expertos enrutados, mientras que el resto de componentes se preservan en sus formatos originales o se gestionan por separado.

El checkpoint parte de la revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb` del modelo base y se ha calibrado con una mezcla del 75% coreano y 25% ingles (384 y 128 muestras de Wikipedia, respectivamente), con 256 tokens por muestra y un total de 131.072 tokens de calibracion. La cuantizacion se realizo con GPTQModel 7.15.0 usando AWQ_TORCH, W4A16, punto cero asimetrico, tamano de grupo 128 y formato GEMM.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion selectiva para MoE que permite servir modelos de ~56.800 millones de parametros totales en hardware de 40 GB; por otro, es un ejemplo de release que no constituye una distribucion de runtime lista para usar, sino un checkpoint que requiere un runtime especifico (vLLM nativo de Qwen4 con backend Marlin MoE y offload a CPU) para reproducir las mediciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | 8.192 tokens en el perfil de serving validado; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | AWQ W4A16, grupo 128, asimetrico, formato GEMM; solo 30.720 proyecciones de expertos enrutados empaquetadas |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 (Copyright 2026 Alibaba Cloud, modelo base) |
| Formato de pesos | safetensors (8 shards, 65.970.060.320 bytes totales; payload de tensores 65.957.287.416 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4. Esta version es una derivacion cuantizada: no se ha reentrenado ni afinado, sino que se han aplicado tecnicas de cuantizacion post-entrenamiento sobre el checkpoint original. Concretamente, se usa GPTQModel 7.15.0 con el algoritmo AWQ_TORCH en modo W4A16 (pesos de 4 bits, activaciones de 16 bits), punto cero asimetrico, tamano de grupo 128 y formato GEMM. La auditoria estructural del export registro 92.160 tensores empaquetados sobre un total de 93.419 tensores.

La innovacion principal es la cuantizacion selectiva: solo se empaquetan las proyecciones de los expertos enrutados (30.720 proyecciones), mientras que el resto de componentes del modelo se preservan o se gestionan por separado. Esto reduce el impacto en calidad de las partes mas sensibles del modelo. La calibracion se realizo con 512 muestras (384 coreanas y 128 inglesas) de Wikipedia, exactamente 256 tokens por muestra, sumando 131.072 tokens. La distribucion de calibracion 75:25 hacia coreano es una decision de diseno, no una prueba de mejora de calidad. No se documenta en la model card el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles (pipeline `text-generation`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Capacidad de mezcla de expertos con enrutamiento selectivo, lo que permite activar solo una fraccion de parametros por token.
- Soporte de contexto de hasta 8.192 tokens en el perfil de serving validado.
- Capacidad de servir con concurrencia de 8 secuencias y hasta 8.192 tokens por lote.
- Vision y MTP (multi-token prediction) deshabilitados en el perfil de texto probado; no se certifica su funcionamiento en esta cuantizacion.
- El constraint de salida solo en coreano es una politica externa (procesador de logits y gateway), no una propiedad de los pesos.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con hasta 8.192 tokens de contexto y 8 secuencias concurrentes, adecuado para centros de soporte que operan principalmente en coreano y necesitan un unico A100 de 40 GB.
- Generacion de contenido editorial en coreano: redaccion y resumen de articulos, con la ventaja de que la calibracion esta ponderada al 75% hacia coreano, lo que reduce el riesgo de degradacion en ese idioma tras la cuantizacion.
- Servicio de chat interno con presupuesto de GPU limitado: el perfil validado (33,38 GiB de VRAM pico en A100 40 GB con offload a CPU) permite desplegar un modelo de ~56.800 millones de parametros totales en hardware de gama alta pero no ilimitado.
- Traduccion y adaptacion ko-en: al soportar ambos idiomas y estar calibrado en una mezcla bilingue, puede usarse para tareas de traduccion o parafraseo entre coreano e ingles.
- Procesamiento por lotes de documentos cortos: con 8.192 tokens por lote y 8 secuencias concurrentes, es adecuado para clasificacion, extraccion o resumen de documentos de longitud media en coreano.
- Prototipado e investigacion sobre cuantizacion MoE: el checkpoint y su documentacion (RUNTIME.md, benchmarks R25) sirven como referencia reproducible para estudiar el impacto de la cuantizacion selectiva de expertos en modelos MoE.
- Despliegue en entornos con memoria de host disponible: el uso de offload a CPU para Engram y la ausencia de offload a disco en inferencia permiten servir el modelo en un solo nodo con RAM de host suficiente, aunque el minimo de RAM no esta verificado.

## Benchmarks y rendimiento

Los datos publicados son observaciones operativas de un benchmark sintetico corto (R25), no puntuaciones estandarizadas de calidad. Se ejecutaron 8 peticiones por oleada en una A100 40 GB para el modelo principal mas offload a CPU, con otra carga presente en una segunda GPU.

| Concurrencia | Peticiones OK | TTFT mediana de servicio | TTFT mediana en cola | P95 extremo a extremo | Paradas por longitud |
|---:|---:|---:|---:|---:|---:|
| 1 | 16/16 | 110 ms | 1.670 ms | 4,477 s | 1 |
| 2 | 16/16 | 125 ms | 1.077 ms | 3,113 s | 2 |
| 4 | 16/16 | 182 ms | 412 ms | 2,212 s | 0 |
| 8 | 144/144 | 238 ms | 241 ms | 1,713 s | 10 |

Datos adicionales: 192/192 peticiones completadas a nivel de API, 13 alcanzaron el limite de longitud de salida, seis comprobaciones de respuesta exacta pasaron y un prompt de 6.091 tokens devolvio la respuesta esperada. El segmento sostenido duro unos 27 segundos. El rendimiento agregado de primera oleada fue de 194,83 tokens/s con concurrencia 8. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 33,38 GiB (34.179 MiB) de pico en la GPU principal para el perfil validado, con 6.262 MiB libres en el minimo observado. No se afirma que los 65,97 GB del checkpoint completo quepan en 40 GB de VRAM.
- GPU recomendada: una A100 de 40 GB para el modelo principal, con offload a CPU para Engram. El checkpoint completo no cabe en una sola GPU consumer.
- GPU consumer: no se certifica su funcionamiento en GPUs consumer; el tamano del checkpoint (65,97 GB) y el perfil de memoria observado lo hacen inviable en tarjetas de 24 GB o menos sin cuantizacion adicional.
- Opciones de despliegue: vLLM nativo de Qwen4 con `--quantization auto_awq`, `--moe-backend marlin`, `--tokenizer-mode qwen4`, `--language-model-only` y configuracion de Engram con `cpu_offload` activado, `disk_offload` desactivado y `dp_shared_memory` desactivado. Cache KV en BF16 y tensor parallel size 1. No se certifica la carga en runtimes genericos.
- Tokenizer: debe usarse el tokenizer de referencia original de Qwen4 fijado a la revision upstream, no el tokenizer fast del candidato.
- Latencia y throughput: TTFT mediana de servicio entre 110 ms (concurrencia 1) y 238 ms (concurrencia 8); P95 extremo a extremo entre 1,713 s y 4,477 s; throughput agregado de 194,83 tokens/s a concurrencia 8.
- RAM de host: el minimo no esta verificado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MyBrainz/Qwen4-35B-A3B-AWQ-W4A16 | 56,82B (MoE) | 8.192 tokens (perfil validado) | AWQ W4A16 selectiva | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | BF16 original | Apache-2.0 | Hugging Face |
| Alternativas MoE cuantizadas de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estandarizados ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El checkpoint puede alucinar, truncar respuestas o producir respuestas incorrectas.
- No es una garantia independiente de salida solo en coreano; esa restriccion depende de un procesador de logits y una politica de gateway externos que no se incluyen en el release.
- No se ha establecido una comparacion estandarizada de precision antes y despues de la cuantizacion.
- No se ha realizado una evaluacion con documentos reales para RAG.
- La distribucion de calibracion (75% coreano) es una decision de diseno, no una prueba de mejora de calidad.
- La carga independiente en runtimes genericos, la paridad de calidad con BF16, el minimo de RAM de host y la reproduccion independiente del benchmark no estan verificados.
- Vision, MTP, contexto superior a 8K y hardware alternativo no estan certificados.
- No se certifica el soporte de tool calling ni de agentes multi-paso.
- El release es un checkpoint, no una distribucion de runtime lista para usar; requiere un runtime nativo especifico de Qwen4.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El modelo esta pensado para cargas centradas en coreano; el rendimiento en otros idiomas distintos del ingles no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MyBrainz/Qwen4-35B-A3B-AWQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: `c06f0c19d9411aba77f8d5948f69ae825c7161cb`
- Guia de runtime: RUNTIME.md (referenciada en la model card, incluida en el repositorio)
- GPTQModel 7.15.0: no disponible enlace directo en la informacion proporcionada
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
