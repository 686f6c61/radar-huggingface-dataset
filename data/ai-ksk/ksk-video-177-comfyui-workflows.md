# AI-KSK/ksk-video-177-comfyui-workflows

## Resumen

AI-KSK/ksk-video-177-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados como episodio 177 de la serie tutorial de AI-KSK. Contiene tres grafos JSON que encadenan modelos de terceros para texto-a-imagen, imagen-a-imagen y ampliacion (upscale) por bloques con modelos del ecosistema Anima, Qwen-Image y FLUX. El repositorio no redistribuye pesos: solo aporta el cableado, los ajustes y la documentacion de ejecucion.

El objetivo practico es servir de plantilla reproducible para generar ilustracion anime, convertir imagenes existentes al estilo anime y ampliarlas por mosaicos. Los grafos se guardan tal como se ejecutaron, con 49 nodos en total (CLIPTextEncode x6, SaveImage x3, UNETLoader x3, CLIPLoader x3, VAELoader x3, KSampler x3), y se acompanan de 8 imagenes de portada que son fotogramas reales de la ejecucion.

Es relevante ahora porque el modelo Anima citado (2.000 millones de parametros, desarrollado junto con Comfy Org) se entrena sin datos sinteticos, un planteamiento que interesa a quienes evaluan la calidad y los sesgos de los generadores de imagen anime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (flujo de trabajo ComfyUI); los grafos invocan UNet difusion de terceros: Anima 2B, Qwen-Image, FLUX |
| Parametros totales | 2.000 millones en el modelo Anima referenciado; el flujo no incluye pesos |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos cargan safetensors sin cuantizar y `.pth` para el upscaler) |
| Idiomas soportados | Ingles (`en`) en los prompts documentados |
| Licencia | Contenidos del repositorio: Apache-2.0; los pesos de terceros tienen sus propios terminos |
| Formato de pesos | Grafos en JSON; pesos referenciados: `.safetensors` y `.pth` |

Modelos referenciados por nombre de fichero en los grafos:

| Modelo | Uso |
|---|---|
| `anima-preview.safetensors` | Modelo base anime 2B (UNet) |
| `qwen_image_vae.safetensors` | VAE de Qwen-Image |
| `qwen_3_06b_base.safetensors` | Codificador de texto base de Qwen3 |
| `Gundam_RX78_Flux.safetensors` | LoRA sobre FLUX (cargado por el nodo LoRA) |
| `4x_NMKD-Siax_200k.pth` | Upscaler 4x para la etapa de ampliacion |

Estructura de los grafos:

| Fichero | Nodos |
|---|---|
| `Anima分块放大.json` | 26 |
| `Anima图生图.json` | 13 |
| `Anima文生图.json` | 10 |

## Arquitectura y entrenamiento

Los grafos se construyen sobre dos familias de modelos de difusion: Qwen-Image (incluyendo Qwen-Image-Edit) y FLUX. El nodo LoRA (`Gundam_RX78_Flux.safetensors`) permite intercambiar adaptadores sin rehacer el grafo. El modelo Anima citado tiene 2.000 millones de parametros, fue desarrollado con Comfy Org y, segun la model card, se entreno con millones de imagenes anime y 800.000 obras de arte no anime sin datos sinteticos (ninguna imagen generada por IA en el conjunto de entrenamiento).

AI-KSK declara explicitamente que no entreno ninguno de estos modelos, no redistribuye sus pesos y no reclama autoria sobre ellos; su aportacion es el cableado de nodos, los ajustes de muestreo y el registro de los fallos encontrados. No se documentan pasos de RLHF, DPO ni un numero concreto de tokens de imagen en la informacion disponible.

## Capacidades

- Generacion texto-a-imagen (UTF: grafo `Anima文生图.json`).
- Conversion imagen-a-imagen hacia estilo anime (grafo `Anima图生图.json`).
- Ampliacion por bloques ("tiled upscale") con etapa dedicada de restauracion y el upscaler 4x NMKD-Siax.
- Carga de adaptadores LoRA en un nodo dedicado, intercambiable sin recablear el grafo.
- Edicion de imagen mediante la variante Qwen-Image-Edit, si el usuario dispone de esos pesos.
- Salida en PNG a traves de nodos `SaveImage` con nodos de vista previa intermedios.
- Prompts en ingles segun los ejemplos documentados.

## Casos de uso

