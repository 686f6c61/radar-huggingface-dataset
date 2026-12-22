# kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot

## Resumen

Kandinsky-ImageSR-2.0-INT8-ConvRot es la version cuantizada a INT8 mediante la tecnica ConvRot del modelo de superresolucion de imagen Kandinsky-ImageSR-2.0, desarrollado por el equipo kandinskylab. Se trata de un transformer de difusion para mejora de imagen a resolucion nativa (x1) y escalado x2/x4, exportado en un unico archivo Safetensors de 3,73 GiB que conserva las tablas de modulacion y timestep ya integradas.

El modelo se distribuye como cuantizacion del transformer, mientras que el VAE (FLUX.1-schnell) y la configuracion del pipeline se toman del bundle BF16 original. La arquitectura subyacente es un DiT (Diffusion Transformer) de aproximadamente 4.000 millones de parametros en BF16, con atencion SDPA nativa y soporte para niveles de "Creativity" que controlan el grado de reinterpretacion de la imagen de entrada.

Su relevancia practica radica en que reduce el pico de VRAM en inferencia a x4 de 11,00 GiB (BF16) a 7,43 GiB, a costa de un aumento de latencia (2,78 s frente a 1,29 s en H100 a 384x288) y una perdida de fidelidad medida en 39,64 dB de PSNR frente a la referencia BF16. Es una opcion util para equipos con GPUs de 8-12 GB que necesitan ejecutar pipelines de superresolucion en ComfyUI o Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con modulacion y timestep integrados |
| Parametros totales | ~4B (modelo base BF16 de 4B; el archivo cuantizado ocupa 3,73 GiB en INT8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | INT8 ConvRot (este repo); el proyecto ofrece tambien GGUF Q8_0 y W4A8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | Safetensors (transformer cuantizado); VAE y configuracion del pipeline desde el bundle BF16 |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) para superresolucion de imagen, con atencion SDPA nativa y tablas de modulacion y timestep precalculadas ("baked") en el propio export. La cuantizacion INT8 ConvRot aplica rotacion de convolucion para reducir el error de cuantizacion en pesos y activaciones, manteniendo el formato Safetensors compatible con el runtime `kandinsky-image-sr` y con ComfyUI a traves del nodo `kandinsky-imagesr` (version 0.1.1 o superior) y Comfy Kitchen (0.2.42 o superior).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta que el modelo base BF16 de 4B ejecuta 1024² a 4096² en 6,02 s en una H100 80 GB con Creativity 4 (mediana de tres ejecuciones en caliente, sin compilacion ni exportacion PNG), y que el runtime nativo ofrece la opcion `--taef1` para vistas previas mas rapidas a costa de detalle.

## Capacidades

- Superresolucion de imagen con factores x1 (mejora a resolucion nativa), x2 y x4.
- Mejora de imagen a resolucion nativa (x1) sin cambiar la escala.
- Control del nivel de "Creativity" (por ejemplo, Creativity 4) para regular cuanto reinterpreta el modelo la imagen de entrada.
- Integracion con pipelines de image-to-image de `diffusers`.
- Compatibilidad con ComfyUI mediante el nodo `kandinsky-imagesr` y Comfy Kitchen.
- Ejecucion en Python mediante `load_quantized_pipeline` del paquete `kandinsky-image-sr`.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision multimodal ni audio.

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo aplica x2 o x4 con un nivel de Creativity ajustable, lo que permite recuperar detalle sin inventar texturas excesivas en imagenes con ruido o compresion.
- Escalado de ilustraciones y arte digital para impresion: el factor x4 sobre imagenes de 1024² produce salidas de 4096², adecuadas para impresion a gran formato con un VAE FLUX.1-schnell.
- Integracion en flujos de trabajo de ComfyUI: el nodo `kandinsky-imagesr` permite encadenar la superresolucion con otros nodos de generacion o postprocesado, y el archivo INT8 ConvRot reduce el consumo de VRAM en equipos de 8-12 GB.
- Procesado por lotes en Python: mediante `load_quantized_pipeline` se puede automatizar el escalado de catalogos de imagenes (por ejemplo, e-commerce o archivos) con un script que llame al pipeline con `upscale_factor` y `creativity`.
- Mejora de fotogramas de video: aunque el proyecto recomienda Kandinsky 6.0 Video Super-Resolution para video, este modelo puede aplicarse fotograma a fotograma en flujos de postproduccion donde no se requiera coherencia temporal estricta.
- Prototipado en entornos con VRAM limitada: el pico de 7,43 GiB a x4 en H100 lo hace viable en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) o en instancias cloud con 12-16 GB, a cambio de una latencia mayor que BF16.
- Evaluacion comparativa de cuantizaciones: el repo sirve como referencia para medir el compromiso entre VRAM (7,43 GiB frente a 11,00 GiB) y fidelidad (39,64 dB de PSNR frente a BF16) antes de decidir el formato de despliegue.

## Benchmarks y rendimiento

Validacion en H100 80 GB con una imagen de 384x288, Creativity 4, DiT en modo eager, SDPA nativa y Comfy Kitchen sobre PyTorch CUDA 12.8. Tiempos como mediana de tres ejecuciones en caliente; PSNR relativo a BF16.

