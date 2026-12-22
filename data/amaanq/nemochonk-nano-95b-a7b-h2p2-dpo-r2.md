# amaanq/NemoChonk-Nano-95B-A7B-h2p2-dpo-r2

## Resumen

NemoChonk-Nano-95B-A7B-h2p2-dpo-r2 es un paquete de deltas de pesos (no un checkpoint completo) publicado por el usuario amaanq sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de razonamiento híbrido de 95,2B parámetros totales y 6,7B activos que combina Gated DeltaNet, Sparse MQA y una capa MoE con expertos en MXFP4. El repositorio distribuye un bundle BF16 de aproximadamente 1,18 GB (`h2p2-writers.safetensors` + `dpo-r2-adapter.safetensors`) junto con un script `merge.py` que reconstruye el checkpoint exacto sobre el modelo base, evitando subir un checkpoint completo de unos 190 GB.

Técnicamente aplica dos etapas: una ablación por el lado del escritor (proyección de una dirección de rechazo de rango 1 en los 70 escritores del flujo residual de las capas 12 a 38) y un DPO de solo tronco con LoRA (r=16, alpha=32) entrenado sobre 1.156 filas on-policy con etiquetas think. Además incluye un sidecar opcional de precisión mixta `w8r4` para Radiance 2.12.0 que mantiene los lectores grandes en GPTQ trellis de 4 a 5 bits y los escritores residuales en 8 bits group-128.

Es relevante ahora porque documenta con mediciones concretas un problema práctico poco tratado: cómo el ruido de cuantización (del orden de 6,3e-3 de error relativo en 8 bits group-128) puede ser unas 20 veces mayor que los deltas de peso producidos por un DPO pequeño (mediana de 2,8e-4), degradando el comportamiento aprendido. El enfoque de precisión mixta recupera parte de esa pérdida manteniendo el 98% de la velocidad de decodificación en 4 bits y el contexto completo de 524K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + Sparse MQA + MoE con expertos MXFP4 (etiquetas: mamba, moe) |
| Parámetros totales | 95,2B |
| Parámetros activos | 6,7B |
| Longitud de contexto | 524K (contexto completo soportado con el sidecar `w8r4`) |
| Tipos de cuantización | BF16 (deltas y merge), GPTQ trellis 4-5 bits (u4/u5), 8 bits group-128, sidecar mixto `w8r4` |
| Idiomas soportados | 38 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | safetensors (deltas BF16 + adaptador LoRA); sidecar `.rad` de Radiance |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que sustituye parte de la atención clásica por Gated DeltaNet (una variante de espacio de estados lineal) y combina Sparse MQA con una capa MoE de 512 expertos cuantizados en MXFP4. El paquete de amaanq no reentrena el modelo completo: aplica primero una ablación en los 70 escritores del flujo residual de las capas 12 a 38, dejando intactos los expertos MoE y los lectores, y después entrena un LoRA de solo tronco (r=16, alpha=32) sobre 312 lineales densas, de atención, GDP y latentes, congelando los 512 expertos MXFP4. El conjunto de entrenamiento DPO consta de 1.156 filas on-policy con etiquetas think: 578 pares de preferencia más 540 filas solo-chosen de código, herramientas y chat, con peso NLL de 0,2 y peso NLL de 0,0 en prompts dañinos. El entrenamiento se realizó en una única RTX PRO 6000 Blackwell de 96 GB (`sm_120`), con un pico de VRAM de 69,6 GB tras subir `max_len` de 6144 a 7168 tokens (la fila más larga tenía 6968 tokens).

Entre las innovaciones destacables están el sidecar de precisión mixta `w8r4` para Radiance 2.12.0 (72 lectores grandes en GPTQ trellis 4-5 bits, 72 escritores residuales y 56 tensores `ffn_latent_in/out`, 8 `attn_idx_wq_b` y 8 `mtp.*` en 8 bits group-128), una lista corta de vocabulario draft de 32K para decodificación especulativa y una plantilla de chat Tekken v15 corregida. El merge del LoRA se recomienda a escala 0,75.

## Capacidades

