# AI-KSK/minimax-h3-ten-official-workflows-288

## Resumen

MiniMax H3 es un modelo de generacion de video omni-modal desarrollado por MiniMax, presentado en este repositorio de Hugging Face no como pesos del modelo, sino como un paquete de diez grafos de ComfyUI exportados del episodio 288 de un tutorial. El paquete documenta cuatro rutas de condicionamiento por fotogramas (texto a video, primer fotograma, ultimo fotograma y primer-y-ultimo fotograma) y seis variantes de referencia-a-video (R2V-01 a R2V-06) que cubren referencias multi-imagen, video puro, personaje con video de movimiento, personaje con audio independiente, personaje con video y audio emparejado, y personaje con video de movimiento y audio nuevo.

El repositorio, publicado por el usuario AI-KSK, tiene un tamano de 0.0 GB y no incluye los pesos de H3, el codificador de texto, los VAE ni los medios de entrada. Se trata exclusivamente de las exportaciones de los grafos y un manifiesto SHA256, sin inferencia ejecutada, sin mediciones de tiempo, sin cifras de VRAM y sin afirmaciones de calidad. La relevancia de este paquete es practica: sirve como referencia reproducible de configuracion de ComfyUI para el stack de video de MiniMax H3, no como un modelo desplegable por si mismo.

