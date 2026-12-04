# keptn/ornith-1.5-9b-exl3

## Resumen

keptn/ornith-1.5-9b-exl3 es una cuantizacion EXL3-V3 de precision mixta del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por el usuario keptn el 2 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de una distribucion optimizada de pesos para el motor de inferencia radiance sobre GPUs AMD RDNA4, empaquetada en cuatro contenedores de entre 7,62 y 9,23 GiB. Cada contenedor preserva la torre de vision y video en BF16 e incorpora el drafter especulativo oficial Ornith-1.5-9B-DFlash.

El modelo base es un transformer denso de aproximadamente 9.000 millones de parametros con ventana de contexto de 262.144 tokens, capacidades de vision, video y texto, y soporte de tool calling y modo thinking. La cuantizacion mantiene el tronco denso con precision mixta por capa y por rol (entre 3,00 y 5,00 bits por peso), la cabeza de salida en EXL3 K8 y los embeddings en BF16.

La relevancia de esta ficha radica en que demuestra que un modelo de 9B con contexto de 262k y torre multimodal puede ejecutarse en GPUs de consumo AMD (8, 12, 16, 24 o 32 GB) con perdida de calidad medible y cuantificada mediante divergencia KL frente a la referencia BF16, alcanzando velocidades de hasta 699,3 tok/s en codigo con el drafter DFlash1 en configuracion de dos tarjetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision + video) con cabeza de salida EXL3 K8; modelo base Qwen3.5 segun tags |
| Parametros totales | ~9.000 millones (modelo base Ornith-1.5-9B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 codebook `mad`, precision mixta DP por capa y rol (3,00 a 5,00 bpw); cuatro variantes m300, m350, m410, m500; KV cache i8 o bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor EXL3-V3 para el motor radiance) |
| Tamano de ficheros | 7,62 GiB (m300), 8,02 GiB (m350), 8,50 GiB (m410), 9,23 GiB (m500) |
| VRAM de pesos estaticos | 5,73 GiB (m300), 6,12 GiB (m350), 6,60 GiB (m410), 7,33 GiB (m500) |
| Entradas | texto, imagen, video (sin torre de audio) |
| Drafter especulativo | DFlash1 incluido (block_size=16, 15 tokens de borrador por pasada) |
| Motor de inferencia | radiance 2.4.1 + plugins exl3-2.4.1-r3.1 |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso multimodal que integra una torre de vision y video junto al tronco de lenguaje, con una ventana de contexto de 262.144 tokens. Los tags del repositorio lo vinculan a la familia Qwen3.5, aunque la model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO. Esa informacion no esta disponible en la documentacion proporcionada.

La aportacion tecnica de esta publicacion no es el entrenamiento sino la cuantizacion: un esquema EXL3-V3 con codebook `mad`, precision mixta por capa y por rol (el tronco denso usa entre 3,00 y 5,00 bits por peso, con asignaciones distintas para las capas full y GDN), cabeza de salida EXL3 K8, embeddings en BF16 fijados por defecto en RAM del host y torre de vision y video preservada integramente en BF16. Ademas, cada contenedor incluye el drafter especulativo oficial DFlash1 (cuerpo en i8 y cabeza de borrador en u2, block_size=16, 15 tokens de borrador por pasada), lo que permite decodificacion especulativa por difusion de bloques con aceleraciones medidas de 2,99x en una R9700 y 2,83x en dos R9700.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Comprension de imagenes (image-text-to-text) mediante torre de vision en BF16.
- Comprension de video de multiples fotogramas (probado con video de 3 fotogramas).
- Generacion de codigo, con rendimiento especialmente alto en decodificacion especulativa (hasta 699,3 tok/s en dos R9700).
- Razonamiento matematico y STEM.
- Tool calling y function calling, verificado en las pruebas del autor.
- Modo thinking activable y desactivable.
- Soporte de rol de sistema.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Sin torre de audio en el modelo base de 9B.

