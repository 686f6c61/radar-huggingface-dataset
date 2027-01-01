# ktquant/nemochonk-nano-95B-a7b-uncensored-ktq

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored (KTQ-v1 for Radiance) es una cuantizacion en cuatro variantes del checkpoint OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un modelo MoE multimodal de tipo imagen-texto a texto con vision, publicado por el usuario ktquant. El modelo base deriva de la familia NemoChonk (95.000 millones de parametros nominales con unos 7.000 millones activos), y esta version aplica el esquema trellis-coded MXFP4 denominado HEPH para el runtime radiance sobre GPUs AMD RDNA 4.

El objetivo del repositorio es ofrecer pesos que quepan por completo en dos tarjetas de 32 GiB (TP2) en AMD RDNA 4 (gfx1201), con mas de un millon de tokens de cache KV en FP8, el torre de vision Pixtral completo en BF16 en RAM de host y una cabeza MTP de borrador de 98.304 filas en 2 bits. Frente a los ficheros legacy h382 y h406, las variantes nuevas reducen la divergencia KL respecto al checkpoint original y decodifican mas rapido al mismo tamano aproximado.

Es relevante ahora por su enfoque especifico para hardware AMD ROCm/RDNA 4, un nicho poco cubierto por las cuantizaciones MoE mainstream, y porque publica metricas de fidelidad (KLD sobre wikitext-2-raw-v1 y eval160_v2_4k) en lugar de solo cifras nominales de bits. El repositorio acumula 9.812 descargas en Hugging Face, con fecha de actualizacion del 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con torre de vision Pixtral BF16 y cabeza de decodificacion especulativa MTP |
| Parametros totales | 95B nominales (denominacion NemoChonk-Nano-95B) |
| Parametros activos | 7B (denominacion A7B) |
| Longitud de contexto | No disponible de forma explicita; capacidad de cache KV de hasta 1,70M tokens en FP8 con TP2 segun la variante |
| Tipos de cuantizacion | KTQ-v1 con trellis-coded MXFP4 (HEPH): cuatro builds m382, m357, m332 y m313 (bits reales por peso de los expertos enrutados, escalas incluidas, por 100) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | KTQ-v1 para el runtime radiance; repositorio de 367,1 GB |

Detalle de las cuatro variantes publicadas:

| Fichero | Tamano exacto | Pesos por tarjeta (TP2) | Capacidad KV FP8 (TP2) | Perfil |
|---|---|---|---|---|
| m382 | 50,56 GiB (54,29 GB) | 23,1 GiB | 1,10M tokens | Maxima calidad: KLD un 17,7 % inferior al legacy h406 con 2,51 GiB menos de VRAM |
| m357 | 47,93 GiB (51,47 GB) | 21,8 GiB | 1,32M tokens | Equilibrio general: KLD un 19,8 % inferior al legacy h382 con 2,77 GiB menos de VRAM |
| m332 | 45,31 GiB (48,65 GB) | 20,5 GiB | 1,54M tokens | VRAM extra para contexto multisesion |
| m313 | 43,34 GiB (46,54 GB) | 19,5 GiB | 1,70M tokens | Maximo margen de VRAM en 2x 32 GiB |

## Arquitectura y entrenamiento

El checkpoint base es un transformer de tipo mezcla de expertos con 95.000 millones de parametros totales y unos 7.000 millones activos por token, acompanado de una torre de vision Pixtral en BF16 y de una cabeza MTP de borrador de 98.304 filas cuantizada a 2 bits que habilita decodificacion especulativa. El pipeline declarado es image-text-to-text, y la variante es "uncensored" y "abliterated", es decir, el checkpoint original fue modificado para eliminar mecanismos de rechazo.

Sobre ese modelo base, ktquant aplica una cuantizacion propietaria KTQ-v1 con codificacion trellis sobre MXFP4 (esquema HEPH) en las capas de expertos enrutados, mientras otras componentes pueden quedar en BF16 (torre de vision) o en baja precision especifica (cabeza MTP a 2 bits). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si hubo etapas de RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 95B con 7B activos, con coste por token de un modelo mucho menor.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante la torre de vision Pixtral en BF16.
- Capacidad de decodificacion especulativa integrada gracias a la cabeza MTP de borrador de 98.304 filas.
- Modo sin censura y ablacionado: el checkpoint base elimina mecanismos de rechazo, lo que amplia el rango de respuestas pero tambien el riesgo de contenido sensible.
- Capacidad multilingue: no documentada en la informacion disponible.
- Soporte de tool calling, function calling y agentes: no documentado en la informacion disponible; la model card menciona evaluaciones con trazas de agente y herramienta en eval160_v2_4k, pero no detalla la funcionalidad.

