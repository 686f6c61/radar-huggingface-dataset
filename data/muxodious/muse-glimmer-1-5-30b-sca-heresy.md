# MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy

## Resumen

Muse-Glimmer-1.5-30B-SCA-heresy es una variante "decensored" (abliterated) del modelo multimodal Muse Glimmer 1.5 de 30B, publicado por el usuario MuXodious en Hugging Face. El modelo base, desarrollado por Meta Superintelligence Labs y liberado en diciembre de 2026 bajo licencia Apache 2.0, es un transformer causal denso de ~29,6B parámetros con un codificador de percepción ViT-G/14 de ~1,8B parámetros, diseñado para flujos agénticos, generación de código y despliegue local eficiente.

Esta versión aplica Sparse Column Abliteration (SCA) con la herramienta Heretic v2.2.0.dev0 para eliminar los mecanismos de rechazo del modelo original: según la model card, las negativas bajan de 101/101 a 2/101 en el conjunto de evaluación, con una divergencia KL de 0,0486 respecto al original. El resultado es un modelo capaz de aceptar peticiones que el original rechazaría, manteniendo supuestamente el resto de capacidades intactas.

Su relevancia radica en combinar tres elementos poco habituales: contexto de 1M+ tokens, soporte nativo de imagen y vídeo, y un proceso de abliteración selectivo (columnas específicas en capas 21-45) que busca minimizar el daño colateral en el rendimiento. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la información disponible sobre su calidad real es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,78B (29.776.626.688 segun metadatos del Hub); ~29,6B incluyendo el encoder de vision |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos); el modelo base ofrece esquemas NVFP4 e INT4 (INT4w/INT8a) con QAD; esta variante solo publica BF16 safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Otros datos tecnicos del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atencion con compuerta, 32 cabezas Q / 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), maximo 4.096 tokens visuales por imagen, corte de conocimiento 2026-02-28.

Parametros SCA de esta variante: policy benign-aware, window_lo 0.42, window_hi 0.85, fraction 0.0081, alpha 10.74, window_start 21, window_end 45, column_budget 10180, columns_selected 10180.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con un patron de atencion hibrido que alterna tres capas locales (ventana deslizante de 2048 tokens) por cada capa global, lo que reduce el coste computacional en contextos largos. Incluye atencion con compuerta y GQA con ratio 16:1 (32 cabezas Q, 2 KV), lo que limita el tamano de la caché KV. El codificador de percepcion es un ViT-G/14 de 50 capas y anchura 1536 con patch size 14, que acepta hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento son multimodal (texto, imagen, video) procedentes de fuentes publicas, datos de terceros y productos de Meta, curados por proveedores externos y personal de Meta. La model card no detalla el numero de tokens ni si hubo RLHF o DPO. Destaca el uso de destilacion con conciencia de cuantizacion (QAD) para producir los esquemas NVFP4 e INT4 del modelo base, junto con drafters DFlash-2 (~2,8B, 5 capas, W4A16) para decodificacion especulativa.

La variante SCA-heresy aplica Sparse Column Abliteration sobre las capas 21 a 45, seleccionando 10.180 columnas (fraction 0.0081) con alpha 10.74. Segun la model card, esto reduce las negativas de 101/101 a 2/101 con KL 0,0486 frente al original. No se documenta el dataset de evaluacion de negativas ni la metodologia completa.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con trazas de razonamiento mas concisas que en la version 1.0 segun la model card.
- Generacion y edicion de codigo, orientada a tareas agénticas complejas.
- Entrada multimodal: texto, imagen y video; salida solo texto.
- Soporte de tool calling y function calling, con secuencias de llamadas mas concisas.
- Capacidad agéntica y razonamiento multi-paso para flujos largos.
- Contexto de 1M+ tokens reforzado con entrenamiento en contexto extendido.
- Inferencia local acelerada mediante decodificacion especulativa (drafters DFlash-2) en el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M+ tokens, manteniendo coherencia en sesiones largas sin truncar contexto.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revisar diffs, proponer parches y ejecutar llamadas a herramientas de build o test en varios pasos.
- Agentes autonomos de larga duracion: la combinacion de contexto de 1M+ tokens y entrenamiento agéntico permite tareas como refactorizaciones multi-archivo o investigacion iterativa con muchas llamadas a herramientas.
- Analisis de documentos con imagenes: al aceptar imagen y texto, puede extraer informacion de capturas, diagramas o tablas escaneadas y responder preguntas sobre ellas en el mismo hilo.
- Procesamiento de video para resumenes: admite video como entrada y puede generar descripciones, resumenes o respuestas a preguntas sobre el contenido, aunque con limite de 4.096 tokens visuales por imagen.
- Despliegue local en estaciones de trabajo: el modelo base incluye esquemas NVFP4 e INT4 con QAD y drafters para decodificacion especulativa, pensados para inferencia local en hardware de consumo o GPUs pre-Blackwell.
- Evaluacion de robustez y red-teaming: al ser una variante abliterated, sirve para estudiar como la eliminacion de rechazos afecta a la utilidad y la seguridad en modelos multimodales.

