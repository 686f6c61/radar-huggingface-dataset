# 1bit-MONSTER/Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP

## Resumen

Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP es un paquete GGUF listo para ejecutar de la variante Flash-Next de la familia Qwen3.8, un modelo MoE de aproximadamente 175.000 millones de parametros totales con 512 expertos y routing top-10. Lo publica el usuario 1bit-MONSTER y combina dos artefactos que Unsloth distribuye por separado: la cuantizacion dinamica UD-Q4_K_XL del modelo base (en cuatro shards) y la cabeza de borrador MTP (multi-token prediction) en Q8_0, pensada para decodificacion especulativa.

El interes practico del repositorio no esta en los pesos —que no son nuevos— sino en la receta: documenta la combinacion de cuantizacion y drafter que el autor midio como el punto dulce de velocidad para Qwen3.8 Flash-Next en hardware AMD de consumo (iGPU Strix Halo), pasando de unos 26 tok/s a 40-49 tok/s al activar la cabeza MTP con `--spec-draft-n-max 3`. Incluye tambien metricas de calidad frente a Q8_0 (KLD 0.00672, same top-p 92,641 %) y advierte explicitamente de que el origen exacto de los ficheros es `provenance-unrecorded`.

Es relevante ahora porque demuestra una via viable para servir un MoE de ~175B en un equipo con unos 110 GB de RAM residente sin GPU dedicada de datacenter, a costa de una perdida de fidelidad medible pero acotada en la cola inferior de la distribucion de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer, arquitectura declarada en metadatos GGUF como `qwen4exp` (512 expertos, routing top-10) |
| Parametros totales | 176.943.899.520 (~176,9B) segun metadatos del Hub |
| Parametros activos | no disponible (la model card indica top-10 sobre 512 expertos, sin cifra de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Dynamic 2.0 de Unsloth) para el modelo base; Q8_0 para la cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | GGUF (4 shards para el modelo base + 1 fichero MTP) |
| Tamano del repositorio | 115,5 GB |
| Modelo base | Qwen/Qwen3.8-Flash-Next; cuantizacion derivada de unsloth/Qwen3.8-Flash-Next-GGUF |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de ~176,9B parametros totales con 512 expertos y seleccion top-10 por token, segun la descripcion del autor. Los metadatos GGUF de shard 1 declaran `general.name = Qwen3.8 Flash Next` y `general.architecture = qwen4exp`, pero no incluyen campo `general.quantized_by`. Este repositorio no entrena ni afina pesos: empaqueta la cuantizacion UD-Q4_K_XL de Unsloth junto con su cabeza MTP correspondiente en Q8_0, un modulo de prediccion multi-token que actua como drafter en decodificacion especulativa.

