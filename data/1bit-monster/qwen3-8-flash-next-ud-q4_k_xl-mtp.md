# 1bit-MONSTER/Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP

## Resumen

Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP es un paquete GGUF publicado por el usuario 1bit-MONSTER que reúne dos artefactos ya existentes: la cuantización dinámica UD-Q4_K_XL de Unsloth del modelo Qwen3.8-Flash-Next (un MoE de aproximadamente 175 000 millones de parámetros totales, 512 expertos con top-10 activos) y su cabeza de predicción multi-token (MTP) complementaria en Q8_0. El objetivo del repositorio no es introducir pesos nuevos, sino documentar y empaquetar la combinación de cuantización y borrador especulativo que el autor midió como el punto óptimo de velocidad de decodificación en hardware AMD de consumo (iGPU Strix Halo).

Con 176 943 899 520 parámetros en los metadatos del Hub y un tamaño de repositorio de 115,5 GB repartido en cuatro shards del modelo base más un fichero MTP, este paquete está pensado para ejecuciones locales en llama.cpp o en el motor propio del autor (1bit engine) mediante decodificación especulativa. La combinación reportada eleva la decodificación de ~26 tok/s (solo el modelo residente) a 40–49 tok/s al activar la cabeza MTP con `--spec-draft-n-max 3`.

Su relevancia ahora reside en dos puntos: por un lado, permite servir un MoE de ~175B en una máquina con ~110 GB de memoria residente, algo fuera del alcance de cuantizaciones de menor compresión; por otro, el autor es explícito sobre las limitaciones de la cuantización (concordancia top-1 del 92,64 % frente a Q8_0, por debajo del umbral del 95 % que él mismo fija) y sobre la procedencia no registrada de los bytes publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`general.architecture = qwen4exp` según metadatos GGUF) |
| Parametros totales | 176 943 899 520 (~175B) |
| Parametros activos | no disponible (modelo base con 512 expertos, top-10 activos según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Dynamic 2.0 de Unsloth) para el modelo base; Q8_0 para la cabeza MTP |
| Idiomas soportados | no disponibles |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | GGUF (4 shards del modelo base + 1 fichero MTP) |

Detalles adicionales del bundle:

| Fichero | Tamano | SHA-256 (prefijo) |
|---|---|---|
| `UD-Q4_K_XL/…-00001-of-00004.gguf` | 10 946 624 B | `4448186216b3af4c…` |
| `UD-Q4_K_XL/…-00002-of-00004.gguf` | 49 859 583 136 B | `3f342f1c1580473f…` |
| `UD-Q4_K_XL/…-00003-of-00004.gguf` | 49 376 141 504 B | `56758f40269cad5c…` |
| `UD-Q4_K_XL/…-00004-of-00004.gguf` | 12 087 983 520 B | `753bda48b98ba4f1…` |
| `MTP/mtp-Qwen3.8-Flash-Next-Q8_0.gguf` | 4 137 429 120 B | `cd87e5d1a4dadaee…` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, un MoE de aproximadamente 175B parámetros con 512 expertos y top-10 activos por token, según describe la model card del paquete. Los metadatos GGUF del primer shard identifican la arquitectura como `qwen4exp`. La cabeza MTP es un borrador de predicción multi-token entrenado para coincidir con el modelo base y habilitar decodificación especulativa en llama.cpp (`--spec-type draft-mtp`). Este repositorio no aporta entrenamiento nuevo: es un empaquetado de artefactos que Unsloth publica por separado en `unsloth/Qwen3.8-Flash-Next-GGUF`.

