# AI-KSK/ksk-video-200-comfyui-workflows

## Resumen

AI-KSK/ksk-video-200-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados como parte del episodio 200 de la serie AI-KSK. El repositorio contiene dos grafos JSON destinados a generacion de imagenes texto-a-imagen con Z-Image Turbo, un modelo de difusion de 8 pasos desarrollado por terceros, junto con notas de un experimento A/B de semilla fija sobre tres complementos: un codificador de texto mejorado (Qwen3-4B-Z-Image-Engineer-V4), Flow-DPO y Ultra Real.

El interes del repositorio reside en que documenta la configuracion concreta de los grafos (227 nodos en total, con 24 nodos `CLIPTextEncode`, 16 `LoraLoaderModelOnly`, 12 `SamplerCustomAdvanced` y 12 `VAELoader`), incluyendo los ajustes que fallaron, para que otros usuarios puedan reproducir el pipeline o adaptarlo. El autor declara explicitamente que no ha entrenado ni redistribuye los pesos de los modelos referenciados.

El repositorio ocupa 0.0 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia declarada es "other" (el contenido propio del repositorio se publica bajo Apache-2.0 segun la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de grafos ComfyUI sobre Z-Image Turbo (modelo de difusion de 8 pasos) |
| Parametros totales | No disponible (depende de los pesos de terceros referenciados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se referencia un GGUF F16: `Qwen3-4b-Z-Image-Engineer-V4-F16.gguf`, y pesos `bf16` y `safetensors`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (contenido del repositorio: Apache-2.0; pesos de terceros bajo sus propios terminos) |
| Formato de pesos | No aplica al repositorio; los grafos referencian archivos `.safetensors` y `.gguf` de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los grafos se construyen sobre Z-Image Turbo, un modelo de difusion texto-a-imagen de 8 pasos, y sobre un codificador de texto basado en Qwen3-4B (referenciado como `Qwen3-4b-Z-Image-Engineer-V4-F16.gguf` y `qwen_3_4b.safetensors`). Se referencian ademas un ControlNet union (`Z-Image-Turbo-Fun-Controlnet-Union-2.1-2601-8steps.safetensors`), un VAE (`ae.safetensors`), el modelo base (`z_image_turbo_bf16.safetensors`) y un adaptador DPO (`zit_fdpo_v1.safetensors`), asi como un archivo `lenovo__z.safetensors`.

Los grafos incluyen 16 nodos `LoraLoaderModelOnly`, lo que permite intercambiar adaptadores LoRA sin recablear el grafo, y una etapa dedicada de reescalado/restauracion con guiado ControlNet. El autor documenta que apilar varios LoRA multiplica su efecto en lugar de mezclarlo, por lo que recomienda cargar un solo movimiento o estilo cada vez. No se proporcionan datos sobre el entrenamiento de los modelos subyacentes (tokens, composicion del dataset, RLHF/DPO) mas alla de la referencia al adaptador Flow-DPO como complemento evaluado en el A/B.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante Z-Image Turbo en 8 pasos.
- Codificacion de prompts con un codificador de texto basado en Qwen3-4B (variante "Engineer V4").
- Aplicacion de adaptadores LoRA intercambiables (16 nodos `LoraLoaderModelOnly`).
- Guiado con ControlNet union para renderizado segmentado.
- Etapa de reescalado y restauracion de detalle.
- Experimentacion A/B con semilla fija para comparar complementos (encoder mejorado, Flow-DPO, Ultra Real).
- Entradas: una o mas imagenes fijas y prompts de texto; salidas: imagenes PNG.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Reproduccion de experimentos A/B de imagen: cargar los dos grafos y ejecutar con la misma semilla para comparar el efecto de Flow-DPO, Ultra Real y el encoder mejorado sobre el modelo base.
- Generacion de imagenes fotorrealistas con Z-Image Turbo: usar el grafo de 180 nodos con la ruta ControlNet + Flow-DPO + Ultra Real para obtener renders de 8 pasos con guiado estructural.
- Renderizado segmentado con ControlNet: emplear el ControlNet union para imponer estructura (bordes, profundidad o segmentacion) sobre la generacion texto-a-imagen.
- Iteracion rapida de estilos con LoRA: intercambiar adaptadores en los 16 nodos `LoraLoaderModelOnly` sin rehacer el cableado del grafo, cargando un solo LoRA por pasada.
- Restauracion y reescalado de imagenes generadas: aprovechar la etapa dedicada de upscale/restore incluida en los grafos para mejorar detalle antes de la salida final.
- Automatizacion en ComfyUI: integrar los grafos JSON en un pipeline de ComfyUI (con Detail Daemon y ComfyUI-Easy-Use) para generar lotes de imagenes con parametros fijos y revisar los nodos de previsualizacion intermedios.
- Ejecucion en la nube sin instalacion local: usar las copias ejecutables en RunningHub enlazadas en la model card para probar los grafos sin montar el entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de ejecucion ("wall-clock") y que el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los pesos de terceros referenciados (Z-Image Turbo en `bf16`, codificador Qwen3-4B en GGUF F16, ControlNet y VAE) y de la resolucion y el offload configurados.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el uso de un codificador de 4B en F16 y pesos `bf16` sugiere requisitos moderados, pero no hay datos confirmados.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones Detail Daemon y ComfyUI-Easy-Use; tambien copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; la model card rechaza dar cifras sin parametros de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con otros modelos de IA; es un conjunto de grafos ComfyUI sobre Z-Image Turbo. No se proporcionan datos de modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se colocan en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa segun el nodo). Es la causa mas comun de fallo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye los pesos de terceros ni reclama autoria sobre ellos; cada peso esta sujeto a sus propios terminos, lo que condiciona el uso comercial.
- La licencia del repositorio figura como "other"; el contenido propio (grafos y notas) se declara Apache-2.0, pero el uso de los modelos referenciados requiere revisar sus licencias individuales.
- Solo se soporta ingles en los prompts.
- No hay benchmarks de rendimiento publicados.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad en el momento de la consulta.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no forma parte tecnica del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-200-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV19YP9zPEcJ/
- Tutorial en YouTube: https://www.youtube.com/watch?v=HtEpu6Yyvck
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999202441175040?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999203321978880?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/7f51e959b863
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-200-comfyui-workflows
- Civitai (grafo 1): https://civitai.com/models/3066045
- Civitai (grafo 2): https://civitai.com/models/3066046
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
