# ifever/krea2-moss-workflows

## Resumen

`ifever/krea2-moss-workflows` es un repositorio de Hugging Face publicado por el usuario `ifever` que no contiene un modelo entrenado propiamente dicho, sino un paquete de recursos para ComfyUI: un flujo de trabajo JSON de edición de imágenes (cuatro modos: edición con dos imágenes, edición con una imagen, extensión de imagen e inpainting/eliminación), junto con los pesos de sus componentes (modelo de difusión, LoRA de edición de identidad, text encoder y VAE) y el código fuente de los nodos personalizados necesarios.

El flujo se apoya en la familia Krea2 (modelo de difusión `krea2_turbo_fp8_scaled.safetensors`), un LoRA de edición de identidad (`Krea2-编辑identity_edit_v1_2.safetensors`), el text encoder `qwen3vl_4b_fp8_scaled.safetensors` (Qwen3-VL de 4 mil millones de parámetros en FP8) y el VAE `qwen_image_vae.safetensors`. El repositorio ocupa 38,6 GB e incluye los nodos `comfyui-krea2edit`, `ComfyUI-Easy-Use`, `ComfyUI-KJNodes`, `rgthree-comfy` y `ComfyUI_essentials`.

Su relevancia es práctica: permite reproducir un pipeline completo de edición de imágenes en ComfyUI con un solo comando de descarga (`hf download`), evitando la búsqueda manual de pesos y dependencias. No es un modelo con arquitectura ni entrenamiento propios, por lo que las secciones de arquitectura, capacidades y benchmarks se refieren a los componentes que empaqueta y a la ausencia de documentación técnica del conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujo de trabajo de ComfyUI sobre un modelo de difusion Krea2 (no se describe la arquitectura interna del modelo de difusion) |
| Parametros totales | No disponible para el conjunto; el text encoder es Qwen3-VL de 4B |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 scaled (en los pesos incluidos: `krea2_turbo_fp8_scaled`, `qwen3vl_4b_fp8_scaled`) |
| Idiomas soportados | No disponibles (el flujo y la documentacion estan en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion_models, loras, text_encoders, vae) y JSON de flujo de trabajo |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento ni arquitectura propia. Se compone de un flujo de trabajo JSON de ComfyUI (`▶▷krea2-图像编辑-整合流.json`) que orquesta cuatro tareas de edicion de imagen: edicion con dos imagenes, edicion con una imagen, extension de imagen y edicion local (inpainting/eliminacion). Los componentes que intervienen son un modelo de difusion Krea2 en variante `turbo` cuantizada a FP8 con escalado, un LoRA de edicion de identidad (`identity_edit_v1_2`), un text encoder multimodal Qwen3-VL de 4B en FP8 y el VAE de Qwen Image.

La estructura de directorios replica la de ComfyUI (`diffusion_models/`, `loras/`, `text_encoders/`, `vae/`, `custom_nodes/`), de modo que el repositorio se puede volcar directamente sobre `ComfyUI/models` y `ComfyUI/custom_nodes`. Los nodos personalizados incluidos son `comfyui-krea2edit` (nodos especificos de Krea2), `ComfyUI-Easy-Use`, `ComfyUI-KJNodes`, `rgthree-comfy` y `ComfyUI_essentials`. No se proporcionan detalles sobre datos de entrenamiento, numero de tokens, tecnicas de alineacion ni innovaciones tecnicas del modelo de difusion.

## Capacidades

- Edicion de imagenes con dos imagenes de entrada (edicion combinada).
- Edicion de imagenes con una sola imagen de entrada.
- Extension de imagen (outpainting).
- Edicion local: inpainting y eliminacion de objetos.
- Edicion de identidad mediante el LoRA `Krea2-编辑identity_edit_v1_2`.
- Orquestacion en ComfyUI mediante flujo JSON listo para cargar.
- Descarga automatizada de pesos y nodos con `hf download` (compatible con entornos tipo Colab).
- No se documentan capacidades de generacion de texto, tool calling, agentes ni multilingues propias del repositorio.

## Casos de uso

- Edicion de retratos con preservacion de identidad: el flujo aplica el LoRA de edicion de identidad sobre una fotografia para cambiar vestuario, fondo o iluminacion manteniendo los rasgos faciales, usando el modo de una imagen del JSON.
- Composicion de dos imagenes: el modo de doble imagen permite fusionar un sujeto con un escenario de referencia, util para prototipado de bodegones, maquetas de producto o escenas publicitarias.
- Extension de encuadre para redes sociales: el modo de extension amplia una imagen recortada a formatos 16:9 o 9:16 sin dejar bordes vacios, partiendo de la imagen original y el prompt del text encoder.
- Eliminacion de objetos en fotografia de producto: el modo de inpainting/eliminacion borra elementos no deseados (cables, etiquetas, reflejos) y rellena la zona con coherencia de textura.
- Reproduccion de entornos en Colab: el bloque de comandos `hf download` descarga pesos, flujo JSON y nodos en un solo paso, lo que permite levantar el pipeline en una sesion de Colab sin configuracion manual de rutas.
- Integracion en pipelines de ComfyUI existentes: al replicar la estructura de directorios, el flujo se puede cargar en una instalacion local de ComfyUI y combinar con los nodos de `rgthree-comfy` o `ComfyUI-KJNodes` para automatizar lotes de edicion.
- Evaluacion comparativa de LoRA de identidad: el repositorio incluye el LoRA concreto (`identity_edit_v1_2`), lo que permite probar su efecto frente a otras variantes dentro del mismo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 38,6 GB, por lo que se necesita al menos ese espacio libre en disco para descargar pesos, flujo y nodos.
- VRAM estimada: no disponible. Los pesos incluidos estan en FP8 scaled (modelo de difusion Krea2 turbo, text encoder Qwen3-VL 4B y VAE), pero no se indica la VRAM minima ni recomendada para ejecutar el flujo.
- GPU recomendadas: no disponibles. No se especifica si el flujo cabe en GPU de consumo (RTX 4090, RTX 3090) ni que GPU de datacenter (A100, H100) se ha probado.
- Opciones de despliegue: ComfyUI con los nodos personalizados incluidos (`comfyui-krea2edit`, `ComfyUI-Easy-Use`, `ComfyUI-KJNodes`, `rgthree-comfy`, `ComfyUI_essentials`); el autor documenta un flujo de descarga para Colab.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo aislado sino un paquete de flujo de trabajo y pesos para ComfyUI, y no se han proporcionado datos de rendimiento ni alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es un empaquetado de pesos de terceros (Krea2, Qwen3-VL, VAE de Qwen Image) y un flujo JSON; la licencia Apache 2.0 del repositorio no necesariamente cubre los pesos incluidos, que pueden tener licencias propias no indicadas.
- La documentacion y el flujo estan en chino; no hay version en castellano ni en ingles.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma del modelo de difusion.
- El flujo depende de cinco repositorios de nodos personalizados externos; cambios en esos nodos pueden romper la compatibilidad del JSON.
- Los pesos estan en FP8 scaled, lo que reduce el peso en disco pero puede afectar la calidad frente a versiones en BF16/FP16; no se aportan comparativas de calidad.
- No se indican requisitos minimos de VRAM ni tiempos de generacion, por lo que el despliegue en produccion requiere validacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues publicos.
- No se especifica si el flujo funciona con versiones recientes de ComfyUI ni que version concreta se ha probado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifever/krea2-moss-workflows
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
