# kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot

## Resumen

Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot es una version cuantizada a INT8 del transformer de superresolucion de imagenes Kandinsky-ImageSR-2.0-Flash, desarrollado por kandinskylab. El modelo realiza tareas de image-to-image orientadas a reescalado de imagenes con factores de x1, x2 y x4, y se distribuye como un unico fichero safetensors cuantizado mediante la tecnica ConvRot.

La version Flash es una variante reducida de 2B parametros del modelo original de 4B, pensada para inferencia mas rapida y con menor huella de memoria. Esta variante INT8 reduce principalmente el peso en memoria de los pesos, manteniendo la configuracion y el VAE del bundle BF16 de referencia. El repositorio ocupa 2.1 GB y esta publicado bajo licencia MIT.

Su relevancia actual radica en que permite ejecutar superresolucion de alta calidad en hardware mas modesto que el modelo BF16 completo, con integracion directa en ComfyUI y en el ecosistema diffusers, y con un pipeline de carga especifico para pesos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para superresolucion (DiT) con atencion de vecindad (NATTEN) |
| Parametros totales | 2B (variante Flash; el modelo original tiene 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ConvRot), W4A8 ConvRot, GGUF Q8_0, BF16 |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformer cuantizado INT8) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) especializado en superresolucion de imagenes, con soporte de factores de reescalado x1, x2 y x4. La arquitectura emplea atencion de vecindad (neighborhood attention) implementada mediante NATTEN para acelerar la atencion local; sin NATTEN, el runtime recurre a una implementacion mas lenta en PyTorch. La variante Flash utiliza un unico dispositivo y recomienda mantener la compilacion del DiT desactivada y la atencion en modo nativo.

La cuantizacion INT8 ConvRot actua sobre los pesos del transformer y reduce principalmente el consumo de memoria de pesos; la latencia depende de los kernels disponibles. El modelo se apoya en el VAE de FLUX.1-schnell (licencia Apache 2.0) y ofrece un modo de previsualizacion opcional con el autoencoder TAEF1, que sacrifica detalle a cambio de velocidad. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Superresolucion de imagenes con factores de x1, x2 y x4 mediante pipeline image-to-image.
- Generacion de imagenes de alta resolucion a partir de entradas de baja resolucion (por ejemplo, 256² a 1024²).
- Control de creatividad mediante el parametro `creativity` (valor de ejemplo: 4).
- Modo de previsualizacion rapida con el autoencoder TAEF1 (menor detalle).
- Integracion con diffusers mediante `load_quantized_pipeline`.
- Integracion con ComfyUI a traves del nodo Kandinsky ImageSR 2.0 (Git o Registry 0.2.0 o posterior).
- Soporte de pesos cuantizados INT8 ConvRot, W4A8 ConvRot y GGUF Q8_0.
- No se documentan capacidades de texto, codigo, tool calling, agentes ni multilingues, al tratarse de un modelo de imagen.

## Casos de uso

- Restauracion y ampliacion de fotografias: el modelo permite reescalar imagenes de 256² a 1024² con un factor x4, adecuado para recuperar detalle en archivos de baja resolucion antes de impresion o publicacion.
- Mejora de assets en pipelines de diseno grafico: integrado en ComfyUI mediante el nodo Kandinsky ImageSR 2.0, permite incorporar superresolucion como paso dentro de grafos de generacion de imagen existentes.
- Previsualizacion rapida en produccion: con el modo TAEF1 se obtienen resultados mas rapidos a costa de detalle, util para iterar sobre composiciones antes de ejecutar la pasada final con el VAE completo.
- Procesado por lotes en servidores con GPU de gama media: al cuantizar a INT8 se reduce la memoria de pesos, lo que facilita desplegar el modelo en entornos donde el BF16 completo no cabe con holgura.
- Ampliacion de miniaturas y previews en plataformas web: el factor x2 o x4 permite generar versiones de mayor resolucion a partir de originales pequenos de forma automatizada.
- Integracion en flujos de video: el ecosistema incluye un modelo hermano de superresolucion de video (Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers), lo que permite combinar imagen y video en pipelines de restauracion.
- Evaluacion comparativa de cuantizaciones: el repositorio publica mediciones frente a BF16, util para decidir el compromiso entre latencia y memoria en un despliegue concreto.

