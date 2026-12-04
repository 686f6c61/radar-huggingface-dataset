# AI-KSK/ksk-video-145-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA en el sentido estricto, sino un archivo de cinco flujos de trabajo (workflows) de ComfyUI en formato JSON, creados por el autor AI-KSK (AIKSK) para el episodio 145 de su serie de tutoriales en vídeo. Los flujos están disenados para orquestar el modelo de edicion de imagen Qwen-Image-Edit-2511, desarrollado por el equipo Qwen de Alibaba, junto con componentes auxiliares como el codificador Qwen2.5-VL-7B, el VAE de Qwen Image, un LoRA de destilacion Lightning de 4 pasos y el estimador de pose SDPose-Wholebody.

El interes del repositorio es practico: documenta configuraciones concretas de ComfyUI para tareas de edicion de imagen como la edicion de una sola imagen con control de deriva (anti-drift), la edicion divergente, la edicion multi-imagen con orden de referencias, la edicion guiada por esqueleto de pose y la prueba de compatibilidad con LoRA de la version 2509. Cada flujo incluye un hash SHA-256 y enlaces a su publicacion en Civitai y RunningHub.

Es relevante para desarrolladores que trabajen con pipelines de generacion y edicion de imagen en ComfyUI, porque ejemplifica patrones de conexion de nodos y de gestion de referencias multiples que no suelen estar documentados en las model cards oficiales. El tamano del repositorio es de 0.0 GB, lo que indica que no aloja pesos de modelo, solo los JSON de los flujos y material grafico de portada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; conjunto de 5 workflows JSON para ComfyUI que orquestan Qwen-Image-Edit-2511 (UNet de difusion), Qwen2.5-VL-7B (codificador texto/vision), VAE de Qwen Image, LoRA Lightning 4 pasos y SDPose-Wholebody |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los flujos referencian pesos bf16 (`qwen_image_edit_2511_bf16.safetensors`) y fp8 escalado para el codificador (`qwen_2.5_vl_7b_fp8_scaled.safetensors`) |
| Idiomas soportados | No disponibles (los prompts de los flujos estan en chino e ingles) |
| Licencia | Apache-2.0 (repositorio); componentes upstream con Apache-2.0 y MIT |
| Formato de pesos | JSON (workflows); los pesos referenciados son safetensors y `.pth` para el upscaler |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido son cinco grafos de nodos de ComfyUI que definen el cableado de un pipeline de edicion de imagen basado en difusion. El nucleo es Qwen-Image-Edit-2511, un UNet de difusion para edicion de imagen que se carga en `ComfyUI/models/diffusion_models/` como `qwen_image_edit_2511_bf16.safetensors`. La codificacion de texto e imagen de referencia la realiza Qwen2.5-VL-7B en version fp8 escalada, y la decodificacion a pixeles usa el VAE `qwen_image_vae.safetensors`. El flujo de prueba de LoRA incorpora ademas el destilador `Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors`, que reduce la inferencia a cuatro pasos, y el upscaler `2xNomosUni_span_multijpg_ldl.pth`.

Los flujos tienen entre 26 y 83 nodos y entre 40 KB y 131 KB de JSON, lo que refleja distintos niveles de complejidad: el de edicion multi-imagen es el mas compacto (26 nodos) y el de prueba de LoRA el mas denso (83 nodos). La guia por esqueleto utiliza SDPose-Wholebody, un estimador de pose de cuerpo completo con licencia MIT, cuyas articulaciones se inyectan como condicionamiento adicional. No se documentan datos de entrenamiento, numero de tokens ni tecnicas de RLHF, porque el repositorio no entrena modelos.

## Capacidades

- Edicion de una sola imagen con control de deriva de pixeles (anti-drift), pensada para preservar detalles finos de la imagen original.
- Edicion divergente de una sola imagen, orientada a cambios creativos mas agresivos.
- Edicion multi-imagen con gestion del orden de las referencias; la model card advierte que la referencia con mas detalle debe colocarse primero.
- Edicion guiada por esqueleto de pose mediante SDPose-Wholebody, para transferir o corregir la postura de un sujeto.
- Prueba de compatibilidad de LoRA de la generacion 2509 sobre el modelo 2511.
- Encadenamiento de upscaling 2x con el modelo SPAN en el flujo de LoRA.
- Orquestacion reproducible: cada flujo incluye hash SHA-256 y enlaces a su version en Civitai y RunningHub.
- No incluye capacidades de texto, codigo, audio ni tool calling; es exclusivamente un pipeline de edicion de imagen.

## Casos de uso

