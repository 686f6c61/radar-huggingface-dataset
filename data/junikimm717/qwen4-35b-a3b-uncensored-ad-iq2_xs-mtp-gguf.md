# junikimm717/Qwen4-35B-A3B-Uncensored-AD-IQ2_XS-MTP-GGUF

## Resumen

`Qwen4-35B-A3B-Uncensored-AD-IQ2_XS-MTP-GGUF` es una cabeza de decodificacion especulativa (MTP, Multi-Token Prediction) en formato GGUF publicada por `junikimm717`. No es un modelo completo, sino un modulo auxiliar (`blk.40`, con `output.weight` y `token_embd.weight`) que se acopla a `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` en su cuantizacion `AD-IQ2_XS` para acelerar la generacion mediante decodificacion especulativa en `llama.cpp`.

El problema que resuelve es concreto: las cabezas MTP originales de Unsloth se entrenaron contra el modelo en BF16, por lo que presentan en torno a un 20 % de desajuste en la distribucion top-1 cuando se emparejan con pesos cuantizados a 2 bits. Esta version V2 cierra esa brecha mediante destilacion EAGLE-3 desenrollada con K=4 sobre rollouts on-policy generados por el propio modelo cuantizado, con una perdida de entropia cruzada y divergencia Jensen-Shannon sobre todo el vocabulario, muestreada con los mismos parametros del sampler (`top_k=20`, `top_p=0.95`).

