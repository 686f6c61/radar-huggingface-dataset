# kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot

## Resumen

Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot es la variante cuantizada a W4A8 (pesos de 4 bits, activaciones de 8 bits) con rotacion de canales (ConvRot) del transformer de superresolucion de imagen Kandinsky-ImageSR-2.0-Flash, desarrollado por kandinskylab. Resuelve el problema de la ampliacion de imagenes (super-resolution, SR) con un modelo de difusion de tipo DiT que soporta factores de escala x1, x2 y x4 sobre una unica GPU. La cuantizacion W4A8 reduce la huella de pesos del transformer y, segun las mediciones del autor, rebaja la memoria pico de inferencia de 7,42 GiB (BF16) a 4,72 GiB en una H100 de 80 GB para una ampliacion de 256² a 1024², con un coste de latencia moderado (0,253 s frente a 0,204 s en BF16).

El modelo es relevante ahora porque permite ejecutar superresolucion de alta calidad en entornos con VRAM limitada, con integracion directa en ComfyUI y en el pipeline de `diffusers` mediante el paquete `kandinsky-image-sr`. Se publica bajo licencia MIT, lo que facilita su uso comercial, y forma parte de una familia mas amplia que incluye un modelo base de 4B, variantes GGUF Q8_0 e INT8 ConvRot, y un modelo de superresolucion de video (Kandinsky-6.0-VSR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con atencion de vecindad (neighborhood attention, NATTEN), cuantizado W4A8 ConvRot |
| Parametros totales | no disponible (el modelo base original de la familia es de 4B; el transformer Flash no declara recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no hay contexto textual) |
| Tipos de cuantizacion | W4A8 ConvRot (pesos 4 bits, activaciones 8 bits); variantes adicionales de la familia: BF16, GGUF Q8_0, INT8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen, sin condicionamiento textual) |
| Licencia | MIT (VAE FLUX.1-schnell bajo Apache 2.0; TAEF1 como descarga opcional separada) |
| Formato de pesos | safetensors (`Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot.safetensors`) |

## Arquitectura y entrenamiento

El transformer sigue una arquitectura de difusion basada en transformer (DiT) con atencion de vecindad, pensada para tareas de restauracion y ampliacion de imagen. La variante W4A8 ConvRot aplica cuantizacion de pesos a 4 bits y activaciones a 8 bits junto con una rotacion de canales (ConvRot) que busca mitigar el impacto de los valores atipicos en la cuantizacion de baja precision. El modelo soporta factores de escala x1, x2 y x4, y se usa junto con la configuracion y el VAE del paquete Flash BF16; el autor advierte explicitamente de no mezclar pesos del modelo de 4B con los de Flash.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de difusion de imagen). Como innovaciones tecnicas destacables, el autor menciona el uso de NATTEN para atencion de vecindad rapida (con una implementacion alternativa mas lenta en PyTorch puro si no se instala), un modo de previsualizacion opcional con el autoencoder TAEF1 (`use_taef1()`) que acelera la generacion a costa de detalle, y un parametro `creativity` en la llamada al pipeline. En ComfyUI, en CUDA 12, puede recurrirse a `--enable-triton-backend` para igualar los pixeles de la ejecucion W4A8 independiente.

## Capacidades

- Superresolucion de imagen con factores de escala x1, x2 y x4.
- Restauracion de detalle en imagenes de baja resolucion mediante un pipeline image-to-image.
- Modo de previsualizacion rapida con el autoencoder TAEF1 (menor detalle, mayor velocidad).
- Control de "creatividad" en la generacion (parametro `creativity`, por ejemplo valor 4 en los ejemplos del autor).
- Integracion con `diffusers` mediante `load_quantized_pipeline` y con ComfyUI mediante el nodo Kandinsky ImageSR 2.0.
- Ejecucion en un unico dispositivo CUDA con soporte BF16.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision por comprension ni audio; es un modelo exclusivamente de imagen.

## Casos de uso

- Ampliacion de fotografias para impresion o publicacion web: el modelo permite pasar de 256² a 1024² (x4) en 0,253 s en una H100, lo que lo hace adecuado para lotes de imagenes en pipelines de preprocesado editorial.
- Restauracion de material de archivo o escaneos de baja resolucion: con el factor x2 o x4 y el parametro `creativity` ajustable, se puede recuperar detalle sin exigir una GPU de gran VRAM gracias a la cuantizacion W4A8 (4,72 GiB pico en H100).
- Integracion en flujos de trabajo de ComfyUI: el grafo de ejemplo (`examples/Flash.json`) y el nodo de registry permiten incorporar la superresolucion como paso final de pipelines generativos existentes.
- Superresolucion previa a modelos de vision: ampliar imagenes de entrada antes de pasarlas a detectores o clasificadores que rinden mejor con mayor resolucion.
- Procesado en entornos con VRAM limitada: la reduccion de 7,42 GiB a 4,72 GiB frente a BF16 facilita desplegar el modelo en GPUs de gama media-alta con menos memoria disponible.
- Prototipado rapido con TAEF1: usar el autoencoder ligero para previsualizar resultados antes de lanzar la generacion final con el VAE FLUX completo.
- Ampliacion de fotogramas en pipelines de video: aunque existe un modelo especifico de video SR (Kandinsky-6.0-VSR), el modelo de imagen puede aplicarse fotograma a fotograma en flujos sencillos.