La innovacion tecnica destacable es precisamente el uso de esa cabeza MTP como drafter nativo en llama.cpp (`--spec-type draft-mtp -md MTP/mtp-Qwen3.8-Flash-Next-Q8_0.gguf -ngld 99 --spec-draft-n-max 3`). El autor senala que, en el momento de la medicion (24 de septiembre de 2026), el `llama.cpp` upstream no podia cargar la cabeza `qwen4exp` de forma independiente por un error de tensores (`check_tensor_dims: output_hc_norm.weight not found`), por lo que hubo de compilar la rama `qwen4exp/mtp` de `danielhanchen/llama.cpp`. El fix upstream (`ggml-org#28243`) se incorporo despues al motor propio del autor (PR #110), pero la ruta nativa no se ha vuelto a verificar. No se dispone de datos de entrenamiento: numero de tokens, composicion del dataset ni uso de RLHF/DPO no estan disponibles.

## Capacidades

- Generacion de texto conversacional en formato GGUF, orientado a despliegue local.
- Decodificacion especulativa mediante cabeza MTP, con aceleracion medida de 26 tok/s a 40-49 tok/s en Strix Halo.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.8 Flash-Next, sin detalle cuantificado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Servicio local de un MoE de ~176B en una estacion de trabajo con iGPU AMD Strix Halo: el paquete esta medido especificamente para ese escenario, con ~110 GB de RAM residente para pesos y 40-49 tok/s de decodificacion al activar la cabeza MTP.
- Aceleracion de inferencia en llama.cpp: la combinacion UD-Q4_K_XL + MTP Q8_0 con `--spec-draft-n-max 3` es la configuracion que el autor reporta como mas rapida de toda la familia Qwen3.8; util para reducir latencia percibida en generacion interactiva.
- Evaluacion de calidad de cuantizaciones: el repositorio publica PPL (3,3346 frente a 3,3139 de Q8_0), KLD medio (0,00672), RMS Δp (7,795 %) y same top-p (92,641 %), lo que permite comparar el impacto de Q4_K_XL frente a una referencia Q8_0 en el mismo modelo.
- Despliegue con presupuesto de memoria ajustado: las variantes documentadas `-ot per_layer_token_embd=CPU` (libera ~27 GB, baja a 17-23 tok/s) y `--cpu-moe` (10-17 tok/s) permiten operar en maquinas con menos RAM a cambio de throughput.
- Experimentacion con decodificacion especulativa en arquitecturas MoE: el bundle sirve como caso reproducible para estudiar el efecto del drafter MTP y del parametro `--spec-draft-n-max` (3 frente a 5, donde 5 resulto mas lento).
- Prototipado de asistentes conversacionales de gran tamano en entornos sin GPU de datacenter, aceptando la perdida de fidelidad en la cola inferior de tokens (same top-p 92,641 % frente a Q8_0).

## Benchmarks y rendimiento

Metricas de calidad medidas el 2026-12-06 con `-c 512 -b 512 --chunks 64`, `-ngl 0 --no-repack`, CPU, 64/64 chunks, frente a `unsloth/Qwen3.8-Flash-Next-GGUF` Q8_0 en el commit `f5d175de`:

| Metrica | Valor | Referencia |
|---|---|---|
| PPL | 3,3346 ± 0,0547 | Q8_0: 3,3139 ± 0,054 |
| KLD medio | 0,00672 ± 0,00312 | Q8_0 |
| RMS Δp | 7,795 ± 0,152 % | Q8_0 |
| Same top-p | 92,641 ± 0,204 % | Q8_0 (umbral del autor: 95 %) |
| Median Δp | −0,003 % (cola 1 %: −27,7 %; cola 0,1 %: −60,0 %; minimo −85,8 %) | Q8_0 |

Rendimiento medido en Strix Halo:

| Prueba | Resultado | Estado MTP |
|---|---|---|
| Decodificacion, UD-Q4_K_XL residente | ~26 tok/s | desactivado |
| Decodificacion con cabeza MTP | 40-49 tok/s | activado, `--spec-draft-n-max 3` |
| Decodificacion con `-ot per_layer_token_embd=CPU` (~27 GB liberados) | 17-23 tok/s | desactivado |
| Decodificacion con `--cpu-moe` | 10-17 tok/s | desactivado |
| Prefill | no medido | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica del orden de 110 GB residentes solo para los pesos; el repositorio ocupa 115,5 GB (shards de 10,9 MB, 49,86 GB, 49,38 GB y 12,09 GB mas la cabeza MTP de 4,14 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada; las mediciones se hicieron en iGPU AMD Strix Halo y en CPU (`-ngl 0`).
- Cabe en GPU de consumo: no disponible como dato medido; con ~110 GB de pesos no cabe en GPUs de consumo actuales sin offload.
- Opciones de despliegue: llama.cpp (rama `qwen4exp/mtp` de `danielhanchen/llama.cpp` para las cifras reportadas), motor propio `1bit serve --mtp`, y ruta GGUF del motor 1bit. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 26 tok/s sin MTP, 40-49 tok/s con MTP y draft n-max 3, 17-23 tok/s con `-ot per_layer_token_embd=CPU`, 10-17 tok/s con `--cpu-moe`; prefill sin medir.
- Nota de memoria: la referencia BF16 completa (335 GiB en safetensors) no cabe en la maquina de medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP (este) | ~176,9B totales, MoE 512 expertos top-10 | no disponible | Same top-p 92,641 % y KLD 0,00672 frente a Q8_0 | qwen-community-1.0 | GGUF en Hugging Face, 739 descargas |
| unsloth/Qwen3.8-Flash-Next-GGUF (Q8_0) | mismo modelo base | no disponible | referencia de calidad en las mediciones del autor | qwen-community-1.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-Flash-Next (BF16) | ~176,9B totales | no disponible | referencia completa, 335 GiB safetensors | qwen-community-1.0 | safetensors en Hugging Face |

No se dispone de datos de rendimiento ni de contexto de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: same top-p de 92,641 % frente a Q8_0, por debajo del 95 % que fijan como barra; la divergencia se concentra en el ~5 % inferior de tokens, con colas de hasta −85,8 % en Δp.
- La comparacion de calidad es contra Q8_0, no contra BF16: no existe GGUF BF16 y la referencia completa (335 GiB) no cabe en la maquina de medicion.
- Procedencia no registrada: el autor declara `provenance-unrecorded`; no puede afirmar el comando de cuantizacion ni el sha256 de origen, y ninguna revision de `unsloth/Qwen3.8-Flash-Next-GGUF` publica exactamente esos bytes (comprobado el 2026-12-01 sobre 42 commits). Los unicos anclajes son los sha256 por fichero del propio repositorio.
- Ruta de ejecucion no reverificada: las cifras se obtuvieron con la rama `qwen4exp/mtp` de `danielhanchen/llama.cpp`; la ruta nativa del motor 1bit (`1bit serve --mtp`) incorpora el fix upstream pero no se ha vuelto a medir por riesgo de OOM.
- Consumo de memoria elevado: ~110 GB residentes para los pesos; las alternativas de offload reducen el throughput a 10-23 tok/s.
- Prefill sin medir: no hay dato de latencia de prefill para este bundle.
- Licencia `qwen-community-1.0`: es una licencia comunitaria con condiciones especificas; deben revisarse antes de uso comercial.
- Idiomas soportados no disponibles: el campo de idiomas del Hub esta vacio, por lo que no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion disponible; son los heredados del modelo base Qwen3.8 Flash-Next.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-Flash-Next-UD-Q4_K_XL-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizaciones de referencia: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Coleccion de variantes Qwen3.8 de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Issue de seguimiento de calidad: https://github.com/1bit-MONSTER/engine/issues/3723
- Fix upstream en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/28243
- Rama con soporte MTP: https://github.com/danielhanchen/llama.cpp (rama `qwen4exp/mtp`)
