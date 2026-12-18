# kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot

## Resumen

Kandinsky-ImageSR-2.0-INT8-ConvRot es una exportación cuantizada en INT8 con esquema ConvRot del modelo de superresolución de imagen Kandinsky-ImageSR-2.0, desarrollado por el laboratorio kandinskylab. Se trata de un transformer de difusión (DiT) especializado en mejora de imagen a resolución nativa (×1) y escalado ×2 y ×4, distribuido en formato safetensors de 3,73 GiB con las tablas de modulación y timestep ya integradas en los pesos.

El modelo resuelve el problema del coste de memoria de la superresolución con difusión: frente a los 11,00 GiB de VRAM que exige la versión BF16 a ×4, esta variante INT8 reduce el pico a 7,43 GiB manteniendo un PSNR de 39,64 dB respecto a la referencia BF16. Es relevante porque permite ejecutar un pipeline de mejora de imagen de alta calidad en GPUs de consumo y en flujos de ComfyUI sin renunciar a la arquitectura original.

La ficha se centra en la variante cuantizada; el paquete BF16 del modelo base aporta el VAE de FLUX.1-schnell y la configuración del pipeline, que esta exportación reutiliza. La licencia es MIT y el repositorio acumula 12.720 descargas y 29 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para superresolucion de imagen, con modulacion y timesteps integrados en los pesos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | INT8 con esquema ConvRot (existe tambien GGUF Q8_0 y W4A8 ConvRot en el mismo repositorio del autor) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente linguistico) |
| Licencia | MIT |
| Formato de pesos | Safetensors (3,73 GiB); empaquetado con diffusers y compatible con ComfyUI |
| Tamano del repositorio | 4,0 GB |
| Modelo base | kandinskylab/Kandinsky-ImageSR-2.0 (BF16) |
| Pipeline | image-to-image |
| Factores de escala | ×1 (resolucion nativa), ×2 y ×4 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de difusión (DiT) para superresolución de imagen, con atención por SDPA nativa y modo eager en las validaciones publicadas. La exportación INT8 ConvRot conserva las tablas de modulación y de timestep "horneadas" en los pesos, de modo que no se recalcula esa parte en inferencia. El pipeline completo se apoya en el VAE de FLUX.1-schnell y en la configuración del pipeline del paquete BF16 del modelo base, que no forma parte de este repositorio cuantizado.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste por preferencias. Tampoco se detalla el método exacto de cuantización ConvRot más allá de su nombre y de los resultados medidos. La innovación técnica destacable es precisamente esa cuantización INT8 con rotación de canales (ConvRot), que reduce el pico de VRAM de 11,00 GiB a 7,43 GiB a ×4 a cambio de un PSNR de 39,64 dB frente a la referencia BF16, con un coste de latencia de aproximadamente 2,15× (2,78 s frente a 1,29 s en una imagen de 384 × 288).

## Capacidades

- Superresolución de imagen con factores ×1 (mejora a resolución nativa), ×2 y ×4.
- Mejora de detalle y restauración de imágenes mediante difusión, controlada por un parámetro de "Creativity" (nivel 4 en los ejemplos y benchmarks).
- Pipeline image-to-image compatible con la librería diffusers.
- Integración nativa en ComfyUI mediante el nodo kandinsky-imagesr (versión 0.1.1 o superior) y Comfy Kitchen (0.2.42 o superior).
- Flujos de trabajo de ejemplo ya publicados para ×1, ×2 y ×4 en ComfyUI.
- Ejecución en Python mediante la rueda kandinsky_image_sr 1.1.2 con extra [convrot] y la función load_quantized_pipeline.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni modo de razonamiento: es un modelo exclusivamente de imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo aplica un escalado ×2 o ×4 con un nivel de Creativity ajustable, lo que permite recuperar detalle fino en caras y texturas sin salir de un flujo de ComfyUI.
- Ampliación de assets para impresión o cartelería: partiendo de una imagen de 384 × 288, el factor ×4 genera una salida de 1536 × 1152 con un pico de 7,43 GiB de VRAM, asequible en GPUs de consumo.
- Mejora de miniaturas y portadas en plataformas de contenido: el modo ×1 a resolución nativa sirve para limpiar artefactos de compresión JPEG y reenfocar bordes sin cambiar las dimensiones.
- Preprocesado en pipelines de visión por computador: el modelo puede actuar como etapa previa de superresolución antes de un detector o un OCR, mejorando la calidad de entrada con un coste de 0,69 s a ×1 en H100.
- Generación de variantes creativas de una imagen: el parámetro Creativity permite introducir detalle nuevo controlado, útil para concept art o variaciones de producto a partir de una referencia.
- Despliegue en entornos con VRAM limitada: la variante INT8 ConvRot cabe en GPUs de 8 GB con margen (7,43 GiB de pico a ×4), lo que habilita la superresolución local en estaciones de trabajo sin GPU de datacenter.
- Integración en flujos de ComfyUI para producción de vídeo o animación: al existir un modelo hermano de superresolución de vídeo (Kandinsky 6.0 Video Super-Resolution), este modelo puede cubrir la parte de fotogramas fijos dentro de una cadena más amplia.

## Benchmarks y rendimiento

Los datos publicados corresponden a una validación en H100 80 GB con una imagen de 384 × 288, Creativity 4, DiT en modo eager, SDPA nativa, Comfy Kitchen y PyTorch CUDA 12.8. Los tiempos son medianas de tres ejecuciones en caliente; el PSNR se mide respecto a BF16.

