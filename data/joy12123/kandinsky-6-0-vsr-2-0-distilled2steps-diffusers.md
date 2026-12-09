# joy12123/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers

## Resumen

Kandinsky Video Super-Resolution 2.0 es un modelo de superresolución de vídeo (VSR) desarrollado por KandinskyLab, publicado como un paquete completo para la librería Diffusers. Se trata de un modelo de difusión de tipo DiT (Diffusion Transformer) de 1.414 millones de parámetros que opera en el espacio latente del VAE de vídeo KVAE, y que permite escalar un vídeo de baja calidad por factores de x2, x2.25 o x4 mediante difusión por mosaicos (tiled diffusion). El repositorio que nos ocupa es una redistribución del checkpoint oficial de KandinskyLab realizada por el usuario joy12123.

La relevancia de esta versión radica en su destilación con π-Flow DX, que reduce el número de evaluaciones del modelo por mosaico a solo 2, frente a las 4 que utiliza por defecto el pipeline de flow-matching. Esto permite una inferencia mucho más rápida sin sacrificar calidad. La versión 2.0 mantiene la misma arquitectura, código de pipeline y banco de VAE y upscalers latentes que la VSR 1.0; únicamente cambian los pesos del DiT de superresolución y el desplazamiento del sampler (de 3.5 a 5), produciendo detalles más naturales y un escalado x4 (de SD a 2K) notablemente más limpio.

El modelo se distribuye bajo licencia MIT, con pesos en formato safetensors y un repositorio de 17,5 GB que incluye todos los componentes necesarios para inferencia mediante `from_pretrained`. Está integrado en Diffusers a través de `Kandinsky6SRPipeline` y cuenta con soporte en vLLM-Omni, SGLang, FastVideo y ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) 3D para superresolucion de video, operando en espacio latente KVAE |
| Parametros totales | 1.414.263.936 (1,4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16 para inferencia) |
| Idiomas soportados | No disponible (modelo de video, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | video-to-video (video-super-resolution) |
| Clase de pipeline | `Kandinsky6SRPipeline` |
| Factores de escala | x2, x2.25, x4 |
| Evaluaciones por mosaico | 2 (destilado con π-Flow DX) |
| Tamano del repositorio | 17,5 GB |
| Modelo base | kandinskylab/Kandinsky-6.0-VSR-5s-Diffusers |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) tridimensional de 1,4 mil millones de parámetros que realiza superresolución de vídeo en el espacio latente del VAE de vídeo KVAE. El proceso se lleva a cabo mediante difusión por mosaicos (tiled diffusion): el vídeo de entrada se divide en mosaicos que se procesan de forma independiente en el espacio latente, lo que permite escalar vídeos de resolución arbitraria sin requerir memoria proporcional a la resolución completa. El paquete incluye el transformer SR (`Kandinsky6SRTransformer3DModel`), el VAE de vídeo KVAE y el banco de upscalers latentes para x2 y x4.