La relevancia es practica: la cabeza ocupa 1,91 GiB en `Q8_0` y mejora la tasa de aceptacion de borradores y el rendimiento de decodificacion sin alterar la distribucion de salida del modelo objetivo. El repositorio tiene 145 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (Multi-Token Prediction) estilo EAGLE-3, bloque `blk.40`, sobre modelo base MoE Qwen4-35B-A3B |
| Parametros totales | 857,3 M parametros entrenables en `blk.40` (cabeza de borrador); el modelo objetivo es Qwen4-35B-A3B |
| Parametros activos | No disponible para la cabeza de borrador; el modelo objetivo es MoE con 3B activos segun su nomenclatura |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q8_0` (unica variante publicada en este repo) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`mtp-Qwen4-35B-A3B-AD-IQ2_XS-Q8_0.gguf`, 1,91 GiB) |

## Arquitectura y entrenamiento

La cabeza de borrador se inicializa desde la V1 destilada, que a su vez partia de `unsloth/Qwen4-35B-A3B-GGUF/MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`. Se entrenan 857,3 M parametros en `blk.40` con pesos maestros en FP32 y autocast en BF16, manteniendo congelados `token_embd.weight` y `output.weight` en BF16, siguiendo el esquema EAGLE-3. El profesor es el propio modelo cuantizado `AtomicChat/Qwen4-35B-A3B-Uncensored-AD-IQ2_XS` (revision `49f35b4c`), del que se extraen estados ocultos `h_nextn` de 8192 dimensiones y probabilidades top-64 exactas (masa media top-64 de 0,953).

El corpus de entrenamiento suma 25,73 M de tokens: 14,0 M de rollouts on-policy generados directamente por el modelo cuantizado (60 % con etiquetas think de razonamiento y 40 % directo, segun la plantilla de chat de Qwen4) sobre prompts de razonamiento, codigo, chat y texto general, mas 12,0 M de tokens off-policy como ancla para evitar colapso de modos. El objetivo combina destilacion multi-paso desenrollada con K=4 y pesos por paso `[1.0, 0.7, 0.5, 0.35]`, entropia cruzada sobre todo el vocabulario mas 0,35 de divergencia Jensen-Shannon frente a una mezcla 0,65/0,35 de probabilidades del sampler (`top_k=20`, `top_p=0.95`) y probabilidades top-64 brutas, y 0,05 de SmoothL1 para alineacion de estados ocultos. La optimizacion se hizo con 4 GPU NVIDIA L40S en DDP, 2.400 pasos de optimizador (39,3 M token-steps, batch efectivo de 32 secuencias de 512 tokens), AdamW con `lr=4e-5` y decaimiento coseno hasta `4e-6`, y exportacion final a `Q8_0` GGUF.

## Capacidades

- Generacion de borradores multi-token para decodificacion especulativa en `llama.cpp` (`--spec-type draft-mtp`).
- Combinable con el modo `ngram-mod` de `llama.cpp` para decodificacion especulativa hibrida.
- Preserva la distribucion de salida del modelo objetivo cuando se usa `--spec-draft-sampling probabilistic` con muestreo por rechazo.
- Ajustada especificamente a la cuantizacion `AD-IQ2_XS` de `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`; no es una cabeza generica.
- Soporta prompts con etiquetas think mediante `--reasoning-format deepseek` y plantilla Jinja (`--jinja`).
- No aporta capacidades propias de generacion, vision, audio, tool calling ni agentes: esas capacidades dependen exclusivamente del modelo objetivo.

## Casos de uso

- Servidor de inferencia local con `llama-server`: acoplar esta cabeza al modelo `AD-IQ2_XS` en un servidor `llama.cpp` para aumentar los tokens por segundo en decodificacion manteniendo la distribucion exacta del objetivo gracias al muestreo por rechazo probabilistico.
- Despliegue en hardware de consumo: en un Apple M4 Pro de 24 GB la cabeza V2 alcanza 105,63 tok/s de media en `main_tg_tps` frente a 100,70 tok/s de la cabeza original de Unsloth, lo que la hace adecuada para estaciones de trabajo con memoria unificada.
- Agentes conversacionales interactivos: en una sesion real de chat con `pi` TUI (3.088 tokens de salida, `reasoning=high`) la cabeza V2 logra 82,7 tok/s con un 70,2 % de aceptacion de borradores, frente a 79,7 tok/s y 56,6 % de la original, lo que reduce la latencia percibida en turnos largos de razonamiento.
- Edicion de codigo asistida: el modo `edit` del benchmark alcanza 194,7 tok/s de media (201,8 en T0 y 187,6 en T1), el mejor resultado de las tres cabezas comparadas, apropiado para herramientas de edicion interactiva de codigo.
- Evaluacion y benchmarking de decodificacion especulativa: el repositorio incluye `eval_report.json` con la evaluacion de 40 prompts on-policy y el banco de servidor en L40S, util para reproducir comparativas de aceptacion entre cabezas MTP.
- Optimizacion de pipelines de generacion en produccion con presupuesto de VRAM ajustado: al ser un modulo `Q8_0` de 1,91 GiB, se puede anadir a un despliegue existente de `llama.cpp` sin cambiar el modelo objetivo ni el espacio de salida.

## Benchmarks y rendimiento

Velocidad de decodificacion en `llama-server` (Apple M4 Pro 24 GB, A/B intercalado a 3 rondas, `--spec-draft-n-max 4 --spec-draft-p-min 0.6 --spec-draft-sampling probabilistic --temp 1.0 --top-p 0.95 --top-k 20`):

| Cabeza MTP | `main_tg_tps` (media) | think T0 / T1 | prose T0 / T1 | write T0 / T1 | edit T0 / T1 (media) |
|---|---:|---:|---:|---:|---:|
| Unsloth MTP original (`Q8_0`) | 100,70 | 98,7 / 95,6 | 94,8 / 83,6 | 122,2 / 109,3 | 203,5 / 171,6 (187,6) |
| V1 destilada (KL off-policy) | 102,87 | 101,2 / 92,9 | 96,8 / 90,1 | 121,6 / 114,8 | 201,4 / 155,1 (178,2) |
| V2 destilada (este modelo) | 105,63 (+4,9 % vs original) | 104,9 / 97,6 | 100,4 / 91,6 | 125,6 / 113,9 | 201,8 / 187,6 (194,7) |

Evaluacion de aceptacion on-policy con 40 prompts (`n_draft=4`, `p_min=0.6`, NVIDIA L40S):

| Cabeza MTP | Tasa de aceptacion greedy | Aceptacion por paso greedy (k=1..4) | Tasa de aceptacion probabilistica (T=1, k=20, p=0.95) | Aceptacion por paso probabilistica (k=1..4) |
|---|---:|---|---:|---|
| Unsloth MTP original | 78,48 % | 89,8 / 89,0 / 88,2 / 85,2 % | 73,18 % | 84,3 / 86,2 / 87,2 / 84,6 % |
| V1 destilada | 83,64 % | 91,9 / 90,7 / 89,4 / 90,0 % | 79,78 % | 88,9 / 86,7 / 88,9 / 85,8 % |
| V2 destilada (este modelo) | 86,43 % (+8,0 pp) | 92,3 / 91,9 / 94,3 / 92,1 % | 81,88 % (+8,7 pp) | 90,5 / 88,4 / 88,7 / 91,2 % |

Chat interactivo real con agente (`pi` TUI, 3.088 tokens de salida, `reasoning=high`):

| Cabeza MTP | Tokens por segundo | Aceptacion de borradores |
|---|---:|---:|
| Unsloth MTP original | 79,7 | 56,6 % |
| V1 destilada | 81,0 | 68,8 % |
| V2 destilada (este modelo) | 82,7 (pico de 85,0) | 70,2 % |

Progreso de validacion en conjunto retenido 100 % on-policy (V1 paso 0 a V2 paso 2.400): KL ponderada de 0,8067 a 0,6615 (-18,0 %), acuerdo top-1 medio (k=1..4) de 68,05 % a 71,81 % (+3,76 pp) y aceptacion TVD exacta (k=1..4) de 67,21 % a 70,96 % (+3,75 pp).

## Requisitos de hardware

- La cabeza de borrador ocupa 1,91 GiB en `Q8_0` y se suma a la memoria del modelo objetivo `AD-IQ2_XS` de 35B en 2 bits, repartido en dos ficheros (`-00001-of-00002.gguf`).
- Entrenada y evaluada en 4 GPU NVIDIA L40S; el banco de servidor se ejecuto en L40S.
- Verificada en Apple M4 Pro con 24 GB de memoria unificada, donde alcanza 105,63 tok/s de media en decodificacion.
- No se dispone de datos de VRAM total ni de latencia en GPU de consumo concreta (RTX 4090, etc.) en la informacion disponible.
- Despliegue mediante `llama-server` de `llama.cpp` con `-md` para la cabeza de borrador, `-ngl 999`, `-fa on`, `-ctk f16`, `-ctv f16`, `--lazy-mode on`, `--spec-type draft-mtp,ngram-mod`, `--spec-draft-n-max 4`, `--spec-draft-p-min 0.6`, `--spec-draft-sampling probabilistic`, `--spec-ngram-mod-n-match 24`, `--spec-ngram-mod-n-min 48`, `--spec-ngram-mod-n-max 64`, `--jinja` y `--reasoning-format deepseek`.
- No hay soporte documentado para vLLM, TGI ni Ollama en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (V2 destilada, `AD-IQ2_XS`) | Cabeza MTP `Q8_0` | 857,3 M entrenables | No disponible | 105,63 tok/s; 86,43 % aceptacion greedy; 81,88 % probabilistica | Apache 2.0 | Hugging Face, 145 descargas |
| Unsloth MTP original (`Q8_0`) | Cabeza MTP `Q8_0` | No disponible | No disponible | 100,70 tok/s; 78,48 % aceptacion greedy; 73,18 % probabilistica | No disponible en la informacion | `unsloth/Qwen4-35B-A3B-GGUF/MTP/` |
| V1 destilada (KL off-policy) | Cabeza MTP `Q8_0` | No disponible | No disponible | 102,87 tok/s; 83,64 % aceptacion greedy; 79,78 % probabilistica | No disponible en la informacion | No disponible como repo independiente |

## Limitaciones y advertencias

- Es una cabeza de borrador, no un modelo autonomo: sin el modelo objetivo `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` en cuantizacion `AD-IQ2_XS` (revision `49f35b4c`) no genera texto por si sola.
- El ajuste esta especializado en esa cuantizacion concreta; con otros cuantizados o con el modelo en BF16 el beneficio de aceptacion puede degradarse.
- Los mejores resultados documentados se obtienen con `--spec-draft-n-max 4` y `--spec-draft-p-min 0.6`; otros valores no estan evaluados en la informacion disponible.
- El modelo base es una variante "uncensored", lo que implica que las salvaguardas de contenido del modelo objetivo pueden ser mas laxas; el autor no documenta evaluaciones de seguridad ni de sesgos.
- No hay datos de idiomas soportados ni de comportamiento multilingue de la cabeza de borrador.
- La decodificacion especulativa con muestreo probabilistico preserva la distribucion del objetivo, pero con muestreo greedy o sin rechazo probabilistico la salida puede diferir de la del modelo objetivo.
- No se han publicado evaluaciones de latencia ni de memoria en GPU de consumo distintas de la L40S.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/junikimm717/Qwen4-35B-A3B-Uncensored-AD-IQ2_XS-MTP-GGUF
- Modelo base cuantizado: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base original en GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cabeza MTP original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf
- Fichero de la cabeza de borrador: https://huggingface.co/junikimm717/Qwen4-35B-A3B-Uncensored-AD-IQ2_XS-MTP-GGUF/blob/main/mtp-Qwen4-35B-A3B-AD-IQ2_XS-Q8_0.gguf
- Informe de evaluacion: https://huggingface.co/junikimm717/Qwen4-35B-A3B-Uncensored-AD-IQ2_XS-MTP-GGUF/blob/main/eval_report.json
