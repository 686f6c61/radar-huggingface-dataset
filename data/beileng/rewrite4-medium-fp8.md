# beileng/rewrite4-medium-fp8

## Resumen

rewrite4-medium-fp8 es un modelo de generacion de texto en chino especializado en la reescritura de novelas web y textos de rol para eliminar el llamado "estilo AI" (去 AI 味). Lo desarrolla el autor beileng como cuarta generacion de su familia rewrite, y deriva del modelo base Qwen/Qwen3.8-27B mediante ajuste fino supervisado sobre un dataset propio denominado v15. La version publicada en este repositorio es una cuantizacion W8A8 per-token FP8 generada con NVIDIA ModelOpt, con un cabezal MTP (multi-token prediction) en BF16 embebido para decodificacion especulativa.

El modelo resuelve un problema muy concreto: reescribir pasajes de ficcion china manteniendo coherencia de persona y hablante, preservando de forma literal etiquetas HTML y barras de estado de interfaz, y evitando las muletillas y estructuras repetitivas tipicas de la prosa generada por LLM. Es relevante porque la familia rewrite4 ha evolucionado hacia variantes MoE mas ligeras (rewrite4-flash, basada en Qwen/Qwen4-35B-A3B con RL online GRM + BRPO), y este checkpoint de 27B denso se conserva como referencia de calidad y como opcion de servicio de alto rendimiento en GPUs de 48 GiB o mas.