## Casos de uso

- Inferencia local de un modelo MoE de 95B en estaciones de trabajo AMD RDNA 4: con dos tarjetas de 32 GiB en TP2 el modelo cabe integramente en VRAM (19,5-23,1 GiB por tarjeta segun la variante), evitando el offload a RAM de host que degrada el throughput en modelos de esta escala.
- Asistentes de chat de contexto largo: la variante m313 permite hasta 1,70M tokens de cache KV en FP8 sobre 2x 32 GiB, adecuado para sesiones prolongadas o procesado de documentos extensos sin reindexar.
- Analisis de imagenes en entornos con presupuesto de memoria ajustado: la torre Pixtral puede residir en RAM de host fijada, lo que libera VRAM para el tronco MoE y la cache KV.
- Despliegue con decodificacion especulativa agresiva: la cabeza MTP incluida permite generar varios tokens por paso de verificacion, util en aplicaciones interactivas donde importa la latencia de salida.
- Escenarios que requieren ausencia deliberada de filtros de contenido, como investigacion sobre seguridad de modelos o generacion de texto creativo sin rechazo sistematico, siempre que se cumpla la licencia y la normativa aplicable.
- Experimentacion con cuantizacion de bajo bit para MoE: las cuatro variantes y sus tablas de KLD permiten elegir el punto de la curva tamano-calidad mas adecuado para cada perfil de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica en cambio metricas de fidelidad de la cuantizacion frente a una referencia golden nativa MXFP4 de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (58,80 GiB), con KV en BF16 exacto y tp-wire: exact, sobre vocabulario completo de 262.144 tokens.

WIKITEXT-2-RAW-V1 (292.285 posiciones, 488 documentos):

| Modelo | Tamano exacto | KLD media | Delta vs Ref | Mediana | p99 | Top-1 | PPL (ratio) |
|---|---:|---:|---:|---:|---:|---:|---:|
| uncensored-iq8r-rtn (tronco 8 bits, MXFP4 intacto) | 55,02 GiB | 0,005128 | +0,005128 | 0,002168 | 0,0492 | 96,75 % | 7,8159 (1,0001x) |
| ktq-v1-m382 (HEPH) | 50,56 GiB | 0,005943 | +0,005943 | 0,002430 | 0,0589 | 96,64 % | 7,8242 (1,0013x) |
| legacy ktq-v1-h406 | 53,07 GiB | 0,007219 | +0,007219 | 0,003129 | 0,0693 | 96,16 % | 7,8300 (1,0019x) |
| ktq-v1-m357 (HEPH) | 47,93 GiB | 0,008212 | +0,008212 | 0,003324 | 0,0814 | 96,10 % | 7,8384 (1,0031x) |
| legacy ktq-v1-h382 | 50,70 GiB | 0,010238 | +0,010238 | 0,004161 | 0,1034 | 95,56 % | 7,8540 (1,0049x) |
| ktq-v1-m332 (HEPH) | 45,31 GiB | 0,011633 | +0,011633 | 0,004644 | 0,1143 | 95,34 % | 7,8673 (1,0068x) |
| ktq-v1-m313 (HEPH) | 43,34 GiB | 0,014949 | +0,014949 | 0,005969 | 0,1499 | 94,75 % | 7,8890 (1,0095x) |

EVAL160_V2_4K (250.364 posiciones, 160 documentos, 39 fuentes):

| Modelo | Tamano exacto | KLD media (39 fuentes) | Mediana | Top-1 | PPL (ratio) | KLD 34 fuentes limpias (Top-1) |
|---|---:|---:|---:|---:|---:|---:|
| ktq-v1-m382 (HEPH) | 50,56 GiB | 0,020565 | 0,001244 | 96,80 % | 4,9630 (1,0008x) | 0,006785 (97,39 %) |
| ktq-v1-m357 (HEPH) | 47,93 GiB | 0,025147 | 0,001623 | 96,35 % | 4,9941 (1,0071x) | 0,008989 (96,97 %) |
| ktq-v1-m332 (HEPH) | 45,31 GiB | 0,029686 | 0,002245 | 95,82 % | 5,0015 (1,0086x) | 0,012473 (96,47 %) |
| ktq-v1-m313 (HEPH) | 43,34 GiB | 0,035222 | 0,002879 | 95,29 % | 4,9935 (1,0070x) | 0,016008 (95,95 %) |