## Benchmarks y rendimiento

El autor publica mediciones de latencia y memoria para una ampliacion de 256² a 1024² en una H100 de 80 GB, con VAE FLUX, `creativity=4`, PyTorch 2.10 + CUDA 12.8 y mediana de tres ejecuciones en caliente sin E/S de ficheros:

| Metrica | W4A8 ConvRot | Flash BF16 |
|---|---|---|
| Latencia (256² -> 1024²) | 0,253 s | 0,204 s |
| Memoria pico PyTorch | 4,72 GiB | 7,42 GiB |

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS, FID) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,72 GiB de asignacion pico de PyTorch medidos en H100 para 256² -> 1024² con W4A8 ConvRot; el BF16 equivalente requiere 7,42 GiB. El tamano del repositorio es de 1,2 GB.
- GPU recomendadas: el autor valida en H100 80 GB; por la huella de memoria, deberia caber en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPUs de 8-12 GB para resoluciones moderadas, aunque no se aportan mediciones en esas tarjetas.
- Cabe en GPU consumer: si, segun la memoria pico medida (4,72 GiB), aunque no hay datos confirmados para resoluciones superiores a 1024².
- Opciones de despliegue: `diffusers` con el paquete `kandinsky-image-sr[convrot]` (instalacion desde Git), ComfyUI (nodo Kandinsky ImageSR 2.0, registry 0.2.0 o superior), y ejecucion en un unico dispositivo CUDA. No se mencionan vLLM, llama.cpp ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: 0,253 s por imagen 256² -> 1024² en H100 con W4A8 ConvRot; 0,204 s en BF16. Requiere NATTEN para atencion de vecindad rapida; sin el, se usa una implementacion PyTorch mas lenta. Mantener la compilacion del DiT desactivada y la atencion en modo nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot | no disponible (familia base 4B) | no aplica | MIT | Hugging Face, ComfyUI, diffusers | Cuantizado W4A8, 4,72 GiB pico, 0,253 s en H100 |
| Kandinsky-ImageSR-2.0-Flash (BF16) | no disponible | no aplica | MIT | Hugging Face | 7,42 GiB pico, 0,204 s en H100 |
| Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot | no disponible | no aplica | MIT | Hugging Face | Cuantizacion INT8, sin mediciones en la informacion disponible |
| Kandinsky-ImageSR-2.0-Flash-GGUF (Q8_0) | no disponible | no aplica | MIT | Hugging Face | Formato GGUF, sin mediciones en la informacion disponible |
| Kandinsky-ImageSR-2.0 (original 4B) | 4B | no aplica | MIT | Hugging Face | Modelo base de mayor tamano; no mezclar pesos con Flash |

No se dispone en la informacion proporcionada de comparativas con modelos de superresolucion de otros autores (por ejemplo, Real-ESRGAN o SwinIR).

## Limitaciones y advertencias

- No se pueden mezclar los pesos del modelo de 4B con los de Flash; hacerlo produce resultados incorrectos.
- La cuantizacion W4A8 reduce principalmente la memoria de pesos; la latencia depende de los kernels disponibles y en ComfyUI con CUDA 12 puede requerir `--enable-triton-backend` para igualar el rendimiento de la ejecucion independiente.
- El modo TAEF1 acelera las previsualizaciones pero reduce el detalle de la imagen generada.
- Sin NATTEN instalado, la atencion de vecindad cae a una implementacion PyTorch mas lenta.
- El modelo esta pensado para un unico dispositivo; no se documenta soporte multi-GPU ni de paralelismo.
- No hay datos publicados de sesgos, tasas de alucinacion visual ni evaluaciones de calidad objetivas (PSNR, SSIM, LPIPS) en la informacion disponible.
- La licencia MIT del modelo es permisiva para uso comercial, pero el VAE FLUX.1-schnell esta bajo Apache 2.0 y TAEF1 es una descarga opcional separada con su propia licencia; conviene revisar ambas antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La fecha de creacion indicada (2026-12-18) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos de la ficha de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot
- Paquete Flash BF16 (configuracion y VAE): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
- Modelo original 4B: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Codigo: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Nodo de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Modelo de superresolucion de video: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Mediciones de rendimiento: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/benchmark.json
- VAE FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- TAEF1: https://huggingface.co/madebyollin/taef1
- NATTEN: https://natten.org/
- Nodo en el registry de ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
