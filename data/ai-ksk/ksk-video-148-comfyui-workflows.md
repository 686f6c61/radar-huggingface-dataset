# AI-KSK/ksk-video-148-comfyui-workflows

## Resumen

AI-KSK/ksk-video-148-comfyui-workflows es un repositorio de flujos de trabajo (workflows) para ComfyUI, no un modelo de IA en sentido estricto. Lo publica el creador de contenido AI-KSK (AIKSK) como archivo del episodio 148 de su serie de tutoriales, y contiene tres ficheros JSON de workflow verificados que orquestan modelos de terceros para edicion de imagen con control de iluminacion y reescalado de alta resolucion.

El repositorio no incluye pesos de modelos: es una capa de orquestacion que referencia el modelo de difusion Qwen-Image-Edit-2511, el codificador texto/vision Qwen2.5-VL-7B, el VAE de Qwen-Image, un LoRA de destilado Lightning de 4 pasos, un LoRA propio de AIKSK para relighting (luz y sombra) y el modelo SeedVR2-7B de ByteDance para superresolucion. Su relevancia es practica: ofrece pipelines reproducibles con hashes SHA-256 y dependencias de nodos documentadas para tareas de edicion fotorrealista y ampliacion a nivel megapixel.

Los workflows cubren tres escenarios: edicion de una sola imagen con anadido de luz y sombra (con variante anti-deriva), edicion multi-imagen con el mismo LoRA de relighting, y un pipeline de ampliacion extrema a resolucion megapixel usando SeedVR2 con tileado. El tamano del repositorio es de 0.0 GB, lo que confirma que solo contiene JSONs, portadas y documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI en JSON); los pipelines orquestan un UNet de difusion Qwen-Image-Edit-2511, un codificador Qwen2.5-VL-7B, un VAE Qwen-Image y un DiT SeedVR2-7B |
| Parametros totales | No disponible (depende de los modelos referenciados; el codificador es de 7B y SeedVR2 de 7B) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencia pesos bf16 (UNet Qwen-Image-Edit-2511), fp8_scaled (codificador Qwen2.5-VL-7B), bf16 (LoRA Lightning), GGUF Q4_K_M (SeedVR2-7B) y fp16 (VAE EMA de SeedVR2) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (repositorio); el LoRA de relighting de AIKSK tiene licencia propia que permite uso comercial y derivados |
| Formato de pesos | JSON (workflows); los pesos referenciados son safetensors y GGUF |
| Numero de workflows | 3 |
| Nodos por workflow | 27 (single image anti-drift), 27 (multi-image), 17 (megapixel upscale) |
| Tamano de los JSON | 40947, 42124 y 28867 bytes respectivamente |
| Verificacion de integridad | SHA-256 publicado para cada workflow |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo. Su contenido son grafos de nodos de ComfyUI que encadenan componentes de inferencia. El workflow de edicion single-image (anti-drift) y el multi-image comparten 27 nodos y combinan el UNet Qwen-Image-Edit-2511 con el codificador Qwen2.5-VL-7B y el VAE de Qwen-Image, aplicando el LoRA Lightning de 4 pasos de lightx2v para reducir el numero de pasos de muestreo, y el LoRA de relighting de AIKSK para enfatizar sombreado en ropa y superficies. Los nodos nativos empleados incluyen `TextEncodeQwenImageEditPlus`, `ReferenceLatent`, `FluxKontextMultiReferenceLatentMethod`, `FluxKontextImageScale`, `ModelSamplingAuraFlow`, `CFGNorm` y `VAEDecodeTiled`.

El workflow de ampliacion megapixel (17 nodos) usa SeedVR2-7B, un modelo DiT de ByteDance, en cuantizacion GGUF Q4_K_M junto con su VAE EMA en fp16, y combina el nodo `SeedVR2VideoUpscaler` con las herramientas de tileado de TTP Toolset (`TTP_Tile_image_size`, `TTP_Image_Tile_Batch`, `TTP_Image_Assy`) para procesar imagenes por teselas y recomponerlas. La innovacion tecnica aqui es la orquestacion: destilado de pocos pasos, tileado para resoluciones altas y referencia latente para preservar consistencia en edicion multi-imagen.

## Capacidades

