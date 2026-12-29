# keptn/nemochonk-nano-95B-a7b-uncensored-ktq

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored (KTQ-v1 para Radiance) es una cuantización de cuatro variantes del checkpoint OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, publicada por el usuario keptn en Hugging Face el 20 de diciembre de 2026. Se trata de un modelo MoE multimodal con torre de visión Pixtral (image-text-to-text) que el autor redistribuye en formato KTQ-v1 con codificación trellis sobre MXFP4 (HEPH), pensado específicamente para su ejecución en tarjetas AMD RDNA 4 (gfx1201) mediante el runtime Radiance.

El modelo original está etiquetado como "uncensored" y "abliterated", es decir, con las capas de rechazo mitigadas o eliminadas, y combina una arquitectura MoE de 95B de parámetros totales con aproximadamente 7B activos por token (de ahí el sufijo A7B). La cuantización reduce el peso total de 58,80 GiB de la referencia MXFP4 nativa a entre 43,34 GiB (m313) y 50,56 GiB (m382), lo que permite cargarlo al 100 % en VRAM en dos tarjetas de 32 GiB con tensor paralelo (TP2).

Su relevancia ahora es doble: por un lado, ofrece una vía práctica de ejecutar un modelo multimodal de 95B en hardware AMD consumer/prosumer; por otro, demuestra que la cuantización trellis-coded MXFP4 puede mantener una divergencia KL muy baja frente al checkpoint original (0,0059 en m382 sobre wikitext-2) mientras reduce el tamaño en más de 8 GiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con torre de visión Pixtral (image-text-to-text) |
| Parámetros totales | 95B (según nombre del modelo original) |
| Parámetros activos | Aproximadamente 7B por token (sufijo A7B) |
| Longitud de contexto | No disponible; el autor indica soporte de más de 1M de tokens en caché KV FP8 con TP2 en 2x 32 GiB |
| Tipos de cuantización | KTQ-v1 con codificación trellis sobre MXFP4 (HEPH); cuatro variantes: m382, m357, m332 y m313 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en HF) |
| Formato de pesos | KTQ-v1 (plugin radiance-ktq); requiere Radiance 2.13.0 o superior |

## Arquitectura y entrenamiento

El modelo base es OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un MoE multimodal de 95B de parámetros totales con aproximadamente 7B activos, equipado con una torre de visión Pixtral en BF16 completa y una cabeza de borrador MTP (multi-token prediction) de 98.304 filas en 2 bits. El autor de la cuantización no documenta los datos de entrenamiento del modelo base, el número de tokens vistos, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al checkpoint original y no está disponible en la model card analizada.

La contribución técnica de esta ficha es la cuantización KTQ-v1: cuatro builds de expertos enrutados codificados con trellis sobre MXFP4 (denominados HEPH) que sustituyen a los antiguos h382 y h406. Según el autor, para el mismo tamaño las nuevas builds se mantienen más cerca del checkpoint original y decodifican más rápido. Las variantes se nombran por los bits reales por peso de los expertos enrutados multiplicados por 100 (382, 357, 332 y 313), con "m" indicando la media sobre todas las capas de expertos. Requiere el runtime stilldeadcode/radiance:2.13.0 y el plugin radiance-ktq 2.13.0-r0.7.10 o superior (recomendado r0.7.13). El autor menciona además una opción `tp-wire: wht6` que acelera los prompts entre un 5 y un 8 % en PCIe 4.0 x16 a cambio de un +26 % de KL en textos largos para m332.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto con salida de texto (pipeline image-text-to-text).
- Torre de visión Pixtral en BF16 completa, lo que permite razonamiento sobre imágenes sin degradar la calidad visual en la cuantización.
- Razonamiento y generación de código: el benchmark eval160_v2_4k incluye slices de prosa, código, matemáticas, ciencia, multilingüe y razonamiento.
- Soporte de agentes y trazas de tool calling: el conjunto de evaluación incluye cinco fuentes de agent/tool-trace con 19.129 posiciones.
- Modo "uncensored" y "abliterated": capas de rechazo mitigadas o eliminadas, orientado a usos sin filtros editoriales.
- Decodificación especulativa mediante la cabeza MTP de 98.304 filas en 2 bits incluida en el despliegue.
- Capacidad multilingüe identificada en el conjunto de evaluación, aunque los idiomas concretos no están listados en la model card.

## Casos de uso