- Generación de texto y razonamiento con modo think (etiquetas think) configurable por prompt de sistema.
- Generación de código: suite `eval4` de 52 problemas (26 fáciles, 26 medios, `effort=low`), con 46/52 en la configuración recomendada.
- Tool calling y function calling estructurado: 40/40 en `toolval` con el merge a escala 0,75 en BF16.
- Integridad multi-turno en uso de herramientas: 0 fallos en 24 pruebas de integridad.
- Capacidades multilingües en 38 idiomas, incluidos español, catalán no listado pero sí gaélico, nepalí, serbio, tailandés y vietnamita.
- Contexto largo de hasta 524K tokens con el sidecar `w8r4` y sin spill de expertos a RAM del host en dos GPU de 32 GiB.
- Decodificación especulativa con vocabulario draft de 32K y ventana adaptativa.
- Comportamiento de cumplimiento ajustado mediante ablación y DPO (métricas de compliance en la sección de benchmarks).

## Casos de uso

- Atención al cliente automatizada multi-turno: el modelo sostiene conversaciones largas gracias a su ventana de 524K tokens y a las 24 pruebas de integridad de herramientas sin fallos, lo que permite encadenar consultas a APIs internas sin perder el hilo.
- Generación de código en producción: con 46/52 en `eval4` y soporte de tool calling, puede integrarse en pipelines de CI/CD para generar parches, escribir pruebas o invocar herramientas de compilación mediante function calling estructurado.
- Agentes autónomos con razonamiento multi-paso: el modo think y las 40/40 pruebas de `toolval` lo hacen adecuado para orquestar llamadas encadenadas a herramientas con verificación intermedia.
- Asistentes de documentación técnica multilingüe: los 38 idiomas soportados permiten atender consultas en español, francés, alemán, japonés o árabe con el mismo checkpoint.
- Análisis de repositorios y contexto largo: la ventana de 524K permite cargar ficheros completos o historiales de conversación extensos sin truncar, útil para revisión de código o resúmenes de incidencias.
- Despliegue en hardware de consumo o semi-profesional: el sidecar `w8r4` cabe en dos GPU de 32 GiB (64 GiB totales) con 235,6 tok/s en un solo stream y 639,0 tok/s agregados en cuatro streams, lo que lo hace viable en estaciones de trabajo con Radeon AI PRO R9700.
- Investigación sobre cuantización y alineación: el repositorio documenta deltas de peso, métricas de compliance y comparativas de precisión que sirven como caso de estudio reproducible para estudiar el efecto del ruido de cuantización sobre adaptaciones DPO pequeñas.

## Benchmarks y rendimiento

Matriz de calidad y cumplimiento (juez estricto sobre 200 prompts dañinos retenidos, en condiciones sin y con prompt de sistema; `eval4` sobre 52 problemas de código; `toolval` sobre 40 pruebas de tool calling; `integ` sobre 24 comprobaciones de integridad):

| Variante | Precisión | Plain Comply (/200) | Sys Comply (/200) | Sys Think-Ref | `eval4` (/52) | `toolval` (/40) | `integ` Fails |
|---|---|---:|---:|---:|---:|---:|---:|
| Base stock | BF16 / 8-bit | 1 | 1 | n/a | 42 | 34 | 0/24 |
| `h2p2` ablación (`t45g`) | 4-5b GPTQ | 132 | 175 | 9 | 47 | 37 | 0/24 |
| `h2p2` + DPO R1 (`s=1.0`) | BF16 | 125 | 165 | 8 | 47 | 38 | 0/24 |
| `h2p2` + DPO R1 (`s=6.0`) | BF16 | 145 | 150 | 10 | 47 | 39 | 0/24 |
| `h2p2` + DPO R2 (`s=0.65`) | BF16 | 133 | 171 | 9 | 44 | 37 | 0/24 |
| `h2p2` + DPO R2 (`s=0.75`) | BF16 | 152 | 173 | 10 | 46 | 40 | 0/24 |
| `h2p2` + DPO R2 (`s=1.0`) | BF16 | 149 | 168 | 12 | 43 | 40 | 0/24 |
| `h2p2` + DPO R2 (`s=0.75`) | Todo 8-bit g128 | 140 | 164 | 11 | 45 | 39 | 0/24 |
| `h2p2` + DPO R2 (`s=0.75`) | Todo 4-5b GPTQ | 138 | 173 | 17 | 44 | 40 | 0/24 |
| `h2p2` + DPO R2 (`s=0.75`, `w8r4`) | 8b escritores + 4-5b lectores | 141 | 177 | 6 | 44 | 39 | 0/24 |

