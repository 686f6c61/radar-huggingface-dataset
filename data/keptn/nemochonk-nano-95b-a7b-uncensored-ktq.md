# keptn/nemochonk-nano-95B-a7b-uncensored-ktq

## Resumen
NemoChonk-Nano-95B-a7b-uncensored-ktq es una familia de cuatro cuantizaciones trellis-coded MXFP4 (denominadas HEPH) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, publicadas por el usuario keptn para el runtime radiance sobre GPU AMD RDNA 4 (arquitectura gfx1201). El modelo base es un MoE multimodal de tipo imagen-texto-a-texto con torre de visión Pixtral en BF16, orientado a generar respuestas sin filtros editoriales ("uncensored" / "abliterated").

La publicación es relevante porque sustituye las cuantizaciones anteriores h382 y h406 por cuatro variantes (m382, m357, m332 y m313) que, con menor huella de VRAM, se mantienen más cerca del checkpoint original medido en divergencia KL y decodifican más rápido. Las cuatro caben íntegramente en VRAM en dos tarjetas de 32 GiB con tensor parallelism 2, dejando espacio para más de un millón de tokens de caché KV en FP8 y para la cabeza de borrador MTP de 98.304 filas incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con torre de vision Pixtral en BF16 y cabeza de borrador MTP; cuantizacion trellis-coded MXFP4 (HEPH) |
| Parametros totales | 95B (segun el nombre del modelo; no se detalla el desglose en la informacion disponible) |
| Parametros activos | 7B (segun el sufijo a7b del nombre del modelo) |
| Longitud de contexto | no disponible (la model card solo reporta capacidad de cache KV: hasta 1,70M tokens en FP8 en m313 con TP2) |
| Tipos de cuantizacion | MXFP4 trellis-coded (HEPH), versiones KTQ-v1 con tasas reales de 3,82, 3,57, 3,32 y 3,13 bits por peso en expertos enrutados (m382, m357, m332, m313) |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (campo license: other) |
| Formato de pesos | KTQ-v1 para el runtime radiance (repo de 367,1 GB; cuatro builds: m382 50,56 GiB, m357 47,93 GiB, m332 45,31 GiB, m313 43,34 GiB) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 95B de parámetros totales y 7B activos por token, ampliado con una torre de visión Pixtral en BF16 para entrada de imagen y texto. Las builds publicadas aquí no reentrenan el modelo: son cuantizaciones post-entrenamiento de tipo trellis-coded MXFP4 con bloques de cuantización HEPH y escalas por experto, ejecutables mediante el plugin radiance-ktq (ABI 53) sobre el runtime stilldeadcode/radiance 2.13.0. Las builds incluyen una cabeza de borrador MTP (multi-token prediction) de 98.304 filas en 2 bits para decodificación especulativa.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El nombre del modelo base indica un proceso de "abliteration" para eliminar rechazos, pero no se documenta la metodología concreta. La calibración de las cuantizaciones se valida contra una referencia dorada nativa MXFP4 de 58,80 GiB mediante divergencia KL sobre vocabulario completo (262.144 tokens) con caché KV en bf16 y tp-wire exacto.

## Capacidades
- Generación de texto y razonamiento multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Procesamiento de visión: torre Pixtral completa en BF16, residente en RAM de host fijada (pinned host RAM).
- Razonamiento en agentes y trazas de herramienta: el conjunto de evaluación incluye fuentes de trazas agente/tool (5 fuentes, 19.129 posiciones en eval160_v2_4k).
- Decodificación especulativa mediante cabeza MTP de 98.304 filas en 2 bits.
- Respuestas sin censura editorial (variante "uncensored"/"abliterated" del modelo base).
- Capacidad multilingüe: no disponible (la evaluación incluye rodajas multilingües, pero no se enumeran idiomas).
- Soporte de tool calling / function calling: no disponible explícitamente; la presencia de trazas de herramienta en la evaluación sugiere cobertura parcial, pero no se confirma.

