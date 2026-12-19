# kandinskylab/Kandinsky-ImageSR-2.0

## Resumen

Kandinsky ImageSR 2.0 es un modelo de superresolucion de imagenes basado en difusion, desarrollado por KandinskyLab y publicado en Hugging Face bajo el identificador `kandinskylab/Kandinsky-ImageSR-2.0`. Resuelve el problema de la mejora de resolucion nativa (x1) y el reescalado x2 y x4 de imagenes mediante un transformer de difusion (DiT) de 3.958.950.976 parametros, distribuido como bundle de Diffusers con pesos en safetensors y BF16.

El modelo incorpora acondicionamiento de texto cero precalculado y modulacion visual para 26 timesteps, lo que elimina la necesidad de un codificador de texto en inferencia y simplifica el pipeline. El transformer ocupa 7,39 GiB en disco y el repositorio completo 18,4 GB, incluyendo el VAE de FLUX.1-schnell (Apache-2.0). Es relevante ahora porque ofrece una alternativa MIT de codigo abierto para pipelines de restauracion y ampliacion de imagen en produccion, con soporte para ComfyUI, cuantizaciones GGUF, INT8 y W4A8, y tiempos de inferencia medidos en H100 (0,172 s para x1 compilado y 4,04 s para x4 compilado sobre una entrada de 1024x1024).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con acondicionamiento de texto cero precalculado y modulacion visual para 26 timesteps |
| Parametros totales | 3.958.950.976 (aproximadamente 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | BF16, GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot |
| Idiomas soportados | No disponible (modelo de imagen sin componente de texto) |
| Licencia | MIT (transformer y pipeline); VAE bajo Apache-2.0 (FLUX.1-schnell) |
| Formato de pesos | safetensors (Diffusers); GGUF Q8_0 como variante adicional |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) de aproximadamente 4B parametros que opera como pipeline image-to-image de Diffusers (`KandinskyImageSRPipeline`). En lugar de depender de un codificador de texto en tiempo de inferencia, utiliza acondicionamiento de texto cero precalculado junto con modulacion visual para 26 timesteps, lo que reduce la complejidad del pipeline y el coste de memoria. El VAE incluido procede de `black-forest-labs/FLUX.1-schnell` bajo licencia Apache-2.0.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el mecanismo de control de "creatividad" (rango 0-8, con nivel 4 por defecto) que ajusta el parametro `t` segun la escala: x1 usa t=0.05 (rango 0.005-0.118), x2 usa t=0.15 (rango 0.07-0.30) y x4 usa t=0.244 (rango 0.17-0.38). Tambien se menciona una ruta acelerada de inferencia con bloques DiT compilados, decodificador VAE compilado y FlashAttention-3, que reduce el tiempo de x4 de 7,98 s a 6,02 s en H100 80 GB para 1024² a 4096².

## Capacidades

- Superresolucion de imagenes con factores x1 (mejora a resolucion nativa), x2 y x4.
- Control de "creatividad" ajustable de 0 a 8 por escala, con nivel 4 por defecto.
- Procesamiento por tiles con solapamiento configurable (25% en las mediciones publicadas) para entradas de gran tamano.
- Integracion nativa con Diffusers mediante `KandinskyImageSRPipeline`.
- Soporte de ComfyUI mediante nodo oficial (`kandinsky-imagesr`).
- Variantes cuantizadas para despliegue con menor huella de memoria: GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot.
- Ruta de inferencia acelerada con compilacion de bloques DiT, VAE y FlashAttention-3.
- Opcion `--taef1` en el runtime nativo para previsualizaciones mas rapidas a costa de detalle.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; es un modelo exclusivamente de imagen.

## Casos de uso

