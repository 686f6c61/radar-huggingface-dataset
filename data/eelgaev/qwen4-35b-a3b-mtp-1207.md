# eelgaev/Qwen4-35B-A3B-MTP-1207

## Resumen

`eelgaev/Qwen4-35B-A3B-MTP-1207` no es un modelo completo, sino un repositorio que reempaqueta unicamente la cabeza de prediccion multi-token (MTP, multi-token prediction) del modelo `Qwen/Qwen4-35B-A3B` de Qwen. Contiene los 31 tensores `mtp.*` en BF16 (1,7 GB) de la actualizacion "Update MTP weights (1207)" publicada por Qwen el 7 de diciembre de 2026, byte a byte identicos a la release oficial (revision `e45bb952`). No se ha reentrenado, fusionado ni recuantizado nada: es un extracto de los pesos originales.

El problema que resuelve es concreto: la primera cabeza MTP de Qwen4-35B-A3B solo genera borradores utiles durante unos tres tokens antes de degradarse, mientras que la actualizada mantiene la aceptacion mucho mas profunda, de modo que la decodificacion especulativa rinde bastante mas. Como la mayoria de copias de Qwen4-35B-A3B en circulacion (descargas anteriores a la actualizacion y todos los GGUF convertidos antes de ella) llevan la cabeza antigua, este repo permite sustituir solo esa cabeza de 1,7 GB sin volver a descargar el checkpoint completo.

El modelo base es un MoE de 35B parametros totales con 3B activos, licencia Apache-2.0, y esta pensado para motores de inferencia que soporten drafting MTP, en particular Legion (del mismo autor), donde el autor reporta aceleraciones de hasta 2,2x en decodificacion sobre una DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) de un transformer MoE; el repo contiene solo los tensores `mtp.*` |
| Parametros totales | 858.624.768 (metadatos del Hub para los pesos del repo; la cabeza MTP ocupa 1.717.253.248 bytes en BF16). Modelo base: 35B totales |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B; no aplica a la cabeza MTP aislada) |
| Longitud de contexto | No disponible en el repo; los ejemplos de Legion usan `--ctx-size 131072` (128K) con el modelo base |
| Tipos de cuantizacion | El repo se distribuye en BF16 sin cuantizar; el modelo base tiene variantes GGUF (Q5_K_M) y NVFP4 en terceros |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (la de Qwen) |
| Formato de pesos | safetensors (`model.safetensors`, 31 tensores BF16) + `config.json` |

## Arquitectura y entrenamiento

La cabeza MTP es el modulo de prediccion multi-token que Qwen4-35B-A3B incorpora para decodificacion especulativa: propone varios tokens candidatos por paso que luego el modelo objetivo verifica. Este repositorio no entrena ni modifica nada; extrae los 31 tensores `mtp.*` de la revision `e45bb952` del checkpoint oficial de Qwen, con los nombres originales, y los copia de `RadixArk/Qwen4-35B-A3B-NVFP4` (revision `b5e5f103`, que mantiene las capas MTP en BF16), verificados tensor a tensor contra la release de Qwen. El sha256 del fichero es `bd766cde5271c89ee08cee9a9b16545ccbb0dbee91bbef37283e90db41ec4e57`.

La innovacion relevante es la actualizacion de pesos del 7 de diciembre de 2026: la cabeza original colapsa tras unos tres tokens de borrador, mientras que la nueva mantiene la aceptacion mas profunda. A ancho de borrador fijo (`--spec-fixed --spec-k 3 --spec-p-min 0`) el texto de salida es byte a byte identico con cualquiera de las dos cabezas, porque el drafting nunca altera los tokens verificados. No hay datos sobre datos de entrenamiento, RLHF/DPO ni composicion del dataset.

## Capacidades

