# kataguru/DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt

## Resumen
DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt es una cuantización de precisión mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario kataguru. Se distribuye en formato Basalt (runtime v10.1) y aplica la metodología QuantWise v2, que combina tres niveles de cuantización (MXFP4, IQ2_XXS e IQ1_M) sobre los expertos enrutados de una arquitectura MoE sin poda de neuronas (35.389.440 neuronas intactas, 0 % REAP, 0-SGD).

El modelo está orientado a prosa creativa, corrección y edición de estilo, traducción multilingüe, código y STEM, con soporte de visión (mmproj) y decodificación especulativa DSpark. Su relevancia radica en que conserva el 98,94 % de la energía en literatura creativa y el 98,53 % en STEM/código a precisión MXFP4, manteniendo un presupuesto de expertos enrutados de 122,998 GiB, además de una tabla Engram completa en FP8 de 188,833 GiB transmitida bajo demanda desde NVMe.

La ventana de contexto declarada es de 1.048.576 tokens (1 M) con KV en fp8, y el modelo base tiene una configuración de 40 capas y 384 expertos por capa. La licencia es MIT y los idiomas declarados son inglés, finlandés y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (sparse Mixture of Experts) base DeepSeek-V4.1-Flash-1214; 40 capas × 384 expertos × 2.304; multimodal (vision/mmproj); decodificación especulativa DSpark |
| Parametros totales | no disponible (configuración indicada: 40L × 384E × 2.304; 35.389.440 neuronas SwiGLU sin podar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1 M, contexto elástico FP8) |
| Tipos de cuantizacion | Expertos enrutados: MXFP4 + IQ2_XXS + IQ1_M (QuantWise v2, K=3); tronco denso: Q8_0 (gguf); Engram: FP8; KV cache: fp8 |
| Idiomas soportados | en, fi, multilingual (12 scripts no latinos probados en traducción: ZH, RU, AR, KA, HY, AM, MY, KM, TH, TA, HI, EL) |
| Licencia | MIT |
| Formato de pesos | basalt (runtime Basalt v10.1), gguf (tronco denso Q8_0), mmproj (visión) |

## Arquitectura y entrenamiento
El modelo es una cuantización del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, una arquitectura MoE dispersa con 40 capas, 384 expertos por capa y dimensión de 2.304. La cuantización QuantWise v2 aplica una asignación global por filas de neuronas en tres bandas: las proyecciones gate/up usan MXFP4 en el 5,17 % de los expertos (reempaquetado bit-exacto, error 0,0), IQ2_XXS en el 19,30 % e IQ1_M en el 75,54 % (con mxfp4_zsign e imatrix recortada); las proyecciones down_proj usan MXFP4 bit-exacto en 1.164 expertos y IQ1_M (snake8) en 14.196. No se elimina ninguna neurona (0 % de poda).

El tronco denso (atención y expertos compartidos) se distribuye en GGUF Q8_0 (8,445 GiB) con una variante gguf_uncensored_creative_v1 que incluye un factor anti-bleed Han × 0,88 y decensura quirúrgica de V_core según la model card. La tabla Engram en FP8 (188,833 GiB) se transmite bajo demanda desde NVMe con O_DIRECT. Se incluye visión nativa (vision/mmproj, 0,905 GiB) y DSpark (spec=8, 7,429 GiB). No se indica el número de tokens de entrenamiento ni si hubo RLHF/DPO, ya que el modelo es una cuantización del checkpoint base.

## Capacidades
- Generación de prosa creativa en inglés y finlandés, con retención declarada del 98,94 % de energía en literatura creativa y control mediante el slider /v1/creativity del runtime Kide v3 (0-100 %).
- Corrección y edición estilística (fi → fi, en → en): gramática, fraseo, hechos, tono y vocabulario; 0/120 de fuga de scripts CJK/cirílico y 82,9 % en ultra_tricky_nouns finlandeses.
- Traducción multilingüe de alta fidelidad, incluyendo libros completos y 12 scripts no latinos hacia finlandés (29/30 semánticamente correctas, 0 fuga de script).
- Razonamiento y código/STEM, con 98,53 % de energía preservada en el núcleo STEM/código y 1.164 expertos down_proj en MXFP4 bit-exacto.
- Capacidades multimodales de visión mediante mimodproj (pipeline image-text-to-text).
- Contexto largo de 1.048.576 tokens para traducción de capítulos completos y conversaciones extensas.
- Decodificación especulativa DSpark (spec=8) y perfil de expertos en VRAM de 41 carriles (deepseek41_quantwise_v2_41lane_profile.bin).
- No se indica explícitamente soporte de tool calling ni de agentes en la información disponible.