- Asistente multimodal en producción local: al soportar image-text-to-text con torre Pixtral completa en BF16 y más de 1M de tokens de contexto en caché KV FP8, se puede desplegar en dos aceleradores RDNA 4 de 32 GiB para tareas de análisis de documentos, capturas o imágenes técnicas sin salida a la nube.
- Análisis de documentación técnica y código: los slices de código y razonamiento del conjunto eval160_v2_4k indican que el modelo está orientado a tareas de ingeniería; puede integrarse en flujos de revisión de código que ya explotan el tool calling.
- Agentes con múltiples pasos y llamadas a herramientas: la presencia de fuentes de agent/tool-trace en la evaluación y el soporte MTP permiten construir agentes con historial largo y latencia reducida.
- Investigación en modelos "uncensored": útil para estudiar el efecto del abliteration y de la cuantización sobre la calidad de un MoE de 95B sin las restricciones editoriales del modelo original.
- Evaluación comparativa de cuantizaciones: las cuatro variantes (m382, m357, m332, m313) ofrecen una curva calidad-tamaño medida en KL, lo que sirve para calibrar pipelines de cuantización propios.
- Despliegue en entornos con hardware AMD RDNA 4: al estar optimizado para `gfx1201` con el runtime Radiance, permite sacar rendimiento a GPUs Radeon Pro/RX de 32 GiB en cargas que tradicionalmente se reservan a GPUs NVIDIA.
- Generación visual con contexto largo en multiconsulta: los modelos m332 y m313 reservan más VRAM para la caché KV (hasta 1,54M y 1,70M de tokens FP8 en TP2) y son adecuados para sesiones múltiples simultáneas con imágenes.

## Benchmarks y rendimiento

El autor publica mediciones de divergencia KL de vocabulario completo (262.144 tokens) frente a una referencia MXFP4 nativa (58,80 GiB) en dos conjuntos. Menor KLD es mejor.

**wikitext-2-raw-v1 (292.285 posiciones, 488 documentos, KV BF16, tp-wire exact)**

| Modelo | Tamaño | KLD medio | Delta KLD | Top-1 | Top-1 delta | PPL (ratio) |
|---|---:|---:|---:|---:|---:|---:|
| Referencia MXFP4 nativa | 58,80 GiB | 0,000000 | +0,000000 | 100,00 % | +0,00 pp | 7,8144 (1,0000x) |
| uncensored-iq8r-rtn | 55,02 GiB | 0,005128 | +0,005128 | 96,75 % | -3,25 pp | 7,8159 (1,0001x) |
| ktq-v1-m382 (HEPH) | 50,56 GiB | 0,005943 | +0,005943 | 96,64 % | -3,36 pp | 7,8242 (1,0013x) |
| ktq-v1-h406 (legacy) | 53,07 GiB | 0,007219 | +0,007219 | 96,16 % | -3,84 pp | 7,8300 (1,0019x) |
| ktq-v1-m357 (HEPH) | 47,93 GiB | 0,008212 | +0,008212 | 96,10 % | -3,90 pp | 7,8384 (1,0031x) |
| ktq-v1-h382 (legacy) | 50,70 GiB | 0,010238 | +0,010238 | 95,56 % | -4,44 pp | 7,8540 (1,0049x) |
| ktq-v1-m332 (HEPH) | 45,31 GiB | 0,011633 | +0,011633 | 95,34 % | -4,66 pp | 7,8673 (1,0068x) |
| ktq-v1-m313 (HEPH) | 43,34 GiB | 0,014949 | +0,014949 | 94,75 % | -5,25 pp | 7,8890 (1,0095x) |

**eval160_v2_4k (250.364 posiciones, 160 documentos, 39 fuentes, KV BF16, tp-wire exact)**

