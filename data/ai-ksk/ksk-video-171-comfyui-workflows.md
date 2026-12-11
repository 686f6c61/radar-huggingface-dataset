# AI-KSK/ksk-video-171-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-171-comfyui-workflows` no es un modelo de pesos, sino un repositorio de documentación que acompaña a un tutorial en vídeo sobre flujos de trabajo de ComfyUI para lip-sync y generación de vídeo talking-head. El autor, AI-KSK, publica aquí el README en inglés y la tabla de parámetros extraída de los grafos JSON del episodio, pero no incluye los propios JSON ni los pesos: el repositorio ocupa 0.0 GB y no contiene ficheros de modelo.

El contenido gira en torno a InfiniteTalk, un método de sincronización labial basado en Wan 2.1 que ComfyUI soporta de forma nativa, y a un grafo de LTX-2 destilado para talking-head. La aportación técnica del tutorial es un bucle de realimentación: el clip renderizado se reutiliza como primer fotograma del siguiente segmento, y el número de iteraciones se calcula a partir de la duración del audio, lo que permite generar vídeos de duración prácticamente ilimitada a partir de una sola imagen y una pista de audio.

Es relevante para quien quiera reproducir pipelines de lip-sync en ComfyUI con parámetros concretos (samplers, LoRAs, resoluciones y recuentos de fotogramas documentados), pero conviene subrayar que no es un modelo evaluable: no hay pesos, no hay benchmarks y la licencia figura como "other" sin texto disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; repositorio de flujos ComfyUI basados en Wan 2.1 (InfiniteTalk), LTX-2 destilado y FlashVSR V1.1 |
| Parametros totales | no disponible (no se distribuyen pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; ventana de vídeo de 81 fotogramas (~3,24 s a 25 fps) por iteración |
| Tipos de cuantizacion | fp8 (referenciados en los grafos: fp8_scaled, fp8_e4m3fn, fp8_scaled_mixed) y bf16 |
| Idiomas soportados | en |
| Licencia | other (sin texto de licencia disponible en la información proporcionada) |
| Formato de pesos | no disponible (el repo no incluye pesos; los grafos referencian safetensors y .pth de terceros) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye ningún modelo. Documenta cuatro grafos de ComfyUI. El grafo de LTX-2 destilado (106 nodos) usa el UNET `ltx-2-19b-distilled-fp8_transformer_only.safetensors`, doble CLIP con `gemma_3_12B_it_fp8_scaled.safetensors` y `ltx-2-19b-embeddings_connector_distill_bf16.safetensors`, VAE `LTX2_video_vae_bf16.safetensors`, latente de 768x512 con 241 fotogramas y batch 1, y tres LoRAs (dos de destilación a 0.6 y una de control de cámara estático a 1).

Los grafos de InfiniteTalk (68 nodos para una persona, 65 para dos) se apoyan en UNETs de la familia Wan 2.1 (`SkyReelsV3-A2V_fp8_scaled_mixed.safetensors` en el caso individual y `wan2.1_i2v_720p_scaled_fp8_e4m3_lightx2v_comfyui.safetensors` en el dual), CLIP `umt5_xxl_fp8_e4m3fn_scaled.safetensors` y VAE `Wan2.1_VAE.pth`. El scheduler usa 4 pasos con denoise 1 y scheduler normal, combinado con LoRAs de destilación (`lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors` a 1 y `Wan_2_1_T2V_14B_720p_rCM_lora_average_rank_94_bf16.safetensors` a 0.3). El cuarto grafo, FlashVSR V1.1 (4 nodos), es un grafo de procesamiento o composición sin cadena UNET/CLIP/VAE, con nodos `FlashVSRNode`, `VHS_LoadVideo`, `VHS_VideoCombine` y `LayerUtility: ImageScaleByAspectRatio V2`.

La innovación técnica descrita es el bucle de realimentación: se generan los primeros 81 fotogramas y el clip resultante se introduce como primer fotograma del segmento siguiente, calculando el número de iteraciones a partir de los milisegundos de audio. Esto extiende la duración, no la expresividad, y acumula deriva a lo largo de las iteraciones.

## Capacidades

- Generación de vídeo talking-head a partir de una imagen y una pista de audio (InfiniteTalk sobre Wan 2.1).
- Sincronización labial en modo individual con bucle de duración casi ilimitada.
- Modo de dos personajes alternando líneas desde una única imagen, con dos audios y dos máscaras pintadas.
- Generación de talking-head con LTX-2 destilado, con control de cámara mediante LoRA estática.
- Reescalado posterior del vídeo generado con FlashVSR V1.1.
- Configuración de segundo de inicio de audio, longitud, anchura y altura en el grafo individual.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés.

## Casos de uso

- Prototipado de avatares parlantes para vídeo corto: cargar una imagen y un audio en el grafo individual y generar un clip de 81 fotogramas como primera ventana de prueba antes de lanzar el bucle.
- Generación de vídeos de formato largo con una sola imagen: usar el bucle de realimentación y calcular las iteraciones desde la duración del audio en milisegundos para producir clips de varios minutos.
- Diálogos de dos personajes desde una sola imagen: pintar dos máscaras, cargar dos audios y alternar líneas, asumiendo que la salida es secuencial y no un diálogo multi-turno real.
- Post-procesado de material generado a 480p: aplicar el grafo FlashVSR V1.1 para reescalar y reducir la falta de nitidez del resultado base.
- Integración en un pipeline de ComfyUI existente: reutilizar los valores de sampler (4 pasos, denoise 1) y las LoRAs de destilación documentadas para acelerar la inferencia.
- Reproducción de un entorno de referencia para comparar implementaciones: el repositorio sirve como tabla de parámetros verificada frente a la que contrastar los grafos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta observaciones cualitativas: el soporte nativo de ComfyUI es más rápido y con mejor calidad que la implementación previa de KJ, con degradación menor en planos de dos personas, y recuentos de 500-600 fotogramas por ejecución bajo la optimización actual de ComfyUI, sin que ello constituya un límite duro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los grafos referencian UNETs de 14B en fp8 y un transformer LTX-2 de 19B en fp8, lo que sitúa el consumo en el rango de GPUs de gama alta, pero no se aportan cifras medidas.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no confirmada; el uso de fp8 y de LoRAs de destilación con 4 pasos sugiere que el objetivo es reducir requisitos, pero no hay datos que lo cuantifiquen.
- Opciones de despliegue: ComfyUI (nativo para InfiniteTalk), con nodos VHS para carga y combinación de vídeo y FlashVSR para reescalado.
- Latencia y throughput: no disponibles. Solo se indica que 500-600 fotogramas por ejecución es la cifra reportada por el autor bajo la optimización actual de ComfyUI.

## Comparativa con modelos similares

| Criterio | Este repositorio (InfiniteTalk en ComfyUI) | Implementación previa de KJ | LTX-2 destilado (grafo del tutorial) |
|---|---|---|---|
| Tipo | Flujos ComfyUI documentados | Implementación de InfiniteTalk | Flujos ComfyUI para talking-head |
| Pesos incluidos | No | No | No |
| Base | Wan 2.1 | Wan 2.1 | LTX-2 19B destilado fp8 |
| Duración | Casi ilimitada por bucle | No documentada | 241 fotogramas por ejecución |
| Licencia | other | no disponible | other |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni JSON de flujos: solo README y tabla de parámetros. Los grafos se distribuyen a través de la página de RunningHub y del episodio.
- La tasa de 25 fps es fija por la aritmética de 81 fotogramas / 3,24 s; cambiarla rompe el cálculo de iteraciones del bucle.
- La salida de dos personas es secuencial, no un diálogo multi-turno real, según el propio autor.
- La resolución de 480p es blanda; sin una pasada de reescalado el resultado se percibe poco nítido.
- El bucle extiende la duración pero no la expresividad: la deriva se acumula con muchas iteraciones.
- Licencia "other" sin texto disponible: no se puede confirmar el uso comercial de los flujos ni de los pesos de terceros referenciados.
- El README incluye enlaces de afiliado y códigos de invitación (RunningHub, 88API) que pueden beneficiar al autor; conviene tenerlo en cuenta al evaluar las recomendaciones.
- No hay benchmarks, métricas objetivas ni evaluación independiente de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-171-comfyui-workflows
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-171-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=OjsHOyPtF0s
- Vídeo original en Bilibili: https://www.bilibili.com/video/BV1mwFLzTELL
- RunningHub - FlashVSR V1.1放大: https://www.runninghub.ai/post/2072999261597638656?inviteCode=rh-v1111
- RunningHub - Ltx 2蒸馏对口型: https://www.runninghub.ai/post/2072999262029651968?inviteCode=rh-v1111
- RunningHub - 单人InfiniteTalk无限时长原生循环: https://www.runninghub.ai/post/2072999263069839360?inviteCode=rh-v1111
- RunningHub - 双人InfiniteTalk无限时长原生循环: https://www.runninghub.ai/post/2072999262549745664?inviteCode=rh-v1111
- Colección de modelos del autor en Quark: https://pan.quark.cn/s/20c6f6f8d87b