## Benchmarks y rendimiento

Se han publicado mediciones de rendimiento para la tarea 256² a 1024² en una H100 80 GB, con FLUX VAE, Creativity 4, PyTorch 2.10 + CUDA 12.8 y mediana de tres ejecuciones en caliente sin E/S de ficheros:

| Modelo | Tiempo | Memoria pico PyTorch |
|---|---|---|
| INT8 ConvRot (esta variante) | 0.402 s | 5.52 GiB |
| Flash BF16 | 0.204 s | 7.42 GiB |

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 2.1 GB; la medicion publicada reporta 5.52 GiB de asignacion pico de PyTorch en H100 80 GB para 256² a 1024² con INT8 ConvRot.
- GPU recomendadas: H100 80 GB es la referencia medida; por el consumo de memoria, el modelo deberia caber en GPUs consumer de gama alta con suficiente VRAM, aunque no se documentan mediciones en RTX 4090 u otras.
- Cabe en GPU consumer: no se especifica; la huella de 5.52 GiB en pico sugiere compatibilidad con GPUs de 8 GB o mas, pero no hay datos confirmados.
- Opciones de despliegue: diffusers con el paquete `kandinsky-image-sr[convrot]`, ComfyUI mediante el nodo Kandinsky ImageSR 2.0, y carga directa de safetensors con `load_quantized_pipeline`.
- Requisitos de software: PyTorch con CUDA y soporte BF16; NATTEN recomendado para atencion de vecindad rapida; mantener compilacion del DiT desactivada y atencion nativa; un solo dispositivo.
- Latencia y throughput: 0.402 s por imagen en H100 80 GB (256² a 1024², INT8 ConvRot).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Tiempo (H100, 256²→1024²) | Memoria pico |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot | 2B | INT8 ConvRot safetensors | MIT | 0.402 s | 5.52 GiB |
| Kandinsky-ImageSR-2.0-Flash (BF16) | 2B | BF16 safetensors | MIT | 0.204 s | 7.42 GiB |
| Kandinsky-ImageSR-2.0 (original) | 4B | no disponible | MIT | no disponible | no disponible |
| Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot | 2B | W4A8 ConvRot | MIT | no disponible | no disponible |
| Kandinsky-ImageSR-2.0-Flash-GGUF | 2B | GGUF Q8_0 | MIT | no disponible | no disponible |

No se dispone de datos de otros modelos de superresolucion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 reduce memoria de pesos pero no garantiza menor latencia; el rendimiento depende de los kernels disponibles. En la medicion publicada, INT8 ConvRot fue mas lento que BF16 (0.402 s frente a 0.204 s).
- No se deben mezclar pesos del modelo de 4B con los de Flash.
- El modelo requiere el bundle BF16 de Flash para la configuracion y el VAE; este repositorio solo contiene el transformer cuantizado.
- Sin NATTEN instalado, la atencion de vecindad cae a una implementacion PyTorch mas lenta.
- El modo TAEF1 reduce el detalle de la salida a cambio de velocidad.
- La licencia MIT cubre el modelo; el VAE de FLUX.1-schnell tiene licencia Apache 2.0 y TAEF1 es una descarga separada con su propia licencia.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma, al ser un modelo de imagen.
- No hay datos publicados de calidad perceptual (PSNR, SSIM, LPIPS) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
- Bundle BF16 de Flash: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Version GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF
- Version W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot
- Modelo original de 4B: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Codigo: https://github.com/kandinskylab/kandinsky-image-sr
- Demo (Space): https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Integracion ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Modelo de superresolucion de video: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Video de Flash 2B: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/flash.mp4
- Resultados de benchmark: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/benchmark.json
- VAE FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- TAEF1: https://huggingface.co/madebyollin/taef1
- NATTEN: https://natten.org/
- Nodo ComfyUI (Registry): https://registry.comfy.org/nodes/kandinsky-imagesr
