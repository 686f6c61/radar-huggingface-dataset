# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw es una cuantización de muy bajo bit (2,2 bits por peso en los módulos MoE) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, publicado por el usuario karwin7664. Emplea el formato propietario VTQ 1.0 (Volta Tensor-Core Lattice Quantization) sobre GGUF v3, un esquema de cuantización vectorial/retricular sin calibración orientado específicamente a las tarjetas NVIDIA Volta (sm_70: Tesla V100 y Titan V) y Turing (sm_75), de modo que el modelo pueda ejecutarse en GPU con núcleos Tensor de primera generación.

El modelo subyacente pertenece a la arquitectura mistral5 (Mistral 5 / Pixtral) con mezcla de expertos: 40 capas troncales (28 MoE, 4 FFN densas y 8 solo mezclador), 512 expertos enrutados con 10 activos por token, dimensión latente de 768, FFN de experto de 4096 y una longitud de contexto declarada de 1 millón de tokens. El pipeline es image-text-to-text, por lo que el modelo base integra capacidades multimodales de visión (etiqueta pixtral) además de generación de texto.

La relevancia práctica de esta publicación reside en que comprime el footprint denso + MoE a unos 27,43 GiB, lo que permite servir un modelo del orden de 95B de parámetros totales en una única tarjeta de 32 GiB como la Tesla V100, mediante el motor de inferencia VoltaXceed/CUDAXceed del mismo autor. El repositorio, de 33,8 GB, acumula unas 3.569 descargas desde su creación el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mezcla de expertos (familia mistral5, con vision tipo pixtral), contexto de 1M y capa MTP para decodificacion especulativa |
| Parametros totales | 95B (según nombre del modelo y modelo base; metadatos del Hub: 1.669.615.616 parámetros indexados) |
| Parametros activos | 7B (según nomenclatura A7B del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (1M, indicado en la model card) |
| Tipos de cuantizacion | VTQ_T2 (2,2 bpw en MoE, 2,47 bpw efectivo en el núcleo), bloques VTQ 1.0 de 128 elementos, GGUF v3 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3 (VTQ 1.0) |

Detalles adicionales de arquitectura declarados: 40 capas troncales (28 MoE, 4 densas, 8 solo mezclador), 512 expertos enrutados con 10 activos, D_lat = 768 y exp_ff = 4096. Los 28 expertos MoE (14.336 expertos enrutados) y 1 capa MoE MTP (512 expertos) se decodifican desde OCP MXFP4 a VTQ 1.0 en disposición uniforme 3D (768, 4096, 512) / (4096, 768, 512), sin tensores de metadatos ffn_exp_ff irregulares (--no-ragged-dead-prune).

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parámetros totales con 7B activos, estructura típica de la familia mistral5. Cada token activa 10 de los 512 expertos enrutados en las 28 capas MoE; las capas restantes son 4 bloques FFN densos y 8 bloques de mezclador (atención o atención lineal, no determinado en la información disponible). El contexto de 1M tokens permite tareas de largo alcance con ventana enorme, y la etiqueta mtp indica la presencia de una cabeza de predicción multi-token que habilita decodificación especulativa.

La cuantización aplicada por karwin7664 decodifica directamente los pesos de OCP MXFP4 del modelo base hacia bloques canónicos VTQ 1.0 de 128 elementos, con un SQNR (relación señal/ruido de cuantización) medido de up = 10,21 según la model card (el texto se corta en la información disponible). Este esquema no requiere calibración y está diseñado para aprovechar los Tensor Cores de las generaciones Volta/Turing mediante los motores de inferencia VoltaXceed, TuringXceed y CUDAXceed. No se describe en la información disponible el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; la etiqueta "abliterated" y "uncensored" indica que el modelo base fue sometido a técnicas de abliteración para eliminar comportamientos de rechazo.

La publicación coincide temporalmente (diciembre de 2026) con la avalancha de cuantizaciones GGUF de la familia Mistral 5, y su nicho es específico: gpu con Tensor Cores sm_70/sm_75 que normalmente quedan fuera de los formatos modernos (MXFP4, FP8). La inferencia se apoya en kernels propios del autor.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano, chino simplificado y japonés.
- Razonamiento y matemáticas básicas, con capacidad de reasoning encadenado (no se confirma modo thinking explícito).
- Capacidades de visión: el pipeline es image-text-to-text y el modelo base lleva la etiqueta pixtral (procesamiento de imágenes y texto combinados).
- Tool calling / function calling: no se menciona explícitamente en la model card; disponible como capacidad deducida de la familia mistral5, pero no confirmada en la documentación.
- Agentes y razonamiento multi-paso: habilitados por el contexto de 1M y la decodificación especulativa MTP.
- Decodificación especulativa mediante capa MTP integrada.
- Comportamiento "uncensored" / sin rechazos (abliterated): el modelo responde sin negativas de seguridad, orientado a investigadores.
- Multimodalidad de entrada imagen + texto con salida textual.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto de 1M tokens permiten mantener historiales largos de una sesión completa sin truncamiento; la cuantización de 2,2 bpw reduce el coste de servidor en V100.
- Investigación en seguridad y evaluaciones de alineación: el modelo abliterated es útil para estudiar comportamientos sin rechazo y medir sesgos de contenido, siempre dentro de marcos controlados.
- Generación de código en entornos con GPU heredadas: al admitir tool calling (según familia mistral5) puede integrarse en pipelines de desarrollo, aunque la documentación no confirma agentes.
- Análisis de documentos escaneados y capturas: al ser image-text-to-text (pixtral), permite OCR semántico y extracción de información de imágenes junto con texto.
- Resumen de documentos largos (hasta 1M tokens): libros, expedientes o logs completos en una sola pasada, con coste de VRAM contenido en una V100 32 GiB.
- Traducción multilingüe en/ko/zh/ja: cuatro idiomas soportados para tareas entre inglés y lenguas asiáticas.
- Chat multimodal en entornos de laboratorio con V100/Titan V: el footprint de 27,43 GiB cabe en una sola tarjeta de 32 GiB, lo que permite prototipar sobre hardware de bajo coste.
- Decodificación especulativa en producción: la capa MTP reduce la latencia en generación token a token, útil para asistentes en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente informa del SQNR de cuantización (SQNR up = 10,21, dato parcialmente visible) y del footprint de VRAM (27,43 GiB denso + MoE).

## Requisitos de hardware

- VRAM estimada: ~27,43 GiB para pesos densos + MoE en VTQ_T2 (2,2 bpw), más espacio para KV cache dependiente del contexto; con contexto de 1M la caché exige gigabytes adicionales no cuantificados.
- GPU objetivo: NVIDIA Volta (Tesla V100 32 GiB, Titan V) sm_70 y Turing (Quadro RTX 6000/8000, 2080 Ti, T4) sm_75; también compatibles Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell mediante los motores CUDAXceed/VoltaXceed/TuringXceed/AmpereXceed/AdaXceed/HopperXceed/BlackwellXceed.
- Cabe en una sola Tesla V100 de 32 GiB; no cabe en consumer GPU de 24 GiB (RTX 4090) sin offloading o reducción de contexto.
- Despliegue: requiere el motor CUDAXceed o VoltaXceed (no se indica soporte de llama.cpp, Ollama, vLLM ni TGI en la información disponible); también hay despliegue en la nube mediante plantillas para Vast.ai y RunPod.
- Latencia y throughput: no disponible en la documentación proporcionada; la decodificación especulativa vía MTP puede mejorar la velocidad, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw | ~95B totales / 7B activos | 1M | en, ko, zh, ja | mistral-5-ecosystem-open-weight-license | Cuantización VTQ_T2 (2,2 bpw) para V100/Turing, uncensored |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | 1M | en, ko, zh, ja | no disponible | Modelo base en MXFP4 sin cuantizar; footprint mayor |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | 1M | no disponible | licencia Mistral | Versión oficial preliminar del modelo NemoChonk |

La información disponible no permite comparar rendimiento con otros modelos de la misma categoría; los tres entradas comparten la misma arquitectura base y difieren en cuantización y ajuste de contenido.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: los filtros de seguridad han sido eliminados, por lo que puede generar contenido dañino o ilegal; requiere uso de investigación y controles propios en producción.
- Cuantización de 2,2 bits: pérdida significativa de precisión (SQNR de cuantización limitado), riesgo de degradación en tareas de razonamiento largo y generación de código.
- Riesgo de alucinación elevado en contexto de 1M tokens si se usa sin retrieval.
- Idiomas: solo inglés, coreano, chino y japonés; rendimiento en castellano no garantizado.
- Licencia mistral-5-ecosystem-open-weight-license: revisar términos exactos antes de uso comercial; está etiquetada como "other" en el Hub.
- Dependencia de motores propios (CUDAXceed/VoltaXceed) para el formato VTQ 1.0: sin ellos, el GGUF no es directamente consumible por los runners habituales.
- Capacidad de tool calling no documentada explícitamente.
- La información de la model card está parcialmente truncada (SQNR up = 10,21), por lo que faltan cifras completas de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y guía GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cloud deploy Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw
- Cloud deploy RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Twitter/X: https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
