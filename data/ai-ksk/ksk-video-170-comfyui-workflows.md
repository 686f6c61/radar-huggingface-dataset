# AI-KSK/ksk-video-170-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-170-comfyui-workflows` no es un modelo de pesos, sino un repositorio de tutoriales y flujos de trabajo de ComfyUI para la edición de imágenes con Qwen-Image-Edit 2511. Lo publica el usuario AI-KSK como material complementario de un episodio de vídeo (Bilibili y YouTube) centrado en la técnica de "repintado con máscara y pegado de vuelta" (masked repaint with crop/paste-back) para imágenes de alta resolución.

El problema que aborda es concreto: editar una región pequeña de una imagen grande con un modelo de difusión suele obligar a reescalar toda la imagen y perder el detalle. El flujo propone lo contrario: pintar una máscara, recortar esa región con información de padding, repintar solo el recorte (opcionalmente con una imagen de referencia para transferencia de objetos) y pegar el resultado de vuelta a resolución completa.

Es relevante para quien trabaja con ComfyUI y Qwen-Image-Edit, pero conviene ser preciso: el repositorio no contiene pesos, ni JSON del grafo, ni portadas. Solo incluye el README con el tutorial en inglés y la tabla de parámetros extraída del JSON del flujo. El grafo real se distribuye a través de la página de RunningHub y del episodio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene modelo; el flujo usa Qwen-Image-Edit 2511) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8mixed y bf16 en los UNET loader del flujo; fp8_scaled en el CLIP loader |
| Idiomas soportados | en (segun la model card) |
| Licencia | other |
| Formato de pesos | no aplica al repositorio (0.0 GB); el flujo referencia safetensors: `qwen_image_edit_2511_fp8mixed.safetensors`, `qwen_image_edit_2511_bf16.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_image_vae.safetensors` |

## Arquitectura y entrenamiento

No hay información sobre arquitectura ni entrenamiento del modelo subyacente en la documentación proporcionada. El repositorio es un artefacto de tutorial: describe un grafo de ComfyUI que orquesta Qwen-Image-Edit 2511 para edición por regiones. Los componentes que cita el flujo son un UNET loader (Qwen-Image-Edit 2511 en fp8mixed o bf16), un CLIP loader con `qwen_2.5_vl_7b_fp8_scaled.safetensors` en modo `qwen_image`, el VAE `qwen_image_vae.safetensors` y un KSampler con 4 pasos, cfg 1, sampler euler, scheduler sgm_uniform y denoise 1.

La innovación técnica del flujo no está en el modelo, sino en el procedimiento: recorte con padding, repintado del bloque y pegado de vuelta usando la información de padding almacenada, manteniendo el lado más largo en 2048 y activando el acelerador de 4 pasos. Se documentan dos variantes: una de 54 nodos ("重绘贴回 2511局部重绘 万物迁移") que usa el UNET fp8mixed y permite transferencia de objetos con imagen de referencia, y otra de 55 nodos ("重绘贴回 2511局部重绘") que usa el UNET bf16 y añade el LoRA `Qwen-edit-2511-multiple-angles.safetensors`. Ambas emplean el LoRA `Qwen-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors` a escala 1.

## Capacidades

- Edición de imágenes por máscara (inpainting) sobre regiones concretas de una imagen de alta resolución sin reescalar la imagen completa.
- Transferencia de objetos desde una imagen de referencia a la región enmascarada ("everything transfer"), por ejemplo pasar una bolsa a un perfume.
- Repintado de recortes con padding y pegado de vuelta automatizado, sin composición manual.
- Variante con LoRA de múltiples ángulos (`Qwen-edit-2511-multiple-angles`) en el flujo de 55 nodos.
- Inferencia acelerada a 4 pasos mediante LoRA Lightning y cfg 1.
- No se documentan capacidades de texto, código, tool calling, agentes ni audio; el alcance es exclusivamente edición de imagen.

## Casos de uso