## Casos de uso
- Despliegue multimodal en estaciones AMD RDNA 4: inferencia local de imagen y texto en dos tarjetas de 32 GiB (por ejemplo, Radeon Pro con gfx1201) usando radiance con TP2, aprovechando las 20-23 GiB de pesos por tarjeta y la caché KV FP8 de más de 1M tokens.
- Atención al cliente con contexto largo: la capacidad de 1,10M a 1,70M tokens de caché KV FP8 según la variante permite mantener sesiones multi-turno extensas con histórico completo en memoria, reduciendo la necesidad de resumen o recuperación.
- Investigación sobre modelos sin filtros editoriales: las variantes "uncensored" permiten estudiar el comportamiento del modelo base sin rechazos, útil para evaluación de seguridad ofensiva y análisis de sesgos en entornos controlados.
- Generación de código en pipelines de CI/CD: el modelo es capaz de generar y revisar código; su ejecución con caché KV amplia facilita analizar repositorios completos en una sola pasada cuando la longitud de contexto real lo permita (dato no publicado).
- Prototipado de agentes multimodales: con MTP como cabeza de borrador y trazas de herramienta presentes en la evaluación, sirve para experimentar con bucles multi-paso que combinan capturas o documentos con acciones estructuradas.
- Archivado y catalogación de imágenes: la torre Pixtral permite describir y etiquetar lotes de imágenes en local sin enviar datos a servicios externos, relevante para datos sensibles sujetos a RGPD.
- Evaluación de cuantización en producción: las cuatro builds permiten elegir el compromiso entre huella (43,34 a 50,56 GiB) y fidelidad (KLD de 0,0149 a 0,0059 en wikitext-2-raw-v1) según el presupuesto de VRAM del clúster.

## Benchmarks y rendimiento

Divergencia KL sobre wikitext-2-raw-v1 (292.285 posiciones, 488 documentos, KV bf16, tp-wire exact). Menor es mejor:

| Modelo | Tamano exacto | KLD medio | Delta vs Ref | Top-1 | PPL (ratio) |
|---|---:|---:|---:|---:|---:|
| uncensored-iq8r-rtn (8-bit trunk) | 55,02 GiB | 0,005128 | +0,005128 | 96,75% | 7,8159 (1,0001x) |
| ktq-v1-m382 (HEPH) | 50,56 GiB | 0,005943 | +0,005943 | 96,64% | 7,8242 (1,0013x) |
| Legacy ktq-v1-h406 | 53,07 GiB | 0,007219 | +0,007219 | 96,16% | 7,8300 (1,0019x) |
| ktq-v1-m357 (HEPH) | 47,93 GiB | 0,008212 | +0,008212 | 96,10% | 7,8384 (1,0031x) |
| Legacy ktq-v1-h382 | 50,70 GiB | 0,010238 | +0,010238 | 95,56% | 7,8540 (1,0049x) |
| ktq-v1-m332 (HEPH) | 45,31 GiB | 0,011633 | +0,011633 | 95,34% | 7,8673 (1,0068x) |
| ktq-v1-m313 (HEPH) | 43,34 GiB | 0,014949 | +0,014949 | 94,75% | 7,8890 (1,0095x) |

Divergencia KL sobre eval160_v2_4k (250.364 posiciones, 160 documentos, 39 fuentes, KV bf16, tp-wire exact):

