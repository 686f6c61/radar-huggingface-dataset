# AI-KSK/minimax-h3-voxcpm-digital-human-289

## Resumen

MiniMax H3 + VoxCPM Digital Human es un paquete de flujos de trabajo (workflows) para ComfyUI publicado por el usuario AI-KSK bajo el identificador `AI-KSK/minimax-h3-voxcpm-digital-human-289`. No se trata de un modelo de pesos en sentido estricto: el repositorio contiene unicamente dos grafos de ComfyUI en formato JSON, dos imagenes promocionales en WebP y un manifiesto SHA256. Los grafos orquestan el checkpoint `minimax_h3_ref2va` de MiniMax H3 junto con el sistema de sintesis de voz VoxCPM para generar video de personas digitales (digital humans) con audio de conduccion.

El paquete define dos rutas: una de un solo personaje (25 nodos, 31 enlaces) y otra de dialogo entre dos personajes (32 nodos, 38 enlaces) que recorta, rellena y concatena dos clips de audio en una unica linea temporal. La generacion de imagen corre a cargo de H3, mientras que VoxCPM produce el habla que actua como audio de conduccion fijado por el nodo `VRGDG_MiniMaxH3AudioDrive`.

Es relevante como referencia practica de integracion de un modelo de video con audio en ComfyUI, pero el propio autor advierte que no se ejecuto ninguna inferencia para este paquete: no hay renders, ni cifras de VRAM, ni latencia, ni afirmaciones de lip-sync o clonacion de voz. Los checkpoints de H3, el modelo VoxCPM, los VAE y los medios de entrada no estan incluidos en el repositorio, cuyo tamano es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no contiene pesos; los grafos invocan MiniMax H3 `ref2va` y VoxCPM como dependencias externas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los nombres de fichero referenciados sugieren int8 para UNET y CLIP, fp16 para VAE de video y fp32 para VAE de audio, sin confirmacion del autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no aplica: el repositorio contiene JSON de workflows, WebP y SHA256SUMS.json; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye ningun modelo. Su contenido son dos grafos de ComfyUI que componen un pipeline de generacion de video condicionado por imagen de referencia y audio. La ruta de un personaje encadena una `LoadImage` de referencia, una `LoadAudio` de referencia para VoxCPM, un `AudioCrop` de 0:00 a 0:10, la generacion de habla con VoxCPM y el nodo `VRGDG_MiniMaxH3AudioDrive`, que fija el audio generado para que H3 solo produzca imagen.

La ruta de dos personajes amplia el grafo a tres slots de imagen (personaje 1, personaje 2 y una tercera referencia), dos clips de audio recortados a 0:00-0:05 y 0:00-0:06, dos nodos `AudioConcat` junto con `EmptyAudio` y `PreviewAudio` para construir una pista combinada, y el mismo nodo de audio-drive. El muestreo en ambos grafos usa `SamplerCustomAdvanced` con `KSamplerSelect` en modo `res_multistep`, `BasicScheduler` en modo `simple`, 20 pasos y denoise 1. La resolucion es 16:9 a 0,9 MP con multiplo de 32; `MiniMaxH3ReferenceToVideo` guarda a 1344x768, longitud 124 y `ref_image_size=match`, con control de duracion de 8 s. La salida del grafo de un personaje usa `CreateVideo` a 24 fps y 8 bits; la del grafo doble usa `VHS_VideoCombine` en h264 mp4, crf 19 y yuv420p.

No hay informacion sobre datos de entrenamiento, tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) de los modelos subyacentes, ya que el autor no los documenta en este repositorio.

## Capacidades

- Generacion de video de personas digitales a partir de una imagen de referencia y audio de conduccion, mediante los grafos de ComfyUI incluidos.
- Sintesis de voz integrada en el pipeline a traves de VoxCPM, con la posibilidad de sustituir el audio generado por una pista externa cambiando deliberadamente el nodo de audio-drive.
- Flujo de un solo personaje con recorte de audio de hasta 10 segundos y salida a 24 fps.
- Flujo de dialogo entre dos personajes con concatenacion de dos clips de audio en una unica linea temporal.
- Contrato de prompt que direcciona a los sujetos como `<Picture 1>` y `<Picture 2>` y al audio como `<Audio 1>`, y que prohibe explicitamente personajes extra, clones o hojas de tres vistas.
- Soporte de nodos personalizados: `MiniMaxH3ReferenceToVideo`, `VRGDG_MiniMaxH3AudioDrive`, `SoundFlow_GetLength`, `MiniMaxH3MemoryEfficientSageAttentionPatch` y `PathchSageAttentionKJ`.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingueismo, ya que el paquete no es un modelo de lenguaje.

## Casos de uso

