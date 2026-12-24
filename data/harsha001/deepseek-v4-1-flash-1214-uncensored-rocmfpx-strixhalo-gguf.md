# Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF es una cuantizacion GGUF de baja precision del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Harsha001. Su objetivo es hacer correr un modelo MoE de gran tamano (646.558.342.704 parametros segun los metadatos del Hub) en una unica maquina AMD Strix Halo con 128 GB de memoria unificada, algo inviable con los pesos en precision completa. Para ello combina poda de expertos (se conservan los 312 expertos "mas utiles" de 384 por capa), cuantizacion de 1 a 2 bits en los expertos, un router en F16 y kernels especificos del proyecto ROCmFPX.

El modelo es relevante porque demuestra inferencia local de un MoE de ~646.000 millones de parametros sobre hardware consumer de AMD: la build ROCMIQ_STRIX_FAST (Q4) ocupa 93,5 GiB de VRAM sin contexto y alcanza unos 28-30 tok/s en generacion, frente a los 18,4 tok/s de la primera version del 15 de diciembre. Ademas, la variante incorpora vision, elimina los rechazos mediante abliteration y ofrece dos builds (Q4 "Strix Fast" y Q5 con 312 expertos) con receta reproducible en el repositorio ROCmFPX.

Es una ficha orientada a desarrolladores que quieren evaluar si merece la pena desplegar un MoE grande en un equipo Strix Halo o si necesitan otro formato de pesos (safetensors, vLLM, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), modelo base DeepSeek-V4.1-Flash-1214, con poda de expertos: 312 de 384 expertos por capa en la build Q5 |
| Parametros totales | 646.558.342.704 (metadatos del Hub, antes de la cuantizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K en capas compartidas + router F16 (build `ROCMIQ_STRIX_FAST`); experts a 1-2 bits y capas compartidas a 5 bits, router F16 y embeddings Q8_0 (build `IQ1_S_ROCMIQ-E312`); imatrix incluida |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria `gguf`, compatible con `endpoints_compatible` y conversacional) |

## Arquitectura y entrenamiento

La build es una cuantizacion de un modelo MoE del cual no se detallan en la ficha datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF/DPO). Lo que si documenta la model card es el proceso de cuantizacion: se parte del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214, se podan los expertos menos utiles (se conservan 312 de 384 por capa en la variante Q5) y se comprimen a 1-2 bits con kernels de ROCmFPX, manteniendo las capas que lee cada token (shared layers) a 4 bits en la build Q4 o 5 bits en la Q5, el router en F16 y los embeddings en Q8_0. Se emplea imatrix para mejorar la precision a bajo bit.

Las innovaciones tecnicas destacadas son las del propio proyecto ROCmFPX: kernels de cuantizacion de bajo bit optimizados para AMD Strix Halo (Vulkan RADV y ROCm), un router en F16 para estabilidad de seleccion de expertos y una receta reproducible (`llama-quantize` presets `ROCMIQ_STRIX_FAST` y `ROCMIQ_STRIX`). Tambien se documenta que la variante "uncensored" se obtuvo por abliteration, quitando la capa de rechazo, y que se anadio soporte de vision y un drafter MTP (aunque en Strix Halo el drafter va mas lento y no se recomienda). Respecto a la decodificacion especulativa, la card indica que el drafter MTP baja el rendimiento en esta plataforma: 22,9 tok/s sin el frente a 19,3 tok/s en codigo o 16,1 tok/s en prosa con el.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, `conversational`).
- Razonamiento y generacion de codigo (medido en la card: 27,8 tok/s en codigo con Strix Fast).
- Soporte de vision (se anaden pesos de vision desde el 16 de diciembre).
- Modelo "uncensored" por abliteration: responde sin las capas de rechazo del modelo base.
- MoE de 646.558.342.704 parametros totales que, tras la poda, retiene 312 de 384 expertos por capa.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso con llama.cpp/ROCmFPX.
- No se documentan tool calling, function calling ni uso de agentes multietapa en la informacion disponible.

## Casos de uso

- **Inferencia local de un MoE de 646.000 millones en una unica maquina AMD Strix Halo**: es el caso de diseno del proyecto. La build `ROCMIQ_STRIX_FAST` ocupa 93,5 GiB y corre a 28-30 tok/s, lo que permite usar un modelo grande sin necesidad de cluster ni GPU de datacenter.
- **Asistente de codigo offline**: con 27,8 tok/s en codigo y soporte de contexto sostenido (24,4 tok/s tras un prompt de 5.187 tokens), es usable para autocompletado y explicacion de codigo en locales sin nube.
- **Chat sobre documentos con vision**: al incluir vision, puede describir imagenes o capturas y responder preguntas sobre ellas, por ejemplo revision de capturas de errores o lectura de diagramas.
- **Prototipado con respuestas sin censura**: para investigacion en seguridad, evaluacion de prompt injection o estudios de alineacion, la variante abliterated permite observar como responde un modelo sin capa de rechazo.
- **Servidor self-hosted para uso personal o de equipo pequeno**: el tag `endpoints_compatible` permite exponerlo como endpoint local y consumirlo desde aplicaciones internas.
- **Reproduccion y experimentacion de cuantizacion de bajo bit**: la receta `ROCMIQ_STRIX_FAST` / `ROCMIQ_STRIX` publicada en ROCmFPX permite rebuilds y ajustes de la cuantizacion (router F16, embeddings Q8_0) para investigar calidad frente a tamano.
- **Comparativa de fidelidad de cuantizacion**: la card reporta KL divergence de 0,545 (Q4) frente a 0,530 (Q5) en CPU, lo que sirve para estudiar el impacto de bajar las shared layers de 5 a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada. Los unicos datos numericos de rendimiento son de velocidad y memoria, medidos por la comunidad en un Minisforum MS-S1 MAX de 128 GB (Linux, Vulkan RADV):