- Ilustracion anime reproducible: apertura del grafo texto-a-imagen, fijacion de la semilla documentada y ejecucion de una sola pasada; sirve como referencia para comprobar calidad del modelo Anima 2B en personajes y escenas.
- Conversion de bocetos o fotos al estilo anime: el grafo imagen-a-imagen toma una imagen de entrada y aplica el estilo del modelo base; util para prototipos de arte conceptual.
- Ampliacion de ilustraciones para impresion: la cadena de mosaicos mas el upscaler 4x permite escalar 4x por pasada conservando detalle, con restauracion en una etapa aislada.
- Estudio comparativo de modelos generativos: al permitir cambiar el loader entre Anima, Qwen-Image y FLUX manteniendo el resto del grafo, resulta adecuado para comparar calidad y coherencia entre familias.
- Ensenanza de ComfyUI: los grafos tienen entre 10 y 26 nodos, un tamano manejable para tutoriales sobre carga de UNet/CLIP/VAE, muestreo y encadenado de etapas.
- Automatizacion en produccion de contenidos: los JSON se pueden cargar por API de ComfyUI y encolar desde un script, con reejecucion selectiva solo de la etapa que falle.
- Experimentacion con LoRA concretos: el nodo LoRA permite probar adaptadores sobre FLUX (por ejemplo, el LoRA Gundam RX-78 incluido) sin reescribir el grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se publican mediciones de tiempo real (wall-clock) porque la duracion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion; depende del modelo cargado (Anima 2B, Qwen-Image o FLUX) y de la resolucion.
- GPU recomendadas: no disponibles de forma explicita; el flujo asume una GPU con capacidad suficiente para modelos de difusion de 2B o superiores.
- Encaje en GPU de consumo: no confirmado en la informacion proporcionada.
- Despliegue: ComfyUI (compilacion reciente) como unica via documentada, con ejecucion remota opcional mediante las copias en RunningHub.
- Dependencias de nodos: ComfyUI-TTP tile tools, ComfyUI-Easy-Use y rgthree-comfy.
- Latencia y throughput: no disponibles; la model card advierte que cualquier cifra sin GPU, resolucion, pasos y offload no tiene sentido.

## Comparativa con modelos similares

| Criterio | AI-KSK episode 177 (workflows) | Anima 2B (modelo base) | Qwen-Image / FLUX (modelos base) |
|---|---|---|---|
| Tipo | Grafos ComfyUI | Modelo difusion texto-a-imagen | Modelos difusion texto-a-imagen/edicion |
| Parametros | No aplica | 2.000 millones | No disponible |
| Contexto | No aplica | No disponible | No disponible |
| Datos de entrenamiento | No aplica | Millones de imagenes anime y 800.000 obras no anime, sin datos sinteticos | No disponible |
| Licencia | Apache-2.0 para grafos; pesos de terceros aparte | No disponible en la informacion | No disponible en la informacion |
| Disponibilidad | Repositorio HF, espejo en ModelScope y copias en RunningHub | Referenciado por nombre de fichero | Referenciado por nombre de fichero |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de fichero exacto; si se renombran o se colocan en otro subdirectorio, los loaders fallan (de forma silenciosa o ruidosa segun el nodo). Es la causa mas comun de fallo documentada.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una compilacion puede fallar en otra sin cambiar el JSON.
- El repositorio no contiene pesos: sin descargar por separado Anima, Qwen-Image/FLUX, el VAE, el codificador de texto y el upscaler, los grafos no ejecutan nada.
- No hay benchmarks publicados; no se puede respaldar con numeros la calidad frente a otras alternativas.
- El modelo Anima es de estilismo anime, con el sesgo de dominio que eso implica para imagenes fuera de ese estilo.
- Los prompts documentados estan en ingles; no se garantiza el comportamiento en otros idiomas.
- La licencia `other` de los pesos de terceros no se detalla en la informacion: hay que revisar los terminos de cada modelo antes de uso comercial.
- Los ficheros de grafo estan parcialmente nombrados en chino; conviene verificar la codificacion al moverlos entre sistemas.
- Enlaces de afiliado y declaracion de comisiones por parte del autor en la seccion de la API 88API.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-177-comfyui-workflows
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-177-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1FscqzREni/
- Tutorial en YouTube: https://www.youtube.com/watch?v=J2A8JWDCUhk
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2072999248792428544?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2072999249316716544?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2072999249761312768?inviteCode=rh-v1111
- Paquete en Quark Drive: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