- Prototipado de presentadores virtuales: el grafo de un personaje permite generar un video de presentador a partir de una imagen fija y una linea de texto sintetizada por VoxCPM, util para validar rapidamente un concepto antes de invertir en un pipeline de produccion.
- Dialogos de dos personajes para guiones cortos: el grafo doble recorta y concatena dos clips de audio en una sola pista, lo que sirve para escenas de conversacion de pocos segundos sin necesidad de montaje manual.
- Evaluacion de la integracion H3 + VoxCPM en ComfyUI: los JSON sirven como referencia de cableado de nodos, orden de muestreo y parametros de resolucion para equipos que ya dispongan de los checkpoints y quieran reproducir la configuracion.
- Base para experimentos de audio-drive: al fijar el audio generado y dejar que H3 solo produzca imagen, el flujo es adecuado para estudiar como responde el modelo de video a distintas pistas de conduccion.
- Docencia y formacion en pipelines generativos: los grafos, con 25 y 32 nodos y grupos definidos, son material didactico para explicar la composicion de un pipeline multimodal en ComfyUI.
- Punto de partida para sustitucion de audio: el autor indica que se puede cambiar el nodo de audio-drive para usar una pista externa, lo que permite experimentar con locuciones grabadas en lugar de sintetizadas.
- Referencia de resolucion y muestreo: los parametros guardados (1344x768, longitud 124, 20 pasos, `res_multistep`) sirven como configuracion de partida para pruebas de generacion de video a 0,9 MP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se ejecuto inferencia para este paquete y que no hay cifras de render, tiempos, VRAM, lip-sync ni clonacion de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica ninguna cifra y no se ejecuto inferencia para el paquete.
- GPU recomendadas: no disponible. Los nombres de fichero referenciados (`minimax_h3_ref2va_int8_convrot.safetensors`, `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`) apuntan a un codificador de texto de 32B en int8, lo que en la practica exige VRAM muy superior a la de una GPU de consumo, pero se trata de una inferencia a partir de los nombres y no de un dato confirmado.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos personalizados `MiniMaxH3ReferenceToVideo`, `VRGDG_MiniMaxH3AudioDrive`, `SoundFlow_GetLength`, `MiniMaxH3MemoryEfficientSageAttentionPatch` y `PathchSageAttentionKJ`. Tambien se ofrecen ejecuciones alojadas en RunningHub (internacional y China) y en Civitai.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables, y el paquete no es un modelo con pesos evaluables, sino un conjunto de workflows.

## Limitaciones y advertencias

- El repositorio no contiene pesos: los checkpoints de H3, el modelo VoxCPM, los VAE y los medios de entrada no estan incluidos, por lo que los grafos no son ejecutables sin descargar esas dependencias por separado.
- No se ejecuto inferencia para este paquete; no hay evidencia de render, tiempos, VRAM ni calidad de resultado.
- El autor no formula ninguna afirmacion de lip-sync, preservacion de voz o velocidad.
- No se declara licencia. El autor indica que no se afirma ninguna licencia comercial o de redistribucion general, y que deben verificarse por separado los derechos de los workflows, nodos, modelos, VoxCPM, audio, imagen de semejanza, imagenes de entrada y portadas.
- El uso de clonacion de voz y de semejanza de personas tiene requisitos legales propios.
- Los enlaces de RunningHub llevan el codigo de invitacion del autor (`rh-v1111`), que puede beneficiarle economicamente.
- En la model card aparece un enlace de afiliado a la plataforma 88API con divulgacion de comision.
- El prefijo de nombre de fichero de salida del grafo doble sigue siendo `AnimateDiff`, un resto historico de la exportacion y no una ruta de modelo distinta.
- Las portadas promocionales son fotogramas de origen (WebP), no frames generados por estos grafos.
- La afirmacion del video tutorial sobre "el digital human open source mas potente" es descripcion del autor y no fue reproducida de forma independiente.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones de contexto e idioma de los modelos subyacentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-voxcpm-digital-human-289
- Tutorial en YouTube: https://youtu.be/mw3JTMK0ZmA
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1kUuW6FEVs/
- RunningHub internacional, un personaje: https://www.runninghub.ai/post/2085293371178201089?inviteCode=rh-v1111
- RunningHub China, un personaje: https://www.runninghub.cn/post/2085223953907404802/?inviteCode=rh-v1111
- Civitai, un personaje: https://civitai.com/models/3033233
- RunningHub internacional, dos personajes: https://www.runninghub.ai/post/2085408407900762114?inviteCode=rh-v1111
- RunningHub China, dos personajes: https://www.runninghub.cn/post/2085223972794355714/?inviteCode=rh-v1111
- Civitai, dos personajes: https://civitai.com/models/3033235
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
- Mirror en ModelScope: no disponible (la model card menciona un enlace a ModelScope pero la URL aparece truncada en la informacion proporcionada)
