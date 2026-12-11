# AI-KSK/ksk-video-207-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un paquete de flujos de trabajo (workflows) de ComfyUI para generar vídeos de avatares digitales con sincronización labial (lip-sync) empleando los modelos de vídeo LTX 2.3 y LTX 2. Lo publica el usuario AI-KSK como material complementario de un episodio de su canal de vídeo, y su función es documentar y distribuir los grafos JSON que reproducen ese episodio: un pipeline de renderizado en tres pasadas que mejora la calidad del lip-sync en retratos hablados.

El contenido técnico relevante es la receta de inferencia: dos grafos (uno para `ltx-2.3-22b-dev` con 64 nodos y otro para `ltx-2-19b-dev` con 69 nodos), cada uno con sus LoRAs asociadas (destilación, control de movimiento, control de cámara), una cadena de sigmas concreta y reglas operativas para alinear audio y vídeo. El repositorio tiene un tamaño de 0,0 GB, es decir, no aloja pesos de modelo: solo notas y JSON de ComfyUI.

Es relevante para quien trabaje con generación de vídeo conversacional en local, porque describe un procedimiento reproducible de tres etapas con parámetros concretos (CFG, sigmas, resoluciones latentes, pesos del nodo image-to-video) y porque documenta explícitamente los casos en que el método falla, como caras demasiado pequeñas en el encuadre o diálogos con dos hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos; los grafos apuntan a los modelos de vídeo LTX 2.3 y LTX 2) |
| Parametros totales | No disponible para este repositorio; los checkpoints referenciados se denominan `ltx-2.3-22b-dev` y `ltx-2-19b-dev` |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la longitud de vídeo la fija la duración del audio; demo de 18 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` (licencia personalizada, no especificada en detalle) |
| Formato de pesos | No aplica: el repositorio contiene notas Markdown y grafos JSON de ComfyUI, sin pesos |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un conjunto de flujos de ComfyUI. Los grafos describen un pipeline de renderizado en tres pasadas sobre modelos de difusión de vídeo de la familia LTX. La primera pasada usa el sampler `euler_ancestral_cfg_pp` con CFG 1 y una cadena de nueve valores de sigma; las dos pasadas siguientes usan `euler_cfg_pp` con CFG 1 y las sigmas `0.85, 0.7250, 0.4219, 0.0`. Los latentes son de 320x288x97 y la condición de audio son 97 fotogramas a 25 fps, con un upscaler espacial de factor 1.0 (variante 2.3 o 2).

Cada grafo incorpora LoRAs específicas: el de LTX 2.3 combina `distil-384` a 0.5 y `ic-lora motion-track-control-ref0.5` a 1.0; el de LTX 2 combina `lora camera-control-static` a 0.5 y `distil-384` a 0.4. No hay información sobre datos de entrenamiento, número de tokens ni procesos de alineación (RLHF/DPO), porque el autor no entrena modelos aquí. La innovación documentada es puramente de inferencia: el esquema 1+3 (una pasada base más tres de refinamiento) y el ajuste de pesos del nodo image-to-video a 0.7, 1 y 1 en las tres pasadas.

## Capacidades

- Generación de vídeo de avatar digital con sincronización labial a partir de una única imagen fija y una pista de audio.
- Control de movimiento mediante LoRA de seguimiento de movimiento (`motion-track-control`) en la variante LTX 2.3.
- Control de cámara estática mediante LoRA específica (`camera-control-static`) en la variante LTX 2.
- Renderizado en tres pasadas con escalado espacial para mejorar el detalle del rostro.
- Ajuste de la duración del vídeo a la longitud del audio de entrada (en la demo, 18 s).
- Variante específica para planos con figuras pequeñas (grafo LTX 2), pensada para caras que ocupan menos de aproximadamente 1/20 del encuadre.
- Soporte de diálogo escrito en el prompt de image-to-video para escenas con dos hablantes, en lugar de conducción por audio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del inglés.

## Casos de uso

- Producción de vídeos de presentador virtual para canales de contenido: se parte de un retrato fijo y una locución grabada, y el grafo 1+3 genera el vídeo hablado manteniendo la cámara estática, lo que encaja con el formato de tutorial y explicación en primera persona.
- Doblaje y localización de material audiovisual: al fijar la duración del vídeo por la del audio, se puede sustituir la pista de voz original por una nueva locución y regenerar el movimiento labial sobre la imagen del hablante.
- Prototipado de avatares para atención al cliente: el pipeline permite generar clips de respuesta pregrabados con una imagen corporativa del asistente, útiles para demos de producto antes de invertir en un sistema en tiempo real.
- Creación de material formativo con figuras a plano general: la variante LTX 2 está pensada para caras pequeñas en el encuadre, adecuada para vídeos de aula o demostraciones donde el ponente aparece de cuerpo entero.
- Escenas de diálogo entre dos personajes: la model card indica escribir el diálogo en el prompt de image-to-video en lugar de conducir por audio, lo que sirve para generar conversaciones guionizadas en una sola toma.
- Iteración rápida en estudios pequeños con ComfyUI: al ser grafos JSON, el equipo puede importarlos, cambiar checkpoints y LoRAs y comparar resultados sin reescribir el pipeline desde cero.
- Reproducción de tutoriales técnicos: los enlaces a RunningHub, Civitai y ModelScope permiten ejecutar los mismos grafos en plataformas alojadas si no se dispone de GPU local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las mejoras de tasa de éxito son "probabilidad observada, no un benchmark".

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Los checkpoints referenciados se denominan 22B y 19B, lo que sitúa el pipeline en la categoría de modelos de vídeo grandes; no se detallan requisitos de memoria.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090 u otros).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (formato nativo de los grafos). También se ofrecen ejecuciones alojadas en RunningHub mediante los enlaces del autor.
- Latencia y throughput: no disponible. Solo se documenta la resolución latente (320x288x97) y la tasa de 25 fps para 97 fotogramas de audio.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de lip-sync o avatares digitales que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo admite una única imagen fija como entrada; no se documenta soporte para vídeo de entrada.
- El sujeto debe permanecer en el encuadre: si sale de él, no se puede sincronizar el audio.
- La cámara debe ser estática; el movimiento de cámara rompe el método según las reglas operativas del autor.
- Con caras que ocupan menos de aproximadamente 1/20 del encuadre, la variante LTX 2.3 genera vídeo estático; hay que usar el grafo LTX 2.
- En escenas con dos hablantes no se debe conducir por audio; hay que escribir el diálogo en el prompt.
- Es necesario aumentar la anchura y altura de `Set Latent Noise Mask` en las pasadas 2 y 3 para evitar desalineación de la condición de audio.
- Las mejoras de éxito son observaciones empíricas del autor, no resultados de benchmark reproducibles.
- Licencia `other`: no se detallan los términos de uso comercial; hay que revisar la licencia antes de emplearlo en producción.
- El repositorio no contiene pesos de modelo (tamaño 0,0 GB); depende de checkpoints y LoRAs alojados externamente, cuya disponibilidad y licencia no se especifican.
- Idioma documentado: solo inglés.
- Los enlaces de RunningHub y 88API son de afiliado y pueden generar comisiones al autor; conviene tenerlo en cuenta al evaluar las recomendaciones de plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-207-comfyui-workflows
- Vídeo original en Bilibili: https://www.bilibili.com/video/BV1HgApzdEm3/
- Vídeo en YouTube: https://youtu.be/m5Mg3OHFPHg
- Segundo vídeo en YouTube: https://www.youtube.com/watch?v=GTuHi9KdNg0
- RunningHub (grafo LTX 2.3): https://www.runninghub.ai/post/2072999189602410496?inviteCode=rh-v1111
- RunningHub (grafo LTX 2): https://www.runninghub.ai/post/2072999190147670016?inviteCode=rh-v1111
- RunningHub (versión en chino, avatar 1+3): https://www.runninghub.ai/zh-cn/post/2072999190147670016?inviteCode=rh-v1111
- Civitai (workflow LTX 2.3): https://civitai.com/models/3066056
- Civitai (workflow LTX 2): https://civitai.com/models/3066057
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-207-comfyui-workflows
- Recursos del creador en Quark: https://pan.quark.cn/s/211fdd2355a7
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