## Casos de uso

- Asistente de codigo en local sobre GPU AMD: el modelo alcanza 456,8 tok/s en una R9700 y 699,3 tok/s en dos R9700 en tareas de codigo gracias al drafter DFlash1, lo que lo hace viable para autocompletado interactivo en un equipo de desarrollo con hardware RDNA4.
- Analisis de documentos largos: con 262.144 tokens de contexto y soporte de needle-in-a-haystack verificado al 10%, 50% y 90% sobre 215k tokens, puede procesar contratos, informes o bases de codigo completas en una sola pasada.
- Procesamiento de imagenes en pipelines de extraccion: la torre de vision en BF16 permite tareas de OCR, extraccion estructurada y descripcion de imagenes; el dominio `extraction` muestra un Top-1 del 99,60% en la variante m500.
- Analisis de video de corta duracion: con soporte de video de 3 fotogramas, adecuado para resumen de clips, inspeccion visual o monitorizacion.
- Agentes con tool calling: la verificacion de llamadas a herramientas y el modo thinking permiten construir agentes multi-paso que razonan antes de invocar funciones, con contexto suficiente para mantener el historial de la sesion.
- Despliegue en estaciones de trabajo con una sola GPU de 12 GB: la variante m350 (6,12 GiB de pesos estaticos, KL 0,02110) permite servir el modelo completo con contexto largo en tarjetas de gama media RDNA4.
- Roleplay y generacion creativa: el dominio `roleplay` mantiene un Top-1 del 97,31% en m500, lo que respalda su uso en aplicaciones conversacionales con personalidad.
- Servicio en dos tarjetas con TP2: la configuracion de tensor parallelism permite servir el modelo con 428,2 tok/s base y hasta 699,3 tok/s en codigo, adecuado para equipos pequenos que compartan inferencia.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), sino metricas de fidelidad de cuantizacion frente a la referencia BF16, medidas con `radiance --kld-ref` sobre 160 documentos, 42.305 posiciones puntuadas, contexto de 8.192 y vocabulario completo de 248.320 tokens.

| Fichero | KV | bpw tronco | Total (GiB) | KL mean | Top-1 | PPL ratio | Score |
|---|---|---:|---:|---:|---:|---:|---:|
| m300 | i8 | 3,00 | 7,62 | 0,04259 | 93,69% | 1,0092 | 179,97 |
| m350 | i8 | 3,50 | 8,02 | 0,02110 | 95,49% | 1,0017 | 208,98 |
| m410 | i8 | 4,10 | 8,50 | 0,00956 | 96,83% | 0,9994 | 237,56 |
| m410 | bf16 | 4,10 | 8,50 | 0,00956 | 96,82% | 0,9993 | 237,55 |
| m500 | i8 | 5,00 | 9,23 | 0,00319 | 98,21% | 1,0023 | 270,52 |
| m500 | bf16 | 5,00 | 9,23 | 0,00313 | 98,23% | 1,0022 | 271,44 |
| k40-uniform (referencia) | i8 | 4,00 | 8,42 | 0,01085 | 96,72% | 0,9961 | 233,33 |
| Block-FP8 (referencia) | i8 | 8,00 | 10,67 | 0,00498 | 97,81% | 1,0005 | 215,79 |
| BF16 (referencia) | i8 | 16,00 | 16,60 | 0,00086 | 98,91% | 1,0008 | 184,66 |

Desglose por dominio de la variante m500 con KV i8:

| Dominio | Posiciones | KL mean | Top-1 |
|---|---:|---:|---:|
| coding | 6.863 | 0,00221 | 98,85% |
| extraction | 1.249 | 0,00350 | 99,60% |
| humanities | 10.204 | 0,00370 | 97,90% |
| math | 4.846 | 0,00171 | 99,17% |
| reasoning | 2.020 | 0,00424 | 98,02% |
| roleplay | 4.608 | 0,00451 | 97,31% |
| stem | 7.228 | 0,002 (dato truncado en la model card) | no disponible |