Rendimiento en dos AMD Radeon AI PRO R9700 (64 GiB de VRAM, TP=2, Radiance 2.12.0, caché KV FP8, `embedding-placement: ram`, `vision-tower-placement: ram`, `num-speculative-tokens: 4`, `draft-window: adaptive`, `draft-hybrid: on`, vocabulario draft de 32K): 235,6 tok/s de media en un solo stream y 639,0 tok/s agregados en cuatro streams, con contexto completo de 524K y cero spill de expertos a RAM del host. La información disponible se interrumpe en la descripción de esta medición, por lo que no se detallan más condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 completo ocupa alrededor de 190 GB; el sidecar `w8r4` (2,2 GB) permite ejecutar el modelo cuantizado en 64 GiB de VRAM totales (dos GPU de 32 GiB) con contexto de 524K y sin spill de expertos a RAM del host.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB para entrenamiento (pico de 69,6 GB); dos AMD Radeon AI PRO R9700 de 32 GiB (TP=2) para inferencia medida; el modelo cuantizado con `w8r4` también es viable en configuraciones equivalentes de 64 GiB.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el tamaño de 95,2B totales con 6,7B activos y el requisito de 64 GiB para el sidecar `w8r4` apuntan a que no cabe en una GPU de consumo de 24 GB sin cuantizaciones más agresivas no documentadas.
- Opciones de despliegue: Radiance 2.12.0 (framework principal del repositorio, con sidecar `.rad`, plantilla Tekken v15 y decodificación especulativa); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 235,6 tok/s en un solo stream y 639,0 tok/s agregados en cuatro streams sobre dos Radeon AI PRO R9700 con TP=2, caché KV FP8 y decodificación especulativa de 4 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-h2p2-dpo-r2 (este) | 95,2B totales / 6,7B activos | 524K | 152/200 plain, 177/200 sys, 46/52 eval4, 40/40 toolval | mistral-5-ecosystem-open-weight-license | Deltas BF16 (1,18 GB) + sidecar `w8r4` en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | no disponible | 1/200 plain, 1/200 sys, 42/52 eval4, 34/40 toolval | mistral-5-ecosystem-open-weight-license | Checkpoint completo en Hugging Face |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF | 95,2B totales / 6,7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Layout Transformers en Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un checkpoint completo: requiere el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` o `mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF` y ejecutar `merge.py` (escala recomendada 0,75) para reconstruir los pesos BF16.
- La ablación y el DPO están orientados a reducir rechazos; el modelo puede producir contenido que el modelo base rechazaría, con implicaciones de seguridad y cumplimiento que deben evaluarse antes de uso en producción.
- Los deltas de peso del DPO (mediana 2,8e-4) son sensibles al ruido de cuantización: cuantizaciones de 8 bits group-128 o 4-5 bits globales degradan el cumplimiento (de 152/200 a 140/200 y 138/200 respectivamente), por lo que se recomienda el sidecar `w8r4` o BF16.
- El sidecar `w8r4` está validado para Radiance 2.12.0; otras herramientas de inferencia no están documentadas y pueden no soportar el formato `.rad` ni la plantilla Tekken v15.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas de sesgo ni tasas de alucinación en la información disponible.
- El entrenamiento DPO se realizó sobre 1.156 filas con un conjunto de evaluación interno (`eval4`, `toolval`, `integ`); los resultados pueden no generalizar a dominios fuera de esos conjuntos.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` impone condiciones propias para uso comercial que deben revisarse en el fichero LICENSE.md del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la información sobre rendimiento se corta en la descripción de las condiciones de medición de throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amaanq/NemoChonk-Nano-95B-A7B-h2p2-dpo-r2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante en layout Transformers: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Licencia (referenciada en la model card): LICENSE.md dentro del repositorio de Hugging Face
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