- Decodificacion especulativa con MTP: genera borradores multi-token que el modelo objetivo verifica, acelerando la decodificacion del modelo base.
- Sustitucion de cabeza en motores compatibles: se carga como `--spec-draft` en Legion (soporte de directorio safetensors desde el PR #520).
- Compatibilidad con objetivos cuantizados: funciona como drafter para un GGUF Q5_K_M (Qwen4-35B-A3B-Uncensored-GGUF) y para el checkpoint NVFP4 de RadixArk.
- Ajustes opcionales de drafting (`--spec-draft-vocab-list builtin`, `--spec-draft-vocab-conv on`, `--spec-pad-longest on`, `--spec-chain-stop on`) que aproximadamente duplican la ganancia en salida estructurada.
- No tiene capacidades autonomas de generacion: no es un modelo que se pueda ejecutar por si solo, solo la cabeza de borrador.
- Capacidades multilingues, tool calling, agentes o vision: no disponibles en esta cabeza; dependen del modelo base Qwen4-35B-A3B.

## Casos de uso

- Acelerar un servidor de inferencia ya desplegado con Qwen4-35B-A3B en GGUF: si el checkpoint se convirtio antes de diciembre de 2026, se descarga esta cabeza de 1,7 GB y se apunta el drafter MTP a ella sin tocar el fichero del modelo. El autor reporta 99,5 a 186,6 tok/s en la tarea "count" con Q5_K_M.
- Salida estructurada (JSON) en produccion: con el head actualizado y los flags de drafting, el autor mide 80,4 a 135,0 tok/s en GGUF y 74,7 a 122,6 tok/s en NVFP4, lo que reduce la latencia en APIs que devuelven JSON validado.
- Generacion de codigo interactiva: en prompts de codigo (LRU / IPv4) se pasa de 74,3/82,1 a 104,6/129,5 tok/s en GGUF, util en asistentes de autocompletado o chat de codigo con un solo usuario.
- Chat multi-turno en local: en la suite de chats del autor se miden 80,2 / 108,7 / 96,9 tok/s frente a 72,1 / 76,3 / 71,5 con la cabeza antigua (hasta 1,4x), adecuado para despliegues de un usuario sobre hardware unificado como una DGX Spark.
- Evaluacion comparativa de cabezas MTP: como el repo contiene exactamente los tensores de Qwen, sirve para reproducir mediciones de aceptacion de borradores y comparar la cabeza 1207 con la original bajo las mismas condiciones.
- Integracion en pipelines de investigacion sobre decodificacion especulativa: permite experimentar con distintas configuraciones de drafting (`--spec-k`, `--spec-p-min`, `--spec-fixed`) manteniendo el modelo objetivo fijo y sin recargar el checkpoint completo.
- Actualizacion de checkpoints NVFP4 propios: si se dispone de una copia de Qwen4-35B-A3B-NVFP4 anterior a la sincronizacion, estos tensores BF16 permiten parchear la cabeza MTP localmente en lugar de redescargar el checkpoint entero (aunque el autor recomienda directamente la revision `b5e5f103` de RadixArk).

## Benchmarks y rendimiento

El autor publica mediciones de tok/s en decodificacion con Legion, 1 usuario, sobre una NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), comparando la cabeza MTP original del modelo con esta cabeza actualizada:

| Modelo objetivo | Prompt | Cabeza MTP original | Esta cabeza | Aceleracion |
|---|---|---:|---:|---:|
| Q5_K_M GGUF | count | 99,5 | 186,6 | 1,9x |
| Q5_K_M GGUF | JSON | 80,4 | 135,0 | 1,7x |
| Q5_K_M GGUF | code (LRU / IPv4) | 74,3 / 82,1 | 104,6 / 129,5 | 1,4x / 1,6x |
| Q5_K_M GGUF | chats | 72,1 / 76,3 / 71,5 | 80,2 / 108,7 / 96,9 | hasta 1,4x |
| RadixArk NVFP4 | count | 93,5 | 207,3 | 2,2x |
| RadixArk NVFP4 | JSON | 74,7 | 122,6 | 1,6x |
| RadixArk NVFP4 | code (LRU / IPv4) | 71,2 / 76,2 | 100,2 / 125,4 | 1,4x / 1,6x |