El autor advierte de que la procedencia exacta de los bytes está sin registrar (`provenance-unrecorded`): no existe un comando de cuantización ni un SHA-256 de origen verificable, y ningún commit de los 42 revisados en `unsloth/Qwen3.8-Flash-Next-GGUF` publica exactamente estos ficheros (el shard 1 actual mide 6 bytes menos y los shards 2–4 difieren en tamaño). Los SHA-256 por fichero incluidos en la tabla anterior son el único anclaje disponible. No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional: el paquete está etiquetado como `conversational` y es compatible con endpoints.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3.8-Flash-Next, si bien la model card de este repositorio no las detalla.
- Decodificación especulativa mediante cabeza MTP: acelera la generación activando un borrador multi-token con `--spec-type draft-mtp -md MTP/mtp-Qwen3.8-Flash-Next-Q8_0.gguf -ngld 99 --spec-draft-n-max 3`.
- Inferencia en CPU y en iGPU AMD (Strix Halo) mediante llama.cpp; el autor reporta resultados medidos en CPU con `-ngl 0 --no-repack`.
- Soporte de descarga parcial de capas a CPU: `-ot per_layer_token_embd=CPU` libera ~27 GB a costa de rendimiento; `--cpu-moe` descarga los expertos a CPU.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de ~175B en estación de trabajo con iGPU Strix Halo: el bundle permite ejecutar el modelo con ~110 GB de memoria residente y decodificar a 40–49 tok/s con la cabeza MTP activa, un rendimiento viable para uso interactivo.
- Aceleración de generación en llama.cpp: cualquier despliegue que ya sirva Qwen3.8-Flash-Next en GGUF puede añadir la cabeza MTP y el flag `--spec-type draft-mtp` para reducir la latencia por token en tareas de generación larga.
- Evaluación de cuantizaciones: el repositorio publica métricas reproducibles (PPL, KLD, same top-1 frente a Q8_0) que sirven como referencia para comparar el impacto de UD-Q4_K_XL en la distribución de salida del modelo.
- Prototipado de asistentes conversacionales en local: la etiqueta `conversational` y la compatibilidad con endpoints permiten montar un servidor OpenAI-compatible en llama.cpp sin depender de API externa.
- Escenarios con restricción de memoria: `-ot per_layer_token_embd=CPU` (17–23 tok/s, ~27 GB liberados) y `--cpu-moe` (10–17 tok/s) ofrecen modos degradados para máquinas con menos RAM que la necesaria para mantener todo el modelo residente.
- Reproducción de benchmarks de decodificación especulativa: el bundle documenta los flags exactos y los resultados por configuración, útil para validar implementaciones propias de MTP en llama.cpp o en motores derivados.
- Despliegue en el motor 1bit engine: el autor indica que `1bit serve --mtp` debería funcionar tras integrar el fix upstream `ggml-org#28243`, aunque advierte de que esa ruta nativa no se ha vuelto a verificar.

## Benchmarks y rendimiento

Métricas de calidad reportadas por el autor (medidas el 2026-12-06, `-c 512 -b 512 --chunks 64`, `-ngl 0 --no-repack`, CPU, 64/64 chunks, frente a `unsloth/Qwen3.8-Flash-Next-GGUF` Q8_0 @ `f5d175de`):

| Metrica | Valor | Referencia |
|---|---|---|
| PPL | 3,3346 ± 0,0547 | Q8_0 base: 3,3139 ± 0,054 |
| KLD media | 0,00672 ± 0,00312 | Q8_0 base |
| RMS Δp | 7,795 ± 0,152 % | Q8_0 base |
| Same top-p | 92,641 ± 0,204 % | Q8_0 base (umbral propio del autor: 95 %) |
| Median Δp | −0,003 % | Q8_0 base (cola 1 %: −27,7 %; cola 0,1 %: −60,0 %; mínimo: −85,8 %) |

Rendimiento de decodificación medido en Strix Halo:

| Prueba | Resultado | Estado MTP |
|---|---|---|
| Decode con UD-Q4_K_XL residente | ~26 tok/s | desactivado |
| Decode con cabeza MTP | 40–49 tok/s | activado (`--spec-type draft-mtp`, draft n-max 3) |
| Decode con `-ot per_layer_token_embd=CPU` (~27 GB liberados) | 17–23 tok/s | desactivado |
| Decode con `--cpu-moe` | 10–17 tok/s | desactivado |
| Prefill | no medido | — |

El autor señala que `--spec-draft-n-max 5` resultó más lento que 3. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la información proporcionada; el modelo base Qwen3.8-Flash-Next no incluye resultados en este paquete.

## Requisitos de hardware

