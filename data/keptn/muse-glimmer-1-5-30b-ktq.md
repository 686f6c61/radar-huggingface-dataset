# keptn/muse-glimmer-1.5-30b-ktq

## Resumen

Muse-Glimmer-1.5-30B KTQ es una cuantización de precisión mixta del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario keptn el 19 de diciembre de 2026 y actualizada el 31 de diciembre de 2026. El formato empleado, KTQ-v1 (Knapsack Trellis Quant), combina tramas híbridas `cub` + `mad` con pasos fraccionarios de 1/8 de bit por peso y está orientado a ejecución en Radiance sobre GPU AMD RDNA 4 (RX 9070 de 16 GiB y R9700 de 32 GiB).

El modelo base es un multimodal de 30.000 millones de parámetros para tareas image-text-to-text, con torre de visión y vídeo BF16 de 609 tensores, proyecciones GQA `attn_k`/`attn_v` en BF16 (104 tensores) y un borrador especulativo DFlash-2 de 1,94 GiB incluido en el contenedor. El repositorio ofrece siete niveles de cuantización, desde `m335` (18,99 GiB) hasta `m695` (29,85 GiB), que permiten ajustar el compromiso entre fidelidad y memoria hasta encajar en una única GPU de 16 GiB.

Su relevancia actual radica en que demuestra una vía práctica para servir modelos multimodales de 30B en hardware AMD de consumo y gama profesional bajo ROCm, con métricas de degradación publicadas frente a la referencia BF16 (KL, top-1 y perplejidad sobre wikitext-2) y compuertas de validación de tool calling, visión y contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención GQA y torre de visión y vídeo; decodificación especulativa DFlash-2 |
| Parametros totales | 30.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada por el autor de la cuantización; la model card cita configuraciones de KV de hasta 1M tokens en BF16 con el nivel `m695` (2x 32 GiB TP2) y ~475K con KV `i8` en `m595` sobre 1x 32 GiB |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant), precisión mixta `cub` + `mad`, pasos fraccionarios de 1/8 bpp; activaciones `a8g128` en FFN no kurtóticas y `f16` exacto en atención; torre de visión y vídeo, `token_embd` y `attn_k`/`attn_v` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` para Radiance (librería `radiance`); repo de 1.258,7 GB con siete variantes y recetas |

## Arquitectura y entrenamiento

La cuantización parte de meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text con atención GQA. La conversión KTQ-v1 preserva íntegros los 609 tensores de la torre de visión y vídeo en BF16, el `token_embd` y las 104 proyecciones `attn_k`/`attn_v`, y aplica precisión mixta sobre el resto: las 93 proyecciones FFN no kurtóticas (52 `ffn_gate_up` y 41 `ffn_down`) usan `mad <= K6.0` con metadatos por tensor `ktq.act.<w>=a8g128` para el prefill, mientras que las proyecciones de atención (`attn_q`, `attn_gate`, `attn_output`), el `lm_head` y las 11 capas `ffn_down` de alta kurtosis (0..7, 23, 32, 43) permanecen en `cub` con activaciones `f16` exactas.

El `lm_head` emplea un Trellis con relleno en orden natural (`cub + hout`, `pad=202240`) que se particiona por filas en TP1, TP2 y TP4 sin `all_gather` entre rangos. Cada build incluye el borrador especulativo DFlash-2 de 1,94 GiB. No se dispone de datos sobre el corpus de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text, con torre de visión en BF16 íntegra.
- Procesamiento de vídeo, dado que la model card menciona explícitamente tensores de visión y vídeo en BF16.
- Tool calling y function calling: las compuertas de silicona TP2 incluyen la prueba `tool_call`.
- Razonamiento matemático con modo de pensamiento: la compuerta `math_thinking` forma parte de las validaciones publicadas.
- Contexto largo: la compuerta `needle_64k` valida la recuperación de información a 64K tokens, y las configuraciones admiten KV de hasta 1M en BF16.
- Decodificación especulativa mediante el borrador DFlash-2 incluido, que acelera la generación de tokens.
- Capacidades multilingües: no disponible.
- Seguimiento de rol de sistema: validado por la compuerta `system_role`.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotografías del producto junto con texto, manteniendo conversaciones multi-turno con ventanas de contexto de 64K a 475K tokens según el nivel elegido.
- Análisis de documentos con imágenes: extracción de información de facturas, informes escaneados o gráficos mediante la torre de visión en BF16, que evita la pérdida de precisión típica al cuantizar la parte visual.
- Asistentes de programación con tool calling: la compuerta `tool_call` validada permite integrar el modelo en agentes que invocan APIs o ejecutan herramientas en pipelines de CI/CD.
- Razonamiento matemático asistido: el modo de pensamiento (`math_thinking`) lo hace adecuado para tutores o verificadores de cálculos en entornos educativos o de ingeniería.
- Procesamiento de vídeo en local: la torre de vídeo en BF16 permite tareas de descripción o etiquetado de vídeo en estaciones de trabajo con una R9700 de 32 GiB, sin depender de la nube.
- Despliegue soberano en hardware AMD: organizaciones con flotas ROCm/RDNA 4 pueden servir el modelo con los YAML TP1, TP2 o TP4 mantenidos por el autor, evitando GPUs NVIDIA.
- Evaluación de cuantizaciones: investigadores que comparan fidelidad por GiB pueden usar la escalera de siete niveles y las métricas KL y perplejidad publicadas como referencia reproducible.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de fidelidad de la cuantización sobre `wikitext-2-raw-v1` (488 fragmentos, 287.883 posiciones, KV BF16, 0 tokens especulativos, referencia BF16 con PPL 7,7910):

| Nivel | Tamano | KL media vs BF16 | Top-1 | PPL | Hardware objetivo |
|---|---:|---:|---:|---:|---|
| m695 | 29,85 GiB | +0,00056 | 99,06 % | 7,7903 | 2x 32 GiB TP2, KV BF16 de 1M |
| m646 | 28,26 GiB | +0,00120 | 98,63 % | 7,7917 | 1x 32 GiB con embed en RAM |
| m595 | 26,68 GiB | +0,00139 | 98,51 % | 7,7967 | 1x 32 GiB, KV i8 de ~475K |
| m545 | 25,25 GiB | +0,00209 | 98,13 % | 7,8022 | 1x 24 GiB con visión en RAM |
| m470 | 22,99 GiB | +0,00490 | 97,20 % | 7,8187 | 2x 16 GiB TP2 o 1x 24 GiB |
| m405 | 21,02 GiB | +0,01080 | 95,85 % | 7,8438 | 1x 24 GiB con KV de ~256K |
| m335 | 18,99 GiB | +0,02710 | 93,50 % | 7,9186 | 1x 16 GiB con DFlash-2 |

Sobre `eval160_glimmer_4k_v3` (160 documentos, 263.514 posiciones, referencia BF16 con PPL 6,6693), los niveles reconstruidos obtienen: m646 con KL 0,01456 (97,99 %), m595 con 0,01677 (97,85 %), m545 con 0,02040 (97,50 %) y m470 con 0,02872 (96,56 %).

Rendimiento de prefill en `2x R9700 TP2` a 230 W: el nivel m595 alcanza 3.872 tok/s a 16K y 3.601 tok/s a 64K, un +15,4 % frente a la versión anterior r0.7.9 con `i8g128` global y un +35 % frente a `cub f16` puro, con 0 sure-flips en wikitext-2-raw-v1. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM según nivel: de 18,99 GiB (m335) a 29,85 GiB (m695), más el borrador DFlash-2 de 1,94 GiB ya incluido en los contenedores.
- GPU recomendadas: RX 9070 de 16 GiB (nivel m335, con embed y visión en RAM), R9700 de 32 GiB (m595 o m646 en TP1), configuraciones TP2 de 2x 16 GiB (m470) o 2x 32 GiB (m695 con KV BF16 de 1M) y TP4 para 4x 32 GiB según los YAML mantenidos.
- En consumer GPU: sí, en RX 9070 de 16 GiB con el nivel m335 o en 2x RX 9070 con m470; en 1x 24 GiB con m545 o m470. No hay soporte documentado para GPUs NVIDIA en esta publicación.
- Opciones de despliegue: Radiance 2.14.0 o superior con el plugin `ktquant/radiance-ktq` (versión `ktq-2.14.0-r0.7.18+` para activar los metadatos `a8g128`), sobre ROCm y arquitectura RDNA 4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 3.872 tok/s a 16K y 3.601 tok/s a 64K en 2x R9700 TP2 a 230 W con m595; no se publica throughput de decodificación ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y hardware |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B KTQ (esta ficha) | 30B | Hasta 1M KV BF16 con m695; 64K validado | Apache 2.0 | `.rad`, AMD ROCm RDNA 4 |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | Apache 2.0 | Pesos del modelo base, formato no disponible |
| Alternativas de 30B multimodal cuantizadas | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de otros autores en la misma categoría y formato.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: incluso el nivel `m335` baja el top-1 al 93,50 % y eleva la KL media a +0,02710 frente a BF16, lo que puede afectar a tareas sensibles a la precisión.
- Los niveles con `embed=ram` o `vision=ram` trasladan parte de los pesos a memoria del sistema, con la penalización de latencia correspondiente en cada acceso.
- La licencia Apache 2.0 del modelo cuantizado no exime de verificar las condiciones del modelo base y de los datos de entrenamiento originales antes de un uso comercial.
- El soporte está limitado a Radiance y AMD RDNA 4 con ROCm; no hay rutas documentadas para NVIDIA, CPU ni otros backends.
- El repositorio ocupa 1.258,7 GB, por lo que la descarga completa de las siete variantes requiere espacio de almacenamiento considerable; conviene descargar solo el nivel necesario.
- Riesgo de alucinación inherente a los modelos de lenguaje de 30B, no cuantificado en la model card.
- No se especifican los idiomas soportados ni sesgos conocidos; debe validarse el comportamiento en castellano antes de producción.
- La cuantización no ha sido entrenada, sino convertida: el rendimiento en tareas fuera de las compuertas publicadas (`system_role`, `math_thinking`, `tool_call`, `vision_png`, `needle_64k`) no está garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keptn/muse-glimmer-1.5-30b-ktq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Releases del plugin Radiance KTQ: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- YAML TP1 (1x 32 GiB): https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- YAML TP2/TP4 (2x/4x 32 GiB): https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
- Sumas de verificación: `SHA256SUMS` y recetas `recipes/` dentro del repositorio