Rendimiento de decodificacion con DFlash1:

| Configuracion | Velocidad base | Velocidad en codigo | Aceleracion |
|---|---:|---:|---:|
| 1x R9700 (TP1) | 282,1 tok/s | 456,8 tok/s | 2,99x |
| 2x R9700 (TP2) | 428,2 tok/s | 699,3 tok/s | 2,83x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos estaticos: 5,73 GiB (m300), 6,12 GiB (m350), 6,60 GiB (m410), 7,33 GiB (m500), con embeddings fijados por defecto en RAM del host.
- GPU objetivo: AMD RDNA4, en concreto Radeon R9700 (probada en configuracion de 1 y 2 tarjetas). El motor radiance y los plugins EXL3 estan orientados a ROCm sobre AMD.
- Tarjetas soportadas segun el autor: 8 GB, 12 GB, 16 GB, 24 GB o 32 GB, en una o dos tarjetas con TP2.
- Cabe en GPU de consumo: si, en R9700 de 32 GB se ejecuta el contexto completo de 262k x 2 sesiones con KV cache i8 y 8,43 GiB de VRAM libre.
- Despliegue: motor radiance 2.4.1 con plugins exl3-2.4.1-r3.1 desde keptn42/radiance-exl3-oot. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput medido: 282,1 a 456,8 tok/s en una R9700 y 428,2 a 699,3 tok/s en dos R9700 con DFlash1 activado.
- No se proporcionan datos de latencia por peticion ni de throughput en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| keptn/ornith-1.5-9b-exl3 (m500) | ~9B | 262.144 | EXL3-V3 `.rad` | MIT | Cuantizacion para radiance/AMD RDNA4, con DFlash1 |
| ornith-ai/Ornith-1.5-9B (BF16) | ~9B | 262.144 | safetensors (presumible) | MIT (segun base) | Referencia sin cuantizar; 16,60 GiB en formato radiance |
| ornith-ai/Ornith-1.5-9B-DFlash | ~9B + drafter | 262.144 | no disponible | MIT (segun base) | Drafter especulativo oficial, incluido en esta publicacion |
| Block-FP8 (variante incluida como referencia) | ~9B | 262.144 | `.rad` | MIT | 10,67 GiB, KL 0,00498, sin DFlash1 |

No se dispone de comparativas con modelos de otros autores del mismo tamano y categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: incluso la variante m500 presenta un KL mean de 0,00319 y un Top-1 del 98,21% frente a la referencia BF16, con un maximo de divergencia de 0,74.
- La variante m300 (8 GB) degrada notablemente la fidelidad (KL 0,04259, Top-1 93,69%), por lo que no es recomendable para tareas sensibles a la precision como matematicas o extraccion estructurada.
- El formato `.rad` esta atado al motor radiance y a los plugins exl3-2.4.1-r3.1; no es portable a vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Requiere hardware AMD RDNA4 y ROCm; no se ha validado en GPUs NVIDIA segun la informacion disponible.
- El modelo base no incluye torre de audio.
- No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF/DPO, por lo que no se pueden evaluar sesgos de entrenamiento.
- Los riesgos de alucinacion del modelo base no se cuantifican en la model card.
- Los idiomas soportados no estan declarados; el rendimiento multilingue es desconocido.
- La licencia MIT del repositorio se hereda del modelo base; conviene verificar las condiciones del modelo original antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion externa de la comunidad.
- El rendimiento de decodificacion especulativa depende de la activacion de DFlash1; sin el, las cifras de tok/s no aplican.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/ornith-1.5-9b-exl3
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Drafter especulativo: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins EXL3 para radiance: https://codeberg.org/keptn42/radiance-exl3-oot/releases/tag/exl3-2.4.1-r3.1