- Edicion de imagen guiada por texto con preservacion de identidad y estructura mediante referencia latente.
- Control de iluminacion y sombreado (relighting) sobre imagenes existentes mediante LoRA dedicado.
- Variante anti-deriva para edicion de una sola imagen, orientada a minimizar desplazamientos no deseados del contenido.
- Edicion multi-imagen, con capacidad de componer varias referencias en una escena (por ejemplo, dos personas en un entorno de cafeteria).
- Ampliacion de imagen a resolucion megapixel con SeedVR2 y procesamiento por teselas.
- Muestreo acelerado en 4 pasos gracias al LoRA Lightning.
- Integracion con nodos nativos de ComfyUI y nodos de terceros (rgthree, ComfyUI_essentials, TTP Toolset, SeedVR2 VideoUpscaler).
- No incluye capacidades de texto generativo, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Relighting de producto para ecommerce: aplicar el workflow single-image anti-drift para recolocar la iluminacion de fotos de catalogo (por ejemplo, comparar una taza con su reflejo bajo luz desde arriba a la izquierda) sin alterar la geometria del objeto.
- Composicion publicitaria multi-imagen: usar el workflow multi-image para insertar dos sujetos en una escena de cafeteria y aplicar sombreado coherente en ropa y mesa, reduciendo el trabajo manual de retoque.
- Restauracion y ampliacion de material grafico: emplear el pipeline megapixel con SeedVR2 y tileado para escalar imagenes de baja resolucion a nivel megapixel manteniendo detalle.
- Generacion de variantes de iluminacion para previsualizacion de arte conceptual: iterar rapidamente sobre direcciones de luz en un mismo encuadre con el LoRA de relighting y el muestreo de 4 pasos.
- Preparacion de assets para impresion o gran formato: ampliar recortes con el workflow de upscale por teselas para obtener resoluciones aptas para impresion.
- Prototipado de pipelines de edicion en ComfyUI: reutilizar los JSON verificados con SHA-256 como base reproducible para construir flujos propios de edicion y superresolucion.
- Docencia y divulgacion tecnica: usar los workflows del episodio 148 como material de acompanamiento de los tutoriales en Bilibili y YouTube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el pipeline de edicion carga un UNet Qwen-Image-Edit-2511 en bf16, un codificador Qwen2.5-VL-7B en fp8_scaled y un VAE Qwen-Image; el pipeline de upscale carga SeedVR2-7B en GGUF Q4_K_M y su VAE EMA fp16. La VRAM real depende de la resolucion y del tileado.
- GPU recomendadas: no disponibles en la informacion. Por el perfil de los componentes (UNet de difusion, codificador de 7B, DiT de 7B) se requiere una GPU con VRAM generosa; no se confirma compatibilidad con GPU de consumo.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: ComfyUI con nodos nativos (`comfy-core`), `numz/ComfyUI-SeedVR2_VideoUpscaler`, `TTPlanetPig/Comfyui_TTP_Toolset`, `rgthree/rgthree-comfy` y `cubiq/ComfyUI_essentials`. Tambien hay entradas publicadas en RunningHub para ejecucion en la nube.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | AI-KSK ksk-video-148-comfyui-workflows | Qwen-Image-Edit-2511 (modelo base) | SeedVR2-7B (modelo base) |
|---|---|---|---|
| Tipo | Repositorio de workflows ComfyUI | Modelo de difusion para edicion de imagen | Modelo DiT de superresolucion |
| Parametros | No aplica | No disponible en la informacion | 7B |
| Contexto | No disponible | No disponible | No disponible |
| Funcion | Orquestacion de edicion y upscale | Edicion de imagen guiada por texto | Ampliacion de imagen |
| Licencia | Apache-2.0 (repo) | Apache-2.0 | Apache-2.0 |
| Disponibilidad | Hugging Face, Civitai, RunningHub | Hugging Face (Qwen y Comfy-Org) | Hugging Face (ByteDance-Seed y mirrors) |

## Limitaciones y advertencias

- No es un modelo de IA: es una coleccion de workflows JSON; no puede usarse para inferencia por si solo sin descargar los pesos de los modelos referenciados.
- Depende de nodos de terceros que pueden cambiar de API o dejar de mantenerse (SeedVR2 VideoUpscaler, TTP Toolset, rgthree, ComfyUI_essentials).
- Los enlaces a RunningHub incluyen codigo de referido del autor; el autor declara que puede recibir un beneficio.
- El LoRA de relighting de AIKSK no es Apache-2.0: tiene licencia propia que permite uso comercial y derivados, pero conviene revisar sus terminos antes de produccion.
- Riesgo de deriva en edicion: el propio autor incluye una variante anti-drift, lo que sugiere que la edicion puede desplazar contenido no deseado en otros ajustes.
- No se documentan sesgos, idiomas soportados ni limites de contexto; al ser workflows, estas limitaciones heredan de los modelos subyacentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La fecha de creacion y actualizacion indicadas (2026) no son verificables en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-148-comfyui-workflows
- Video original en Bilibili: https://www.bilibili.com/video/BV1DgvWBiEMG/
- Video original en YouTube: https://youtu.be/K33Vs_x7Tuo
- Articulo en DEV.to: https://dev.to/ai-ksk/light-and-shadow-lora-for-qwen-image-edit-2511-what-relight-means-here-3ooo
- Qwen-Image-Edit-2511 (Qwen): https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Qwen-Image-Edit ComfyUI (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI
- Qwen-Image ComfyUI (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI
- LoRA Lightning de 4 pasos (lightx2v): https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- LoRA de relighting en Civitai: https://civitai.com/models/2269735?modelVersionId=2554813
- SeedVR2-7B (ByteDance-Seed): https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- SeedVR2 ComfyUI (numz): https://huggingface.co/numz/SeedVR2_comfyUI
- SeedVR2 GGUF (cmeka): https://huggingface.co/cmeka/SeedVR2-GGUF
- SeedVR2 ComfyUI (AInVFX): https://huggingface.co/AInVFX/SeedVR2_comfyUI
- Repositorio SeedVR2 VideoUpscaler: https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler
- Repositorio TTP Toolset: https://github.com/TTPlanetPig/Comfyui_TTP_Toolset
- Repositorio rgthree-comfy: https://github.com/rgthree/rgthree-comfy
- Repositorio ComfyUI_essentials: https://github.com/cubiq/ComfyUI_essentials
- Workflows en Civitai: https://civitai.com/models/2291406?modelVersionId=2578555 , https://civitai.com/models/2291445?modelVersionId=2578601 , https://civitai.com/models/2291469?modelVersionId=2578628
- Entradas en RunningHub: https://www.runninghub.ai/post/2005600933931352066/ , https://www.runninghub.ai/post/2005600974947450882/ , https://www.runninghub.ai/post/2005617652724891650/
