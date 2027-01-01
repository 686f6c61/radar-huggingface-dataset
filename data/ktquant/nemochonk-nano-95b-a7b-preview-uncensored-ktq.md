# ktquant/nemochonk-nano-95B-a7b-preview-uncensored-ktq

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored KTQ es una cuantización de cuatro bits con codificación trellis (KTQ-v1, formato MXFP4 con esquema HEPH) del checkpoint OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un modelo Mixture-of-Experts multimodal de tipo imagen-texto a texto. Lo publica el usuario ktquant y está empaquetado específicamente para el motor de inferencia radiance sobre GPU AMD RDNA 4 (gfx1201).

El modelo resuelve un problema muy concreto: ejecutar un MoE de 95.000 millones de parámetros (con unos 7.000 millones activos, según la nomenclatura A7B) en dos tarjetas de 32 GiB con todo el peso en VRAM, incluyendo la torre de visión Pixtral en BF16 en memoria host fijada y una cabeza de borrador MTP de 98.304 filas en 2 bits para decodificación especulativa. Se ofrecen cuatro variantes (m382, m357, m332 y m313) que intercambian calidad por VRAM.

Su relevancia ahora es doble: por un lado, demuestra que una cuantización a 3-4 bits por peso de los expertos enrutados puede mantener la divergencia KL muy cerca del checkpoint nativo (0,0059 frente a 0,0000 en wikitext-2-raw-v1 para la variante m382) y, por otro, es el primer ejemplo público de un flujo de cuantización orientado exclusivamente al stack AMD ROCm, una alternativa a las herramientas centradas en NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con torre de visión Pixtral; pesos cuantizados en MXFP4 con codificación trellis (KTQ-v1, HEPH) |
| Parámetros totales | 95B (según el nombre del checkpoint base) |
| Parámetros activos | 7B (según el nombre del checkpoint base; no disponible el reparto por capa) |
| Longitud de contexto | No disponible en la información proporcionada; las mediciones de calidad se hicieron sobre ventanas de 4K y se estima capacidad de caché KV FP8 de hasta 1,70M tokens en TP2 para m313 |
| Tipos de cuantización | MXFP4 trellis (KTQ-v1) con 3,13 / 3,32 / 3,57 / 3,82 bits efectivos por peso en expertos enrutados; caché KV FP8 opcional; torre de visión en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Formato propietario KTQ para el runtime radiance (no se distribuye en GGUF ni safetensors estándar) |

Tamaño exacto de cada variante incluida en el repositorio (367,1 GB totales):

| Fichero | Tamaño exacto | Peso por tarjeta (TP2) | Capacidad KV FP8 (TP2) |
|---|---:|---:|---:|
| m382 | 50,56 GiB (54,29 GB) | 23,1 GiB | 1,10M |
| m357 | 47,93 GiB (51,47 GB) | 21,8 GiB | 1,32M |
| m332 | 45,31 GiB (48,65 GB) | 20,5 GiB | 1,54M |
| m313 | 43,34 GiB (46,54 GB) | 19,5 GiB | 1,70M |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parámetros con aproximadamente 7B activos por token y una torre de visión de tipo Pixtral, lo que le permite procesar entradas de imagen y texto conjuntamente (`image-text-to-text`). El sufijo «Uncensored» del checkpoint de origen indica que se trata de una variante sometida a *abliteration*, es decir, eliminación direccional de las capas de rechazo mediante edición de pesos, sin reentrenamiento completo. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación de esta ficha está en la cuantización, no en el entrenamiento. ktquant aplica lo que denomina KTQ-v1 con codificación trellis sobre bloques MXFP4 (esquema HEPH): los expertos enrutados se cuantizan a un número fraccionario de bits por peso (medido como bits efectivos incluyendo escalas, expresado como entero ×100) mientras el tronco denso y la torre de visión se mantienen en mayor precisión. Además, el paquete incluye una cabeza de borrador MTP en 2 bits con 98.304 filas para decodificación especulativa, y soporta dos modos de transporte tensorial: `tp-wire: exact` (por defecto, mejor calidad) y `tp-wire: wht6` (5-8 % más rápido en prompts sobre PCIe 4.0 x16 a cambio de un 26 % más de KL en textos largos). Requiere `stilldeadcode/radiance:2.13.0` y el plugin `radiance-ktq` en versión `ktq-2.13.0-r0.7.10` o superior (recomendada `r0.7.13`).

