# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw es un checkpoint cuantizado en formato FITQ 2.0 (trellis quantization) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664. El modelo original es un modelo image-text-to-text de 30.000 millones de parametros nominales, mientras que este checkpoint comprimido declara 3.931.761.808 parametros en los metadatos del Hub y ocupa 11,7 GB en el repositorio.

La relevancia de esta publicacion radica en su objetivo de despliegue: el autor indica que el checkpoint esta disenado para GPUs de 12 GB de VRAM, con 9,53 GiB de pesos de texto y 1,35 GiB adicionales del codificador visual fq6, lo que deja margen para cache KV de mas de 32k tokens y activaciones. La cuantizacion se realizo con la herramienta Morrowmake/fitq v2.0.1 aplicando redondeo trellis bilateral `H_out` y un proceso de "healing" de escalas de fila (`+0 B`), que segun la model card reduce la KL de validacion un 9,95 % (macro -10,82 %) respecto al modelo BF16 original.

El modelo se distribuye bajo licencia Apache-2.0 y esta integrado en el ecosistema CUDAXceed, aunque el soporte de inferencia nativo para FITQ 2.0 esta anunciado como objetivo para la version v1.1 de los motores de inferencia, no disponible en el momento de publicar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 3.931.761.808 (metadatos Hub); el nombre comercial indica 30B en el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor menciona margen para cache KV de 32k+ tokens) |
| Tipos de cuantizacion | FITQ 2.0 trellis a 2,50 bpw (2-sided `H_out` trellis rounding con `+0 B` row-scale healing); codificador visual en fq6 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria trellis) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza multimodal image-text-to-text. La model card del checkpoint cuantizado describe el proceso de compresion: cuantizacion trellis FITQ 2.0 (`v2.0.1`) de 2,50 bpw con redondeo trellis bilateral `H_out` y una comprobacion de "healing" de escalas de fila (`--heal`, `+0 B`) aplicada tras la cuantizacion. Segun el autor, este proceso redujo la KL de validacion un 9,95 % (macro -10,82 %) frente al modelo BF16 de referencia, evaluado con `fitq eval`.

El checkpoint separa los pesos de texto (9,53 GiB) de un codificador visual cuantizado en fq6 (1,35 GiB), sumando 10,88 GiB de pesos totales en GPU. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus, ni sobre si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes combinada con texto (entrada image-text-to-text).
- Modelo "uncensored": el autor lo etiqueta como tal, orientado a reducir rechazos en contenido sensible.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, multilingues y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: permitiria al modelo recibir capturas o imagenes adjuntas de los usuarios junto con texto, integrándose en flujos de soporte con conversaciones multi-turno; no obstante, la falta de datos sobre contexto y calidad de la cuantizacion exige validacion previa.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando el codificador visual fq6 con la generacion de texto.
- Despliegue en estaciones de trabajo con GPU de 12 GB: el objetivo declarado de 2,50 bpw y 10,88 GiB de pesos permite ejecutar un modelo de categoria 30B en GPUs consumer de gama alta, algo inviable en BF16.
- Prototipado de asistentes conversacionales sin censura: el tag `uncensored` lo orienta a casos donde se necesita reducir rechazos, con las advertencias legales y eticas correspondientes.
- Investigacion sobre cuantizacion trellis: el checkpoint sirve como referencia reproducible para evaluar el impacto de FITQ 2.0 a 2,5 bpw frente al modelo BF16 original.
- Evaluacion comparativa de motores CUDAXceed: al ser parte del ecosistema CUDAXceed, puede usarse para probar el soporte FITQ 2.0 cuando se publique la version v1.1 de dichos motores.
- Experimentos academicos de compresion de modelos multimodales: util para estudiar el equilibrio entre 2,5 bpw y la degradacion de calidad medida en KL de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo informa de la metrica de cuantizacion: reduccion de la KL de validacion del 9,95 % (macro -10,82 %) tras el `+0 B` scale healing frente al modelo BF16 original.

## Requisitos de hardware

- VRAM estimada: 10,88 GiB de pesos totales en GPU (9,53 GiB de texto + 1,35 GiB de codificador visual); con cache KV para 32k+ tokens y activaciones, el autor apunta a GPUs de 12 GB de VRAM.
- GPU recomendadas: no disponible de forma explicita; el ecosistema CUDAXceed cubre NVIDIA sm_61..sm_121a (Volta, Turing, Ampere, Ada, Blackwell), con forks Dense especificos por arquitectura.
- Compatibilidad consumer: cabe en GPUs de 12 GB (p. ej. RTX 3060 12 GB, RTX 4070 12 GB) segun el objetivo declarado del autor.
- Opciones de despliegue: motores CUDAXceed y sus forks (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed); el soporte nativo FITQ 2.0 esta previsto para la version v1.1. vLLM, llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw | 3.931.761.808 (metadatos; 30B nominales) | no disponible | Apache-2.0 | safetensors FITQ 2.0 trellis 2,5 bpw | Publicado en este repo |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (BF16) | aprox. 30B | no disponible | Apache-2.0 | BF16 | Referencia original |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia externa de calidad.
- El soporte de inferencia nativo FITQ 2.0 solo esta anunciado para la version v1.1 de los motores CUDAXceed; en la version actual del ecosistema no esta disponible.
- La cuantizacion a 2,50 bpw introduce perdida de calidad frente al BF16; el autor solo reporta un cambio en KL de validacion, no benchmarks de tareas.
- Los metadatos declaran 3.931.761.808 parametros, lo que no coincide con los 30B del nombre ni con el codificador visual, por lo que el recuento real de parametros del modelo base no esta detallado.
- Modelo etiquetado como "uncensored": riesgo de generacion de contenido danino o inapropiado; requiere filtros adicionales en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado mediciones al respecto.
- Idiomas soportados no disponibles: el comportamiento multilingue es incierto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de un modelo "uncensored" y el uso responsable recae en el desarrollador.
- El repositorio tiene fechas de creacion y actualizacion del 2026-12-27 con apenas 33 segundos de diferencia, lo que sugiere publicacion reciente y sin mantenimiento posterior.
- No se dispone de informacion sobre la arquitectura interna, longitud de contexto real ni datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Herramienta de cuantizacion FITQ: https://github.com/Morrowmake/fitq
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed, https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
