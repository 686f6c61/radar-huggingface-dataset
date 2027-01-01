# karwin7664/BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4

## Resumen

BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4 es una conversión cuantizada en formato GGUF v3 (MXFP4 para los expertos del bloque MoE y Q8_0 para las capas densas) del modelo multimodal Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, derivado a su vez del checkpoint base mistralai/NemoChonk-Flash-422B-A24B-Preview. El autor de la conversión es el usuario de Hugging Face karwin7664, y el artefacto está específicamente optimizado para la librería CUDAXceed y su fork BlackwellXceed, orientados a GPU NVIDIA Blackwell (arquitecturas `sm_120a`/`sm_121a`).

El modelo es de tipo Mixture-of-Experts (MoE) con 422.000 millones de parámetros totales y aproximadamente 24.000 millones activos por token (según la nomenclatura A24B del checkpoint base), y mantiene la pila de visión de tipo Pixtral para tareas image-text-to-text. Incorpora poda estructural de neuronas muertas (*dead-neuron pruned*) y un alineamiento *ragged pad64* por experto, además de una variante "uncensored" del checkpoint base. Repo de 207,5 GB repartido en 13 ficheros GGUF.

Es relevante porque cubre un nicho muy concreto: inferencia cuantizada de un MoE multimodal de 422B sobre GPU Blackwell con kernels nativos MXFP4 y soporte de decodificación especulativa mediante un fichero *drafter* MTP independiente de 5,85 GiB. No obstante, la card no publica métricas de calidad tras la poda ni tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto + imagen, pila de visión tipo Pixtral) con poda de neuronas muertas y alineamiento ragged pad64 por experto; cuantización híbrida MXFP4 (expertos) + Q8_0 (densas) |
| Parametros totales | 422B (según nomenclatura del modelo base: 422B) |
| Parametros activos | 24B aprox. (A24B en el nombre del checkpoint base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos MoE) y Q8_0 (capas densas), formato GGUF v3 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (`license: other`) |
| Formato de pesos | GGUF v3, shardeado en 11 ficheros de pesos + 1 fichero MTP drafter + 1 fichero extra (13 GGUF en total, 207,49 GB / 193,24 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts con bloque multimodal (pipeline image-text-to-text) basado en la pila de visión Pixtral. Sobre el checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview, la variante de Xylolabs aplica un proceso "uncensored" (sin documentar en detalle en la card) y la conversión de karwin7664 añade dos transformaciones estructurales: poda exacta de neuronas muertas (*exact dead-neuron pruning*) y reempaquetado *ragged pad64* por experto, lo que permite un diseño de bloques MoE con relleno de 64 para ejecución matricial eficiente en tensores MXFP4.

El reparto de cuantización es híbrido: los expertos se almacenan en MXFP4 y las capas densas en Q8_0. Se incluye un fichero *sidecar* de decodificación especulativa MTP (*Multi-Token Prediction drafter*) de 6.282.843.584 bytes que acelera la generación al ejecutarse junto al modelo principal. El repo se distribuye en shards GGUF v3 con fichero `SHA256SUMS.txt` y verificación de cabeceras, alineamiento y escalas de bloque finitas no nulas. No se documenta en la card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. La receta de conversión declarada es `convert_mistral5_flash_blackwell.py --uncensored --ragged-align 64`.

## Capacidades

- Generación de texto en inglés, coreano, chino y japonés.
- Comprensión y generación sobre imagen y texto (pipeline `image-text-to-text` con torre de visión tipo Pixtral).
- Razonamiento y conversación multi-turno (alcance de contexto no disponible).
- Decodificación especulativa mediante el fichero MTP drafter incluido.
- Comportamiento "uncensored": la card declara la eliminación o relajación de filtros de moderación del checkpoint original, sin detallar el método.
- Ejecución nativa en GPU Blackwell `sm_120a`/`sm_121a` y compatibilidad portátil con otros forks de CUDAXceed (Hopper, Ada, Ampere, Turing, Volta).
- No se documenta en la card soporte de tool calling, function calling ni uso como agente; no disponible.

## Casos de uso

- Despliegue de un MoE multimodal de gran escala en hardware Blackwell: el formato MXFP4 con kernels nativos de CUDAXceed permite ejecutar un modelo de 422B parámetros con 24B activos en GPUs Blackwell (B200, B300, RTX PRO 6000, RTX 50) sin recurrir a conversiones adicionales.
- Inferencia multimodal de documentos técnicos: la torre Pixtral permite alimentar el modelo con capturas, diagramas o páginas escaneadas en inglés, coreano, chino o japonés y generar resúmenes o extracciones, aprovechando el contexto largo del MoE (si el despliegue lo configura).
- Evaluación de latencia con decodificación especulativa: el fichero MTP drafter incluido permite medir el speed-up de generación respecto a decodificación autoregresiva y validar el pipeline de inferencia en un entorno controlado.
- Investigación sobre modelos "uncensored": útil para estudiar sesgos, seguridad y comportamiento de modelos sin alineación de moderación explícita, comparándolo con el checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview.
- Benchmark de cuantización: comparar la calidad del checkpoint original en BF16/FP16 frente a este GGUF MXFP4+Q8_0 con poda de neuronas muertas en tareas de razonamiento y visión.
- Integración en pipelines de generación de contenido multilingüe (en/ko/zh/ja): traducción automática asistida, generación de descripciones de imágenes o subtitulado, siempre que el contexto lo permita.
- Servidor de inferencia en cloud (Vast.ai, RunPod): la card incluye enlaces de despliegue con gate de GPU de 5 segundos, útil para pruebas puntuales sin aprovisionar hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 207,49 GB (193,24 GiB) en 13 GGUF v3; el modelo no cabe en GPU consumer de forma directa (RTX 4090, 24 GB de VRAM, es aproximadamente 8 veces inferior al tamaño total, y aunque los 24B activos por capa mitigan cierta carga, el peso debe residir en memoria o en disco mediante offload).
- En Blackwell, la ejecución nativa está optimizada para `sm_120a`/`sm_121a` (RTX PRO 6000, RTX 50, B200/B300, DGX Spark); con CUDAXceed hay soporte portátil para Hopper (`sm_90a`), Ada (`sm_89`), Ampere (`sm_80`), Turing (`sm_75`) y Volta (`sm_70`).
- No se especifica en la card la VRAM mínima requerida para un despliegue completo ni para un *offload* parcial; no disponible.
- No se especifica si el fichero MTP drafter puede residir en una GPU distinta de la principal; la card solo lo enuncia como sidecar nativo.
- Opciones de despliegue: BlackwellXceed/CUDAXceed (nativo), y soporte comunitario GGUF vía llama.cpp no confirmado; la card no menciona vLLM, TGI, Ollama ni llama.cpp.
- No se publican latencias ni throughput medidos; no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4 (este) | 422B totales / 24B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | HF, GGUF v3, 13 ficheros, 207,49 GB |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored (base directo) | 422B / 24B | no disponible | no disponible | no disponible en la ficha | HF, checkpoint base |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base original) | 422B / 24B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | HF, checkpoint oficial |
| Alternativa de cuantización GGUF de terceros para el mismo estándar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se displone de datos públicos sobre otros modelos de 422B A24B en la misma categoría; la comparativa realista es frente a los dos checkpoints base y frente al propio fichero en su formato nativo (BF16/FP16) que no se ha distribuido en esta ficha.