| Build | Velocidad | VRAM sin contexto | Tamano de descarga |
|---|---|---|---|
| `ROCMIQ_STRIX_FAST` (Q4) | 27,8 tok/s en codigo; 28,1 tok/s en prosa; 24,4 tok/s tras prompt de 5.187 tokens | 93,5 GiB | 211 GB |
| `IQ1_S_ROCMIQ-E312` (Q5) | 22,9 tok/s (medicion del 20 de diciembre, kernels antiguos; la Q5 refrescada no se ha cronometrado) | 94,9 GiB | 212,2 GB |
| Primera build (15 de diciembre) | 18,4 tok/s | no disponible | no disponible |

Con los dos ultimos acelerados de shaders en ROCmFPX `main` (commit `8d665d579`) se reportan 28,6 tok/s en codigo, 28,7 tok/s en prosa y 26,1 tok/s tras 5.187 tokens de prompt. Con drafter MTP activado la velocidad baja a 19,3 tok/s (codigo) y 16,1 tok/s (prosa).

## Requisitos de hardware

- **VRAM estimada para inferencia**: 93,5 GiB (build Q4, sin contexto) y 94,9 GiB (build Q5, sin contexto); el contexto adicional puede anadir varios GiB por encima de esos 93,5 GiB.
- **GPU objetivo**: AMD Strix Halo con 128 GB de memoria unificada (medido en Minisforum MS-S1 MAX). Es el unico hardware validado en la informacion disponible.
- **GPU recomendadas**: ninguna GPU de datacenter o consumer NVIDIA se ha validado; el tamano de los pesos (211-212 GB de descarga; 446,1 GB el repositorio completo) impide cargarlo en una RTX 4090 (24 GB), A100 (80 GB) o H100 (80 GB) sin sharding en varios nodos.
- **Cabe en consumer GPU**: no en GPUs consumer de 8-24 GB; si cabe en equipos Strix Halo de 128 GB de memoria unificada.
- **Opciones de despliegue**: llama.cpp con los kernels de ROCmFPX (`-lm dio -lzm on`, no usar `-lm mmap`, que puede colgar el driver), sobre Vulkan RADV o ROCm; build desde el `main` de ROCmFPX (23 de diciembre o posterior).
- **Latencia y throughput estimados**: 28-30 tok/s en generacion con Strix Fast; ~25 tok/s de media en respuestas de 40.000 tokens; carga en 45 segundos. Windows y ROCm no se han cronometrado con este archivo.
- **Nota de proceso**: en Strix Halo no se recomienda el drafter MTP (baja de 22,9 a 19,3 tok/s en codigo). Los usuarios que descargaron antes del 22 de diciembre deben volver a bajar la primera shard.

## Comparativa con modelos similares

No hay una comparativa cuantitativa con otros modelos publicada en la informacion disponible. La unica comparacion que se puede ofrecer es entre las builds de este mismo repositorio:

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF (Q4 `ROCMIQ_STRIX_FAST`) | 646.558.342.704 | no disponible | 28,6-28,7 tok/s en Strix Halo | MIT | GGUF, 211 GB |
| DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF (Q5 `IQ1_S_ROCMIQ-E312`) | no disponible | no disponible | 22,9 tok/s (cronometrado antes del refresco) | MIT | GGUF, 212,2 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Riesgo de alucinacion**: al ser una cuantizacion de bajo bit (1-2 bits en expertos y shared layers a 4-5 bits), la divergencia frente al modelo completo es medible (KL divergence 0,545 en Q4 y 0,530 en Q5 sobre CPU), por lo que los errores factuales y de coherencia pueden aumentar respecto al modelo sin cuantizar.
- **Sesgos**: no hay informacion sobre sesgos del modelo base ni del proceso de abliteration; quitar las capas de rechazo elimina la alineacion de seguridad, lo que puede producir respuestas daninas o inapropiadas.
- **Sin filtro de seguridad**: el modelo "uncensored" no debe exponerse a usuarios finales sin capas de moderacion propias.
- **Limitaciones de contexto**: no disponible en la informacion proporcionada; la propia card advierte de que las respuestas muy largas se ralentizan (~25 tok/s de media en 40.000 tokens).
- **Idiomas**: no disponibles; la card no enumera idiomas y los ejemplos son en ingles, por lo que el soporte de castellano no esta verificado.
- **Restricciones de licencia**: licencia MIT (permite uso comercial), pero el modelo base puede tener su propia licencia que habria que revisar.
- **Advertencia operativa importante**: con esta cuantizacion el drafter MTP empeora la velocidad en Strix Halo; no debe activarse en esa plataforma. Ademas, el driver puede colgarse si se usa `-lm mmap` en lugar de `-lm dio -lzm on`.
- **Hardware muy especifico**: solo se ha validado en Strix Halo de 128 GB; no hay evidencia de funcionamiento en otras GPUs, ni mediciones en Windows o ROCm.
- **Repositorio de gran tamano**: 446,1 GB en total, lo que exige espacio en disco y tiempo de descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF
- Repositorio ROCmFPX: https://github.com/HV3002/ROCmFPX
- Receta de cuantizacion (RECIPES.md): https://github.com/HV3002/ROCmFPX/blob/main/tools/strix-bed/RECIPES.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Discusiones y mediciones de la comunidad: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/2 y https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/3
- Papers referenciados en los tags: arxiv:2604.18556 y arxiv:2605.00649 (no se dispone de enlace directo en la informacion proporcionada)