## Benchmarks y rendimiento

La model card solo publica dos metricas del proceso de abliteracion, no benchmarks estandar de capacidades:

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Negativas (refusals) | 2/101 | 101/101 |
| Divergencia KL | 0,0486 | 0 (por definicion) |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~60 GB solo para pesos (29,78B parametros x 2 bytes), mas activaciones y cache KV; el repo ocupa 59,6 GB.
- En cuantizacion INT4 (si se aplica externamente): ~15-18 GB de pesos, mas cache KV y activaciones; el modelo base publica esquemas INT4/NVFP4 con QAD, pero esta variante solo ofrece BF16.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16; para cuantizacion INT4/NVFP4, GPUs Blackwell (B100/B200) o pre-Blackwell con soporte INT8.
- GPU de consumo: en BF16 no cabe en RTX 4090 (24 GB). Con cuantizacion INT4 de terceros podria acercarse a 24 GB, pero no se garantiza calidad al no haber QAD aplicado a esta variante.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura, y la model card del base remite a una guia temporal hasta que los motores upstream soporten Muse Glimmer 1.5.
- Latencia y throughput: no disponibles. El modelo base menciona decodificacion especulativa con drafters DFlash-2 para acelerar inferencia local, pero esta variante no incluye esos drafters.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SCA-heresy | ~29,78B | 1M+ | Si (imagen, video) | Apache 2.0 | Variante abliterated, 0 descargas, solo BF16 |
| Muse-Glimmer-1.5-30B (base) | ~29,6B | 1M+ | Si (imagen, video) | Apache 2.0 | Original de Meta, con esquemas NVFP4/INT4 y drafters |
| Alternativas de ~30B denso multimodal | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada; la unica referencia directa es el modelo base del que deriva.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo: el modelo aceptara peticiones que el original rechazaria, con implicaciones de seguridad y cumplimiento normativo.
- Divergencia KL de 0,0486 respecto al original: implica cambios en la distribucion de salida que pueden degradar sutilmente capacidades no medidas.
- No se han publicado benchmarks de capacidades; no hay evidencia publicada de que el rendimiento en codigo, razonamiento o vision se mantenga.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni informes de uso en produccion.
- Solo se publican pesos BF16: no se incluyen los esquemas NVFP4/INT4 con QAD ni los drafters DFlash-2 del modelo base, por lo que las ventajas de despliegue local eficiente no estan disponibles en esta variante.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado.
- La model card no detalla el dataset de evaluacion de negativas ni la metodologia de medicion de KL, lo que limita la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el uso de una variante abliterated puede incumplir politicas de proveedores o requisitos regulatorios en aplicaciones sensibles.
- Riesgo de alucinacion no cuantificado; el modelo base no publica tasas de alucinacion.
- La guia de inicio del modelo base es temporal hasta que los motores upstream soporten la arquitectura, lo que puede complicar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Heretic: https://heretic-project.org
- Paper del encoder de percepcion (arXiv 2504.13181): https://arxiv.org/abs/2504.13181
- Paper citado en tags (arXiv 2609.19969): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog de QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
