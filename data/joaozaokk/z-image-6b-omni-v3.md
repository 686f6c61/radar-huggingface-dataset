# JoaoZaokk/Z-Image-6B-Omni-v3

## Resumen

Z-Image-6B-Omni-v3 es un fine-tune del modelo de difusion Z-Image de Tongyi-MAI (Alibaba), desarrollado por el usuario JoaoZaokk, que unifica once tareas de imagen en un unico modelo de 6,15 mil millones de parametros en formato BF16 completo (12,31 GB en safetensors). Emplea la arquitectura S3-DiT (single-stream DiT) nativa de Z-Image con condicionamiento omni de 0, 1 o 2 imagenes, sin necesidad de apilar LoRA ni adaptadores externos.

El modelo cubre generacion texto-a-imagen a 2K nativo (2048x1152), superresolucion hasta 8K por mosaicos, edicion global y por mascara, mejora y restauracion de imagen, estimacion de profundidad, segmentacion, deteccion de bordes y normales, entre otras tareas. Su relevancia practica radica en que todo el flujo cabe en una unica GPU de consumo de 24 GB (RTX 3090) con un pico de VRAM medido de aproximadamente 17,1 GB para generacion nativa a 2048x1152, y es compatible de forma nativa con ComfyUI sin conversion de pesos.

La licencia es Apache 2.0, lo que permite uso comercial, y el autor publica metricas de evaluacion sobre escenas no vistas (0 % de solapamiento con el conjunto de entrenamiento) junto con limitaciones conocidas explicitas, como la sensibilidad al CFG en la tarea de upscale y artefactos en la eliminacion de objetos por mascara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | S3-DiT (single-stream Diffusion Transformer) con condicionamiento omni de 0/1/2 imagenes |
| Parametros totales | 6,15 mil millones (6.15B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | BF16 completo (full-bf16); el autor no publica variantes cuantizadas oficiales |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12,31 GB); compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

El modelo se basa en `ZImageTransformer2DModel` de Z-Image, un transformer de difusion de flujo unico (single-stream) que procesa conjuntamente tokens de texto e imagen. La innovacion clave es el condicionamiento omni nativo de 0, 1 o 2 imagenes, que permite al mismo backbone resolver tareas texto-a-imagen (0 imagenes de entrada), edicion o profundidad (1 imagen) y edicion por mascara o comparativa (2 imagenes) sin cambiar de arquitectura ni cargar adaptadores adicionales.

El fine-tune se realizo sobre 42 escenas de entrenamiento y se evaluo sobre 9 escenas completamente no vistas (97 pares de test, 0 % de solapamiento). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que los pesos mapean 521 de 521 claves Diffusers S3-DiT de forma nativa en ComfyUI mediante `comfy.utils.z_image_to_diffusers` (modo `lumina2` / `z_image_modulation=True`), lo que confirma compatibilidad directa con el ecosistema diffusers sin conversion manual.

## Capacidades

- Generacion texto-a-imagen a resolucion nativa 2K (2048x1152).
- Superresolucion y upscale por mosaicos hasta 8K (tareas `upscale` y `upscale_8k`).
- Edicion global de imagen guiada por prompt de texto (`edit`).
- Edicion por region enmascarada con dos imagenes de entrada (`edit_region_mask`).
- Mejora y restauracion de imagen (`enhance`), con mejoras medidas de PSNR de 8,88 a 19,30 dB y LPIPS de 0,728 a 0,299 sobre escenas no vistas.
- Estimacion de profundidad monocula (`depth`), con mejora de delta1 de 0,310 a 0,464.
- Segmentacion semantica (`segmentation`), con boundary F1 de 0,388 a 0,429.
- Deteccion de bordes (`edges`) y estimacion de normales (`normals`).
- Edicion de tipo "bring forward" y eliminacion de objetos (esta ultima con limitaciones conocidas).
- Compatibilidad nativa con ComfyUI y con la libreria diffusers.
- No se documenta soporte de tool calling, agentes ni capacidades de audio o thinking mode, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Generacion de imagenes publicitarias a 2K: el modelo produce imagenes de 2048x1152 en una sola pasada con 28 pasos y CFG 3,5 en una RTX 3090, adecuado para catalogos y banners sin depender de servicios en la nube.
- Superresolucion de archivo fotografico a 8K: la tarea `upscale_8k` con CFG 1,0 permite ampliar imagenes de 1K a 4K o de 2K a 8K por mosaicos manteniendo detalle pixelado, util para impresion o archivo patrimonial.
- Restauracion de fotografia antigua o borrosa: la tarea `enhance` mejora PSNR de 8,88 a 19,30 dB y reduce LPIPS de 0,728 a 0,299 sobre escenas no vistas, lo que la hace viable para digitalizacion y limpieza de fondos documentales.
- Edicion de producto por region: con `edit_region_mask` y dos imagenes de entrada se puede sustituir un objeto o fondo manteniendo el resto de la escena intacto, util en comercio electronico y diseno grafico.
- Generacion de mapas de profundidad para pipelines 3D: la tarea `depth` produce mapas monoculares con delta1 de 0,464, aprovechables como entrada para reconstruccion 3D, control de video o composicion VFX.
- Segmentacion y extraccion de mascaras: la tarea `segmentation` con boundary F1 de 0,429 sirve para preetiquetado en flujos de anotacion o para recorte automatico en herramientas de diseno.
- Integracion en ComfyUI para flujos creativos: al cargarse de forma nativa con 521 de 521 claves mapeadas, el modelo se puede insertar en grafos de nodos existentes con el text encoder `qwen_3_4b` (tipo `lumina2`) y el VAE de 16 canales de Z-Image/FLUX.
- Edicion atmosferica guiada por prompt: la tarea `edit` permite transformar una fotografia a una atmosfera concreta (por ejemplo, neon ciberpunk nocturno) conservando el encuadre original.