- Retoque de producto con preservacion de etiquetas: el flujo anti-drift permite editar una foto de producto manteniendo la fidelidad del texto pequeno; la model card advierte inspeccionar la etiqueta antes de usarla como imagen comercial.
- Generacion de variantes creativas de una imagen base: el flujo divergente sirve para explorar cambios de estilo o composicion partiendo de una referencia.
- Composicion multi-referencia: el flujo multi-imagen permite combinar varias imagenes de referencia respetando un orden de prioridad, util para escenas con varios objetos o personajes.
- Transferencia de pose: el flujo con SDPose-Wholebody permite imponer una postura concreta a un sujeto editado, util en ilustracion y previsualizacion de animacion.
- Evaluacion de LoRA: el flujo de prueba de LoRA 2509 permite comprobar si adaptadores entrenados para la generacion anterior siguen funcionando sobre 2511 antes de integrarlos en produccion.
- Automatizacion en ComfyUI: los JSON pueden importarse directamente en una instalacion de ComfyUI o desplegarse en RunningHub para reproducir los resultados del tutorial.
- Documentacion de referencia para equipos: sirve como plantilla de cableado de nodos para construir pipelines propios de edicion de imagen con Qwen-Image-Edit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del UNet Qwen-Image-Edit-2511 en bf16, del codificador Qwen2.5-VL-7B en fp8 y del VAE, cuyos requisitos no se detallan.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; el uso de fp8 en el codificador y del LoRA Lightning de 4 pasos sugiere optimizaciones para reducir requisitos, pero no se confirman cifras.
- Opciones de despliegue: ComfyUI (formato nativo de los workflows) y RunningHub (enlaces de ejecucion remota incluidos).
- Latencia y throughput: no disponibles; el LoRA Lightning de 4 pasos esta disenado para reducir el numero de pasos de inferencia, pero no se aportan mediciones.

## Comparativa con modelos similares

| Aspecto | AI-KSK ksk-video-145 | Qwen-Image-Edit-2511 (modelo subyacente) | Flujos ComfyUI genericos |
|---|---|---|---|
| Tipo | Repositorio de workflows JSON | Modelo de difusion para edicion de imagen | Grafos de nodos de la comunidad |
| Parametros | No aplica | No disponible en la informacion | No aplica |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Variable |
| Disponibilidad | Hugging Face, Civitai, RunningHub | Hugging Face (Qwen y Comfy-Org) | Variable |
| Valor anadido | Configuraciones verificadas con hash y enlaces de ejecucion | Pesos del modelo | Depende del autor |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni puede ejecutarse por si solo; requiere descargar los componentes upstream indicados.
- La edicion multi-imagen pierde fidelidad en detalles pequenos: la propia model card advierte que en la escena del perfume la botella se conserva pero la tipografia mas pequena se degrada.
- El orden de las referencias importa: colocar primero la referencia menos detallada puede degradar el resultado.
- Los enlaces a RunningHub incluyen un codigo de referido del autor, con posible beneficio economico; conviene tenerlo en cuenta al evaluar la independencia del material.
- Dependencia de versiones concretas de ComfyUI y de los nodos personalizados; los flujos pueden romperse con actualizaciones.
- La compatibilidad de LoRA 2509 sobre 2511 se presenta como prueba, no como garantia.
- No hay informacion sobre sesgos, alucinacion o limitaciones linguisticas porque el repositorio no es un modelo de lenguaje.
- La licencia Apache-2.0 del repositorio cubre los JSON, pero cada componente upstream conserva su propia licencia (Apache-2.0 o MIT) y debe verificarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-145-comfyui-workflows
- Video original en Bilibili: https://www.bilibili.com/video/BV1RHBRBgEo7/
- Video original en YouTube: https://youtu.be/8gpnO-0tJj8
- Articulo en DEV.to: https://dev.to/ai-ksk/qwen-image-edit-2511-controlling-pixel-drift-multi-image-reference-order-and-pose-guided-edits-4k1n
- Modelo Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Pesos para ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI
- Codificador y VAE: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI
- LoRA Lightning 4 pasos: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- SDPose-Wholebody: https://huggingface.co/teemosliang/SDPose-Wholebody
- SDPose en Comfy-Org: https://huggingface.co/Comfy-Org/SDPose
- Upscaler NomosUni: https://openmodeldb.info/models/2x-NomosUni-span-multijpg-ldl
- Flujo anti-drift en Civitai: https://civitai.com/models/2288487?modelVersionId=2575326
- Flujo divergente en Civitai: https://civitai.com/models/2288506?modelVersionId=2575346
- Flujo multi-imagen en Civitai: https://civitai.com/models/2288518?modelVersionId=2575357
- Flujo de esqueleto en Civitai: https://civitai.com/models/2288537?modelVersionId=2575376
- Flujo de prueba LoRA en Civitai: https://civitai.com/models/2288550?modelVersionId=2575390