Nota de la model card: la columna de 34 fuentes limpias excluye 5 fuentes de trazas de agente y herramienta (19.129 posiciones) con turnos de usuario y prompt enmascarados de Tekken v15 sin calibrar.

## Requisitos de hardware

- Dos o cuatro GPU AMD RDNA 4 (gfx1201) con 32 GB de VRAM, sistema Linux, runtime stilldeadcode/radiance:2.13.0 (ABI de plugin 53) y el conjunto de plugins oficial radiance-ktq ktq-2.13.0-r0.7.10 o superior (recomendado ktq-2.13.0-r0.7.13).
- VRAM: con TP2, entre 19,5 y 23,1 GiB de pesos por tarjeta segun la variante, mas torre de vision en RAM de host fijada y cache KV.
- No cabe en GPU de consumo (por ejemplo RTX 4090 de 24 GB) de forma completa: el fichero mas pequeno de los cuatro ocupa 43,34 GiB solo en pesos.
- Capacidad de contexto en VRAM: 1,10M tokens (m382) a 1,70M tokens (m313) de cache KV en FP8 sobre 2x 32 GiB.
- Opciones de despliegue: runtime radiance con plugins ktq, en configuracion TP2 o TP4. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: la model card menciona la opcion tp-wire: wht6 para prompts entre un 5 y un 8 % mas rapidos sobre PCIe 4.0 x16, a cambio de un 26 % mas de KLD en texto largo en m332. No se publican cifras de throughput o latencia de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ktq-v1-m357 (HEPH), este repo | 95B MoE / 7B activos | Hasta 1,32M tokens KV FP8 en TP2 | KLD media 0,008212 en wikitext-2 (47,93 GiB) | mistral-5-ecosystem-open-weight-license | Radiance + RDNA 4 |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B MoE / 7B activos | No disponible | Referencia golden MXFP4 nativa (58,80 GiB) | No disponible en detalle | Hugging Face |
| uncensored-iq8r-rtn (tronco 8 bits) | 95B MoE / 7B activos | No disponible | KLD media 0,005128 en wikitext-2 (55,02 GiB) | No disponible en detalle | Hugging Face |
| Legacy ktq-v1-h382 | 95B MoE / 7B activos | No disponible | KLD media 0,010238 en wikitext-2 (50,70 GiB) | mistral-5-ecosystem-open-weight-license | Radiance + RDNA 4 |

No hay datos suficientes en la informacion proporcionada para comparar contra familias externas de 95B MoE como NemoChonk original o alternativas similares de otros autores.

## Limitaciones y advertencias

- Sesgos no documentados en la informacion disponible, pero el checkpoint base esta marcado como uncensored y abliterated: la eliminacion de mecanismos de rechazo aumenta la probabilidad de contenido sensible, ofensivo o peligroso.
- Riesgo de alucinacion: no cuantificado en la model card; las tablas publicadas miden divergencia respecto al checkpoint de referencia, no calidad de facto.
- El modelo solo funciona de forma practica en el runtime radiance 2.13.0 con plugins ktq 2.13.0-r0.7.10 o superior y hardware AMD RDNA 4 (gfx1201); no es portable a otros backends sin reconversion.
- Licencia mistral-5-ecosystem-open-weight-license, etiquetada como "other" en Hugging Face: deben revisarse las condiciones concretas antes de cualquier uso comercial.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla de la derivada del checkpoint base.
- Hay inconsistencias en el checkpoint base: la model card del repositorio de cuantizacion no detalla la configuracion de contexto nativa ni el dataset de entrenamiento.
- Las metricas de KLD con tp-wire: wht6 degradan el texto largo en un 26 % en m332, lo que puede afectar a casos de uso con prompts muy extensos.
- El costo de infraestructura es elevado: exige dos o cuatro GPU RDNA 4 de 32 GB, lo que deja fuera a la mayor parte de usuarios domingos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-uncensored-ktq
- Checkpoint base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Runtime radiance: https://codeberg.org/StillDeadcode/radiance
- Release recomendada del plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq/releases/tag/ktq-2.13.0-r0.7.13
