# DepraAI/controlnet-scribble

## Resumen

`DepraAI/controlnet-scribble` es un espejo (mirror) del modelo ControlNet v1.1 Scribble para Stable Diffusion 1.5, en su variante de precisión fp16. El repositorio no contiene un modelo propio: replica byte a byte el fichero `control_v11p_sd15_scribble_fp16.safetensors` publicado en el repositorio `comfyanonymous/ControlNet-v1-1_fp16_safetensors`, con el mismo SHA256 (`99edfd25b54c18c0ab19fba8c5618f741aac1f8c3101e7fa62cce925ad87ae68`) y un tamano de 722.601.100 bytes (aproximadamente 0,7 GB).

ControlNet es un modulo de control condicional para modelos de difusion latente: toma una imagen de condicion (en este caso, un boceto o garabato, "scribble") y guia la generacion de Stable Diffusion 1.5 para que la imagen resultante respete la estructura del trazo. La relevancia de este repositorio es limitada: es un duplicado creado para que la aplicacion BekAI pueda descargar el modelo, y no anade entrenamiento, cuantizacion ni modificaciones respecto al original.

La ficha se redacta a partir de la informacion disponible en el repositorio; los datos que el autor no publica (pipeline, idiomas, parametros exactos, benchmarks) se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet v1.1 sobre Stable Diffusion 1.5 (red de difusion latente con rama de control condicional) |
| Parametros totales | no disponible (el fichero pesa 722.601.100 bytes en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | fp16 (unico fichero publicado en este repositorio) |
| Idiomas soportados | no disponible (no aplica a un modelo de imagen) |
| Licencia | openrail (CreativeML OpenRAIL) |
| Formato de pesos | safetensors (`control_v11p_sd15_scribble_fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ControlNet v1.1 para Stable Diffusion 1.5 en la tarea "scribble". ControlNet anade una rama paralela de codificadores con conexiones de salto "zero-convolution" que inyectan la condicion de control en el UNet de Stable Diffusion, de modo que la generacion queda guiada por la imagen de entrada (un boceto de trazos) sin destruir las capacidades del modelo base. La variante v1.1 corresponde a la segunda generacion de ControlNets de lllyasviel, con mejoras en la fidelidad del control respecto a v1.0.

El repositorio de DepraAI no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo ajuste con RLHF o DPO; es un espejo sin modificaciones. Los detalles de entrenamiento del ControlNet original no estan incluidos en la informacion proporcionada y deberian consultarse en la documentacion del proyecto ControlNet. No se describe ninguna innovacion tecnica adicional en este repositorio.

## Capacidades

- Generacion de imagenes condicionada por un boceto o garabato (scribble) como entrada de control.
- Control estructural de la composicion: el modelo respeta la disposicion de trazos del boceto al generar la imagen.
- Integracion con Stable Diffusion 1.5 como modelo base (requiere un checkpoint SD 1.5 compatible).
- Uso en pipelines de difusion (por ejemplo, `diffusers` con `ControlNetModel`, Automatic1111, ComfyUI).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; no aplica a este tipo de modelo.
- Capacidades multilingues: no aplica.

## Casos de uso

- Ilustracion a partir de bocetos: un artista dibuja un garabato rapido y el modelo lo convierte en una imagen detallada manteniendo la composicion, util para explorar variaciones de una idea.
- Prototipado de conceptos en diseno: generar imagenes de producto o escena a partir de trazos esquematicos para validar direcciones visuales antes de producir arte final.
- Generacion de assets para videojuegos: crear sprites, fondos o conceptos a partir de bocetos de diseno, con control sobre la silueta y la disposicion.
- Flujos de trabajo en ComfyUI o Automatic1111: conectar el ControlNet scribble en un grafo de generacion para tareas de img2img guiado por bocetos.
- Educacion y demostraciones: explicar conceptos de difusion condicional mostrando como un trazo simple guia la generacion.
- Automatizacion de variaciones: a partir de un boceto fijo, generar multiples interpretaciones cambiando el prompt y la semilla, manteniendo la estructura.
- Restauracion de bocetos: completar o colorear dibujos lineales existentes con un estilo indicado en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa unos 0,7 GB en fp16; en la practica se suma el checkpoint de Stable Diffusion 1.5 (aproximadamente 2 GB en fp16) y los tensores de activacion, por lo que se recomienda al menos 6-8 GB de VRAM para generar a resoluciones tipicas de 512x512.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; tarjetas consumer como RTX 3060, RTX 4070 o RTX 4090 son suficientes. En entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 6-8 GB o mas.
- Opciones de despliegue: `diffusers` (Python), Automatic1111 WebUI, ComfyUI, Forge; al ser un safetensors de ControlNet, se carga como modulo adicional junto al checkpoint SD 1.5.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepraAI/controlnet-scribble | ControlNet SD 1.5 (scribble, fp16) | no disponible (0,7 GB) | no aplica | openrail | Hugging Face (espejo) |
| comfyanonymous/ControlNet-v1-1_fp16_safetensors | ControlNet SD 1.5 (varias tareas, fp16) | no disponible | no aplica | openrail | Hugging Face (original) |
| lllyasviel/ControlNet-v1-1 | ControlNet SD 1.5 (varias tareas) | no disponible | no aplica | openrail | Hugging Face (proyecto original) |

El repositorio de DepraAI es un duplicado exacto del fichero de comfyanonymous; la diferencia practica es la disponibilidad y el mantenimiento, no el contenido. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no hay garantia de mantenimiento ni de actualizaciones por parte de DepraAI.
- Requiere un checkpoint de Stable Diffusion 1.5 compatible; no funciona de forma autonoma.
- La calidad de la generacion depende del prompt, del checkpoint base y de la fidelidad del boceto de entrada.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base Stable Diffusion 1.5 y de sus datos de entrenamiento; no se documentan en este repositorio.
- Licencia openrail: permite uso comercial con restricciones de uso (no uso ilicito, danino o discriminatorio); conviene revisar el texto completo de la licencia en el origen.
- No se documentan idiomas, parametros exactos ni benchmarks; cualquier evaluacion de rendimiento debe hacerse sobre el modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto interno de la aplicacion BekAI mas que un modelo de referencia publica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/controlnet-scribble
- Fuente original del fichero: https://huggingface.co/comfyanonymous/ControlNet-v1-1_fp16_safetensors/blob/ab830a51c5c573a5b85bfdbaa3ae0ab7e1baf5f7/control_v11p_sd15_scribble_fp16.safetensors
- Repositorio de ControlNet v1.1 (proyecto original): https://huggingface.co/lllyasviel/ControlNet-v1-1
- Repositorio de ControlNet (proyecto original): https://github.com/lllyasviel/ControlNet