| Modelo | Tamaño | KLD medio | Top-1 | PPL (ratio) | KLD 34 fuentes limpias (Top-1) |
|---|---:|---:|---:|---:|---:|
| Referencia MXFP4 nativa | 58,80 GiB | 0,000000 | 100,00 % | 4,9590 (1,0000x) | 0,000000 (100,00 %) |
| ktq-v1-m382 (HEPH) | 50,56 GiB | 0,020565 | 96,80 % | 4,9630 (1,0008x) | 0,006785 (97,39 %) |
| ktq-v1-m357 (HEPH) | 47,93 GiB | 0,025147 | 96,35 % | 4,9941 (1,0071x) | 0,008989 (96,97 %) |
| ktq-v1-m332 (HEPH) | 45,31 GiB | 0,029686 | 95,82 % | 5,0015 (1,0086x) | 0,012473 (96,47 %) |
| ktq-v1-m313 (HEPH) | 43,34 GiB | 0,035222 | 95,29 % | 4,9935 (1,0070x) | 0,016008 (95,95 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible; las tablas anteriores son las únicas métricas publicadas.

## Requisitos de hardware

- VRAM estimada: 100 % en VRAM con TP2 en dos tarjetas de 32 GiB. Pesos por tarjeta según variante: 23,1 GiB (m382), 21,8 GiB (m357), 20,5 GiB (m332) y 19,5 GiB (m313) en TP2; capacidad de caché KV FP8 correspondiente: 1,10M, 1,32M, 1,54M y 1,70M tokens.
- GPU recomendadas: tarjetas AMD RDNA 4 (gfx1201) de 32 GiB en configuración TP2; la torre Pixtral BF16 completa se mantiene en RAM del host fijada (pinned host RAM).
- ¿Cabe en GPU consumer? Las variantes están pensadas para 2x 32 GiB y no se documenta ejecución en GPUs consumer de 24 GiB o inferiores; tampoco se documenta ejecución en una sola tarjeta.
- Opciones de despliegue: runtime Radiance 2.13.0 (stilldeadcode/radiance) con el plugin radiance-ktq 2.13.0-r0.7.10 o superior (recomendado r0.7.13); el modelo no está en formato GGUF, por lo que llama.cpp, Ollama, vLLM y TGI no son compatibles según la información disponible.
- Latencia y throughput: el autor indica que las builds HEPH decodifican más rápido que h382 y h406 y que la opción `tp-wire: wht6` acelera los prompts entre un 5 y un 8 % en PCIe 4.0 x16; no se proporcionan cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tamaño | KLD en wikitext-2 (vs ref) | Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| OpenUncensored Native MXFP4 (referencia) | 58,80 GiB | 0,000000 | 100,00 % | no disponible | HF (OpenUncensored) |
| uncensored-iq8r-rtn | 55,02 GiB | 0,005128 | 96,75 % | no disponible | no disponible |
| ktq-v1-m382 (HEPH) | 50,56 GiB | 0,005943 | 96,64 % | mistral-5-ecosystem-open-weight | HF (keptn) |
| ktq-v1-h406 (legacy) | 53,07 GiB | 0,007219 | 96,16 % | mistral-5-ecosystem-open-weight | HF (keptn, sustituido) |
| ktq-v1-m357 (HEPH) | 47,93 GiB | 0,008212 | 96,10 % | mistral-5-ecosystem-open-weight | HF (keptn) |
| ktq-v1-h382 (legacy) | 50,70 GiB | 0,010238 | 95,56 % | mistral-5-ecosystem-open-weight | HF (keptn, sustituido) |
| ktq-v1-m332 (HEPH) | 45,31 GiB | 0,011633 | 95,34 % | mistral-5-ecosystem-open-weight | HF (keptn) |
| ktq-v1-m313 (HEPH) | 43,34 GiB | 0,014949 | 94,75 % | mistral-5-ecosystem-open-weight | HF (keptn) |

No se dispone de comparativas frente a otros modelos de la misma categoría y tamaño (por ejemplo otros MoE multimodales de 95B) en la información proporcionada: no disponible.

## Limitaciones y advertencias

- Al ser una cuantización agresiva (0,5 bits por peso efectivos en los expertos enrutados en la variante m357 y por debajo en m313), la fidelidad al modelo original se degrada de forma medible: la KLD crece de 0,0059 en m382 hasta 0,0149 en m313 en wikitext-2.
- El modelo base está marcado como "uncensored" y "abliterated": elimina o mitiga las capas de rechazo, lo que incrementa el riesgo de generar contenido sensible sin filtros y puede afectar a la fiabilidad en tareas con requisitos editoriales o legales.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual sobre el modelo cuantizado; las métricas publicadas son de divergencia KL frente a la referencia, no de exactitud en tareas.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license condiciona el uso comercial a los términos del ecosistema Mistral; conviene revisar sus cláusulas antes de desplegar en producción, y el model card de Hugging Face la etiqueta como "other" con el nombre concreto indicado.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe más allá de lo que indique el modelo original.
- Compatibilidad: solo funciona con Radiance 2.13.0 y el plugin radiance-ktq en versiones concretas y en GPUs AMD RDNA 4 (gfx1201); no hay soporte documentado para CUDA, vLLM, Ollama o llama.cpp.
- Calidad de la caché KV: las tablas KL se midieron con KV BF16 y `tp-wire: exact`; el despliegue por defecto usa KV FP8 en contexto largo, lo que puede introducir degradación no cuantificada en las métricas publicadas.
- Las trazas de agente y tool calling del conjunto eval160_v2_4k pueden contener turnos enmascarados sin calibrar (Tekken v15); las métricas "limpias" excluyen esas cinco fuentes.
- La variante m313 y m332 sacrifican calidad a cambio de VRAM para sesiones múltiples; elegir en función de la carga real, no solo del tamaño.
- Tamaño total del repositorio: 367,1 GB, superior a la suma de un solo archivo, por lo que el almacenamiento local debe planificarse con margen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/nemochonk-nano-95B-a7b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq (release recomendada ktq-2.13.0-r0.7.13): https://git.stilldeadco.de/ktquant/radiance-ktq/releases/tag/ktq-2.13.0-r0.7.13
- Repositorio del plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