| Formato | ×1 | ×2 | ×4 | VRAM pico a ×4 | PSNR a ×4 |
|---|---:|---:|---:|---:|---:|
| BF16 | 0,32 s | 0,33 s | 1,29 s | 11,00 GiB | Referencia |
| GGUF Q8_0 | 0,35 s | 0,36 s | 1,39 s | 7,57 GiB | 43,14 dB |
| INT8 ConvRot | 0,69 s | 0,70 s | 2,78 s | 7,43 GiB | 39,64 dB |

No se han publicado resultados de benchmarks estándar (PSNR/SSIM sobre datasets de referencia, LPIPS, etc.) más allá de esta comparativa interna frente a BF16. Las mediciones usan la ruta de compatibilidad CUDA 12.8; los kernels de CUDA 13 quedan fuera del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,43 GiB de pico a ×4 en H100 con el formato INT8 ConvRot (frente a 11,00 GiB en BF16 y 7,57 GiB en GGUF Q8_0).
- GPU recomendadas: H100 80 GB es la plataforma de validación publicada; por el pico de VRAM, cabría en GPUs de 8 GB o más (RTX 3060 Ti 8 GB, RTX 4060 Ti 8 GB, RTX 4070 12 GB, RTX 4080/4090 16-24 GB, A100 40/80 GB).
- Cabe en GPU de consumo: sí, siempre que se disponga de al menos 8 GB de VRAM y se use el formato INT8 ConvRot o GGUF Q8_0.
- Opciones de despliegue: ComfyUI (nodo kandinsky-imagesr ≥ 0.1.1 y Comfy Kitchen ≥ 0.2.42), Python con diffusers y la rueda kandinsky_image_sr 1.1.2 con extra [convrot], y variantes GGUF Q8_0 para entornos llama.cpp-compatibles.
- Latencia y throughput estimados: a 384 × 288 en H100, 0,69 s (×1), 0,70 s (×2) y 2,78 s (×4) en INT8 ConvRot; 0,35-0,36 s y 1,39 s respectivamente en GGUF Q8_0. No se publican cifras de throughput por lotes ni latencias en GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Escalas | VRAM pico a ×4 | PSNR a ×4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-INT8-ConvRot | INT8 ConvRot, safetensors | ×1, ×2, ×4 | 7,43 GiB | 39,64 dB | MIT | Hugging Face, ComfyUI, Python |
| Kandinsky-ImageSR-2.0 (BF16) | BF16, safetensors | ×1, ×2, ×4 | 11,00 GiB | Referencia | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-GGUF | GGUF Q8_0 | ×1, ×2, ×4 | 7,57 GiB | 43,14 dB | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-W4A8-ConvRot | W4A8 ConvRot | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de superresolución de otros autores (por ejemplo, familias ESRGAN, SwinIR o Real-ESRGAN), por lo que la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El PSNR a ×4 es de 39,64 dB frente a la referencia BF16, inferior al de la variante GGUF Q8_0 (43,14 dB): la cuantización INT8 ConvRot introduce una pérdida de fidelidad medible que puede ser relevante en aplicaciones que exijan máxima fidelidad.
- La latencia a ×4 es aproximadamente 2,15× la de BF16 (2,78 s frente a 1,29 s), por lo que no es la opción adecuada si el cuello de botella es el tiempo de inferencia.
- El parámetro Creativity introduce detalle generado por difusión: a niveles altos puede alterar contenido de la imagen original y no es apto para usos forenses o de restauración documental estricta.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni comportamiento en dominios específicos (médico, satelital, etc.), por lo que el rendimiento fuera de imágenes naturales es incierto.
- Las mediciones publicadas corresponden a una única resolución (384 × 288) y a una GPU (H100); el comportamiento en resoluciones mayores o en GPUs de consumo no está documentado.
- Los kernels de CUDA 13 quedan fuera del benchmark publicado; en esa ruta de ejecución el rendimiento no está garantizado.
- Aunque la licencia es MIT (permite uso comercial), el pipeline depende del VAE de FLUX.1-schnell y de la configuración del paquete BF16, cuyos términos deben verificarse por separado antes de un despliegue comercial.
- Requiere versiones mínimas concretas de ComfyUI (nodo 0.1.1) y Comfy Kitchen (0.2.42); versiones anteriores no cargarán el formato INT8 ConvRot.
- No es un modelo de texto ni multimodal: no admite prompts lingüísticos ni tool calling, solo parámetros de escala y creatividad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Modelo base BF16: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Guía de configuración de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui#int8-convrot
- Nodo en Comfy Registry: https://registry.comfy.org/nodes/kandinsky-imagesr
- Pesos ConvRot Safetensors: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot/resolve/main/Kandinsky-ImageSR-2.0-INT8-ConvRot.safetensors
- Flujo de trabajo de ejemplo en ComfyUI: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot/blob/main/examples/Kandinsky%20ImageSR%202.0%20-%20INT8%20ConvRot.json
- Rueda de Python kandinsky_image_sr 1.1.2: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot/resolve/main/python/kandinsky_image_sr-1.1.2-py3-none-any.whl
- Modelo hermano de superresolución de vídeo: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de superresolución de vídeo: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Repositorio GitHub de vídeo: https://github.com/kandinskylab/kandinsky-video-sr
