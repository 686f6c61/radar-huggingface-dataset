# kandinskylab/Kandinsky-6.0-VSR-5s-Diffusers

## Resumen

Kandinsky 6.0 VSR (video super-resolution) es un modelo de difusion para superresolucion de video desarrollado por Kandinsky Lab (Sber). Forma parte de la familia Kandinsky 6.0, orientada a generacion sincronizada de video y audio, y actua como el componente complementario de escalado que eleva la salida de los modelos generativos de la familia hasta Full-HD (1920x1080). El modelo toma un video de baja calidad y lo reescala por factores de x2, x2.25 o x4 mediante difusion por teselas en el espacio latente del VAE de video (KVAE).

Tecnicamente es un Diffusion Transformer (DiT) de 1,41 mil millones de parametros entrenado con flow matching, que ejecuta cuatro pasos de Euler por tesela. El repositorio empaqueta el pipeline completo listo para `from_pretrained`: el transformer SR, el VAE de video KVAE (1,74B) y un banco de upscalers latentes x2/x4 (3,65B), sumando un total de aproximadamente 6,8 mil millones de parametros entre todos los componentes. La licencia es MIT, lo que lo hace especialmente atractivo para uso comercial.

Su relevancia actual radica en que resuelve el cuello de botella de resolucion de los modelos generativos de video: en lugar de generar directamente en Full-HD (costoso en computo), la familia genera clips de 5 segundos con audio sincronizado a menor resolucion y este modelo los eleva. Ademas, cuenta con integraciones oficiales en Diffusers, vLLM, SGLang, FastVideo y ComfyUI, y una variante destilada con pi-Flow (2 evaluaciones por tesela) para reducir latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching; VAE de video (KVAE) y banco de upscalers latentes x2/x4 |
| Parametros totales | 1.413.231.168 en el transformer SR; ~6,8B sumando VAE (1,74B) y upscalers (3,65B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de video); clips de 5 segundos |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 para inferencia) |
| Idiomas soportados | no disponible (modelo de video, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (bundle Diffusers) |

## Arquitectura y entrenamiento

El componente principal es `Kandinsky6SRTransformer3DModel`, un DiT de 1,41B parametros que opera con formulacion de flow matching y un scheduler `FlowMatchEulerDiscreteScheduler` con `shift = 5.0`, ejecutando 4 pasos de Euler por tesela. La superresolucion se realiza mediante difusion por teselas (tiled diffusion) en el espacio latente del VAE de video KVAE, lo que permite procesar videos de duracion arbitraria sin agotar memoria, dividiendo el fotograma en bloques. El pipeline incluye un banco de upscalers latentes (`Kandinsky6SRLatentUpscalerBank`) con variantes x2 y x4, de modo que el factor x2.25 se obtiene combinando ambas rutas.

El modelo emplea atencion flex (flex-attention) con compilacion de bloques repetidos (`compile_repeated_blocks`), y la model card advierte que es necesario activar `torch._inductor.config.max_autotune` para que inductor seleccione teselas de flex-attention compatibles con la mascara del bloque SR. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO (no aplicables en un modelo de difusion de video). Existe una variante destilada con pi-Flow que reduce las evaluaciones por tesela de 4 a 2.

## Capacidades

- Superresolucion de video con factores de escala x2, x2.25 y x4.
- Procesamiento de clips de 5 segundos mediante difusion por teselas en espacio latente.
- Elevacion de resolucion hasta Full-HD (1920x1080) como parte del pipeline Kandinsky 6.0.
- Salida de video exclusivamente: el audio de origen debe remultiplexarse manualmente si se necesita en el resultado.
- Integracion nativa con el pipeline `Kandinsky6SRPipeline` de Diffusers.
- Compatibilidad con vLLM (vllm-omni), SGLang, FastVideo y ComfyUI.
- Soporte de atencion flex y compilacion de bloques para acelerar la inferencia.
- No es un modelo linguistico: no soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Restauracion de metraje de archivo: escalar grabaciones antiguas o de baja resolucion (por ejemplo, 480p o 720p) a Full-HD con el factor x2.25 o x4, usando difusion por teselas para procesar clips completos sin limite de memoria.
- Postproduccion de video generado por IA: tomar los clips de 5 segundos producidos por Kandinsky 6.0 Video Lite o Pro y elevarlos a Full-HD, completando el flujo de generacion en dos etapas.
- Mejora de contenido para plataformas de streaming: reescalar material subido por usuarios a resoluciones de emision antes de la transcodificacion, reduciendo el coste frente a regenerar el contenido.
- Pipelines de VFX y motion graphics: integrar el modelo en ComfyUI para iterar visualmente sobre secuencias de baja resolucion y validar el resultado antes del render final.
- Investigacion en diffusion models: usar el bundle como referencia reproducible de superresolucion de video con flow matching, comparando la variante de 4 pasos con la destilada de 2 pasos.
- Prototipado rapido en produccion: desplegar el modelo con vLLM o SGLang para servir peticiones de escalado en un servicio interno, aprovechando la licencia MIT para uso comercial sin restricciones.
- Restauracion de video para patrimonio digital: recuperar grabaciones historicas o de baja calidad con un modelo de licencia permisiva que puede integrarse en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el transformer SR (1,41B) en bfloat16 requiere unos 3 GB; sumando el VAE (1,74B) y los upscalers latentes (3,65B), el bundle completo en bfloat16 ocupa aproximadamente 14 GB de pesos. La difusion por teselas reduce el pico de memoria de activaciones, pero el uso real depende de la resolucion de salida y del tamano de tesela.
- GPU recomendadas: A100 (40/80 GB) o H100 para procesar clips completos sin offload; RTX 4090 (24 GB) es viable con `enable_model_cpu_offload()` y teselas moderadas.
- GPU de consumo: cabe en RTX 4090 y potencialmente en GPUs de 16 GB con offload a CPU y cuantizacion, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: Diffusers (`Kandinsky6SRPipeline`), vLLM (vllm-omni), SGLang, FastVideo y ComfyUI.
- Latencia y throughput: no disponibles. La model card indica 4 pasos de Euler por tesela en esta variante y 2 evaluaciones por tesela en la destilada, lo que sugiere una reduccion de latencia cercana al 50% en la variante pi-Flow.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky 6.0 VSR (este) | 1,41B (SR) + ~5,4B auxiliares | DiT flow matching + VAE + upscalers | Clips de 5 s, escala x2/x2.25/x4 | MIT | Diffusers, vLLM, SGLang, FastVideo, ComfyUI |
| Kandinsky 6.0 VSR distilled2steps | no disponible | DiT destilado pi-Flow (2 eval/tesela) | Clips de 5 s | MIT | Diffusers |
| Kandinsky ImageSR 2.0 | no disponible | Superresolucion de imagen | Imagenes | no disponible | Diffusers, demo HF |
| Otros modelos de VSR open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El pipeline de Diffusers es solo de video: el audio de origen no se conserva y debe remultiplexarse manualmente.
- Disenado para clips de 5 segundos; el comportamiento con clips mas largos no esta documentado.
- Requiere configuracion especifica de PyTorch (`torch._inductor.config.max_autotune`) y backend de atencion flex; sin ello, la inferencia puede fallar o degradarse.
- La difusion por teselas puede introducir artefactos de costura entre bloques en escenas con movimiento rapido o texturas de alta frecuencia.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede inventar detalles plausibles que no existen en el video original, especialmente en zonas muy degradadas.
- No hay informacion publicada sobre sesgos, composicion del dataset de entrenamiento ni evaluacion cualitativa sistematica.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- El repositorio ocupa 31,2 GB, lo que exige espacio de almacenamiento considerable para el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-5s-Diffusers
- Variante destilada: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-distilled2steps-5s-Diffusers
- Pagina del modelo en Kandinsky Lab: https://kandinskylab.ai/models/super-resolution/
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-6-sr
- Paper (arXiv): https://arxiv.org/pdf/2610.05608
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Coleccion de modelos Kandinsky 6.0 VSR: https://huggingface.co/collections/kandinskylab/kandinsky-60-vsr
- Documentacion de Diffusers: https://huggingface.co/docs/diffusers/main/en/api/pipelines/kandinsky6#video-super-resolution
- Documentacion de vLLM: https://docs.vllm.ai/projects/vllm-omni/en/latest/api/vllm_omni/diffusion/models/kandinsky6_sr/
- Cookbook de SGLang: https://docs.sglang.io/cookbook/diffusion/Kandinsky/Kandinsky6-SR
- FastVideo: https://haoailab.com/FastVideo/inference/kandinsky6_sr/
- Nodo de ComfyUI: https://registry.comfy.org/nodes/kandinsky6-sr
- Kandinsky ImageSR 2.0 (modelo): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Kandinsky ImageSR 2.0 (demo): https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Kandinsky ImageSR 2.0 (GitHub): https://github.com/kandinskylab/kandinsky-image-sr