| Formato | x1 | x2 | x4 | VRAM pico a x4 | PSNR a x4 |
|---|---:|---:|---:|---:|---:|
| BF16 | 0,32 s | 0,33 s | 1,29 s | 11,00 GiB | Referencia |
| GGUF Q8_0 | 0,35 s | 0,36 s | 1,39 s | 7,57 GiB | 43,14 dB |
| INT8 ConvRot | 0,69 s | 0,70 s | 2,78 s | 7,43 GiB | 39,64 dB |

Nota del autor: estas mediciones usan la ruta de compatibilidad CUDA 12.8; los kernels de CUDA 13 quedan fuera del benchmark. Ademas, el modelo BF16 de 4B ejecuta 1024² a 4096² en 6,02 s en H100 80 GB con Creativity 4 (mediana de tres ejecuciones en caliente, sin compilacion ni exportacion PNG); son tiempos de referencia BF16 y los modelos cuantizados tienen un rendimiento distinto.

## Requisitos de hardware

- VRAM estimada: 7,43 GiB de pico a x4 en H100 80 GB segun la validacion del autor (frente a 11,00 GiB en BF16 y 7,57 GiB en GGUF Q8_0).
- GPU recomendadas: H100 80 GB para la validacion oficial; por el pico de VRAM, tambien cabe en GPUs consumer de gama alta como RTX 4090 (24 GB) y, con margen ajustado, en GPUs de 8-12 GB.
- Cabe en GPU consumer: si, siempre que se disponga de al menos ~8 GB de VRAM para el transformer cuantizado, mas el espacio del VAE FLUX.1-schnell y las activaciones.
- Opciones de despliegue: `diffusers` con el paquete `kandinsky-image-sr[convrot]` (instalacion desde GitHub), ComfyUI con el nodo `kandinsky-imagesr` >= 0.1.1 y Comfy Kitchen >= 0.2.42, y el runtime nativo con soporte para `--taef1`.
- Latencia y throughput: en H100 80 GB, 0,69 s (x1), 0,70 s (x2) y 2,78 s (x4) para una imagen de 384x288 a Creativity 4. No se proporcionan datos de throughput por lotes ni de latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-INT8-ConvRot (este) | ~4B (base BF16), 3,73 GiB en INT8 | no aplica (imagen) | 2,78 s a x4, 7,43 GiB VRAM, 39,64 dB PSNR vs BF16 (H100) | MIT | Hugging Face, ComfyUI, Python |
| Kandinsky-ImageSR-2.0 (BF16) | ~4B | no aplica (imagen) | 1,29 s a x4, 11,00 GiB VRAM (H100) | MIT | Hugging Face, ComfyUI, Python |
| Kandinsky-ImageSR-2.0-GGUF (Q8_0) | ~4B | no aplica (imagen) | 1,39 s a x4, 7,57 GiB VRAM, 43,14 dB PSNR vs BF16 (H100) | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-W4A8-ConvRot | ~4B | no aplica (imagen) | no disponible en la informacion proporcionada | MIT | Hugging Face |

No se dispone de datos de benchmarks frente a otros modelos de superresolucion de imagen ajenos al proyecto Kandinsky en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad frente a BF16: 39,64 dB de PSNR a x4, inferior a los 43,14 dB del GGUF Q8_0; puede ser perceptible en imagenes con texturas finas o texto.
- Mayor latencia que BF16 y GGUF Q8_0: 2,78 s frente a 1,29 s y 1,39 s respectivamente a x4 en H100, aproximadamente el doble.
- Requiere versiones minimas del ecosistema: nodo `kandinsky-imagesr` >= 0.1.1 y Comfy Kitchen >= 0.2.42; versiones anteriores no cargaran el formato INT8 ConvRot.
- Dependencia del bundle BF16: el VAE FLUX.1-schnell y la configuracion del pipeline no estan incluidos en este repo y deben obtenerse de `kandinskylab/Kandinsky-ImageSR-2.0`.
- Los benchmarks se limitan a CUDA 12.8; el comportamiento con kernels de CUDA 13 no esta validado.
- No se documentan sesgos conocidos, riesgos de alucinacion visual ni limitaciones de idioma en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las licencias de los componentes de terceros (VAE FLUX.1-schnell) antes de desplegar en produccion.
- El nivel de Creativity alto puede reinterpretar la imagen de entrada; para tareas de restauracion fiel conviene usar valores bajos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Modelo base BF16: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo ImageSR: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GitHub del proyecto: https://github.com/kandinskylab/kandinsky-image-sr
- Guia de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Comfy Registry: https://registry.comfy.org/nodes/kandinsky-imagesr
- Workflow de ejemplo (INT8 ConvRot): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot/blob/main/examples/Kandinsky%20ImageSR%202.0%20-%20INT8%20ConvRot.json
- Kandinsky 6.0 Video Super-Resolution (demo): https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Kandinsky 6.0 Video Super-Resolution (modelo): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- GitHub de video super-resolution: https://github.com/kandinskylab/kandinsky-video-sr
- Variante Flash 2B (BF16): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Variante Flash 2B (INT8 ConvRot): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
