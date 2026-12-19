# AI-KSK/ksk-video-179-comfyui-workflows

## Resumen

Este repositorio de Hugging Face no contiene un modelo de IA en sentido estricto, sino un paquete de flujos de trabajo (workflows) de ComfyUI publicados por el usuario AI-KSK dentro de su serie de tutoriales "Episode 179". El contenido son tres grafos JSON exportados desde ComfyUI (23, 43 y 62 nodos respectivamente) que documentan un tutorial sobre entrenamiento rápido de LoRA a partir de imágenes (ruta Image-to-LoRA de Z-Image) y su posterior prueba con un ControlNet de profundidad.

El repositorio no redistribuye pesos de modelo: los grafos referencian por nombre de fichero modelos de terceros como Z-Image Turbo, un ControlNet Union, un LoRA de destilación a 4 pasos, el VAE `ae.safetensors` y el codificador de texto `qwen_3_4b.safetensors`. El tamaño del repositorio es de 0,0 GB, lo que confirma que solo contiene JSON, notas e imágenes de portada (8 ficheros PNG extraídos de la ejecución grabada).

Su relevancia es práctica para la comunidad de generación de imágenes: sirve como referencia reproducible de cableado, ajustes y errores documentados de una tubería concreta de ComfyUI, no como un modelo evaluable con benchmarks o especificaciones de arquitectura propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de workflows de ComfyUI, no de un modelo |
| Parametros totales | No disponible (los grafos referencian modelos de terceros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el codificador de texto referenciado es `qwen_3_4b.safetensors`, sin contexto declarado) |
| Tipos de cuantizacion | No disponible (se referencia `z_image_bf16.safetensors` en bf16) |
| Idiomas soportados | Inglés (`language: [en]` en la model card) |
| Licencia | `other` en los metadatos de Hugging Face; el contenido del repositorio (grafos y notas) se declara Apache-2.0; los modelos de terceros referenciados tienen sus propios términos |
| Formato de pesos | No aplica al repositorio (contiene JSON y PNG); los pesos referenciados son `.safetensors` y `.pth` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal propia que describir. El repositorio agrupa tres grafos de ComfyUI construidos sobre Z-Image (Z-Image Turbo, un modelo de imagen de 8 pasos según la model card) y modelos auxiliares de terceros: `Z-Image-Fun-Controlnet-Union-2.1.safetensors`, `Z-Image-Fun-Lora-Distill-4-Steps-2602-ComfyUI.safetensors`, `4x_NMKD-Siax_200k.pth` (upscaler), `ae.safetensors` (VAE) y `qwen_3_4b.safetensors` (codificador de texto).

La composición de nodos de los grafos parseados es: `LoadImage` ×18, `CLIPTextEncode` ×8, `VAELoader` ×5, `SaveImage` ×4, `RandomNoise` ×4 y `SamplerEulerAncestral` ×4, con 5 nodos de carga de LoRA y etapas de upscale/restore y guiado por ControlNet. El flujo que documenta el tutorial es: 6 imágenes de entrada, generación de un LoRA de estilo mediante la ruta Image-to-LoRA de Z-Image, ejecución text-to-image con ese LoRA y prueba del mismo LoRA dentro de un ControlNet de profundidad. No se publican datos de entrenamiento, número de tokens ni detalles de RLHF/DPO porque el autor no entrena los modelos base.

## Capacidades

- Generación de imágenes text-to-image mediante grafos de ComfyUI sobre Z-Image Turbo (8 pasos).
- Entrenamiento rápido de LoRA de estilo a partir de un conjunto reducido de imágenes (6 imágenes en el ejemplo documentado).
- Aplicación de LoRA entrenados en una pasada posterior de generación.
- Guiado condicional con ControlNet de profundidad (ControlNet Union 2.1).
- Etapa de upscale/restore con el modelo `4x_NMKD-Siax_200k.pth`.
- Carga de hasta 5 adaptadores LoRA en los grafos, intercambiables sin recablear.
- Entrada de imágenes fijas y prompts de texto; salida en PNG.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés declarado.

## Casos de uso

