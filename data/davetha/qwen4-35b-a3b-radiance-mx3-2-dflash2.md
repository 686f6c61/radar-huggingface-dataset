# davetha/Qwen4-35B-A3B-Radiance-MX3.2-DFlash2

## Resumen

Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 es una cuantización de precisión mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario davetha en Hugging Face. Se distribuye como contenedor del runtime Radiance 2.5.0 e incorpora los expertos enrutados (routed experts) del modelo MoE cuantizados con un esquema IQR-V4 de precisión mixta por capa, junto con el drafter de decodificación especulativa Qwen4-35B-A3B-Dflash2 de RadixArk ya fusionado en el contenedor.

El objetivo declarado es hacer caber el modelo en una GPU de 24 GB (o en una de 32 GB compartida con el escritorio) con 128K de contexto y 4 secuencias concurrentes, manteniendo todos los expertos residentes en VRAM. Según la model card, se verificó en una Radeon AI PRO R9700 con un presupuesto de 20 GiB de VRAM, obteniendo 280,5 tok/s de decodificación media en BetterBench quick (40/40 tareas), frente a 272 tok/s de una build IQ4R-V4 + DFlash2 en una sola tarjeta.

La relevancia de esta ficha radica en que documenta una técnica de cuantización guiada por divergencia KL medida, con asignación de bits por unidad (banda de 4 capas × proyección gate_up/down) resuelta mediante un problema de mochila exacto, lo que permite superar a una cuantización uniforme de 3 bits con solo 0,74 GiB adicionales de peso de expertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tronco híbrido: atención y capas SSM (referencias a `attn_qg` y `ssm_inz`), torre de visión y drafter de decodificación especulativa |
| Parámetros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (según el nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 131.072 tokens (128K), según la configuración de servicio incluida |
| Tipos de cuantización | Precisión mixta IQR-V4 por capa y proyección: expertos down a 4 bits en capas 4–19 y 24–31, 3 bits en el resto; todos los gate_up a 3 bits; entradas del tronco `attn_qg`/`ssm_inz` a 5 bits trellis; resto en int8 rotado; mixers y tabla n-gram en E4M3; torre de visión en bf16; lineales del drafter en int8 rotado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`) con recetas `.recipe` y configuración YAML de servicio |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales y 3B activos. La model card describe un tronco calibrado compartido entre todas las builds comparadas, con atención y capas de tipo SSM (los tensores de entrada del tronco se denominan `attn_qg` y `ssm_inz`), una torre de visión en bf16 y una tabla n-gram de aproximadamente 19 GiB que permanece en RAM del sistema. El contenedor incluye además el drafter Qwen4-35B-A3B-Dflash2 de RadixArk para decodificación especulativa.

La innovación principal es el método de selección de la mezcla de precisión. Se definieron 20 unidades (banda de 4 capas × proyección gate_up/down) y cada una se valoró sustituyéndola individualmente a 2, 3, 4 o 5 bits sobre una build uniforme, midiendo el cambio en divergencia KL (60 swaps en total). Con esos precios unitarios se resolvió una mochila exacta que minimiza la KL dentro del presupuesto de bytes. Los precios unitarios predicen las builds uniformes con un error del 3–9 %, y la build resultante midió ligeramente mejor que lo predicho. El formato de los expertos es IQR-V4 con trellis calculado y calibración GPTQ (rotación fwht128, act order, 2 bits con `tcq=15`). Radiance sirve una codificación por capa y proyección, por lo que la mezcla es por capa y no por experto.

La evaluación de calidad se realizó con el evaluador KL integrado de Radiance (`kld-record` / `kld-ref`, top-512 más cola) sobre 48 documentos reservados y 106.780 posiciones puntuadas, cubriendo código fuente, Q&A de código, tool calling, prosa técnica y documentos de contexto largo (~24K tokens), sin solapamiento con los datos de calibración.

## Capacidades

- Generación de texto y prosa técnica, con evaluaciones específicas de prosa en la medición de KL.
- Generación y comprensión de código fuente y Q&A de código.
- Tool calling / function calling, verificado en las comprobaciones de correctitud de la model card.
- Razonamiento multi-turno y contexto largo de hasta 128K tokens.
- Capacidades de visión, gracias a la torre de visión en bf16 incluida en el contenedor.
- Decodificación especulativa mediante el drafter DFlash2 fusionado, con ventana adaptativa (`draft-window: adaptive`).
- Despliegue con offload jerárquico de expertos a RAM fijada (pinned RAM) mediante `placement: expert_tiered`, con política LFU de calor que decae en el tiempo, copia anticipada de expertos para prefill y prefetch de la siguiente capa durante decode.
- Opciones adicionales de gestión de memoria: `expert-profile` + `expert-pin-top` para fijar expertos calientes, y `weights-disk-tier: true` para streaming de pesos fríos desde disco.
- No se documentan capacidades de audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto, con 4 secuencias concurrentes en un presupuesto de 20 GiB de VRAM, lo que permite mantener historiales largos de cliente sin truncar.
- Generación de código en producción: la build fue evaluada específicamente en código fuente y Q&A de código, y las comprobaciones de correctitud incluyen tool call, por lo que es adecuada para pipelines que requieren invocación de funciones.
- Asistentes de programación integrados en IDE: con 280,5 tok/s de decodificación media en una Radeon AI PRO R9700 y 128K de contexto, la latencia es compatible con autocompletado y edición asistida sobre repositorios grandes.
- Procesamiento de documentos largos: la evaluación KL incluyó documentos de ~24K tokens, y el contexto de 128K permite análisis de contratos, informes o expedientes completos en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de consumo: cabe en una tarjeta de 24 GB con todos los expertos en VRAM, o en una de 32 GB compartida con el escritorio, lo que habilita inferencia local de un MoE de 35B sin servidor dedicado.
- Servicio multiusuario de baja concurrencia: la configuración de referencia soporta 4 secuencias simultáneas con caché KV en int8 (`kv-cache-dtype: i8`), adecuada para equipos pequeños o entornos de desarrollo compartido.
- Inferencia con offload en entornos con RAM abundante: si se dispone de RAM del sistema, el modo `expert_tiered` permite ejecutar cuantizaciones mayores (por ejemplo IQ4R-V4 + DFlash2) en el mismo presupuesto de VRAM, manteniendo los expertos más usados en GPU.
- Análisis de imágenes combinado con texto: la torre de visión en bf16 permite tareas multimodales dentro del mismo contenedor.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son de divergencia KL frente al modelo bf16 y de rendimiento de decodificación.

Calidad (KL frente a bf16, menor es mejor; 48 documentos reservados, 106.780 posiciones):

| Build | Peso de expertos | Bits medios de expertos | KL media vs bf16 | Mediana | p99.9 | Top-1 match | PPL vs bf16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2R-V4 (uniforme 2 bits) | 8,90 GiB | 2,0 | 0,1365 | 0,0400 | 4,26 | 86,5 % | +4,34 % |
| MX2.8 | 11,90 GiB | 2,8 | 0,0682 | 0,0178 | 2,83 | 90,7 % | +0,92 % |
| IQ3R-V4 (uniforme 3 bits) | 12,66 GiB | 3,0 | 0,0558 | 0,0140 | 2,32 | 91,5 % | +0,77 % |
| MX3.2 (esta build) | 13,40 GiB | 3,2 | 0,0493 | 0,0123 | 2,42 | 92,0 % | +0,68 % |
| IQ4R-V4 (uniforme 4 bits) | 16,40 GiB | 4,0 | 0,0327 | 0,0077 | 1,49 | 93,5 % | +0,33 % |
| IQ5R-V4 (uniforme 5 bits) | 20,50 GiB | 5,0 | 0,0254 | 0,0058 | 1,10 | 94,2 % | +0,21 % |

Rendimiento de decodificación (BetterBench quick, un solo stream, Radeon AI PRO R9700 con presupuesto de 20 GiB de VRAM, 128K de contexto, 4 secuencias):

| Build | Tokens/s decodificación media | Tareas |
|---|---:|---:|
| MX3.2 + DFlash2 (esta build) | 280,5 | 40/40 |
| IQ4R-V4 + DFlash2 (una tarjeta) | 272 | no disponible |

## Requisitos de hardware

- VRAM estimada: 13,40 GiB para los expertos enrutados más aproximadamente 4 GiB para el resto del modelo en la tarjeta (tronco, lm_head, mixers, torre de visión y drafter), lo que da un total de aproximadamente 17,4 GiB. La configuración de servicio incluida fija un presupuesto de 20 GiB (`gpu-memory-mib: 20480`).
- La tabla n-gram de aproximadamente 19 GiB permanece en RAM del sistema, por lo que se necesita RAM del host adicional.
- GPU recomendadas: la build se verificó en una Radeon AI PRO R9700 con ROCm (tags `rocm`, `rdna4`). Está pensada para tarjetas de 24 GB o de 32 GB compartidas con el escritorio.
- Cabe en GPU de consumo de 24 GB con el presupuesto de 20 GiB configurado; no se documenta compatibilidad con tarjetas de menos VRAM en la información disponible.
- Opciones de despliegue: contenedor Docker `stilldeadcode/radiance:2.5.0` con configuración YAML; requiere `--device /dev/kfd`, `--device /dev/dri`, `--ulimit memlock=-1:-1` y los grupos `video` y `render`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 280,5 tok/s de decodificación media en un solo stream con la configuración de referencia.
- Offload: el modo `expert_tiered` permite mantener expertos en RAM fijada (`host-pool-mib: 16384` en el ejemplo, además de ~21 GiB para la tabla n-gram). En amdgpu, el total fijado está limitado a aproximadamente RAM − RAM/64 − 1,5 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL vs bf16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 (esta build) | 35B totales / 3B activos | 128K | 0,0493 KL media; 92,0 % top-1 | Apache 2.0 | Hugging Face, contenedor Radiance |
| Qwen4-35B-A3B-Radiance-IQ4.3R-RCO (rkcth) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 (davetha) | 35B totales / 3B activos | 128K | 0,0327 KL media; 93,5 % top-1 | Apache 2.0 | Hugging Face, contenedor Radiance |
| Qwen/Qwen4-35B-A3B (base bf16) | 35B totales / 3B activos | no disponible | referencia (0) | Apache 2.0 | Hugging Face |

Frente a IQ4R-V4-DFlash2, esta build sacrifica calidad (KL 0,0493 frente a 0,0327) a cambio de 3 GiB menos de peso de expertos (13,40 frente a 16,40 GiB), lo que permite caber en 20 GiB de VRAM con 128K de contexto. Frente a IQ3R-V4 uniforme, mejora la KL un 12 % con 0,74 GiB más de expertos.

## Limitaciones y advertencias

- La calidad se degrada respecto al modelo bf16: KL media de 0,0493, top-1 match del 92,0 % y un incremento de perplejidad del 0,68 %. No es equivalente al modelo original en precisión completa.
- La evaluación de calidad se limita a 48 documentos reservados y 106.780 posiciones en cinco dominios (código, Q&A de código, tool calling, prosa técnica y contexto largo); no hay benchmarks estándar publicados.
- La mezcla de precisión es por capa y proyección, no por experto, debido a que Radiance sirve una codificación por capa y proyección.
- Requiere el runtime Radiance 2.5.0 y ROCm en amdgpu; no se documenta soporte para CUDA ni para otros runtimes de inferencia.
- La tabla n-gram de ~19 GiB debe residir en RAM del sistema, lo que impone un requisito de memoria del host además de la VRAM.
- El offload a RAM fijada en amdgpu está limitado a aproximadamente RAM − RAM/64 − 1,5 GiB.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-06), por lo que no hay historial de uso en producción.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos de esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del runtime Radiance y del drafter DFlash2 no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-MX3.2-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build IQ4R-V4 + DFlash2 del mismo autor: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Build IQ4.3R-RCO de rkcth: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