La innovación técnica principal es la destilación con π-Flow DX, que reduce a 2 las evaluaciones del modelo por mosaico (frente a las 4 del ajuste estándar de flow-matching). La versión 2.0 comparte arquitectura y código con la VSR 1.0, pero introduce nuevos pesos del DiT SR y desplaza el sampler de 3.5 a 5. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Superresolución de vídeo con factores de escala x2, x2.25 y x4 en una sola pasada.
- Escalado de SD a 2K mediante el factor x4 con mayor limpieza de detalle que la versión 1.0.
- Generación de detalle natural y coherente temporalmente gracias al procesamiento en espacio latente KVAE.
- Procesamiento por mosaicos que permite manejar vídeos de alta resolución con memoria acotada.
- Inferencia rápida con solo 2 evaluaciones del modelo por mosaico gracias a la destilación π-Flow DX.
- Integración con Diffusers mediante `Kandinsky6SRPipeline` y compatibilidad con `enable_model_cpu_offload`.
- Soporte de backend de atención flex y compilación de bloques repetidos (`compile_repeated_blocks`) para acelerar la inferencia.
- No incluye procesamiento de audio: el pipeline es solo de vídeo y el audio debe remezclarse por separado.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Restauración de metraje de archivo: el modelo puede escalar vídeos antiguos o de baja resolución (por ejemplo, SD) a 2K mediante el factor x4, generando detalle natural que mejora la percepción de calidad sin requerir el original en alta definición.
- Mejora de vídeo generado por IA: los vídeos producidos por modelos de generación suelen tener resoluciones limitadas; este modelo permite escalarlos a x2 o x2.25 para su uso en producción, manteniendo la coherencia temporal gracias al VAE KVAE.
- Postproducción y masterización: integrable en pipelines de edición para elevar la resolución de clips antes del montaje final, con la ventaja de procesar por mosaicos vídeos de resolución arbitraria.
- Restauración de contenido para streaming: escalado de vídeo comprimido o de baja calidad para su publicación en plataformas que requieren 1080p o 2K, usando el factor x2.25 como término medio entre calidad y coste computacional.
- Mejora de vídeo para vigilancia o análisis forense: el escalado x2 o x4 puede facilitar la identificación de detalles en grabaciones de baja resolución, aunque con las cautelas propias de la generación de detalle sintético.
- Prototipado rápido en ComfyUI: al existir un nodo de ComfyUI, el modelo puede integrarse en flujos de trabajo visuales para pruebas de escalado sin escribir código, útil en investigación y desarrollo de pipelines de vídeo.
- Investigación en difusión de vídeo: la destilación π-Flow DX a 2 evaluaciones por mosaico lo convierte en un caso de estudio para técnicas de aceleración de modelos de difusión aplicadas a vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 17,5 GB en safetensors y la model card recomienda `bfloat16` junto con `enable_model_cpu_offload()`, lo que sugiere que el modelo completo en bf16 requiere del orden de 3 GB solo para el DiT, más el VAE y los upscalers latentes.
- GPU recomendadas: no especificadas en la documentación; por el tamaño del modelo (1,4 B de parámetros) y el uso de bf16, es viable en GPU de consumo con suficiente VRAM, aunque el procesamiento por mosaicos de vídeo de alta resolución puede requerir más memoria.
- Cabe en GPU de consumo: probablemente sí para resoluciones moderadas y con offload de CPU activado; no se confirma en la documentación.
- Opciones de despliegue: Diffusers (`Kandinsky6SRPipeline`), vLLM-Omni, SGLang, FastVideo y ComfyUI (nodo `kandinsky6-sr`).
- Latencia y throughput: no disponibles; la destilación a 2 evaluaciones por mosaico reduce el coste frente a los 4 pasos del ajuste estándar de flow-matching.
- Requisito de configuración: `torch._inductor.config.max_autotune = True` para que inductor seleccione mosaicos de flex-attention compatibles con la máscara de bloques del SR.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / escala | Evaluaciones por mosaico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-6.0-VSR-2.0-distilled2steps (este) | 1,4 B | x2, x2.25, x4 | 2 | MIT | Hugging Face, Diffusers, vLLM-Omni, SGLang, FastVideo, ComfyUI |
| Kandinsky-6.0-VSR-distilled2steps-5s (VSR 1.0) | 1,4 B (misma arquitectura) | x2, x2.25, x4 | 2 | MIT | Hugging Face, Diffusers |
| Kandinsky ImageSR 2.0 | No disponible | Escalado de imagen | No disponible | MIT (segun model card) | Hugging Face, demo en Spaces, GitHub |

La comparativa se limita a las variantes del propio ecosistema Kandinsky, ya que la información proporcionada no incluye datos de benchmarks ni especificaciones de modelos competidores de superresolución de vídeo.

## Limitaciones y advertencias

- El pipeline es exclusivamente de vídeo: no procesa audio, que debe remezclarse por separado si se necesita en la salida.
- Es obligatorio pasar `num_inference_steps=2`; el pipeline por defecto usa 4 pasos (ajuste de flow-matching) y no toma el número de pasos del paquete, por lo que omitir el argumento ejecuta el modelo fuera de su calendario de entrenamiento.
- Es necesario activar `torch._inductor.config.max_autotune = True` para que inductor elija mosaicos de flex-attention compatibles con la máscara del SR; sin ello, la inferencia puede fallar o degradarse.
- El repositorio es una redistribución no oficial (usuario joy12123) del checkpoint de KandinskyLab; conviene verificar la integridad de los pesos frente al original.
- Riesgo de alucinación de detalle: al ser un modelo generativo de superresolución, puede inventar texturas o detalles que no estaban en el original, especialmente en escalados x4.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni evaluación de robustez en dominios específicos.
- La licencia MIT permite uso comercial, pero al tratarse de una redistribución conviene confirmar los términos del modelo base original.
- No hay datos publicados de benchmarks que permitan comparar objetivamente la calidad frente a alternativas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/joy12123/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-5s-Diffusers
- Repositorio oficial VSR 2.0: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- VSR 1.0: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-distilled2steps-5s-Diffusers
- Coleccion Kandinsky 6.0 VSR: https://huggingface.co/collections/kandinskylab/kandinsky-60-vsr
- Pagina del modelo en KandinskyLab: https://kandinskylab.ai/models/super-resolution/
- GitHub Kandinsky 6 SR: https://github.com/kandinskylab/kandinsky-6-sr
- GitHub Kandinsky 6: https://github.com/kandinskylab/kandinsky-6
- GitHub Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Informe tecnico (arXiv): https://arxiv.org/pdf/2610.05608
- Documentacion Diffusers (VSR): https://huggingface.co/docs/diffusers/main/en/api/pipelines/kandinsky6#video-super-resolution
- vLLM-Omni: https://docs.vllm.ai/projects/vllm-omni/en/latest/api/vllm_omni/diffusion/models/kandinsky6_sr/
- SGLang: https://docs.sglang.io/cookbook/diffusion/Kandinsky/Kandinsky6-SR
- FastVideo: https://haoailab.com/FastVideo/inference/kandinsky6_sr/
- ComfyUI: https://registry.comfy.org/nodes/kandinsky6-sr
- Demo ImageSR 2.0: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Modelo ImageSR 2.0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
