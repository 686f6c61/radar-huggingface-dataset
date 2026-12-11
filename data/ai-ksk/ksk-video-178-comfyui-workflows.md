# AI-KSK/ksk-video-178-comfyui-workflows

## Resumen

AI-KSK/ksk-video-178-comfyui-workflows no es un modelo de lenguaje, sino un repositorio de flujos de trabajo (workflows) para ComfyUI asociado a un tutorial en video sobre el modelo de difusion de imagenes Z-Image. El autor, AI-KSK, publica aqui la documentacion en ingles y la tabla de parametros extraida del grafo JSON del episodio, pero no incluye pesos, ficheros JSON ni material grafico en el repositorio (tamano de 0.0 GB).

El contenido gira en torno a tres flujos: Z-Image Base con ControlNet 2.1 (14 nodos, KSampler de 30 pasos, cfg 3), la aceleracion de Z-Image Base con LoRAs destiladas de 4 y 8 pasos (53 nodos) y una reparacion en dos etapas de alto/bajo ruido que combina Base con ControlNet y Turbo (44 nodos, BasicScheduler de 10 pasos y denoise 0.51 en la segunda etapa). La tesis del tutorial es que Base ofrece buen control estructural pero una estetica mediocre, y que Turbo recupera calidad en la mitad de bajo ruido.

Es relevante como referencia practica para quien construye pipelines de generacion de imagen controlada en ComfyUI, y como advertencia: los aceleradores de 4 y 8 pasos no se pueden combinar con ControlNet y reducen la variedad de resultados. El repositorio no constituye un modelo entrenado ni publica pesos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no define arquitectura; referencia flujos sobre Z-Image, un modelo de difusion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se referencian pesos `z_image_bf16.safetensors` en bf16) |
| Idiomas soportados | en (documentacion del tutorial) |
| Licencia | other |
| Formato de pesos | no disponible (no se incluyen pesos; los flujos referencian `.safetensors` externos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado ni describe un proceso de entrenamiento. Documenta grafos de ComfyUI para Z-Image, un modelo de difusion de imagenes, con tres configuraciones: un UNET loader sobre `z_image_bf16.safetensors`, un CLIP loader sobre `qwen_3_4b.safetensors` (con variantes de tipo `qwen_image` y `lumina2`) y un VAE `ae.safetensors`.

La innovacion tecnica que describe es el muestreo en dos etapas por nivel de ruido: la primera mitad del muestreo la ejecuta Base (con ControlNet 2.1 aplicado como model patch a traves del nodo Z-Image Fun), y la segunda mitad la asume Turbo con un BasicScheduler de 10 pasos y denoise 0.51, seguido de un pase final de Turbo. Los flujos de aceleracion emplean LoRAs destiladas `Z-Image-Fun-Lora-Distill-4-Steps-2602-ComfyUI.safetensors` y `Z-Image-Fun-Lora-Distill-8-Steps-2602-ComfyUI.safetensors` a fuerza 1. No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de imagenes condicionada por prompt de texto a traves de Z-Image Base y Turbo en ComfyUI.
- Control estructural preciso mediante ControlNet 2.1, cargado como model patch en el nodo Z-Image Fun, con imagen de control, preprocesador y escalado del objetivo por pixeles.
- Reparacion estetica en dos etapas: Base para la mitad de alto ruido y Turbo para la de bajo ruido, con un pase final adicional de Turbo.
- Aceleracion de muestreo mediante LoRAs destiladas de 4 y 8 pasos (KSampler con cfg 1 y euler simple).
- Resoluciones de trabajo documentadas: 720x1280 y 1280x720 en los flujos de Base y aceleracion, y 512x472 en el flujo combinado Base + ControlNet + Turbo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Generacion de imagenes con control estructural estricto: usar Z-Image Base con ControlNet 2.1 y una imagen de control preprocesada para fijar la composicion, aceptando una primera pasada de calidad estetica limitada.
- Reparacion estetica de una primera pasada: encadenar Base en la mitad de alto ruido con Turbo en la de bajo ruido para conservar el control de Base y recuperar la calidad visual de Turbo en un unico pipeline.
- Prototipado rapido de composiciones: emplear la LoRA destilada de 4 pasos con cfg 1 para obtener variantes en pocos pasos antes de fijar una direccion creativa.
- Evaluacion comparativa de aceleradores: montar el flujo de 53 nodos con KSamplers de 4, 8 y 20 pasos para medir la perdida de variedad frente al muestreo completo de 30 pasos.
- Docencia y formacion en ComfyUI: reutilizar los grafos documentados (14, 44 y 53 nodos) como material de partida para explicar model patching, schedulers y muestreo por niveles de ruido.
- Integracion en produccion de imagen controlada: desplegar el flujo Base + ControlNet + Turbo en ComfyUI y exportarlo a una plataforma de ejecucion como RunningHub, teniendo en cuenta que los enlaces del README llevan codigo de invitacion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta valoraciones cualitativas del autor: el control de Base con ControlNet 2.1 es excelente pero su estetica es mediocre, la combinacion de aceleradores con ControlNet es "extremadamente mala" y la aceleracion reduce la variedad, con el modo de 4 pasos como el que mas valor conserva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no incluye pesos ni mediciones; los flujos referencian pesos bf16 externos (`z_image_bf16.safetensors`).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI como entorno principal; los flujos pueden ejecutarse en la plataforma RunningHub.
- Latencia y throughput: no disponible. Solo se documentan recuentos de pasos por KSampler (4, 8, 10, 20 y 30) y valores de cfg (1 y 3).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de difusion comparables ni metricas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos, JSON ni portadas: solo README y tabla de parametros. Los grafos se distribuyen a traves de la publicacion del episodio y de la pagina de RunningHub.
- Base + ControlNet no es usable tal cual para trabajo final: el control es bueno, la estetica no.
- Los aceleradores de 4 y 8 pasos no se combinan con ControlNet y el autor califica la combinacion como extremadamente mala.
- La aceleracion reduce la variedad de resultados; el modo de 4 pasos conserva mas valor pero sigue costando diversidad.
- El repintado local de Base con ControlNet 2.1 no se ha probado en este episodio.
- Licencia "other": no se detallan condiciones de uso comercial; hay que consultar los terminos del autor antes de usarlo en produccion.
- Los enlaces de RunningHub del README llevan codigo de invitacion del autor, y el README incluye un enlace de afiliado a la plataforma 88API con divulgacion de comision. Verificar la procedencia de los pesos externos antes de descargarlos.
- El prompt debe describir lo que contiene realmente la imagen de control; en caso contrario el condicionamiento estructural y el texto entran en conflicto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-178-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=mYpdxdHGlQM
- Video original en Bilibili: https://www.bilibili.com/video/BV1quZ7BpEPE
- RunningHub - Z Image Base + ControlNet: https://www.runninghub.ai/post/2072999244166111232?inviteCode=rh-v1111
- RunningHub - Z Image Base + ControlNet + Turbo alto/bajo ruido: https://www.runninghub.ai/post/2072999245239853056?inviteCode=rh-v1111
- RunningHub - Z Image Base 8 pasos y 4 pasos aceleracion: https://www.runninghub.ai/post/2072999244744925184?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-178-comfyui-workflows
- Civitai - Z-Image Base + ControlNet 2.1 JSON Workflow: https://civitai.com/models/3064865
- Civitai - Z-Image Base + ControlNet + Turbo Split-Sigma JSON Workflow: https://civitai.com/models/3064868
- Recursos de la serie Z-Image en Quark: https://pan.quark.cn/s/7f51e959b863
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
