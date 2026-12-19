# kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot

## Resumen

Kandinsky-ImageSR-2.0-W4A8-ConvRot es una version cuantizada en 4 bits del transformer de superresolucion de imagenes Kandinsky ImageSR 2.0, desarrollado por kandinskylab. El modelo restaura imagenes a su resolucion de entrada (x1) y permite reescalados x2 y x4 con ocho niveles de "Creativity" (0-8), funcionando como un pipeline de image-to-image dentro del ecosistema diffusers.

La variante W4A8 aplica pesos ConvRot de 4 bits en las proyecciones de atencion y feed-forward, junto con activaciones INT8 dinamicas en los backends acelerados de Comfy Kitchen. El archivo de pesos Safetensors ocupa 2,28 GB (2,13 GiB), lo que reduce de forma notable los requisitos de VRAM frente al modelo BF16 original (unos 5,7 GiB de pico frente a 11 GiB en H100 a x1).

Su relevancia actual radica en que permite ejecutar un modelo de superresolucion de alta calidad en GPUs de consumo con memoria limitada, manteniendo las tablas de modulacion originales, el condicionamiento sin texto y el VAE BF16 de FLUX.1-schnell. El transformer y el pipeline son MIT, mientras que el VAE cargado por separado es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para superresolucion (base Kandinsky ImageSR 2.0) |
| Parametros totales | No disponible (pesos cuantizados de 2,28 GB / 2,13 GiB; el modelo base se describe como 4B BF16) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | W4A8 ConvRot (pesos 4 bits, activaciones INT8 dinamicas) |
| Idiomas soportados | No disponible |
| Licencia | MIT (transformer y pipeline); VAE FLUX.1-schnell Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del transformer de Kandinsky ImageSR 2.0, un modelo de difusion orientado a superresolucion de imagenes que opera como pipeline image-to-image. Las proyecciones de atencion y feed-forward emplean pesos ConvRot de 4 bits con activaciones INT8 dinamicas en los backends acelerados de Comfy Kitchen. El release conserva las tablas de modulacion precalculadas (baked modulation tables), el condicionamiento sin texto (zero-text conditioning) y el VAE BF16 de FLUX.1-schnell.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que el modelo es una cuantizacion del original y la model card no detalla el proceso de entrenamiento. La innovacion tecnica destacable es el esquema de cuantizacion ConvRot W4A8, que reduce el pico de VRAM aproximadamente a la mitad (5,71-5,96 GiB frente a 10,97-11,22 GiB en BF16) con un coste de latencia moderado.

## Capacidades

- Superresolucion de imagenes con factores x1 (restauracion a resolucion de entrada), x2 y x4.
- Control de "Creativity" con ocho niveles (0-8) para ajustar el grado de generacion de detalle.
- Procesamiento por tiles con solapamiento del 25% para imagenes de gran tamano.
- Integracion con diffusers mediante `load_quantized_pipeline` y con ComfyUI mediante el nodo Kandinsky ImageSR.
- Backend acelerado Triton ConvRot para la ejecucion W4A8.
- Opcion `--taef1` en el runtime nativo para previsualizaciones mas rapidas a costa de detalle.
- No dispone de capacidades de texto, codigo, tool calling, agentes ni vision semantica; es exclusivamente un modelo de imagen.

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo puede llevar una imagen a su resolucion original (x1) o ampliarla x2/x4, ajustando el nivel de Creativity para controlar cuanto detalle nuevo se introduce.
- Ampliacion de imagenes para impresion: con x4 sobre una entrada de 1024x1024 se obtienen salidas de 4096x4096, adecuadas para impresion de gran formato con el procesamiento por tiles.
- Mejora de material grafico en produccion editorial o web: permite reescalar imagenes de stock o capturas de baja calidad antes de publicarlas, con un coste de VRAM reducido gracias a la cuantizacion W4A8.
- Integracion en flujos de ComfyUI: el nodo Kandinsky ImageSR y el workflow W4A8 permiten incorporar la superresolucion como paso final de pipelines generativos existentes.
- Procesado por lotes en GPUs de consumo: el pico de VRAM de unos 5,7-6 GiB a 1024x1024 permite ejecutar el modelo en tarjetas de gama media-alta sin recurrir a hardware de datacenter.
- Generacion de assets para videojuegos o entornos 3D: ampliacion de texturas y sprites con control de detalle mediante los niveles de Creativity.
- Prototipado e investigacion en superresolucion: la licencia MIT y la disponibilidad de variantes BF16, INT8 y GGUF facilitan la comparacion de esquemas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS, etc.) en la informacion disponible. La model card incluye unicamente mediciones de latencia y memoria en H100 80 GB HBM3, PyTorch 2.10.0+cu128, Comfy Kitchen 0.2.42, atencion nativa de PyTorch, backend Triton ConvRot para W4A8, entrada de 1024x1024, Creativity 4 y solapamiento de tiles del 25% (mediana de tres ejecuciones tras warm-up, sin exportacion ni carga de modelo):