- Restauracion de archivo fotografico: el modelo permite mejorar imagenes historicas o de baja resolucion con x1 o x2, ajustando la creatividad para preservar fidelidad al original en lugar de inventar detalle.
- Ampliacion de material de marketing: para activos graficos que deben imprimirse o mostrarse en pantallas de alta densidad, el factor x4 con tiles y solapamiento del 25% permite pasar de 1024x1024 a 4096x4096 en pocos segundos en H100.
- Pipeline de e-commerce: normalizacion de imagenes de producto de proveedores a una resolucion minima comun antes de publicarlas, usando x2 con creatividad moderada para no alterar el producto.
- Integracion en ComfyUI para flujos creativos: el nodo oficial permite encadenar ImageSR 2.0 despues de un modelo de generacion (por ejemplo FLUX o SDXL) para ampliar el resultado sin salir del grafo.
- Superresolucion de fotogramas en produccion de video: aunque existe un modelo especifico (Kandinsky 6.0 Video Super-Resolution), ImageSR 2.0 puede aplicarse fotograma a fotograma en pipelines de postproduccion donde se priorice la calidad de imagen fija.
- Despliegue en entornos con VRAM limitada: las variantes GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot permiten ejecutar el modelo en GPUs de consumo o en servidores con menos de 10 GiB de VRAM, manteniendo el pipeline de Diffusers.
- Servicio de mejora de imagen bajo demanda: con tiempos de 0,172 s (x1 compilado) a 4,04 s (x4 compilado) por tile de 1024x1024 en H100, es viable montar una API de superresolucion con SLA de segundos por peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta tiempos de inferencia en H100 80 GB (mediana de tres ejecuciones en caliente, sin exportacion PNG):

| Escala | Eager | Compilado |
|---|---|---|
| x1 | 0,327 s | 0,172 s |
| x2 | 2,86 s | 1,46 s |
| x4 | 7,96 s | 4,04 s |

El run compilado de x4 alcanzo un pico de 9,35 GiB de VRAM en PyTorch. Para x4 de 2048x2048 a 8192x8192, una ejecucion compilada en BF16 tardo 19,56 s en una H100 y 11,88 s en dos H100. La ruta acelerada reduce el tiempo de x4 (1024² a 4096²) de 7,98 s a 6,02 s en H100 80 GB con Creatividad 4.

## Requisitos de hardware

- VRAM estimada: el transformer BF16 ocupa 7,39 GiB en disco; el pico medido en x4 compilado es de 9,35 GiB de VRAM en PyTorch, mas el VAE y las activaciones intermedias.
- GPU recomendadas: H100 80 GB para los tiempos publicados; A100 80 GB como alternativa razonable; en consumer, RTX 4090 (24 GB) deberia acomodar el modelo en BF16 con margen.
- Cabe en GPU de consumo: si, en RTX 4090 y probablemente en GPUs de 16 GB usando las variantes INT8 ConvRot o W4A8 ConvRot; las variantes GGUF Q8_0 permiten despliegue con llama.cpp-like runtimes.
- Opciones de despliegue: Diffusers (`KandinskyImageSRPipeline`), runtime nativo `kandinsky-image-sr`, ComfyUI mediante nodo oficial, y variantes GGUF/INT8/W4A8 para entornos con restricciones de memoria.
- Latencia y throughput: 0,172 s (x1 compilado) y 4,04 s (x4 compilado) por tile de 1024x1024 en H100 80 GB; 11,88 s en dos H100 para x4 de 2048x2048 a 8192x8192.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada frente a otros modelos de superresolucion. Como alternativas de la misma categoria pueden considerarse modelos de superresolucion basados en difusion como Stable Diffusion x4 Upscaler o Real-ESRGAN, pero no hay datos en la informacion disponible para establecer una comparacion cuantitativa fiable en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No se han documentado sesgos conocidos en la model card; al ser un modelo de imagen, los sesgos dependerian de los datos de entrenamiento no detallados.
- Riesgo de alucinacion visual: el parametro de creatividad controla cuanto detalle se inventa; valores altos pueden introducir texturas o elementos no presentes en la imagen original.
- El acondicionamiento de texto es cero y precalculado, por lo que no se puede guiar la superresolucion con prompts de texto.
- La licencia MIT cubre transformer y pipeline, pero el VAE incluido es Apache-2.0 (FLUX.1-schnell); hay que respetar ambas licencias en redistribucion.
- Los tiempos publicados corresponden a H100 80 GB en BF16; las variantes cuantizadas tienen rendimiento distinto y no se han publicado sus tiempos.
- El modelo esta orientado a imagen fija; para video existe un modelo separado (Kandinsky 6.0 Video Super-Resolution).
- No se detallan datos de entrenamiento, por lo que no es posible evaluar la cobertura de dominios ni el comportamiento fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Sitio del laboratorio: https://kandinskylab.ai/
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Guia ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Variante Flash 2B (BF16): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Modelo de video super-resolution relacionado: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de video super-resolution: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Repositorio de video super-resolution: https://github.com/kandinskylab/kandinsky-video-sr
