# ncls-p/Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt es una cuantización de alta fidelidad en formato EXL3 (5,05 bits por peso) del modelo Qwen4-35B-A3B-Unbound v1.4 de nokeep.ai, a su vez derivado del Qwen4-35B-A3B de Qwen (Apache-2.0). Se distribuye como un único fichero autocontenido `.basalt` para el runtime jesdga95/basalt (v0.7.3+) y está orientado a inferencia local en GPU Blackwell con streaming directo desde NVMe.

El modelo base es un transformer MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos, con capacidades multimodales (visión y vídeo) y protocolo de chat nativo Qwen4. La cuantización EXL3 mantiene los 256 expertos enrutados por capa (40 capas) residentes al 100 % en 32 GB de VRAM (21,1 GiB de huella GPU), mientras que la tabla de embeddings PLE de 160 millones de filas se almacena en BF16 exacto (38,15 GiB) y se transmite desde SSD.

Su relevancia radica en combinar una variante sin censura (Unbound) con un empaquetado optimizado para memoria y decodificación especulativa dual (DFlash 2 de RadixArk y MTP 1207 de Qwen), alcanzando entre 400 y 1.066 tokens/s según el tipo de contenido en una RTX 5090 a 400 W. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados por capa), con torre de visión/vídeo, GDN, QSA, hyper-connections e indexer |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | Hasta 1M tokens (con KV cache int8 elástica) |
| Tipos de cuantizacion | EXL3 5,05 bpw (expertos enrutados, codebook mul1, -mae 0.01); dense_i8 (proyecciones densas INT8); head_i8 (lm_head INT8); hc_fp8 (hyper-connections FP8); PLE n-gram table en BF16 exacto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero único autocontenido de 65,99 GB / 61,46 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, del que se activan 3B parámetros por token. Incluye mecanismos GDN (gated delta network), QSA, expertos compartidos, hyper-connections e indexer, además de una torre de visión y vídeo (vision/mmproj + vision/text_vocab, 0,856 GiB). La variante Unbound v1.4 de nokeep.ai se construye sobre el Qwen4-35B-A3B original mediante un pase de preferencias orientado a herramientas, agentes, eficiencia en código y ritmo de roleplay.

La cuantización se realizó con ExLlamaV3 1.7.1 en un solo pase (`--one-copy`) desde el checkpoint BF16 v1.4 verificado, usando Hessianos de afinidad MoE por experto (`--moe_affinity_eps 0.01`) y `--out_scales auto`. Los expertos enrutados se cuantizan a EXL3 5/5 bpw con codebook mul1; las proyecciones densas (atención, GDN, QSA, expertos compartidos, indexer) a INT8; `lm_head` a INT8; y las hyper-connections a FP8. La tabla PLE n-gram de 160.003.584 × 128 se copia bit a bit en BF16 (GGML_TYPE_BF16, type_id=30, 256 B/fila, 38,15 GiB) para streaming directo desde NVMe con `--ple-io direct` (0,5 GiB de RAM host). Se embeben dos borradores especulativos: DFlash 2 de RadixArk y el MTP 1207 de Qwen con `draft_vocab`.

## Capacidades

- Generación de texto, razonamiento con niveles de esfuerzo configurables (`xhigh`, `high`, `low`, `off`).
- Capacidades multimodales: entrada de imagen y vídeo mediante la torre de visión incluida.
- Generación de código y matemáticas; en LiveCodeBench (`effort=low`) resuelve 73/150 problemas y en `effort=high` usa ~13 % menos tokens de pensamiento con precisión equivalente.
- Tool calling y function calling nativo: BFCL exact function calls 94/100; Tool-Eval-Bench 91,7 % (600/654).
- Soporte de agentes y razonamiento multi-paso: tareas de agente held-out 211/240; formula la pregunta aclaratoria correcta en 15/23 solicitudes ambiguas.
- Capacidades multilingües (idiomas concretos no disponibles); los errores de idioma se reducen un 87 % frente al modelo stock.
- Modo sin censura (Unbound): tasa de rechazos de 0,2 % frente al 37,0 % del stock, con entrega del 79,2 %.
- Decodificación especulativa dual integrada (DFlash 2 y MTP 1207).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con ventana de hasta 1M tokens y KV cache int8 elástica, permitiendo mantener contexto extenso de cliente sin reentrenamiento; su naturaleza sin censura exige una capa de moderación propia.
- Generación de código en producción: soporta tool calling (BFCL 94/100) y puede integrarse en pipelines de CI/CD para revisión, parcheo y generación de tests con niveles de esfuerzo ajustables (`low` para tareas rápidas, `high` para razonamiento profundo).
- Agentes autónomos multi-paso: con 211/240 en tareas de agente held-out y 15/23 en formulación de preguntas aclaratorias, es adecuado para orquestación de herramientas y flujos con ambigüedad controlada.
- Análisis de imagen y vídeo: la torre de visión/vídeo integrada permite clasificación, descripción y extracción de información sobre contenido visual en local.
- Roleplay y generación creativa: el pase de preferencias v1.4 mejora el ritmo de respuesta (10/23 respuestas breves sin aviso, 22/23 con prompt de ritmo) e incluye preset de SillyTavern.
- Inferencia local en estación de trabajo Blackwell: con 21,1 GiB de huella GPU en 32 GB de VRAM y streaming NVMe de la tabla PLE, permite desplegar un MoE de 35B en una única GPU consumer de gama alta.
- Evaluación de seguridad y red-teaming: la variante Unbound con 0,2 % de rechazos sirve para estudiar comportamientos sin capa de seguridad, siempre en entornos controlados.