La informacion disponible no permite confirmar la arquitectura interna de H3, su numero de parametros, su longitud de contexto ni sus idiomas soportados. Lo que si se documenta con detalle son los requisitos compartidos de los grafos: el UNET `minimax_h3_fl2va_bf16.safetensors`, el CLIP `qwen3vl_32b_minimax_h3_int8_convrot.safetensors` (tipo `minimax`), y dos VAE, uno de video en fp16 y otro de audio en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (stack de video omni-modal MiniMax H3; pesos no incluidos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 para el codificador de texto (`qwen3vl_32b_minimax_h3_int8_convrot`); bf16 para el UNET; fp16 para VAE de video; fp32 para VAE de audio |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (referenciados, no incluidos en el repo) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de MiniMax H3 ni sobre su proceso de entrenamiento en los datos proporcionados. El paquete documenta unicamente la topologia de los grafos de ComfyUI: los nodos de condicionamiento son `MiniMaxH3ImageToVideo` (rutas T2V y de fotogramas) y `MiniMaxH3ReferenceToVideo` (rutas R2V), con este ultimo guardado a 1344x768, 124 y `match`. El muestreo en los diez grafos usa `KSamplerSelect` con `res_multistep` y `BasicScheduler` simple, 20 pasos, denoise 1, a traves de `SamplerCustomAdvanced`. Ninguno de los grafos guardados contiene nodos LoRA.

El codificador de texto referenciado es `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`, lo que sugiere el uso de un Qwen3-VL de 32B en int8 como encoder multimodal de texto e imagen. Los VAE separados de video (fp16) y audio (fp32) indican que el stack genera video y audio de forma conjunta. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (T2V) con prompts de escena, como el ejemplo guardado de POV en primera persona de MotoGP.
- Generacion de video condicionada por primer fotograma, ultimo fotograma, o ambos simultaneamente, preservando la identidad del sujeto entre fotogramas.
- Referencia a video (R2V) con multiples imagenes de referencia (cuatro slots de LoadImage).
- Referencia a video puro mediante LoadVideo, Video Slice y GetVideoComponents.
- Referencia de personaje combinada con video de movimiento.
- Referencia de personaje combinada con audio independiente (ruta local-only).
- Referencia de personaje con video y su pista de audio emparejada.
- Referencia de personaje con video de movimiento y una nueva pista de audio que sustituye a la original.
- Generacion de audio conjunta con el video, segun la presencia de VAE de audio y nodos LoadAudio con TrimAudioDuration.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni thinking mode en la informacion disponible.

## Casos de uso

- Prototipado de pipelines de video generativo en ComfyUI: los diez grafos sirven como plantillas importables para arrancar flujos T2V y R2V sin construir la topologia desde cero, con nodos y conexiones ya definidos.
- Generacion de video con fotograma final fijo: la ruta 01 permite fijar el destino y dejar que el modelo invente el desarrollo previo, util para animar transiciones hacia una imagen concreta.
- Interpolacion entre primer y ultimo fotograma: la ruta 03 mantiene el mismo sujeto en ambos extremos, adecuada para animaciones de producto o retratos con estado inicial y final conocidos.
- Creacion de video a partir de texto en formato vertical: la ruta 02 genera 10 segundos en 16:9 a 0.8 MP sin entrada de imagen, apropiada para clips promocionales o escenas conceptuales.
- Referencia de personaje con movimiento: las rutas 07 y 10 permiten transferir el movimiento de un video de referencia a un personaje dado por imagenes, util para doblaje visual o animacion de avatares.
- Sincronizacion de audio con personaje: las rutas 08 y 09 combinan imagenes de personaje con audio independiente o con la pista emparejada del video, aplicable a doblaje y videoclips.
- Evaluacion comparativa de rutas de condicionamiento: al compartir los mismos requisitos de carga y muestreo, los diez grafos permiten comparar systematicamente el efecto de cada ruta sobre el resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto inferencia para este paquete: no hay render, ni tiempos, ni cifras de VRAM, ni afirmaciones de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no proporciona cifras de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI, con los nodos `UNETLoader`, `CLIPLoader`, `VAELoader`, `MiniMaxH3ImageToVideo`, `MiniMaxH3ReferenceToVideo`, `KSamplerSelect`, `BasicScheduler`, `SamplerCustomAdvanced` y `SaveVideo`.
- Ficheros requeridos: `minimax_h3_fl2va_bf16.safetensors` (UNET), `qwen3vl_32b_minimax_h3_int8_convrot.safetensors` (CLIP, tipo `minimax`), `minimax_h3_video_vae_fp16.safetensors` y `minimax_h3_audio_vae_fp32.safetensors` (VAE). No incluidos en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo, codificador de texto, VAE ni medios de entrada; solo los grafos exportados y un manifiesto SHA256. No es desplegable por si mismo.
- No se ejecuto inferencia para el paquete: no hay evidencia de calidad, tiempos ni consumo de VRAM.
- La ruta R2V-04 (personaje con audio independiente) es local-only; no se reclama enlace de RunningHub para ella.
- Los enlaces de RunningHub incluyen un codigo de invitacion que puede beneficiar al autor.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- Los idiomas soportados no estan disponibles.
- No se documentan sesgos conocidos ni riesgo de alucinacion; al tratarse de generacion de video, la fidelidad de la salida respecto a las referencias no esta verificada.
- El paquete no se reclama como autor de la plantilla original; las notas Markdown de los grafos enlazan a los ficheros oficiales de Comfy-Org/MiniMax-H3 y al blog de MiniMax H3.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-ten-official-workflows-288
- Tutorial original en YouTube: https://youtu.be/RhszI-72alU
- Video en Bilibili: https://www.bilibili.com/video/BV1MrMk69Ejk/
- RunningHub internacional (ruta 01): https://www.runninghub.ai/post/2084856939058995202?inviteCode=rh-v1111
- RunningHub China (ruta 01): https://www.runninghub.cn/post/2084544642758037506/?inviteCode=rh-v1111
- Civitai (ruta 01): https://civitai.com/models/3033405
- RunningHub internacional (ruta 02): https://www.runninghub.ai/post/2084884460173434882?inviteCode=rh-v1111
- RunningHub China (ruta 02): https://www.runninghub.cn/post/2084544656423088130/?inviteCode=rh-v1111
- Civitai (ruta 02): https://civitai.com/models/3033407
- RunningHub internacional (ruta 03): https://www.runninghub.ai/post/2084544510515855361?inviteCode=rh-v1111
- RunningHub China (ruta 03): https://www.runninghub.cn/post/2084850865038520322/?inviteCode=rh-v1111
- Civitai (ruta 03): https://civitai.com/models/3033409
- RunningHub internacional (ruta 04): https://www.runninghub.ai/post/2084544525590413313?inviteCode=rh-v1111
- RunningHub China (ruta 04): https://www.runninghub.cn/post/2084850825154875394/?inviteCode=rh-v1111
- Civitai (ruta 04): https://civitai.com/models/3033412
- RunningHub internacional (ruta 05): https://www.runninghub.ai/post/2084856950755741698?inviteCode=rh-v1111
- RunningHub China (ruta 05): https://www.runninghub.cn/post/2084544634998575105/?inviteCode=rh-v1111
