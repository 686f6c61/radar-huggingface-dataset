# AI-KSK/ksk-video-225-comfyui-workflows

## Resumen

AI-KSK/ksk-video-225-comfyui-workflows es un repositorio de flujos de trabajo (workflows) para ComfyUI, no un modelo de IA en sentido estricto. Lo publica el usuario AI-KSK como parte de su serie "Episode 225" y contiene tres grafos JSON exportados que implementan generacion texto-a-imagen con un pase de hires por espacio latente (1,5x), imagen-a-imagen y ampliacion por mosaicos (tiled upscale). El objetivo declarado es comparar la ampliacion en espacio latente frente a la ampliacion en pixeles y situar en 4 megapixeles el punto dulce de resolucion.

Los grafos estan construidos sobre modelos de terceros: WAI-ANIMA (un merge basado en Anima Preview 3), Qwen-Image y la familia FLUX, ademas de un LoRA concreto (`Gundam_RX78_Flux.safetensors`) y un modelo de superresolucion (`RealESRGAN_x4plus_anime_6B.pth`). El repositorio no redistribuye pesos ni entrena modelos: aporta el cableado de nodos, los ajustes y el registro de lo que fallo. Su relevancia es practica para quien quiera reproducir un pipeline de generacion anime con ampliacion controlada en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de workflows; los grafos referencian modelos de terceros basados en difusion: WAI-ANIMA/Anima Preview 3, Qwen-Image y FLUX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en` segun metadatos) |
| Licencia | `other` en metadatos de Hugging Face; el contenido del repositorio (grafos y notas) se declara Apache-2.0, mientras que los modelos referenciados tienen sus propias condiciones |
| Formato de pesos | No aplica al repositorio (no contiene pesos). Los grafos referencian `.safetensors` y `.pth` de terceros |

## Arquitectura y entrenamiento

No hay arquitectura ni entrenamiento propio que describir: el repositorio contiene tres archivos JSON de ComfyUI con 55 nodos en total, analizados nodo a nodo por el autor. La composicion de nodos incluye `CLIPTextEncode` (x6), `ClownsharKSampler_Beta` (x4), `SaveImage` (x3), `UNETLoader` (x3), `VAELoader` (x3) y `CLIPLoader` (x3), ademas de un nodo de carga de LoRA que permite intercambiar adaptadores sin recablear el grafo.

Los grafos se apoyan en modelos de terceros que se resuelven por nombre exacto de archivo: `Gundam_RX78_Flux.safetensors`, `RealESRGAN_x4plus_anime_6B.pth`, `qwen_3_06b_base.safetensors`, `qwen_image_vae.safetensors` y `waiANIMA_v10（anima3）.safetensors`. La innovacion tecnica que propone el episodio es metodologica: aplicar un pase de hires de 1,5x en espacio latente en lugar de ampliar en pixeles, y trabajar en torno a 4 megapixeles como resolucion objetivo.

## Capacidades

- Generacion texto-a-imagen con pase de hires en espacio latente (1,5x) sobre WAI-ANIMA.
- Imagen-a-imagen (img2img) con los grafos proporcionados.
- Ampliacion por mosaicos (tiled upscale) mediante ComfyUI-TTP tile tools y RealESRGAN_x4plus_anime_6B.
- Carga de LoRA intercambiable sin recablear el grafo (un nodo de carga de LoRA).
- Salida en imagenes PNG.
- Entrada de una o varias imagenes fijas y prompts de texto.
- No dispone de tool calling, soporte de agentes, modo de razonamiento ni capacidades de audio o video, al no ser un modelo de lenguaje.

## Casos de uso

- Generacion de ilustraciones anime en produccion: el grafo texto-a-imagen con pase de hires latente de 1,5x permite obtener imagenes de mayor resolucion sin rehacer el muestreo completo, adecuado para ilustracion finalista.
- Restauracion y ampliacion de arte existente: el grafo de tiled upscale con RealESRGAN_x4plus_anime_6B sirve para escalar ilustraciones antiguas o de baja resolucion por mosaicos, evitando el consumo de VRAM de una ampliacion global.
- Iteracion sobre imagenes de referencia: el grafo de imagen-a-imagen permite partir de un boceto o captura y refinarlo con prompts, util en flujos de diseno conceptual.
- Reproduccion de experimentos: los grafos conservan los ajustes originales y las semillas, lo que permite auditar que configuracion produjo cada resultado y comparar latente frente a pixel.
- Integracion en pipelines de ComfyUI existentes: al ser JSON exportados con el layout original de nodos, se pueden importar y adaptar en instalaciones de ComfyUI con los nodos indicados (ComfyUI-TTP tile tools, ComfyUI-Easy-Use, rgthree-comfy).
- Formacion y documentacion tecnica: el repositorio incluye capturas reales de la ejecucion y tutoriales en video (Bilibili y YouTube), lo que lo hace util como material de referencia para explicar diferencias entre ampliacion latente y en pixeles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que no publica mediciones de tiempo de ejecucion porque dependen de GPU, resolucion, numero de pasos y ajustes de offload, y que cualquier cifra sin esos parametros seria enganosa.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los modelos de terceros referenciados (WAI-ANIMA/Anima Preview 3, Qwen-Image, FLUX) y de la resolucion objetivo (el episodio trabaja en torno a 4 megapixeles).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el grafo de tiled upscale esta pensado precisamente para reducir el pico de memoria frente a una ampliacion global.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-TTP tile tools, ComfyUI-Easy-Use y rgthree-comfy. Existe una copia ejecutable en RunningHub.
- Latencia y throughput: no disponibles; el autor no publica cifras de wall-clock.

## Comparativa con modelos similares

| Aspecto | AI-KSK/ksk-video-225-comfyui-workflows | Flujos ComfyUI estandar texto-a-imagen | Flujos ComfyUI con hires en pixeles |
|---|---|---|---|
| Tipo | Repositorio de workflows JSON | Workflows de la comunidad | Workflows de la comunidad |
| Modelos base | WAI-ANIMA (Anima Preview 3), Qwen-Image, FLUX | Variable | Variable |
| Estrategia de ampliacion | Hires 1,5x en espacio latente + tiled upscale | Sin pase de hires o hires en pixeles | Hires en pixeles |
| Resolucion objetivo declarada | ~4 megapixeles | No especificada | No especificada |
| Licencia del contenido | Apache-2.0 (grafos); `other` en metadatos HF | Variable | Variable |
| Pesos incluidos | No | No | No |

No se dispone de datos comparativos de rendimiento entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, arquitectura ni evaluacion propia; cualquier afirmacion sobre calidad depende de los modelos de terceros referenciados.
- Los grafos resuelven los pesos por nombre exacto de archivo; si los archivos se renombran o se colocan en otra subcarpeta, los loaders fallan, de forma silenciosa o ruidosa segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- La licencia de los metadatos de Hugging Face es `other`, mientras que el contenido del repositorio se declara Apache-2.0; los modelos de terceros tienen sus propias condiciones, que deben revisarse antes de uso comercial.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no forma parte del contenido tecnico.
- Idioma declarado: solo ingles en los metadatos; los nombres de archivo de los grafos estan en chino.
- Riesgo de alucinacion no aplica directamente al tratarse de un pipeline de difusion, pero si la fidelidad de las imagenes generadas a los prompts, que no se cuantifica en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-225-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1q7drB7Ecp/
- Tutorial en YouTube: https://www.youtube.com/watch?v=4MlEMZ1NdEw
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999084107276288?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/f2b25509534c
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-225-comfyui-workflows
- Civitai, texto-a-imagen con hires latente: https://civitai.com/models/3066069
- Civitai, tiled upscale: https://civitai.com/models/3066070
- Civitai, imagen-a-imagen: https://civitai.com/models/3066071
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