| Escala | BF16 | W4A8 ConvRot | BF16 pico asignado | W4A8 pico asignado |
|---|---:|---:|---:|---:|
| x1 | 0.34 s | 0.44 s | 10.97 GiB | 5.71 GiB |
| x2 | 2.91 s | 3.78 s | 11.04 GiB | 5.77 GiB |
| x4 | 8.13 s | 10.52 s | 11.22 GiB | 5.96 GiB |

En la ejecucion W4A8 a x4, el asignador de PyTorch reservo 7,06 GiB. El modelo BF16 original, con la ruta acelerada, pasa de 7,98 s a 6,02 s en 1024² -> 4096² en H100 80 GB (Creativity 4, mediana de tres ejecuciones). Estos tiempos son de referencia BF16; los modelos cuantizados tienen un rendimiento distinto.

## Requisitos de hardware

- VRAM estimada para inferencia (W4A8 ConvRot, 1024x1024): pico asignado de 5,71 GiB (x1), 5,77 GiB (x2) y 5,96 GiB (x4); reserva del asignador de 7,06 GiB a x4.
- VRAM estimada para la variante BF16: pico asignado de 10,97-11,22 GiB segun escala.
- GPU recomendadas: H100 80 GB para los tiempos de referencia publicados; GPUs con al menos 8 GB de VRAM para W4A8 y 12-16 GB para BF16.
- Cabe en GPUs de consumo: si, la variante W4A8 esta disenada para ello, aunque los resultados dependen del backend, el tamano de salida y la VRAM disponible.
- Opciones de despliegue: runtime nativo `kandinsky-image-sr` con extra `convrot`, ComfyUI (nodo Kandinsky ImageSR), diffusers mediante `load_quantized_pipeline`. Existen variantes GGUF Q8_0 e INT8 ConvRot del modelo base.
- Latencia y throughput: en H100, 0,44 s (x1), 3,78 s (x2) y 10,52 s (x4) para W4A8; 0,34 s, 2,91 s y 8,13 s para BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-W4A8-ConvRot | No disponible (pesos 2,28 GB) | No aplica | 3,78 s a x2 en H100 (W4A8) | MIT (VAE Apache-2.0) | Hugging Face, ComfyUI, diffusers |
| Kandinsky-ImageSR-2.0 (BF16) | 4B (segun model card) | No aplica | 2,91 s a x2 en H100 (BF16) | MIT (VAE Apache-2.0) | Hugging Face, ComfyUI, diffusers |
| Kandinsky-ImageSR-2.0-INT8-ConvRot | No disponible | No aplica | No disponible | MIT (VAE Apache-2.0) | Hugging Face |
| Kandinsky-ImageSR-2.0-GGUF (Q8_0) | No disponible | No aplica | No disponible | MIT (VAE Apache-2.0) | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada. La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion W4A8 introduce diferencias en texturas finas respecto al BF16, especialmente en rotulacion y pelo de animales, segun la propia model card.
- El modelo no tiene capacidades de texto ni de comprension semantica; es exclusivamente de superresolucion de imagenes.
- La calidad de salida depende del backend, del tamano de salida y de la VRAM disponible; los tiempos publicados son de H100 y no se garantizan en GPUs de consumo.
- El VAE se carga por separado desde FLUX.1-schnell y tiene licencia Apache-2.0, distinta de la MIT del transformer y del pipeline; conviene revisar ambas licencias en uso comercial.
- Los niveles altos de Creativity pueden generar detalle no presente en la imagen original; en aplicaciones forenses o medicas esto puede ser inaceptable.
- No se han publicado evaluaciones cuantitativas de calidad (PSNR, SSIM, LPIPS) que permitan verificar la fidelidad de la reconstruccion.
- El procesamiento por tiles con solapamiento del 25% puede introducir artefactos en las costuras si la imagen tiene patrones repetitivos.
- No se dispone de informacion sobre sesgos en los datos de entrenamiento ni sobre el comportamiento en dominios especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Comfy Kitchen: https://github.com/Comfy-Org/comfy-kitchen
- Guia de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- VAE FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Variante Flash BF16: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Variante Flash W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot
