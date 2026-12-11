# AI-KSK/minimax-h3-video-upscale-six-routes-294

## Resumen

`AI-KSK/minimax-h3-video-upscale-six-routes-294` no es un modelo de IA en sentido estricto, sino un paquete de seis grafos de ComfyUI exportados para reescalado y redibujado generativo de video. Cinco de las rutas emplean la familia MiniMax H3 (variantes FL2VA de primer/ultimo fotograma y Ref2VA multi-referencia, en configuraciones de dos y tres etapas), mientras que la sexta utiliza LTX 2.5 en modo V2V (video a video) como detailer. El paquete lo publica el usuario AI-KSK y esta asociado al episodio 294 de un tutorial en video.

El repositorio no contiene pesos de modelo, LoRAs, CLIP, VAE ni upscalers: unicamente incluye los ficheros JSON de los flujos de trabajo, seis imagenes de portada y un manifiesto SHA256. El tamano del repo es de 0,0 GB, lo que confirma que no se distribuye ningun artefacto de inferencia. El autor declara explicitamente que no se ha ejecutado inferencia alguna para este paquete: no hay renders, ni mediciones de tiempo, ni cifras de VRAM, ni afirmaciones de calidad.

La relevancia es por tanto instrumental: sirve como referencia reproducible de pipelines de upscaling generativo sobre ComfyUI para quienes ya dispongan de los modelos base. No debe evaluarse como un modelo con capacidades propias, sino como una coleccion de configuraciones de grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de flujos ComfyUI); los grafos invocan MiniMax H3 y LTX 2.5 |
| Parametros totales | No disponible (los pesos no se incluyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias a int8 (VAE de video H3), fp32 (VAE de audio H3), nvfp4 AWQ (CLIP Qwen3-VL 32B), bf16 e int8 convrot (LTX 2.5) en los nombres de fichero citados |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No se incluyen pesos; los grafos esperan safetensors (`.safetensors`) para VAE, CLIP y LoRAs |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo. Los grafos orquestan dos familias de modelos generativos de video: MiniMax H3 (rutas FL2VA y Ref2VA) y LTX 2.5 (ruta V2V). En las rutas H3 se cargan un VAE de video int8 (`minimax_h3_video_vae_int8_convrot.safetensors`), un VAE de audio fp32 (`minimax_h3_audio_vae_fp32.safetensors`) y un codificador CLIP basado en Qwen3-VL 32B en nvfp4 AWQ (`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, tipo `minimax`). Las LoRAs turbo se aplican por etapas: `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16` en la primera pasada y `minimax_h3_fl2v_turbo_4step_v1_768p_comfyui_bf16` en las pasadas segunda y tercera; las rutas Ref2VA anaden `minimax_h3_ref2v_turbo_4step_*` y una LoRA de referencia de rango 256.

El patron de dos etapas consiste en una primera pasada a 8 pasos, CFG 1, sampler beta, denoise 1 y sigma shift 6/3; a continuacion un upscale en espacio de pixeles con nodo RTX (x1.5), y una segunda pasada a 4 pasos con denoise 0.65 y shift 12/3 ejecutada al tamano ya ampliado. La variante de tres etapas anade un segundo upscale RTX x1.5 y una tercera pasada de 4 pasos. La ruta LTX 2.5 emplea `LTXVLoopingSampler` con sampler euler, `ManualSigmas`, `CFGGuider`, codificacion VAE por mosaicos y decodificacion `LTXVSpatioTemporalTiledVAEDecode`, con salida a 30 fps. El autor documenta dos inconsistencias preservadas: en varios ficheros el titulo del nodo RTX indica x1.5 mientras el widget guardado es 2.0, y en el fichero 03 un titulo de scheduler de la pasada 2 dice "8 steps / denoise 0.30" frente a los widgets guardados de 4 pasos y 0.65.

## Capacidades

- Re escalado generativo de video con redibujado de detalle, no simple remuestreo.
- Ruta FL2VA (primer y ultimo fotograma) en configuracion de dos y tres etapas.
- Ruta Ref2VA multi-referencia con hasta cinco o seis imagenes de referencia y condicionadores por pasada.
- Ruta universal de una sola pasada para redibujado HD rapido.
- Ruta LTX 2.5 V2V como detailer/upscaler alternativo.
- Preservacion de audio: en la ruta FL2VA de tres etapas el autor recomienda conservar el audio de la primera pasada para la exportacion final.
- Salidas a 2K en las rutas de tres etapas, con seleccion de resolucion por relacion de aspecto (9:16 y 16:9) y presupuesto en megapixeles.
- Integracion nativa con ComfyUI (carga de video, escalado RTX, VAE por mosaicos, guardado de video).

## Casos de uso

- Restauracion y ampliacion de metraje de archivo: la ruta universal de una pasada permite redibujar un clip existente a mayor resolucion con detalle generado, adecuada cuando se busca un primer resultado rapido sin cadena de varias pasadas.
- Interpolacion y refinado entre fotogramas clave: la ruta FL2VA de dos etapas parte de un primer y un ultimo fotograma y recondiciona en la segunda pasada al tamano ampliado, util para completar transiciones con coherencia temporal.
- Consistencia de personaje o producto en reescalado: la ruta Ref2VA con cinco o seis imagenes de referencia mantiene la identidad visual a lo largo de las pasadas, apropiada para planos con sujetos recurrentes.
- Acabado a 2K para publicacion: las rutas de tres etapas encadenan dos upscales x1.5 y tres pasadas de muestreo, pensadas para entregables finales de mayor resolucion.
- Redibujado estilizado de video: la ruta LTX 2.5 V2V con LoRA detailer permite reinterpretar el aspecto del metraje original conservando su estructura temporal.
- Base para automatizacion por lotes: al ser grafos JSON con parametros explicitos (pasos, denoise, shift, prefijos de salida), se pueden versionar y encadenar en pipelines de procesamiento por episodios, como demuestra la propia organizacion del paquete por episodio (294).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto inferencia para este paquete y que no hay cifras de tiempo, VRAM ni afirmaciones de calidad.

## Requisitos de hardware

- VRAM estimada: no disponible; el autor no publica cifra alguna y los pesos no se incluyen.
- GPU recomendadas: no disponible. Los grafos hacen referencia a un nodo de upscale "RTX", lo que sugiere uso previsto en GPUs NVIDIA, pero no se especifica modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI es el unico entorno soportado, ya que los artefactos son grafos nativos de esa herramienta. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El paquete no es un modelo con parametros y contexto comparables; es una coleccion de flujos de trabajo. Las alternativas equivalentes serian otros paquetes de grafos de ComfyUI para upscaling de video, pero no se dispone de datos en la informacion proporcionada para establecer una comparacion con cifras.

## Limitaciones y advertencias

- No contiene pesos: sin los modelos MiniMax H3, LTX 2.5, CLIP, VAE, LoRAs y upscalers, los grafos no son ejecutables.
- Ausencia total de validacion: no hay renders, tiempos, consumo de VRAM ni evaluacion de calidad publicados por el autor.
- Inconsistencias internas documentadas: titulos de nodos que no coinciden con los widgets guardados (multiplicador RTX x1.5 frente a 2.0; scheduler "8 steps / denoise 0.30" frente a 4 pasos y 0.65). Es necesario revisar los valores guardados antes de encolar.
- Procedencia parcial de terceros: varios grafos conservan notas que referencian MarkDKBerry.com (YouTube/Patreon); el paquete no reclama ser la fuente original.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; ademas, la licencia de los modelos base subyacentes es independiente y debe verificarse por separado.
- Dependencia de versiones concretas de ComfyUI y de nodos personalizados (RTX upscale, `MiniMaxH3HybridLoader`, `LTXVLoopingSampler`), lo que puede romper la reproducibilidad con versiones distintas.
- Idiomas y sesgos: no aplica ni se documenta, al no tratarse de un modelo de lenguaje o multimodal con comportamiento propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-video-upscale-six-routes-294
- Tutorial original en YouTube: https://youtu.be/gWAvmRaJ9gY
- Version en Bilibili: https://www.bilibili.com/video/BV1kZbQ6xEMg/
- Referencia de terceros citada en las notas de los grafos: MarkDKBerry.com (YouTube/Patreon)