## Capacidades

- Generación de texto y razonamiento en cadenas largas sobre un MoE de 95B con unos 7B activos por token.
- Comprensión de imagen a texto: el pipeline es `image-text-to-text` y la torre Pixtral se mantiene íntegra en BF16 en memoria host fijada.
- Soporte de agentes y trazas de herramientas, evidenciado por que el conjunto de evaluación `eval160_v2_4k` incluye cinco fuentes de trazas de agente y herramientas.
- Capacidad de decodificación especulativa mediante la cabeza MTP de 98.304 filas incluida en el paquete.
- Comportamiento multilingüe esperado por la composición del conjunto de evaluación (rebanadas de prosa, código, matemáticas, ciencia, multilingüe y razonamiento), aunque el listado de idiomas oficial no está disponible.
- Variante «Uncensored»/abliterated: el checkpoint base ha sido editado para reducir rechazos, lo que amplía el rango de prompts aceptados.
- No se documentan capacidades de tool calling estructurado ni de audio en la información disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD RDNA 4: el paquete está diseñado para ejecutarse al 100 % en VRAM sobre dos tarjetas de 32 GiB (gfx1201) con radiance 2.13.0, lo que convierte a cualquier equipo con 2×32 GiB en un entorno viable para un MoE de 95B, algo inviable con cuantizaciones estándar de mayor tamaño.
- Atención a documentos extensos con caché KV FP8: las variantes m332 y m313 ofrecen entre 1,54M y 1,70M tokens de caché KV en FP8 en configuración TP2, adecuadas para indexado y resumen de corpus largos o procesamiento de contratos y expedientes completos.
- Procesamiento de imágenes en pipelines de agentes: la torre Pixtral en BF16 permite tareas de extracción de información de capturas, formularios o gráficas como primer paso de un flujo multiherramienta.
- Investigación sobre edición de pesos y seguridad: la combinación de base abliterated y cuantización trellis de 3-4 bits permite estudiar cómo degrada la cuantización las modificaciones direccionales aplicadas al checkpoint original.
- Evaluación de calidad de cuantizaciones: el autor publica métricas de divergencia KL por documento, mediana, p99, p99.9 y top-1, de modo que el modelo sirve como referencia metodológica para comparar esquemas de compresión de MoE.
- Despliegue de asistentes de generación de código y matemáticas en entornos con restricción de licencia comercial, siempre que se verifique la compatibilidad con `mistral-5-ecosystem-open-weight-license`.
- Sustitución de variantes legacy: si un despliegue ya usaba `ktq-v1-h406` o `h382`, la variante m382 ofrece un 17,7 % menos de KL que h406 con 2,51 GiB menos de VRAM, y m357 un 19,8 % menos de KL que h382 con 2,77 GiB menos de VRAM, sin cambiar el hardware.

## Benchmarks y rendimiento

El autor publica evaluaciones de divergencia KL (no benchmarks de tareas como MMLU o HumanEval), medidas frente a una referencia nativa MXFP4 de 58,80 GiB construida a partir del checkpoint base, con caché KV en BF16 y `tp-wire: exact`. Menor KLD es mejor. No se han publicado resultados de benchmarks de tareas tipo MMLU, HumanEval o GSM8K en la información disponible.

`wikitext-2-raw-v1` (292.285 posiciones, 488 documentos):