Arquitectura transformer densa de 27B parametros (segun la model card), contexto de servicio recomendado de 14336-16384 tokens, licencia Apache-2.0 heredada del modelo base, y un tamano de repositorio de 30,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5 text, tag `qwen3_5_text`), con cabezal MTP embebido en BF16 |
| Parametros totales | 27B (denominacion del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 14336 o 16384 tokens recomendados en servicio; `max_tokens` de generacion 10240 |
| Tipos de cuantizacion | W8A8 per-token FP8 (ModelOpt); la familia incluye BF16, NVFP4, GGUF Q8_0, IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a los terminos de Qwen) |
| Formato de pesos | safetensors (repo de 30,4 GB; ~28,3 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros construido sobre Qwen/Qwen3.8-27B, con la arquitectura de texto de la familia Qwen3.5 (`qwen3_5_text`). Sobre esa base se aplico un ajuste fino especifico para la tarea de reescritura de novelas web en chino, entrenado con el dataset interno v15. La model card menciona dos fases de entrenamiento y detalles de destilacion MTP, pero remite al TECHNICAL_REPORT.md del repositorio para el detalle completo de composicion del dataset, rangos SVD de las dos fases y parametros de muestreo.

La innovacion tecnica destacable es la inclusion de un cabezal MTP (multi-token prediction) en precision BF16 dentro de los pesos FP8, que permite activar decodificacion especulativa nativa con `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":2}'` en vLLM, sin necesidad de cargar un modelo borrador externo. Existe tambien un cabezal DFlash2 opcional (3,6 GiB) para aceleracion adicional, aunque la propia model card indica que su ganancia es limitada. La cuantizacion es W8A8 per-token FP8 generada con ModelOpt, pensada para servicio de alta concurrencia en GPUs con 48 GiB o mas de VRAM.

## Capacidades

- Generacion de texto en chino orientada a reescritura de ficcion y novelas web.
- Eliminacion de "estilo AI" (去 AI 味): reduccion de muletillas, estructuras repetitivas y prosa generica.
- Mantenimiento de consistencia de persona gramatical y de hablante en dialogos multi-personaje.
- Preservacion literal de etiquetas HTML y barras de estado de interfaz (front-end status bars) sin alterarlas.
- Refuerzo en dominios marginales o poco frecuentes (边缘领域表达) y consistencia multilingue dentro de textos en chino.
- Decodificacion especulativa nativa mediante cabezal MTP (k = 2).
- Formato conversacional (`conversational`), compatible con endpoints de inferencia.
- No es un modelo de creacion desde cero ni de continuacion libre: la model card lo restringe explicitamente a tarea de reescritura.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento agentico en la informacion disponible.

## Casos de uso

- Reescritura de capitulos de novela web: el modelo recibe un pasaje generado por otro LLM y lo reescribe para eliminar cliches y estructuras repetitivas, manteniendo la trama y los personajes; es adecuado porque fue entrenado especificamente sobre ese dominio con el dataset v15.
- Limpieza de dialogos con multiples personajes: gracias al refuerzo en consistencia de persona y hablante, se usa para corregir cambios indebidos de punto de vista o de voz narrativa en escenas con varios interlocutores.
- Procesamiento de textos con marcado HTML: al preservar de forma literal etiquetas y barras de estado, sirve para reescribir contenido de plataformas de lectura o de interfaces de rol sin romper el renderizado.
- Pipeline de post-procesado en plataformas de ficcion colaborativa: integrado via vLLM con `--max-num-seqs 32` y MTP activado, puede procesar lotes de capitulos en paralelo con alta concurrencia en GPUs de 48 GiB.
- Evaluacion comparativa de calidad de prosa: la model card documenta el uso de un modelo juez externo (jevnovel3 0.8B) para puntuar antes y despues de la reescritura, por lo que este checkpoint sirve como referencia de calidad frente a las variantes MoE mas recientes.
- Servicio de reescritura bajo demanda para autores: con contexto de 14336-16384 tokens y generacion de hasta 10240 tokens, el modelo puede reescribir capitulos largos completos en una sola pasada.
- Investigacion sobre estilos de prosa y deteccion de marcas de generacion automatica: el modelo permite generar pares de texto original/reescrito para estudiar que rasgos caracterizan la prosa "AI".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones mediante el modelo juez jevnovel3 0.8B y remite al TECHNICAL_REPORT.md del repositorio para los datos de evaluacion, pero no incluye cifras en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: ~28,3 GiB de pesos en FP8; la model card recomienda 48 GiB o mas de VRAM para servicio de alta concurrencia.
- Alternativas de menor huella en la misma familia: NVFP4 18,3 GiB (solo vLLM en Blackwell), GGUF IQ4_XS 13,4 GiB (recomendado para 16 GB), Q4_K_M 15,8 GiB (24 GB), Q3_K_M 12,8 GiB (16 GB con contexto amplio), IQ3_XS 11,4 GiB (12 GB).
- GPUs recomendadas: A100/H100 de 80 GiB o GPUs de 48 GiB para la version FP8; en consumer, las variantes GGUF de 4 bits caben en RTX 4090 (24 GB) y las de 3 bits en GPUs de 16 GB.
- Despliegue: vLLM es la opcion documentada, con `--kv-cache-dtype fp8`, `--gpu-memory-utilization 0.85` y MTP via `--speculative-config`. Las variantes GGUF estan pensadas para llama.cpp/Ollama.
- Latencia y throughput: no se proporcionan cifras concretas; la model card indica que activar MTP con k = 2 aporta "alto throughput concurrente", sin cuantificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-fp8 (este) | 27B denso | 14336-16384 recomendado | Reescritura de novelas web en chino | Apache-2.0 | HF, pesos FP8 |
| rewrite4-flash (BRPO) | 35B MoE, 3B activos | No disponible | Reescritura, con RL online GRM + BRPO | Apache-2.0 (heredada) | HF, NVFP4 y GGUF Q4_K_M/Q3_K_M |
| rewrite4-medium-bf16 | 27B denso | Igual que este | Referencia de calidad / madre de cuantizaciones | Apache-2.0 | HF, 50,9 GiB |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | Modelo generalista en chino | Apache-2.0 | HF |

La propia model card indica que rewrite4-flash (basada en Qwen/Qwen4-35B-A3B) supera a este modelo en calidad de reescritura, consistencia de persona y hablante, estabilidad logica y dominios marginales, ademas de ser mas facil de desplegar en el borde gracias a su estructura MoE con 3B activos y una tabla PLE de 20,5B que se puede alojar en memoria del sistema.

## Limitaciones y advertencias

- El modelo esta especializado en reescritura: no esta pensado para creacion desde cero ni continuacion libre de texto.
- Solo soporta chino (zh); no hay soporte documentado de otros idiomas.
- La model card advierte de que problemas de语病 y漏字 (frases mal formadas y caracteres omitidos) observados en versiones previas se debian al uso de `top_p`/`top_k` y penalizaciones de repeticion en lugar de `min_p`; es imprescindible usar la configuracion recomendada (`temperature = 0.90`, `min_p = 0.08`, `top_p = 1.0`, `top_k = -1`, `repetition_penalty = 1.0`).
- Se debe usar el `INSTRUCTION.txt` incluido en la raiz del repositorio; los prompts de versiones anteriores (rewrite3) no son compatibles.
- Riesgo de alucinacion y de deriva narrativa: no se documentan tasas; la propia model card reconoce problemas historicos de estabilidad logica.
- Restricciones de licencia: pesos bajo Apache-2.0, pero la model card remite a los terminos oficiales de Qwen para el uso efectivo; el autor indica que el modelo es solo para fines de investigacion y prohibe usos ilegales.
- La cuantizacion FP8 puede introducir degradacion de calidad frente a la version BF16; se recomienda validar con el modelo juez jevnovel3 0.8B antes de usar en produccion.
- Requiere configuracion especifica de vLLM (variables `VLLM_USE_FLASHINFER_SAMPLER=0` y `VLLM_DISABLED_KERNELS` con los kernels NVFP4 deshabilitados) segun los comandos de la model card.
- La familia ha quedado parcialmente superada por rewrite4-flash; la model card recomienda a nuevos usuarios migrar a esa variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-fp8
- Informe tecnico: https://huggingface.co/beileng/rewrite4-medium-fp8/blob/main/TECHNICAL_REPORT.md
- Coleccion rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Coleccion rewrite4-flash (BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- rewrite4-medium-bf16: https://huggingface.co/beileng/rewrite4-medium-bf16
- rewrite4-medium-nvfp4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- rewrite4-medium-q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- rewrite4-medium-iq4xs: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- rewrite4-medium-q4km: https://huggingface.co/beileng/rewrite4-medium-q4km
- rewrite4-medium-q3km: https://huggingface.co/beileng/rewrite4-medium-q3km
- rewrite4-medium-iq3xs: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- rewrite4-medium-dflash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
