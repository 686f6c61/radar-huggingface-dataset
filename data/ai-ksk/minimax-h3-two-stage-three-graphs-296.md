# AI-KSK/minimax-h3-two-stage-three-graphs-296

## Resumen

AI-KSK/minimax-h3-two-stage-three-graphs-296 no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) para ComfyUI exportados del episodio 296 de la serie AI-KSK. Contiene tres grafos JSON construidos sobre MiniMax H3, un modelo de generacion de video con audio de terceros, y documenta la configuracion exacta con la que se ejecutaron: un primer pase a baja resolucion, un upscale latente 3D aprendido, reconstruccion de condicionamiento en alta resolucion y un pase de refinamiento de bajo ruido.

El repositorio no redistribuye pesos ni entrena modelos: su aportacion es el cableado de nodos, los ajustes y el registro de fallos. Los grafos referencian por nombre de archivo pesos de MiniMax H3 (VAE de audio y video, upscaler latente 3D, LoRAs turbo de 4 y 8 pasos, variantes int8 y un codificador Qwen3-VL de 32B en NVFP4 AWQ), que el usuario debe obtener por separado.

Es relevante para quienes trabajan con pipelines de generacion de video en ComfyUI, porque ofrece grafos funcionales y verificados (126 nodos en total) para tareas de texto-a-video, primeros/ultimos fotogramas y generacion con multiples referencias, con sincronizacion labial guiada por audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos de inferencia ComfyUI sobre MiniMax H3 (arquitectura del modelo base no disponible) |
| Parametros totales | no disponible (repositorio de workflows, no de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Referencias a fp32, fp16, bf16, int8 (convrot), NVFP4 AWQ en los nombres de los pesos |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (contenido del repositorio); los pesos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | safetensors (referenciados, no incluidos) y JSON para los grafos de ComfyUI |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Los tres grafos JSON implementan un pipeline de dos pasadas sobre MiniMax H3: una primera pasada a baja resolucion, seguida de un upscale latente 3D aprendido (`minimax_h3_latent_upscaler_3d_fp16.safetensors`), reconstruccion del condicionamiento a alta resolucion y una segunda pasada de refinamiento con ruido bajo. Cada grafo utiliza un sampler personalizado (`SamplerCustomAdvanced`).

La composicion de nodos de los grafos analizados incluye `MarkdownNote` x10, `ComfyMathExpression` x10, `LoadImage` x7, `VAELoader` x6, `AudioCrop` x6 y `SamplerCustomAdvanced` x5, ademas de 3 nodos cargadores de LoRA que permiten intercambiar adaptadores sin recablear el grafo. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base MiniMax H3.

## Capacidades

- Generacion de video a partir de texto e imagenes (ruta FL2VA: texto y primeros/ultimos fotogramas).
- Generacion de video con multiples referencias (ruta Ref2VA).
- Sincronizacion labial guiada por audio, con nodos `AudioCrop` para recortar la pista de audio.
- Etapa dedicada de upscale y restauracion en dos pasadas (baja resolucion y refinamiento).
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Intercambio de adaptadores LoRA sin modificar el cableado del grafo.
- Soporte de prompts en ingles y chino.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision general; el codificador Qwen3-VL de 32B aparece como peso referenciado, pero su funcion exacta en el grafo no se detalla.

## Casos de uso

- Generacion de videos de texto a video con primeros y ultimos fotogramas: el grafo `01_MiniMax+H3+FL2VA` (39 nodos) permite fijar el fotograma inicial y final y generar la transicion intermedia con sincronizacion de audio.
- Restauracion y reescalado de video existente: el grafo `02_MiniMax+H3` (28 nodos) aplica el upscale latente 3D y el refinamiento de bajo ruido sobre un video de entrada para obtener una version de mayor calidad.
- Generacion de video con multiples referencias de personaje o estilo: el grafo `03_MiniMax+H3+Ref2VA` (59 nodos) admite varias imagenes de referencia para mantener coherencia visual entre tomas.
- Doblaje y sincronizacion labial: los nodos `AudioCrop` y el VAE de audio permiten alinear el movimiento labial de un personaje generado con una pista de voz concreta.
- Prototipado de pipelines de video en ComfyUI: los grafos sirven como base reproducible para experimentar con distintos LoRAs turbo (4 y 8 pasos) y comparar calidad frente a coste computacional.
- Produccion de clips cortos para redes sociales: el ensamblaje directo a MP4 mediante VideoHelperSuite permite obtener el archivo final sin postprocesado externo.
- Ejecucion en la nube sin instalacion local: las seis copias en RunningHub permiten lanzar los mismos grafos desde navegador para evaluar resultados antes de montar el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica mediciones de tiempo de ejecucion porque dependen de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los pesos referenciados incluyen variantes int8 y NVFP4 AWQ, lo que sugiere despliegues con requisitos reducidos respecto a fp16, pero no se publican cifras.
- GPU recomendadas: no disponible. El uso de pesos en NVFP4 AWQ apunta a GPUs NVIDIA con soporte de cuantizacion de 4 bits, sin modelos concretos confirmados.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-VideoHelperSuite, nodos nativos LTX-2, ComfyUI-KJNodes, ComfyUI-Easy-Use y ComfyMath/JSON extract. Tambien disponibles copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es un conjunto de workflows sobre MiniMax H3 y no se proporcionan datos de modelos comparables ni metricas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se colocan en otra subcarpeta, los cargadores fallan de forma silenciosa o ruidosa segun el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- La licencia Apache-2.0 cubre solo los grafos y notas del repositorio; los pesos de MiniMax H3 y del resto de modelos referenciados son de terceros y se rigen por sus propios terminos, que deben verificarse antes de uso comercial.
- El repositorio no incluye pesos (tamano de 0.0 GB), por lo que no es ejecutable sin descargar los modelos por separado.
- No se documentan sesgos ni tasas de alucinacion del modelo base.
- Los grafos estan pensados para prompts en ingles y chino; el soporte de otros idiomas no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-two-stage-three-graphs-296
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-two-stage-three-graphs-296
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1Bw8w6yEko/
- Tutorial en YouTube: https://www.youtube.com/watch?v=WKGrtR3p_0U
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2089986546912030722?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2090027189914918914?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2090060185078419458?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 4: https://www.runninghub.ai/post/2092970395062657025?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 5: https://www.runninghub.ai/post/2092970902862848001?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 6: https://www.runninghub.ai/post/2092970914324537345?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