| Modelo | Tamano exacto | KLD medio (39 fuentes) | Top-1 | KLD 34 fuentes limpias (Top-1) |
|---|---:|---:|---:|---:|
| ktq-v1-m382 | 50,56 GiB | 0,020565 | 96,80% | 0,006785 (97,39%) |
| ktq-v1-m357 | 47,93 GiB | 0,025147 | 96,35% | 0,008989 (96,97%) |
| ktq-v1-m332 | 45,31 GiB | 0,029686 | 95,82% | 0,012473 (96,47%) |
| ktq-v1-m313 | 43,34 GiB | 0,035222 | 95,29% | 0,016008 (95,95%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de capacidad en la información disponible.

## Requisitos de hardware
- VRAM estimada: 23,1 GiB por tarjeta en m382, 21,8 GiB en m357, 20,5 GiB en m332 y 19,5 GiB en m313 con TP2 sobre 2x 32 GiB.
- GPU recomendadas: exclusivamente AMD RDNA 4 (gfx1201) con 32 GB, dos o cuatro tarjetas; no se soportan GPUs NVIDIA según la información disponible.
- Cabe en GPU de consumo: no disponible; RDNA 4 de consumo (por ejemplo gfx1201 con menos de 32 GB) no se contempla en la model card, que exige tarjetas de 32 GB.
- Opciones de despliegue: runtime stilldeadcode/radiance 2.13.0 con plugin radiance-ktq 2.13.0-r0.7.10 o superior (recomendado r0.7.13), Linux. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos; la model card indica que las builds HEPH decodifican más rápido que las legacy h382/h406. La opción tp-wire: wht6 acelera los prompts entre un 5 y un 8% en PCIe 4.0 x16 a cambio de un 26% más de KL en textos largos con m332 (0,0043 a 0,0055).
- RAM de host: se requiere RAM fijada suficiente para alojar la torre de visión Pixtral completa en BF16 (tamaño no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD wikitext-2) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ktq-v1-m382 (HEPH) | 95B totales / 7B activos | no disponible (1,10M tokens KV FP8) | 0,005943 | 50,56 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face, 9.812 descargas |
| ktq-v1-m357 (HEPH) | 95B totales / 7B activos | no disponible (1,32M tokens KV FP8) | 0,008212 | 47,93 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Legacy ktq-v1-h406 | 95B totales / 7B activos | no disponible | 0,007219 | 53,07 GiB | mistral-5-ecosystem-open-weight-license | reemplazado por las builds HEPH |
| uncensored-iq8r-rtn | 95B totales / 7B activos | no disponible | 0,005128 | 55,02 GiB | mistral-5-ecosystem-open-weight-license | variante de referencia de 8 bits en el tronco |

No se ofrecen comparaciones con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias
- Sesgos: el modelo base está marcado como "uncensored" y "abliterated", por lo que puede producir contenido sensible o inapropiado que otros modelos rechazarían; no se documentan sesgos medidos.
- Riesgo de alucinación: la model card no aporta evaluaciones de fidelidad factual; la divergencia KL mide parecido al checkpoint original, no veracidad.
- Idiomas: no se enumeran idiomas soportados; la evaluación incluye rodajas multilingües pero sin detalle.
- Licencia: mistral-5-ecosystem-open-weight-license (campo license: other); es necesario revisar los términos del ecosistema antes de uso comercial, especialmente por el estado "uncensored" del modelo base.
- Restricción de hardware: solo funciona en AMD RDNA 4 (gfx1201) con el runtime radiance 2.13.0 y el plugin radiance-ktq; no hay soporte documentado para NVIDIA, llama.cpp, vLLM ni Ollama.
- Dependencia de plugins: requiere la versión del plugin ktq-2.13.0-r0.7.10 o superior; el ABI 53 limita la compatibilidad con versiones del runtime.
- Calidad de cuantización: las variantes menores (m332, m313) tienen KLD hasta 2,5 veces mayor que m382 y pérdidas de Top-1 de hasta 2 puntos porcentuales.
- Trazas de herramienta no calibradas: 5 de las 39 fuentes de eval160_v2_4k contienen turnos de usuario/prompt enmascarados sin calibrar en Tekken v15, lo que eleva el KLD agregado (0,0206 en m382 frente a 0,0068 en las 34 fuentes limpias).
- La caché KV en FP8 no está medida; las cifras de capacidad (1,10M a 1,70M tokens) son estimaciones de diseño.
- El repositorio pesa 367,1 GB, lo que exige espacio en disco considerable incluso aunque solo se descargue una build.

## Enlaces
- Hugging Face: https://huggingface.co/keptn/nemochonk-nano-95B-a7b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Runtime radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq (release recomendada): https://git.stilldeadco.de/ktquant/radiance-ktq/releases/tag/ktq-2.13.0-r0.7.13
