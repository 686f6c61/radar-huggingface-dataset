# AI-KSK/minimax-h3-keyframe-timeline-two-graphs-300

## Resumen

Este repositorio, publicado por AI-KSK bajo el identificador `AI-KSK/minimax-h3-keyframe-timeline-two-graphs-300`, no contiene un modelo entrenado por el autor, sino un paquete de flujos de trabajo (workflows) para ComfyUI que orquestan los modelos de terceros MiniMax H3 en sus variantes FL2VA (first/last frame to video with audio) y Ref2VA (reference to video with audio). Corresponde al episodio 300 de la serie AI-KSK y se centra en el control de línea temporal de fotogramas clave, sincronización labial guiada por audio y una etapa dedicada de reescalado y restauración.

El repositorio incluye dos grafos de ComfyUI (80 y 87 nodos respectivamente, con 128 enlaces, 6 grupos y 35 tipos de nodo distintos) y dos imágenes de portada extraídas de una ejecución real. Los pesos de los modelos MiniMax H3 referenciados no se redistribuyen: los grafos los resuelven por nombre exacto de fichero, por lo que el usuario debe disponer de ellos localmente en las rutas esperadas.

Su relevancia es práctica: documenta una configuración concreta y reproducible de un pipeline de generación de vídeo con audio, con los ajustes «incómodos» conservados tal como se ejecutaron, lo que resulta útil para depurar fallos en cadenas de nodos complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows de ComfyUI; los modelos subyacentes son MiniMax H3 FL2VA y Ref2VA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible como modelo; los grafos referencian ficheros int8 (`minimax_h3_fl2va_int8_convrot.safetensors`, `minimax_h3_ref2va_int8_convrot.safetensors`) y nvfp4/awq (`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`) |
| Idiomas soportados | en, zh (según las etiquetas de la model card) |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); los modelos referenciados son de terceros bajo sus propios términos |
| Formato de pesos | safetensors (referenciados por nombre, no redistribuidos) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica pesos: es un conjunto de dos grafos de ComfyUI construidos sobre los modelos MiniMax H3, concretamente las variantes FL2VA (first/last frame to video with audio) y Ref2VA (reference to video with audio). La composición de nodos de los grafos analizados incluye `ComfyMathExpression` (×24), `PrimitiveInt` (×16), `LoadImage` (×12), `MarkdownNote` (×10), `H3ModeSwitch` (×10) y `BasicGuider` (×6), entre otros, hasta 35 tipos de nodo distintos.

Los ficheros de modelo referenciados por los grafos son `MiniMax-H3-FL2VA-Acc-8Step_comfyui_pdd-T8.safetensors`, `MiniMax-H3-Ref2VA-Acc-8Step_comfyui_pdd-T8.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_fl2va_int8_convrot.safetensors`, `minimax_h3_latent_upscaler_3d_fp16.safetensors`, `minimax_h3_ref2va_int8_convrot.safetensors`, `minimax_h3_video_vae_fp16.safetensors` y `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`. La configuración de 8 pasos (`Acc-8Step`) sugiere una destilación o aceleración del muestreo, aunque el repositorio no documenta el método de entrenamiento ni los datos utilizados.

## Capacidades

- Generación de vídeo a partir de fotograma inicial y final (FL2VA) con control de línea temporal de fotogramas clave.
- Generación de vídeo a partir de múltiples imágenes de referencia (Ref2VA) con control de «beats» narrativos por fotograma clave.
- Sincronización labial guiada por pista de audio (audio-driven lip sync).
- Etapa dedicada de reescalado y restauración (latent upscaler 3D en fp16).
- Entrada multimodal: una o más imágenes fijas, un vídeo fuente y una pista de audio.
- Soporte de modo dual mediante nodos `H3ModeSwitch`.
- Idiomas de prompt: inglés y chino.
- No se documentan tool calling, function calling ni capacidades de agente.

## Casos de uso

- Generación de vídeo con transición controlada entre primer y último fotograma: el grafo FL2VA permite fijar el fotograma inicial y final y controlar la evolución intermedia mediante la línea temporal de fotogramas clave, útil para animar ilustraciones o productos.
- Vídeo con personaje consistente a partir de múltiples referencias: el grafo Ref2VA usa varias imágenes de referencia para mantener la identidad del sujeto a lo largo de la secuencia, adecuado para contenido narrativo con beats definidos.
- Sincronización labial para doblaje o avatares: la etapa de audio-driven lip sync permite animar una cara a partir de una pista de voz, aplicable a presentadores virtuales o vídeos formativos.
- Restauración y reescalado de vídeo generado: el nodo de upscaler latente 3D en fp16 permite recuperar detalle tras una generación a baja resolución, útil en pipelines de producción que necesitan entrega final a mayor resolución.
- Reproducción de ejecuciones concretas: al conservar los ajustes originales y las semillas, los grafos sirven para auditar qué configuración produjo un resultado y aislar qué etapa falló reejecutando solo el tramo afectado.
- Prototipado en ComfyUI para investigación en vídeo generativo: la estructura de 80-87 nodos con grupos y nodos de previsualización intermedios facilita inspeccionar cada etapa antes de lanzar un render largo.
- Ejecución en la nube sin instalación local: los enlaces a RunningHub permiten lanzar los mismos grafos en un entorno gestionado, útil para equipos sin GPU adecuada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de pared y que el rendimiento depende de la GPU, la resolución, el número de pasos y la configuración de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los grafos referencian un VAE de audio en fp32, VAE de vídeo en fp16, upscaler latente 3D en fp16 y un modelo Qwen3-VL de 32B cuantizado en nvfp4/awq, lo que implica requisitos elevados, pero no se publica cifra concreta.
- GPU recomendadas: no disponible en la documentación. Por el tamaño del modelo Qwen3-VL 32B y las etapas de vídeo, se requiere una GPU de gama alta o profesional, pero el repositorio no especifica modelos concretos.
- ¿Cabe en consumer GPU?: no disponible; no se indica.
- Opciones de despliegue: ComfyUI (build reciente) con nodos nativos LTX-2, nodos ComfyMath / JSON extract, y los ficheros de pesos colocados en las rutas esperadas. También hay copias ejecutables en RunningHub.
- Latencia y throughput estimados: no disponible; la model card declina publicar cifras sin parámetros de contexto.

## Comparativa con modelos similares

No disponible. El repositorio no compara su pipeline con otras alternativas de generación de vídeo con audio, y no se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa según el nodo.
- Los resultados dependen del hardware y de la versión de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye los pesos de MiniMax H3 ni de Qwen3-VL; el usuario debe obtenerlos por su cuenta y cumplir sus licencias respectivas.
- La licencia Apache-2.0 cubre únicamente los grafos y notas del repositorio, no los modelos de terceros referenciados.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas más allá de los idiomas en y zh indicados.
- No hay benchmarks publicados, por lo que no es posible evaluar calidad objetiva frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria.
- El contenido incluye un enlace de afiliado a una plataforma de API (88API) con disclosure de comisión; conviene tenerlo en cuenta al evaluar la independencia del material.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-keyframe-timeline-two-graphs-300
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1L4tn6WEVb/
- Tutorial en YouTube: https://www.youtube.com/watch?v=ZP3rffpcIXg
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2095021906982813697?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2095023418159714305?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-keyframe-timeline-two-graphs-300
- Civitai (FL2VA): https://civitai.com/models/3032741
- Civitai (Ref2VA): https://civitai.com/models/3032742
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