| Modelo | Tamaño exacto | KLD medio | Delta vs ref | Mediana | p99 | Top-1 | PPL (ratio) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Referencia nativa MXFP4 | 58,80 GiB | 0,000000 | +0,000000 | 0,000000 | 0,0000 | 100,00 % | 7,8144 (1,0000x) |
| `uncensored-iq8r-rtn` (tronco 8 bits) | 55,02 GiB | 0,005128 | +0,005128 | 0,002168 | 0,0492 | 96,75 % | 7,8159 (1,0001x) |
| **ktq-v1-m382** | 50,56 GiB | 0,005943 | +0,005943 | 0,002430 | 0,0589 | 96,64 % | 7,8242 (1,0013x) |
| ktq-v1-h406 (legacy) | 53,07 GiB | 0,007219 | +0,007219 | 0,003129 | 0,0693 | 96,16 % | 7,8300 (1,0019x) |
| **ktq-v1-m357** | 47,93 GiB | 0,008212 | +0,008212 | 0,003324 | 0,0814 | 96,10 % | 7,8384 (1,0031x) |
| ktq-v1-h382 (legacy) | 50,70 GiB | 0,010238 | +0,010238 | 0,004161 | 0,1034 | 95,56 % | 7,8540 (1,0049x) |
| **ktq-v1-m332** | 45,31 GiB | 0,011633 | +0,011633 | 0,004644 | 0,1143 | 95,34 % | 7,8673 (1,0068x) |
| **ktq-v1-m313** | 43,34 GiB | 0,014949 | +0,014949 | 0,005969 | 0,1499 | 94,75 % | 7,8890 (1,0095x) |

`eval160_v2_4k` (250.364 posiciones, 160 documentos, 39 fuentes; la columna de 34 fuentes limpias excluye 19.129 posiciones de trazas de agente y herramientas con turnos enmascarados sin calibrar):

| Modelo | Tamaño exacto | KLD medio completo | Mediana | p99 | Top-1 completo | PPL (ratio) | KLD 34 fuentes limpias (Top-1) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Referencia nativa MXFP4 | 58,80 GiB | 0,000000 | 0,000000 | 0,0000 | 100,00 % | 4,9590 (1,0000x) | 0,000000 (100,00 %) |
| **ktq-v1-m382** | 50,56 GiB | 0,020565 | 0,001244 | 0,2891 | 96,80 % | 4,9630 (1,0008x) | 0,006785 (97,39 %) |
| **ktq-v1-m357** | 47,93 GiB | 0,025147 | 0,001623 | 0,3681 | 96,35 % | 4,9941 (1,0071x) | 0,008989 (96,97 %) |
| **ktq-v1-m332** | 45,31 GiB | 0,029686 | 0,002245 | 0,4776 | 95,82 % | 5,0015 (1,0086x) | 0,012473 (96,47 %) |
| **ktq-v1-m313** | 43,34 GiB | 0,035222 | 0,002879 | 0,5975 | 95,29 % | 4,9935 (1,0070x) | 0,016008 (95,95 %) |

Nota del autor sobre rendimiento: `tp-wire: wht6` acelera los prompts entre un 5 y un 8 % en PCIe 4.0 x16, a cambio de un 26 % más de KL en textos largos en m332 (de 0,0043 a 0,0055, equivalente a bajar un escalón de tamaño). La medición del impacto de la caché KV FP8 no estaba disponible en el momento de publicar la model card.

## Requisitos de hardware