## Benchmarks y rendimiento

Metricas medidas por el autor sobre 9 escenas no vistas (97 pares de test, 0 % de solapamiento con las 42 escenas de entrenamiento), en una A100-SXM4-80GB:

| Tarea | Base PSNR / SSIM / LPIPS | Omni v3 PSNR / SSIM / LPIPS | Notas |
|---|---:|---:|---|
| enhance | 8,88 / 0,156 / 0,728 | 19,30 / 0,592 / 0,299 | edge_corr 0,087 -> 0,724 |
| edit | 9,46 / 0,267 / 0,722 | 15,51 / 0,607 / 0,402 | edge_corr 0,188 -> 0,545 |
| depth | 7,46 / 0,248 / 0,816 | 9,88 / 0,502 / 0,660 | depth_delta1 0,310 -> 0,464 |
| edit_region_mask | 9,02 / 0,216 / 0,754 | 9,62 / 0,457 / 0,486 | edge_corr 0,168 -> 0,424 |
| segmentation | 5,77 / 0,161 / 0,864 | 5,54 / 0,298 / 0,782 | boundary_f1 0,388 -> 0,429 |
| edges | 4,66 / 0,019 / 0,753 | 3,29 / 0,074 / 0,619 | edge_f1 0,643 -> 0,669 |
| upscale (cfg=3,5) | 9,93 / 0,217 / 0,742 | 8,61 / 0,203 / 0,792 | Usar cfg=1,0 segun el autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores son de reconstruccion de imagen (PSNR, SSIM, LPIPS) y de tareas visuales especificas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,1 GB de pico en generacion nativa a 2048x1152 con BF16 completo, segun el autor.
- GPU recomendadas: RTX 3090 (24 GB) verificada por el autor; A100-SXM4-80GB usada para la evaluacion. Cualquier GPU con 24 GB o mas de VRAM en BF16 es adecuada.
- Cabe en GPU de consumo: si, en RTX 3090 y modelos con 24 GB o mas (RTX 4090, RTX 5090). En GPUs de 16 GB no cabe en BF16 completo sin cuantizacion adicional, que el autor no publica.
- Opciones de despliegue: diffusers con el script CLI `infer_zimage_omni.py`; ComfyUI con carga nativa del safetensors (`UNETLoader`), text encoder `qwen_3_4b.safetensors` tipo `lumina2` y VAE de 16 canales de Z-Image/FLUX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles de forma explicita; el autor indica 28 pasos y CFG 3,5 para generacion y edicion, y 20 pasos con CFG 1,0 para upscale 8K, pero no publica tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-6B-Omni-v3 | 6,15B (BF16) | 2K nativo, 8K por mosaicos | 11 tareas de imagen | Apache 2.0 | Hugging Face, ComfyUI nativo |
| Tongyi-MAI/Z-Image (base) | No disponible en la informacion | No disponible | Texto-a-imagen | No disponible en la informacion | Hugging Face |
| FLUX.1 (referencia de VAE 16 canales) | No disponible en la informacion | No disponible | Texto-a-imagen y edicion | No disponible en la informacion | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria; el unico punto de comparacion directo son las metricas base frente a Omni v3 de la tabla de benchmarks.

## Limitaciones y advertencias

- Sensibilidad al CFG en upscale: el autor advierte que `upscale` y `upscale_8k` deben ejecutarse siempre con `--cfg 1.0`; con CFG 3,5 se sobreamplifica el contraste y aparecen alucinaciones.
- Eliminacion de objetos por mascara: en la version v3, la tarea `edit_remove` puede pintar parches blancos dentro de la region borrada (LPIPS 0,954); el autor anuncia una v3.1 entrenada con pares reales de eliminacion interactiva.
- Alucinacion en tareas generativas: como todo modelo de difusion, la generacion y edicion pueden introducir detalles no presentes en la imagen original; las metricas de reconstruccion (PSNR/SSIM/LPIPS) no garantizan fidelidad semantica.
- Evaluacion limitada: las metricas provienen de 9 escenas no vistas y 97 pares de test, un conjunto pequeno que puede no representar dominios muy distintos a los de entrenamiento.
- Idiomas: no se documenta el soporte multilingue de los prompts de texto; no hay informacion sobre el text encoder mas alla de la referencia a `qwen_3_4b`.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Z-Image de Tongyi-MAI debe verificarse por separado si se redistribuye.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 15 de diciembre de 2026; se recomienda validar la reproducibilidad de los pesos antes de usarlo en produccion.
- No se publican variantes cuantizadas oficiales; el despliegue en GPUs de menos de 24 GB requerira cuantizacion propia no validada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoaoZaokk/Z-Image-6B-Omni-v3
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- Script de inferencia CLI: `infer_zimage_omni.py` (descargable desde el repositorio del modelo)
- Galeria de ejemplos y rejillas de comparacion: carpeta `examples/` y `examples/grids/` del repositorio
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos fuera del repositorio de Hugging Face.