El prefill no cambia. Los objetivos empleados son `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` Q5_K_M (convertido antes de la actualizacion) y `RadixArk/Qwen4-35B-A3B-NVFP4` en su primera revision `7d83fac3`; en las filas NVFP4 los mismos tensores se insertan dentro del checkpoint actualizado de RadixArk y se usa `--spec mtp` con los flags de drafting (mediana de dos servidores). No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para la cabeza MTP: 1,7 GB en BF16 (tamano del fichero `model.safetensors`, 1.717.253.248 bytes), sumados a la memoria que ocupe el modelo objetivo.
- El modelo base Qwen4-35B-A3B en Q5_K_M o NVFP4 exige, junto con 128K de contexto, memoria unificada o VRAM de gama alta; el autor lo ejecuta en una DGX Spark (GB10, 128 GB unificados).
- No hay datos de requisitos en consumer GPU para el modelo base en la informacion disponible; la cabeza en si (1,7 GB) cabe en cualquier GPU consumer, pero no tiene sentido sin el objetivo cargado.
- Opciones de despliegue documentadas: Legion (`legion serve --model <target> --device cuda --max-seqs 16 --ctx-size 131072 --spec mtp --spec-draft <este repo> ...`), con soporte de directorio safetensors como drafter desde el PR #520. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cabeza.
- Throughput medido: 104,6 a 186,6 tok/s en GGUF Q5_K_M y 100,2 a 207,3 tok/s en NVFP4 segun prompt, con 1 usuario; latencia y prefill no se reportan numericamente.

## Comparativa con modelos similares

| Elemento | Este repo (cabeza MTP 1207) | Cabeza MTP original de Qwen4-35B-A3B | Checkpoint NVFP4 de RadixArk (rev. `b5e5f103`) |
|---|---|---|---|
| Contenido | 31 tensores `mtp.*` BF16 (1,7 GB) | Cabeza MTP previa a la actualizacion | Modelo completo NVFP4 con cabeza actualizada |
| Uso | Drafter externo via `--spec-draft` | Drafter integrado en checkpoints antiguos y GGUF previos | `--spec mtp` sin repo adicional |
| Rendimiento (count, GGUF/NVFP4) | 186,6 / 207,3 tok/s | 99,5 / 93,5 tok/s | Incluye la cabeza nueva |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible en la informacion proporcionada |
| Disponibilidad | Repo de 1,7 GB | Integrada en checkpoints previos | Checkpoint completo |

No se dispone de datos de otros modelos comparables (por ejemplo, cabezas MTP de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B (o una copia cuantizada compatible) no puede generar texto.
- Solo es util con motores que soporten drafting MTP desde directorio safetensors; en la informacion disponible solo se documenta Legion.
- Los GGUF convertidos antes de la actualizacion seguiran llevando la cabeza antigua salvo que se use este repo como drafter externo; la mejora no es automatica.
- Si se usa el checkpoint NVFP4 de RadixArk en su revision actual (`b5e5f103`), este repo es redundante.
- Las mediciones son de un unico usuario en una DGX Spark; no hay datos de rendimiento con concurrencia alta ni en otras GPUs.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas de la cabeza MTP; esos aspectos dependen del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los checkpoints de terceros empleados como objetivo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recien publicado por un tercero, no una release oficial de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eelgaev/Qwen4-35B-A3B-MTP-1207
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia Legion: https://github.com/eelgaev/Legion
- PR de Legion con soporte de cabeza safetensors: https://github.com/eelgaev/Legion/pull/520
- Checkpoint NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- GGUF objetivo usado en las mediciones: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Proyecto Basalt (detecto la actualizacion): https://github.com/jesdga95/basalt
- Pack Basalt de Qwen4-35B-A3B: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
