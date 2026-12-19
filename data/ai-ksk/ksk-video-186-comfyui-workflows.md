# AI-KSK/ksk-video-186-comfyui-workflows

## Resumen

AI-KSK/ksk-video-186-comfyui-workflows no es un modelo de IA, sino un repositorio de grafos de ComfyUI publicados por AI-KSK como material complementario del episodio 186 de su serie de vídeos sobre generación de vídeo con IA. El repositorio contiene 17 ficheros de workflow en JSON (dos de ellos grafos ComfyUI completos, con 135 y 66 nodos respectivamente), dos imágenes de portada extraídas de la ejecución real y notas de instalación. Los grafos implementan una ruta de generación de vídeo condicionada por pose y por vídeo fuente sobre el modelo VACE de Wan 2.1, en concreto la variante SkyReels V3 R2V fusionada, con ensamblado de MP4 mediante VideoHelperSuite.

El valor del repositorio es de reproducibilidad: recoge el cableado de nodos, los ajustes exactos y los fallos conocidos de una configuración que el autor ejecutó realmente, sin redistribuir pesos de terceros. No hay pesos en el repositorio (tamaño 0,0 GB), no hay benchmark de rendimiento publicado y no se declara autoría sobre los modelos subyacentes. La licencia Apache-2.0 se aplica únicamente a los grafos y notas; los modelos referenciados (Wan 2.1 VAE, UMT5-XXL, VACE SkyReels V3 R2V, YOLOX-L, DWPose) se rigen por sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de grafos ComfyUI (JSON) sobre modelos de difusión de vídeo VACE / Wan 2.1 / SkyReels V3 R2V |
| Parametros totales | No disponible (los grafos referencian pesos Wan 14B VACE; el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica al repositorio; los grafos referencian pesos en fp32 y en fp8 e4m3fn (scaled) |
| Idiomas soportados | en, zh (según metadatos y model card) |
| Licencia | Apache-2.0 para los grafos y notas; pesos de terceros bajo sus propias licencias |
| Formato de pesos | No incluidos. Los grafos referencian `.safetensors`, `.pth` y `.torchscript.pt` |

## Arquitectura y entrenamiento

El repositorio no entrena ni define arquitectura propia. Los grafos se construyen sobre la rama de control VACE, que permite condicionar la generación de vídeo con señales de control (pose, vídeo de referencia, profundidad) además del prompt textual. La composición de nodos de los grafos analizados es: 135 nodos no identificados en el recuento del autor, 10 `LoadImage`, 8 `ImageResizeKJv2`, 6 `ImageConcanate`, 4 `CLIPTextEncode` y 4 `VHS_VideoCombine`, lo que indica un pipeline de carga de imágenes, redimensionado, concatenación de condicionamiento visual, codificación de texto y ensamblado de vídeo a MP4.

Los modelos referenciados por nombre de fichero son `Wan2.1_VAE.pth`, `dw-ll_ucoco_384_bs5.torchscript.pt` (DWPose para extracción de esqueleto), `nsfw_wan_umt5-xxl_fp8_scaled.safetensors` y `umt5_xxl_fp8_e4m3fn_scaled.safetensors` (codificador de texto UMT5-XXL en fp8), `wan-14B_vace_skyreels_v3_R2V_e4m3fn_v1.safetensors` y `wan-14B_vace_skyreels_v3_R2V_fp32_v1.safetensors` (el modelo VACE SkyReels V3 R2V de 14B en dos precisiones) y `yolox_l.torchscript.pt` (detector para el preprocesado de pose). No se publican datos de entrenamiento, número de tokens ni métodos de alineación, ya que corresponden a los modelos de terceros referenciados.

## Capacidades

- Generación de vídeo condicionada por pose: los grafos incluyen extracción de esqueleto mediante DWPose y detección con YOLOX-L, lo que permite seguir el movimiento de una persona desde una imagen o vídeo fuente.
- Generación de vídeo condicionada por vídeo fuente (R2V, reference-to-video) sobre la variante SkyReels V3 R2V fusionada con VACE.
- Control de consistencia temporal y de fondo mediante el modelo de fusión R2V×VACE, según el título original del episodio.
- Ensamblado de vídeo a MP4 mediante `VHS_VideoCombine` (VideoHelperSuite) y salida de imágenes PNG.
- Codificación de prompts en inglés y chino mediante UMT5-XXL.
- Utilidades de segmentación de subtítulos: 15 ficheros JSON adicionales con variantes y utilidades, incluidos `merge_segments*.json` y `source_segments_from_srt_sorted.json`, que no son grafos ComfyUI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Reproducción de un episodio concreto de AI-KSK: abrir el grafo `VACE_Skyreels_V3_R2V_Merge骨骼引导视频.json` en ComfyUI, apuntar cada cargador al fichero de pesos local con el nombre exacto esperado y ejecutar una pasada para obtener el mismo resultado grabado en el episodio 186.
- Transferencia de movimiento a partir de una imagen fija: usar una imagen como referencia y un vídeo fuente como guía de pose; el esqueleto extraído por DWPose condiciona la generación para que el sujeto de la imagen reproduzca la acción del vídeo.
- Generación de vídeo con fondo estable: emplear la fusión R2V×VACE cuando se necesita mantener el fondo coherente entre fotogramas mientras el sujeto se mueve, un caso típico de vídeo publicitario o de producto.
- Preprocesado de vídeo por segmentos: usar `source_segments_from_srt_sorted.json` y los ficheros `merge_segments*.json` para trocear un vídeo según un SRT y procesar cada segmento por separado antes de recomponer.
- Base para ajustes de pipeline en producción: partir de los grafos como plantilla y sustituir los nombres de los pesos por los ficheros propios (por ejemplo, la versión fp8 en lugar de fp32) manteniendo emparejados los pares HIGH/LOW.
- Depuración de fallos de carga: usar la lista de nombres de fichero esperados como referencia para diagnosticar por qué un grafo falla silenciosamente (renombrado de pesos o carpeta incorrecta), que el autor identifica como la causa más común.
- Ejecución en la nube sin instalación local: emplear la copia ejecutable en RunningHub enlazada en la model card para lanzar el mismo grafo sin montar ComfyUI ni descargar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj y que el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y los ajustes de offload, de modo que cualquier cifra sin esos parámetros sería engañosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Los grafos referencian el modelo VACE Wan 14B en dos precisiones (fp32 y fp8 e4m3fn), lo que implica requisitos muy distintos según la variante elegida.
- GPU recomendadas: no disponible. El autor no publica GPU de referencia ni tiempos medidos.
- Compatibilidad con GPU de consumo: no disponible. Depende de la variante de pesos (fp8 frente a fp32) y de los ajustes de offload del grafo, que no se detallan.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-VideoHelperSuite y ComfyUI-KJNodes; copia ejecutable en RunningHub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Modelos referenciados | Licencia | Disponibilidad |
|---|---|---|---|---|
| AI-KSK/ksk-video-186-comfyui-workflows | Grafos ComfyUI y notas (17 JSON, 2 imágenes) | VACE Wan 14B SkyReels V3 R2V, UMT5-XXL, DWPose, YOLOX-L | Apache-2.0 (grafos); pesos de terceros | Hugging Face, ModelScope, Civitai, RunningHub |
| ModelScope Sunjian520/ksk-video-186-comfyui-workflows | Espejo del mismo episodio | Los mismos | No disponible en la información | ModelScope |
| Civitai VACE_Skyreels_V3_R2V_Merge骨骼引导视频 | Workflow ComfyUI del mismo episodio | Los mismos | No disponible en la información | Civitai |

No se dispone de datos sobre parámetros, contexto ni rendimiento de alternativas comparables dentro de la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es imprescindible descargar por separado todos los modelos referenciados, cada uno con su propia licencia y condiciones de uso.
- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros están renombrados o en otra subcarpeta, los cargadores fallan de forma silenciosa o ruidosa según el nodo.
- Los ficheros `merge_segments*.json` son utilidades de segmentos de subtítulos, no grafos ComfyUI; cargarlos en ComfyUI produce un lienzo vacío.
- Los resultados dependen del hardware y de la versión de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Uno de los pesos referenciados lleva el prefijo `nsfw_` en el nombre, lo que debe tenerse en cuenta en despliegues con requisitos de contenido.
- No hay benchmark de rendimiento publicado, por lo que no es posible estimar latencia ni throughput a partir del repositorio.
- El repositorio incluye un enlace de afiliado a la plataforma 88API; el autor declara que puede recibir comisión por registro.
- El autor no reclama autoría sobre los modelos subyacentes y no redistribuye sus pesos; la licencia Apache-2.0 cubre solo los grafos y notas.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-186-comfyui-workflows
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-186-comfyui-workflows
- Workflow en Civitai: https://civitai.com/models/3066027
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999234833784832?inviteCode=rh-v1111
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1zTfABHEkr/
- Tutorial en YouTube: https://www.youtube.com/watch?v=sjANLBQP-G8
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
