# AI-KSK/vace-comfyui-native-workflows-image-reference-keyframes-controlnet-video

## Resumen

Este repositorio de Hugging Face no contiene un modelo de IA en sentido estricto, sino un paquete de 7 grafos de ComfyUI (189 nodos en total) para generación de vídeo con los modelos Wan2.1 VACE y SVI. Lo publica el usuario AI-KSK bajo licencia Apache-2.0 y su funcionamiento se apoya en pesos de terceros que no se redistribuyen: `wan2.1_vace_14B_fp16.safetensors`, `Wan21_CausVid_14B_T2V_lora_rank32-1.safetensors`, `umt5_xxl_fp8_e4m3fn_scaled.safetensors`, `wan_2.1_vae_Comfy-Org.safetensors` y `sam2.1_hiera_large.safetensors`.

El problema que resuelve es de tipo práctico: documentar y reproducir una configuración concreta de tuberías image-to-video con condicionamiento por pose, repintado con máscara y ensamblaje MP4 mediante VideoHelperSuite, dejando constancia de los ajustes que realmente se ejecutaron, incluidos los problemáticos. Es relevante para desarrolladores que quieran partir de un cableado verificado en lugar de reconstruir a mano la integración de VACE con ComfyUI.

El repositorio pesa 0.0 GB porque solo incluye los JSON de los flujos y una imagen de portada; los pesos deben obtenerse por separado. No es un modelo entrenado por el autor y no hay parámetros, contexto ni idiomas propios que reportar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: paquete de 7 grafos de ComfyUI sobre los modelos Wan2.1 VACE (14B) y SVI |
| Parametros totales | No disponible (los pesos de terceros referenciados son Wan2.1 VACE 14B; el repositorio no los contiene) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como modelo; los grafos referencian pesos en fp16 (`wan2.1_vace_14B_fp16`) y fp8 (`umt5_xxl_fp8_e4m3fn_scaled`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (solo para los grafos y notas del repositorio; los pesos de terceros se rigen por sus propias licencias) |
| Formato de pesos | No aplica al repositorio (0.0 GB). Los grafos esperan archivos `.safetensors` de terceros referenciados por nombre exacto |

## Arquitectura y entrenamiento

El contenido del repositorio son 7 grafos de ComfyUI exportados con su disposición original de nodos, sin reconstrucción ni limpieza. La composición de nodos de los grafos analizados es: `INTConstant` ×16, `CLIPTextEncode` ×14, `VHS_VideoCombine` ×10, `ImageResizeKJ` ×8, `VAEDecode` ×7 y `TrimVideoLatent` ×7. Los grafos se apoyan en SVI (LoRA de continuación) y en la rama de control VACE, e incluyen 7 nodos cargadores de LoRA para intercambiar adaptadores sin recablear.

No hay entrenamiento ni ajuste fino por parte del autor: los modelos base son de terceros y el repositorio no redistribuye pesos ni reclama autoría. La aportación es el cableado, los ajustes y el registro de lo que falló. Los archivos de flujo son `单图参考-Wan2.1-VACE-Native.json` (23 nodos), `参考编辑-Wan2.1-VACE-Native.json` (30), `双图参考-Wan2.1-VACE-Native.json` (39), `控制+参考-Wan2.1-VACE-Native.json` (27), `文生视频-Wan2.1-VACE-Native.json` (19), `视频扩展-Wan2.1-VACE-Native.json` (26) y `首尾帧-Wan2.1-VACE-Native.json` (25).

## Capacidades

- Generación de vídeo a partir de texto (flujo text-to-video de 19 nodos).
- Generación de vídeo condicionada por una o dos imágenes de referencia (flujos de 23 y 39 nodos).
- Edición de vídeo con referencia y repintado con máscara (flujo de 30 nodos).
- Condicionamiento por pose combinado con referencia (flujo de 27 nodos).
- Extensión de vídeo y continuación mediante SVI (flujo de 26 nodos).
- Generación con primer y último fotograma (flujo de 25 nodos).
- Ensamblaje de salida en MP4 mediante `VHS_VideoCombine` y exportación de PNG.
- Carga de LoRA intercambiable sin recablear el grafo (7 nodos cargadores).
- No dispone de tool calling, agentes, visión ni capacidades multilingües propias del repositorio.

## Casos de uso

- Reproducción de una ejecución concreta: cargar el grafo correspondiente y fijar la semilla para replicar la ejecución registrada, útil para auditar resultados antes de escalar a producción.
- Prototipado de image-to-video con una sola imagen: usar el flujo de 23 nodos como base para animar retratos o productos con condicionamiento VACE.
- Edición de vídeo con máscara: aplicar el flujo de repintado para sustituir regiones concretas de un clip manteniendo el resto del fotograma.
- Control de movimiento por pose: emplear el flujo de control más referencia (27 nodos) cuando se necesita guiar la cinemática del sujeto con esqueletos o mapas de pose.
- Extensión de clips cortos: usar el flujo de extensión (26 nodos) con LoRA SVI para alargar secuencias sin cortes visibles.
- Interpolación de primer y último fotograma: generar transiciones entre dos imágenes fijas con el flujo de 25 nodos.
- Integración en pipelines de ComfyUI existentes: reutilizar los grafos como plantillas y sustituir únicamente los cargadores de pesos por las rutas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ninguna medición de tiempo de reloj y que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; los grafos referencian Wan2.1 VACE 14B en fp16 y el codificador de texto UMT5-XXL en fp8, lo que sitúa el requisito en el rango de GPU de gama alta o profesional.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en el repositorio; los grafos incluyen nodos de offload configurables, pero no se documentan umbrales de VRAM.
- Opciones de despliegue: ComfyUI con los nodos ComfyUI-WanVideoWrapper, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use y ComfyUI-LayerStyle. También hay copias ejecutables alojadas en RunningHub.
- Latencia y throughput: no disponibles; el autor descarta publicar cifras sin los parámetros de ejecución asociados.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con otros por parámetros o contexto, sino un paquete de flujos para Wan2.1 VACE. Como referencia de las piezas que integra:

| Pieza | Papel en los grafos | Licencia | Disponibilidad |
|---|---|---|---|
| Wan2.1 VACE 14B | Rama de control y generación de vídeo | No indicada en el repositorio | Pesos de terceros, no redistribuidos |
| SVI (CausVid LoRA rank 32) | Continuación de vídeo | No indicada en el repositorio | Pesos de terceros, no redistribuidos |
| UMT5-XXL fp8 | Codificador de texto | No indicada en el repositorio | Pesos de terceros, no redistribuidos |
| SAM 2.1 Hiera Large | Segmentación auxiliar | No indicada en el repositorio | Pesos de terceros, no redistribuidos |
| Grafos AI-KSK | Cableado y ajustes | Apache-2.0 | Incluidos en el repositorio |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; si los archivos se renombran o se colocan en otra subcarpeta, los cargadores fallan de forma silenciosa o ruidosa según el nodo. Es la causa más habitual de fallo con un grafo por lo demás correcto.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la versión de ComfyUI: un grafo que funciona en una compilación puede fallar en otra sin cambios en el JSON.
- No hay pesos incluidos: el repositorio ocupa 0.0 GB y no permite ejecutar nada sin descargar los modelos de terceros.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática, al no tratarse de un modelo de lenguaje.
- La licencia Apache-2.0 cubre únicamente los grafos y notas; el uso comercial de los pesos referenciados exige revisar las condiciones de cada tercero.
- El repositorio incluye enlaces de afiliado y de plataformas de terceros (RunningHub, 88API) que no forman parte del contenido técnico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/vace-comfyui-native-workflows-image-reference-keyframes-controlnet-video
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1RMJBzFEuN/
- Tutorial en YouTube: https://www.youtube.com/watch?v=IYG_TkUxgPY
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999762233958400?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999762674360320?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999763114762240?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999763643244544?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999764167532544?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999764716986368?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/606e4e6087d6
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