- VRAM/RAM estimada: ~110 GB residentes solo para los pesos del modelo base en UD-Q4_K_XL (el autor menciona ~109 GB para el conjunto). Con `-ot per_layer_token_embd=CPU` se liberan ~27 GB; con `--cpu-moe` se descargan los expertos a CPU.
- Hardware medido: iGPU AMD Strix Halo, ejecutando en CPU con `-ngl 0 --no-repack` y, para los resultados con MTP, compilación desde la rama `qwen4exp/mtp` de `danielhanchen/llama.cpp`.
- GPU recomendadas: no disponible. El repositorio no documenta resultados en A100, H100 ni RTX 4090; el tamaño del conjunto (~115,5 GB en disco) excede la VRAM de GPUs de consumo.
- Cabe en GPU de consumo: no con los pesos completos; las configuraciones parciales (`-ot per_layer_token_embd=CPU`, `--cpu-moe`) están orientadas a máquinas con memoria unificada grande o mucha RAM de sistema.
- Opciones de despliegue: llama.cpp (ruta GGUF), 1bit engine (`1bit serve --mtp`), y la rama `danielhanchen/llama.cpp` `qwen4exp/mtp` para la cabeza MTP. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: decodificación de ~26 tok/s sin MTP y 40–49 tok/s con MTP en Strix Halo; prefill no medido. El autor advierte de que la ruta nativa del motor 1bit no se ha vuelto a verificar tras integrar el fix upstream `ggml-org#28243`.
- Advertencia de memoria: el autor indica que el benchmark no se repitió en la build nativa por el riesgo de OOM en una máquina compartida; se necesita espacio de RAM suficiente (~110 GB) para evitar ese riesgo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP (este repo) | ~175B totales (MoE, 512 expertos, top-10) | no disponible | GGUF + MTP | qwen-community-1.0 | Empaquetado por 1bit-MONSTER |
| unsloth/Qwen3.8-Flash-Next-GGUF (Q8_0) | ~175B totales | no disponible | GGUF | qwen-community-1.0 | Repositorio público de Unsloth |
| Qwen/Qwen3.8-Flash-Next (BF16, 335 GiB safetensors) | ~175B totales | no disponible | safetensors | qwen-community-1.0 | Repositorio oficial |

Diferencias clave frente a Q8_0 de Unsloth: este bundle usa UD-Q4_K_XL (~115,5 GB en disco) en lugar de Q8_0 y añade la cabeza MTP Q8_0 (~4,1 GB), habilitando la decodificación especulativa. La PPL empeora de 3,3139 a 3,3346 y la concordancia top-1 baja al 92,64 % frente al umbral propio del autor del 95 %. No hay otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: same top-p del 92,64 % frente a Q8_0, con divergencia concentrada en la cola inferior (~5 %) de la distribución de tokens; el autor lo declara explícitamente como incumplimiento de su barra del 95 %.
- Referencia de calidad incompleta: no existe un GGUF BF16 y el safetensors completo (335 GiB) no cabe en la máquina de medida, por lo que no hay número de same top-1 frente al modelo en precisión completa.
- Procedencia no registrada: no hay comando de cuantización ni SHA-256 de origen verificable; ningún commit de `unsloth/Qwen3.8-Flash-Next-GGUF` publica exactamente estos bytes. Los SHA-256 por fichero son el único anclaje.
- Compatibilidad con llama.cpp upstream: en el momento de la última medición (2026-09-24), la rama upstream no cargaba la cabeza MTP `qwen4exp` por separado (`check_tensor_dims: output_hc_norm.weight not found`); fue necesario compilar desde `danielhanchen/llama.cpp` rama `qwen4exp/mtp`. El fix upstream `ggml-org#28243` se integró en la PR #110 del motor 1bit, pero el benchmark no se ha re-ejecutado en ella: la ruta nativa está sin verificar.
- Prefill no medido: no hay datos de latencia de prompt para este bundle.
- Requisitos de memoria muy altos: ~110 GB residentes solo para pesos; configuraciones alternativas degradan el rendimiento a 17–23 tok/s (`-ot per_layer_token_embd=CPU`) o 10–17 tok/s (`--cpu-moe`).
- Licencia: `qwen-community-1.0` con `license: other`; no se detallan en el repositorio las restricciones específicas de uso comercial, por lo que hay que consultar el fichero `LICENSE` y los términos de Qwen antes de desplegarlo en producción.
- Idiomas y sesgos: no se documentan idiomas soportados ni sesgos conocidos en la información proporcionada.
- Riesgo de alucinación: no se aportan evaluaciones de fiabilidad o alucinación; asumible el riesgo habitual de un modelo de esta escala cuantizado a Q4.
- Metadatos incompletos: sin pipeline declarado, sin lista de idiomas y sin `general.quantized_by` en los metadatos GGUF, lo que dificulta la trazabilidad en auditorías.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Colección de variantes Qwen3.8 de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Página del autor: https://huggingface.co/1bit-MONSTER
- Issue de seguimiento de calidad (engine#3723): https://github.com/1bit-MONSTER/engine/issues/3723#issuecomment-7453823125
- Fix upstream en ggml-org: https://github.com/ggml-org/llama.cpp/pull/28243