- VRAM: entre 19,5 GiB y 23,1 GiB por tarjeta en configuración tensor-paralelo de 2 (TP2), incluyendo pesos, escalas y estado de runtime; en total, entre 43,34 GiB (m313) y 50,56 GiB (m382).
- GPU: exclusivamente AMD RDNA 4 (`gfx1201`) con ROCm, según el autor; el paquete está empaquetado para el motor radiance y no se menciona soporte para NVIDIA ni Apple Silicon.
- Configuración mínima recomendada: 2×32 GiB de VRAM (TP2) para todas las variantes, con la torre de visión BF16 en memoria host fijada y margen para la cabeza MTP en 2 bits.
- Colonias: no cabe en GPU de consumo de 24 GB ni en una sola tarjeta de 48 GB, porque la arquitectura exige dos dispositivos para el paralelismo de tensores previsto.
- Despliegue: runtime radiance `stilldeadcode/radiance:2.13.0` con el conjunto de plugins `radiance-ktq` versión `ktq-2.13.0-r0.7.10` o posterior (recomendada `ktq-2.13.0-r0.7.13`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor solo indica mejoras relativas (5-8 % más rápido con `wht6`, decodificación especulativa activada con la cabeza MTP; los builds m382/m357 decodifican más rápido que los legacy h406/h382 según la model card); no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | KLD medio (wikitext-2) | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Referencia nativa MXFP4 del checkpoint base | 58,80 GiB | MXFP4 sin trellis | 0,000000 | 100,00 % | mistral-5-ecosystem-open-weight-license | Checkpoint base en Hugging Face |
| `uncensored-iq8r-rtn` | 55,02 GiB | Tronco IQ8 + RTN, MXFP4 intacto | 0,005128 | 96,75 % | igual que la base | Build publicado por el mismo autor |
| ktq-v1-m382 (este modelo) | 50,56 GiB | KTQ-v1 HEPH, 3,82 bits/experto | 0,005943 | 96,64 % | mistral-5-ecosystem-open-weight-license | Hugging Face (ktquant) |
| ktq-v1-m357 (este modelo) | 47,93 GiB | KTQ-v1 HEPH, 3,57 bits/experto | 0,008212 | 96,10 % | mistral-5-ecosystem-open-weight-license | Hugging Face (ktquant) |
| ktq-v1-m332 (este modelo) | 45,31 GiB | KTQ-v1 HEPH, 3,32 bits/experto | 0,011633 | 95,34 % | mistral-5-ecosystem-open-weight-license | Hugging Face (ktquant) |
| ktq-v1-m313 (este modelo) | 43,34 GiB | KTQ-v1 HEPH, 3,13 bits/experto | 0,014949 | 94,75 % | mistral-5-ecosystem-open-weight-license | Hugging Face (ktquant) |
| ktq-v1-h406 / h382 (legacy) | 53,07 / 50,70 GiB | KTQ-v1 legacy, reemplazados | 0,007219 / 0,010238 | 96,16 % / 95,56 % | igual que la base | Sustituidos por los anteriores |

No hay comparación con cuantizaciones GGUF de terceros ni con otros motores porque el formato KTQ es propietario de radiance; no se ha podido encontrar un modelo de la misma categoría evaluado en condiciones equivalentes.

## Limitaciones y advertencias

- Dependencia total de hardware AMD y del runtime radiance: los ficheros no son portables a GGUF ni a safetensors estándar y probablemente no carguen en vLLM, llama.cpp u Ollama.
- Riesgo de alucinación y de contenido inadecuado aumentado por el sufijo «Uncensored»: el checkpoint base ha sido ablitterated, lo que elimina las capas de rechazo y no corrige los sesgos subyacentes ni garantiza precisión factual.
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia de pesos abiertos específica del ecosistema Mistral, no una licencia permisiva de tipo Apache o MIT; es obligatorio revisar sus términos antes de cualquier uso comercial y verificar cómo se aplica a una obra derivada cuantizada por un tercero con un nombre distinto.
- Sesgos conocidos: no disponibles en la información proporcionada; dado que el modelo base es un checkpoint reeditado por terceros y no un entrenamiento verificado de Mistral, no existen evaluaciones de sesgo publicadas.
- Idiomas soportados sin documentar: el paquete no enumera idiomas, por lo que no se puede confirmar cobertura de castellano ni de lenguas minoritarias sin pruebas propias.
- Pérdida de calidad medible: incluso la mejor variante (m382) pierde 3,36 puntos porcentuales de top-1 y multiplica la perplejidad por 1,0013 frente a la referencia nativa; en el test multicategoría completo la pérdida de top-1 sube a 3,20 pp y el p99.9 multiplica por más de tres el error del p99.
- Configuración de transporte tensorial sensible: `tp-wire: exact` degrada la velocidad de prompts frente a `wht6`, pero `wht6` penaliza con un 26 % más de KL en textos largos, por lo que hay que elegir según el caso de uso.
- Caché KV FP8 sin medir: el autor no había completado las mediciones sobre el impacto de la caché FP8 en el momento de publicar la ficha, así que la calidad en contextos largos con esa configuración es incierta.
- Las métricas de calidad son divergencias de distribución, no resultados de tareas; no se documentan resultados de benchmarks de razonamiento, código ni matemáticas.
- Reputación del repositorio: 3 me gusta y 9.812 descargas; el proyecto está en fase preview y los ficheros legacy ya se han sustituido una vez, por lo que puede haber cambios de formato.

## Enlaces

- Página en Hugging Face: https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-preview-uncensored-ktq
- Checkpoint base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq (versión recomendada): https://git.stilldeadco.de/ktquant/radiance-ktq/releases/tag/ktq-2.13.0-r0.7.13