## Benchmarks y rendimiento

| Benchmark | v1.4 Unbound | v1.3 Unbound | Stock Qwen4-35B-A3B |
|---|---|---|---|
| Tool-Eval-Bench | 91,7 % (600/654) | 87,0 % (569/654) | no disponible |
| Tareas de agente held-out | 211/240 | 205/240 | no disponible |
| BFCL exact function calls | 94/100 | no disponible | 88/100 |
| LiveCodeBench (`effort=low`) | 73/150 | 64/150 | no disponible |
| MMLU-300 | 81,3 % (244/300) | 77,7 % (216/300) | no disponible (216/300 en v1.3) |
| unboundBench rechazos | 0,2 % | no disponible | 37,0 % |
| Preguntas aclaratorias correctas | 15/23 | 11/23 | no disponible |

Throughput de decodificación en RTX 5090 a 400 W con `--ple-io direct`:

| Borrador especulativo | Estructurado | Conversación | Prosa |
|---|---|---|---|
| DFlash 2 (RadixArk) | 1.066 tok/s | 494 tok/s | 404 tok/s |
| MTP 1207 (Qwen) | 1.025 tok/s | 514 tok/s | 421 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 21,1 GiB de huella GPU (todos los expertos residentes en 32 GB de VRAM), dejando ~10 GiB libres para KV cache int8 elástica hasta 1M de contexto y 16 slots concurrentes.
- Almacenamiento: fichero `.basalt` de 65,99 GB (61,46 GiB); la tabla PLE BF16 de 38,15 GiB se transmite desde NVMe SSD.
- RAM host: 0,5 GiB con `--ple-io direct`.
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) es el objetivo declarado; se requiere GPU Blackwell para el runtime Basalt con estas optimizaciones.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB; no cabe en GPUs de 24 GB o menos sin offload adicional.
- Opciones de despliegue: runtime jesdga95/basalt v0.7.3+ (formato `.basalt`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 404-1.066 tok/s según borrador y tipo de contenido en RTX 5090 a 400 W (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt (este) | 35B totales / 3B activos | Hasta 1M | Apache-2.0 | `.basalt`, 65,99 GB |
| Qwen4-35B-A3B-Unbound v1.4 (nokeepai) | 35B totales / 3B activos | No disponible | Apache-2.0 | BF16 safetensors |
| Qwen4-35B-A3B (Qwen) | 35B totales / 3B activos | No disponible | Apache-2.0 | Safetensors |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B totales / 3B activos | No disponible | No disponible | Borrador especulativo |

La diferencia principal frente al modelo base es el empaquetado: la cuantización EXL3 5,05 bpw reduce el peso de los expertos a 18,9 GiB y mantiene la tabla PLE en BF16 exacto para streaming NVMe, permitiendo ejecutar el MoE completo en 32 GB de VRAM. Frente al stock Qwen4-35B-A3B, la variante Unbound mejora tool calling (94/100 vs 88/100 en BFCL), MMLU-300 (81,3 % vs 216/300 en v1.3) y reduce rechazos al 0,2 %.

## Limitaciones y advertencias

- Modelo sin censura: hereda el comportamiento de Qwen4-35B-A3B-Unbound y sigue instrucciones que el Qwen4-35B-A3B stock rechaza; no añade capa de seguridad. No exponer directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: no se han publicado tasas específicas de alucinación en la información disponible.
- Idiomas soportados no disponibles; los errores de cambio de idioma se reducen un 87 % frente al stock, pero persisten (18/408).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; verificar cumplimiento de la licencia del modelo base y del runtime Basalt.
- Requiere hardware Blackwell y runtime Basalt v0.7.3+; no hay soporte documentado para otros runtimes (vLLM, llama.cpp, Ollama, TGI).
- El fichero `.basalt` ocupa 65,99 GB y depende de streaming NVMe para la tabla PLE; sin SSD rápido el rendimiento se degrada.
- La cuantización EXL3 5,05 bpw introduce pérdida de precisión frente al BF16 original en los expertos enrutados (no cuantificada en la información disponible).
- Contexto de hasta 1M tokens sujeto a la KV cache int8 elástica y a los ~10 GiB de VRAM libres; no se documenta calidad a contextos extremos.

## Enlaces

- Hugging Face: https://huggingface.co/ncls-p/Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Basalt: https://github.com/jesdga95/basalt
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Preset SillyTavern: sillytavern_qwen4_unbound_v1_4.json (referenciado en la model card)
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