## Limitaciones y advertencias

- El modelo ha sido podado (dead-neuron pruning) y cuantizado a MXFP4/Q8_0 sin documentación de evaluación post-poda, por lo que la pérdida de calidad frente al base es desconocida.
- La variante "uncensored" relaja o elimina las restricciones de contenido del checkpoint original; no es apta para aplicaciones sujetas a moderación obligatoria sin filtros externos.
- La licencia es "other" (mistral-5-ecosystem-open-weight-license): es necesario revisar `LICENSE.md` antes de cualquier uso comercial; la card no especifica restrictions adicionales.
- El modelo está restringido a cuatro idiomas (en, ko, zh, ja); no se ha validado su rendimiento en castellano ni en otros idiomas.
- La card no documenta la longitud de contexto, por lo que cualquier caso de uso con ventanas largas requiere validación empírica.
- La ejecución nativa está atada a GPU Blackwell `sm_120a`/`sm_121a`; en otras arquitecturas se pierde el nivel de optimización principal y solo se garantiza compatibilidad portátil.
- No se documentan resultados de benchmarks, latencias ni calidad de la torre de visión tras la cuantización.
- El fichero MTP drafter debe cargarse como sidecar para obtener decodificación especulativa; sin él, el rendimiento cae al modo autoregresivo estándar.
- El humanities son 207,49 GB: el modelo no cabe en una sola GPU consumer y requiere múltiples GPUs, offload a CPU o servicios de cloud GPU con memoria agregada.
- No se publican detalles de entrenamiento (tokens, datos, RLHF/DPO), lo que impide auditar sesgos o riesgos de alucinación con datos objetivos.
- La card incluye enlaces promocionales a Vast.ai y RunPod con identificadores de referido; conviene revisar condiciones antes de su uso.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/karwin7664/BX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4
- Modelo base Uncensored: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio de despliegue cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Template de Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FBX-NemoChonk-Flash-422B-Uncensored-Pruned-MXFP4
- RunPod: https://runpod.io?ref=f5b5tjov
- X (Twitter) del autor de la conversión: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