## Casos de uso
- Traducción de libros completos: con 1.048.576 tokens de contexto, el modelo puede traducir capítulos enteros manteniendo terminología coherente y sin fuga de script, adecuado para editoriales que trabajan con textos largos en múltiples idiomas.
- Corrección y edición estilística en finlandés e inglés: permite pasar un texto por el modelo en una sola pasada para corregir gramática, fraseo y tono, con métricas verificadas de 82,9 % en morfología difícil y 0 fuga de scripts no latinos.
- Escritura creativa asistida: el slider /v1/creativity (0-100 %) del runtime Kide v3 permite ajustar el registro literario, con retención del 98,94 % de energía creativa frente a cuantizaciones agresivas.
- Generación de código y tareas STEM: el modelo conserva el 98,53 % de energía en STEM/código y los 1.164 expertos down_proj más activos en MXFP4, lo que permite usarlo en asistentes de programación locales.
- Despliegue en hardware de consumo: con 48 GiB de VRAM (RTX 5070 Ti + 2× RTX 5060 Ti) y 122 GiB de RAM se obtienen 24,8 tok/s en c=1 y 31,1 tok/s en c=2, suficiente para uso interactivo local sin GPU de datacenter.
- Análisis de documentos con imágenes: al incluir visión nativa (image-text-to-text), puede procesar documentos escaneados o capturas junto con texto largo en un mismo contexto.
- Asistencia multilingüe con scripts no latinos: maneja 12 scripts (ZH, RU, AR, KA, HY, AM, MY, KM, TH, TA, HI, EL) hacia finlandés con 29/30 de precisión semántica y sin alucinaciones geográficas declaradas.

## Benchmarks y rendimiento

| Modelo (linaje DeepSeek-V4.1-Flash-1214) | Poda | Expertos enrutados | Kotus-200 (FI) | ultra_tricky (70) | Euro-120 CJK/Cir | OOD-30 (bleed) | Velocidad c=1 FI | Velocidad think / c=2 |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| QuantWise v2 (MXFP4/IQ2/IQ1) | 0 % | 123,0 GiB | 85,0 % (170/200) | 82,9 % (58/70) | 0/120 (0,0 %) | 23/30 regex / 29/30 sem. (0 bleed) | 24,8 tok/s | 28,2 / 31,1 tok/s |
| QuantWise v1 (IQ3/IQ2/IQ1) | 0 % | 123,0 GiB | 85,5 % (171/200) | 77,1 % (54/70) | 0/120 (0,0 %) | 25/30 regex / 29/30 sem. (0 bleed) | 27,5 tok/s | 33,1 tok/s (dato parcial) |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM: el modelo completo requiere 133,3 GiB residentes entre GPU y RAM (con 48 GiB de VRAM y 122 GiB de RAM en la máquina de pruebas, con 17 GiB de RAM libre y 0 de swap). El perfil de expertos enrutados ocupa 122,998 GiB y la tabla Engram 188,833 GiB en NVMe.
- GPU recomendadas: el autor lo probó en 1× RTX 5070 Ti 16 GB + 2× RTX 5060 Ti 16 GB (48 GiB VRAM totales) con gpu-mode=peer y NVMe SSD; no se indican resultados en A100/H100.
- GPU de consumo: sí es viable en GPUs de consumo múltiples (RTX 5070 Ti y RTX 5060 Ti), siempre que se acompañen de RAM del sistema suficiente y NVMe para el streaming de Engram.
- Despliegue: runtime Basalt v10.1 con gguf para el tronco denso y mmproj para visión; no se especifica soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: carga en frío desde NVMe 33,9 s; 24,8 tok/s en c=1 en finlandés; 28,2 tok/s con think y 31,1 tok/s en c=2; contexto configurado a 1.048.576 tokens, KV en fp8 y spec=8.

## Comparativa con modelos similares

| Modelo | Poda | Expertos enrutados | Kotus-200 (FI) | ultra_tricky | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| QuantWise v2 (este modelo) | 0 % | 123,0 GiB | 85,0 % | 82,9 % | MIT | Hugging Face (0 descargas) |
| QuantWise v1 (Zenodo) | 0 % | 123,0 GiB | 85,5 % | 77,1 % | no disponible | Zenodo / HF |
| Checkpoints podados 58-72 GiB (p. ej. SpitTake-58Gb) | 58-72 GiB | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay otros modelos comparables con datos publicados en la información disponible; la model card cita SpitTake-58Gb como ejemplo de checkpoint podado especializado en STEM/código.

## Limitaciones y advertencias
- El modelo es una cuantización del checkpoint base; no hay datos de entrenamiento propios ni de RLHF/DPO, por lo que los sesgos son los heredados de deepseek-ai/DeepSeek-V4.1-Flash-1214, no disponibles.
- La cuantización IQ1_M e IQ2_XXS en la mayoría de expertos enrutados puede degradar tareas fuera de las métricas evaluadas (Kotus-200, ultra_tricky, Euro-120, OOD-30); no se han publicado MMLU, HumanEval ni GSM8K.
- La tabla Engram (188,833 GiB) requiere almacenamiento NVMe y streaming O_DIRECT; sin SSD rápido el rendimiento puede degradarse y el modelo no cabe en VRAM de consumo por sí solo.
- El autor declara una variante gguf_uncensored_creative_v1 con decensura quirúrgica de V_core; aunque afirma no debilitar pesos de seguridad, conviene revisar el comportamiento en producción.
- Solo se han publicado pruebas en inglés y finlandés (más 12 scripts no latinos hacia finlandés); el soporte real en otros idiomas no está verificado.
- Licencia MIT, sin restricciones comerciales declaradas, pero el modelo base tiene su propia licencia no especificada en esta ficha.
- No se indica soporte de tool calling, agentes ni función de API concreta más allá del runtime Basalt v10.1 y el endpoint /v1/creativity de Kide v3.

## Enlaces
- Hugging Face: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt
- Paper QuantWise (Zenodo): https://doi.org/10.5281/zenodo.25586970
- Paper Kide Part III (Router Steering, Zenodo): https://doi.org/10.5281/zenodo.25561145
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (no se proporciona URL directa en la información disponible)