- Retoque de producto en ecommerce: sustituir un objeto (por ejemplo, una bolsa por un perfume) en una fotografía de catálogo de alta resolución, usando la máscara sobre el objeto original y la imagen de referencia del producto nuevo.
- Transferencia de objetos entre imágenes: insertar un accesorio o elemento decorativo de una imagen de referencia en una escena existente, aprovechando el modo de transferencia del flujo de 54 nodos.
- Corrección localizada de detalles: repintar zonas pequeñas (manos, dedos, pliegues de ropa) sin degradar el resto de la imagen, ya que solo se procesa el recorte.
- Restauración o limpieza de imágenes grandes: eliminar elementos no deseados en una región enmascarada manteniendo la resolución original del resto del lienzo.
- Flujos de posproducción fotográfica: integrar el grafo en un pipeline de ComfyUI para aplicar ediciones repetibles con pegado de vuelta consistente.
- Experimentación con variaciones de ángulo: usar el flujo de 55 nodos con el LoRA de múltiples ángulos para generar vistas alternativas de un objeto dentro de la máscara.
- Docencia y reproducción de técnicas: el repositorio sirve como material de referencia para aprender la técnica de crop/paste-back en ComfyUI, con la tabla de parámetros ya extraída del JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card califica a Qwen-Image-Edit 2511 como "el modelo de edición open source más fuerte", pero el propio autor aclara que es una opinión y no una comparación medida.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no incluye pesos ni mediciones; depende de los requisitos de Qwen-Image-Edit 2511 y del CLIP Qwen 2.5 VL 7B, que no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: ComfyUI, con dependencia de un plugin de nodos de terceros. Según el autor, sin ese plugin la ruta nativa de ComfyUI no funciona.
- Latencia y throughput: no disponible. El flujo usa 4 pasos con cfg 1 y LoRA Lightning, lo que reduce el coste de muestreo, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos ni datos medidos de alternativas.

## Limitaciones y advertencias

- El repositorio no contiene el JSON del grafo ni los pesos: solo el README y la tabla de parámetros. El flujo se obtiene a través de la página de RunningHub o del episodio.
- Depende de un plugin de nodos de terceros; sin él, la ruta nativa de ComfyUI no funciona según el propio autor.
- El caso de 2048x2048 cuadrado se señala explícitamente como el que no se sostiene bien.
- Las costuras del pegado de vuelta dependen del recorte con padding; mover o redimensionar el bloque después rompe la alineación.
- La afirmación de "modelo de edición open source más fuerte" es opinión del autor, no una comparación medida.
- Licencia "other": no se especifican los términos de uso comercial en la información disponible; hay que consultar la licencia del modelo Qwen-Image-Edit subyacente.
- Idioma del tutorial: inglés.
- Los enlaces a RunningHub y a 88API incluyen códigos de referido y afiliación; el autor declara que puede recibir un beneficio.
- Riesgo de artefactos en la región repintada: la model card recomienda inspeccionar los dedos y la ropa fuera de la máscara tras el pegado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-170-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=nlkrfEaScM0
- Vídeo original en Bilibili: https://www.bilibili.com/video/BV1SK68BwE33/
- RunningHub - 重绘贴回 2511局部重绘 万物迁移: https://www.runninghub.ai/post/2017885601479004162/?inviteCode=rh-v1111
- RunningHub - 重绘贴回 2511局部重绘: https://www.runninghub.ai/post/2018213964676603905/?inviteCode=rh-v1111
- RunningHub - enlace adicional 1: https://www.runninghub.ai/post/2072999266748243968?inviteCode=rh-v1111
- RunningHub - enlace adicional 2: https://www.runninghub.ai/post/2072999266295259136?inviteCode=rh-v1111
- Recursos del vídeo original: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-170-comfyui-workflows
- Civitai - Qwen-Image-Edit-2511 Crop Repaint and Paste-Back JSON Workflow: https://civitai.com/models/3064846
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