- Reproducción de un tutorial de entrenamiento Image-to-LoRA: abrir el grafo `Z Image i2L (Image to LoRA)快速lora训练+测试.json` (23 nodos), apuntar los loaders a los pesos locales y ejecutar la ruta completa para obtener un LoRA de estilo reutilizable a partir de 6 imágenes.
- Prueba de un LoRA entrenado dentro de un ControlNet de profundidad: usar el grafo de 43 nodos (`...快速lora训练+联合CN测试.json`) para validar que el estilo aprendido se mantiene bajo condicionamiento estructural.
- Tubería completa con upscale final: emplear el grafo de 62 nodos (`...快速lora训练+联合CN测试+放大.json`) cuando se necesite una etapa de restauración/ampliación tras la generación condicionada.
- Documentación de depuración en producción: los grafos conservan la disposición original de nodos y los ajustes que fallaron, lo que sirve como referencia de qué configuraciones no funcionan en una build concreta de ComfyUI.
- Punto de partida para integraciones propias: los JSON exportados pueden importarse en ComfyUI y modificarse para sustituir el codificador de texto o el VAE por alternativas locales.
- Despliegue en plataformas gestionadas: el autor enlaza copias ejecutables en RunningHub de los mismos grafos, útiles para probar el flujo sin instalar dependencias locales.
- Formación interna de equipos: los enlaces a los vídeos de Bilibili y YouTube permiten usar el repositorio como material de onboarding sobre ComfyUI, LoRA y ControlNet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ninguna medición de tiempo de reloj porque el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; depende de los modelos de terceros referenciados (Z-Image Turbo en bf16, ControlNet Union, VAE y codificador Qwen de 4B).
- GPU recomendadas: no disponible; el autor no especifica modelo de GPU utilizado en la grabación.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-TTP tile tools, Detail Daemon, ComfyUI-Easy-Use y rgthree-comfy; también copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; la model card rechaza publicar cifras sin parámetros de ejecución.

## Comparativa con modelos similares

| Aspecto | AI-KSK ksk-video-179-comfyui-workflows | Repositorio de pesos de Z-Image Turbo | Repositorio de pesos de ControlNet Union 2.1 |
|---|---|---|---|
| Tipo de contenido | Grafos JSON de ComfyUI y notas | Pesos del modelo base | Pesos del adaptador de control |
| Parámetros | No aplica | No disponible | No disponible |
| Contexto | No aplica | No disponible | No aplica |
| Rendimiento | Sin benchmarks publicados | No disponible | No disponible |
| Licencia | Apache-2.0 (contenido) / `other` (metadatos HF) | Términos del autor de Z-Image | Términos del autor del ControlNet |
| Disponibilidad | Público en Hugging Face, 0 descargas y 0 likes en el momento de la consulta | Público (referenciado por nombre de fichero) | Público (referenciado por nombre de fichero) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros paquetes de workflows de ComfyUI) más allá de la observación de que este repositorio es específico de un episodio tutorial y no un modelo evaluable.

## Limitaciones y advertencias

- No es un modelo: no puede evaluarse con benchmarks, no tiene arquitectura propia ni pesos redistribuidos.
- Los grafos resuelven los pesos por nombre de fichero exacto; si los ficheros locales están renombrados o en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa según el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la model card recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la versión de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- La licencia declarada en Hugging Face es `other` y el contenido del repositorio se declara Apache-2.0, pero los modelos de terceros tienen sus propios términos que deben revisarse antes de uso comercial.
- El repositorio incluye un enlace de afiliado a la plataforma 88API; el autor declara que puede recibir comisión por registros.
- Idioma declarado únicamente inglés; los nombres de fichero de los grafos están en chino, lo que puede complicar el manejo en entornos con codificación limitada.
- No hay pipeline declarado en Hugging Face ni métricas de descargas/likes, lo que indica un repositorio de reciente creación y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-179-comfyui-workflows
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-179-comfyui-workflows
- Vídeo tutorial en Bilibili: https://www.bilibili.com/video/BV1qXZMBwEC7/
- Vídeo tutorial en YouTube: https://www.youtube.com/watch?v=wT9ob7rFONM
- Copia ejecutable en RunningHub (grafo 1): https://www.runninghub.ai/post/2072999145641910272?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (grafo 2): https://www.runninghub.ai/post/2072999241104269312?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (grafo 3): https://www.runninghub.ai/post/2072999241909575680?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/7f51e959b863
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
