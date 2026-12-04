# kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers

## Resumen

Kandinsky Video Super-Resolution 2.0 es un modelo de superresolución de vídeo desarrollado por KandinskyLab, empaquetado como bundle completo de Diffusers. Se trata de un Diffusion Transformer (DiT) de aproximadamente 1.400 millones de parámetros que opera en el espacio latente del VAE de vídeo KVAE y que ha sido destilado mediante π-Flow DX para reducir la inferencia a tan solo 2 evaluaciones del modelo por tile. El modelo forma parte de la familia Kandinsky 6.0 y se distribuye bajo licencia MIT.

El modelo resuelve el problema de aumentar la resolución espacial de vídeos existentes en factores de x2, x2.25 o x4 mediante difusión por tiles en el espacio latente. La versión 2.0 comparte arquitectura, código de pipeline y banco de upscalers latentes con la versión 1.0, pero cambia los pesos del DiT de superresolución y el parámetro de muestreo (shift de 3.5 a 5), lo que según el autor produce un detalle más natural y un escalado x4 (de SD a 2K) notablemente más limpio.

Su relevancia actual radica en la combinación de destilación agresiva (2 pasos) con un ecosistema de despliegue amplio: soporte nativo en Diffusers, vLLM-Omni, SGLang, FastVideo y ComfyUI. Esto lo convierte en una opción práctica para pipelines de restauración y escalado de vídeo en producción, con un coste computacional muy reducido frente a modelos de difusión de múltiples pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) 3D sobre espacio latente KVAE, con destilacion π-Flow DX |
| Parametros totales | 1.414.263.936 (bundle completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo oficial) |
| Idiomas soportados | no disponible (modelo de video, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (bundle Diffusers) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer tridimensional (`Kandinsky6SRTransformer3DModel`) que realiza superresolución por tiles en el espacio latente del VAE de vídeo KVAE. El bundle incluye tres componentes: el DiT de superresolución de 1.4B parámetros, el VAE de vídeo KVAE y un banco de upscalers latentes para factores x2 y x4. La superresolución se aplica en espacio latente, lo que reduce el coste frente a operar directamente en píxeles.

La innovación técnica principal es la destilación mediante π-Flow DX, que reduce la inferencia a exactamente 2 evaluaciones del modelo por tile, frente a los múltiples pasos habituales en modelos de flow matching. El sampler shift se fija en 5 (frente a 3.5 en VSR 1.0). El pipeline oficial emplea atención flex (`set_attention_backend("flex")`) y compilación de bloques repetidos con `torch.compile` (`compile_repeated_blocks(fullgraph=True)`) para optimizar el rendimiento. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Superresolución de vídeo con factores de escala x2, x2.25 y x4.
- Procesamiento por tiles en espacio latente KVAE, lo que permite escalar vídeos de resolución SD hasta 2K.
- Generación de detalle natural en vídeo, con mejoras notables en el escalado x4 respecto a la versión 1.0.
- Inferencia en 2 pasos por tile gracias a la destilación π-Flow DX.
- Integración con el pipeline `Kandinsky6SRPipeline` de Diffusers.
- Soporte de despliegue en vLLM-Omni, SGLang, FastVideo y ComfyUI.
- No es un modelo de texto: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- El pipeline es solo de vídeo; el audio de origen debe remultiplexarse manualmente si se necesita en la salida.

## Casos de uso

- Restauración de archivo audiovisual: escalar metraje histórico o de baja resolución (SD) a 2K con el factor x4, aprovechando el detalle más limpio de la versión 2.0 para recuperar texturas y bordes en material degradado.
- Postproducción y remasterización: integrar el modelo en pipelines de VFX para aumentar la resolución de planos rodados a baja resolución antes de la composición final, con 2 pasos por tile que reducen el tiempo de render.
- Mejora de vídeo generado por IA: los vídeos sintéticos suelen generarse a resoluciones modestas; este modelo permite escalarlos a x2 o x2.25 para su publicación o uso en producción.
- Streaming y plataformas de contenido: escalado de vídeo subido por usuarios a resoluciones superiores antes de la transcodificación, usando el despliegue en vLLM-Omni o SGLang para servir múltiples peticiones.
- Investigación en difusión de vídeo: el bundle completo con VAE y upscalers latentes sirve como base para experimentos de superresolución y para comparar con VSR 1.0 bajo la misma arquitectura.
- Prototipado en ComfyUI: nodos oficiales (`kandinsky6-sr`) permiten a artistas y técnicos probar el escalado x2/x4 en flujos de trabajo visuales sin escribir código.
- Pipelines de vídeo a gran escala con FastVideo: el soporte en FastVideo facilita el procesamiento por lotes de grandes volúmenes de vídeo con latencia controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.4B parámetros en bfloat16 los pesos ocupan aproximadamente 2.8 GB, pero el VAE KVAE, el banco de upscalers y las activaciones de vídeo por tiles incrementan el consumo. El ejemplo oficial usa `enable_model_cpu_offload()`, lo que sugiere que la carga completa no cabe cómodamente en GPUs de gama baja.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del bundle (17.5 GB de repo) y el uso de atención flex y `torch.compile`, se recomienda una GPU con soporte de bfloat16 y suficiente memoria para el VAE y las activaciones; no se confirman modelos concretos.
- Cabeza en GPU de consumo: no confirmado; el uso de CPU offload en el ejemplo oficial indica que puede requerir gestión de memoria incluso en GPUs de gama alta de consumo.
- Opciones de despliegue: Diffusers (`Kandinsky6SRPipeline`), vLLM-Omni, SGLang, FastVideo y ComfyUI.
- Latencia y throughput: no disponibles; la destilación a 2 evaluaciones por tile reduce el coste frente a modelos de múltiples pasos, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Pasos por tile | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky VSR 2.0 (este) | 1.4B | DiT + KVAE, π-Flow DX | 2 | MIT | Diffusers, vLLM-Omni, SGLang, FastVideo, ComfyUI |
| Kandinsky VSR 1.0 | 1.4B | DiT + KVAE, π-Flow DX | 2 | MIT | Diffusers |
| Otros modelos de VSR | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos de superresolución de vídeo no está disponible en la información proporcionada. La alternativa más cercana documentada es Kandinsky VSR 1.0, con la misma arquitectura y pipeline pero pesos del DiT y shift distintos; la versión 2.0 produce detalle más natural y un x4 más limpio según el autor.

## Limitaciones y advertencias

- El pipeline es solo de vídeo: el audio de origen no se conserva y debe remultiplexarse manualmente.
- Es obligatorio pasar `num_inference_steps=2`; el pipeline por defecto usa 4 pasos y no toma el valor del bundle, por lo que omitir el argumento ejecuta el modelo fuera de su schedule de entrenamiento.
- Requiere configurar `torch._inductor.config.max_autotune = True` para que inductor seleccione tiles de flex-attention compatibles con la máscara de bloques del SR.
- No se dispone de información sobre sesgos, tasas de alucinación o limitaciones idiomáticas, al no ser un modelo lingüístico.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las licencias de los componentes del bundle (VAE KVAE, upscalers) y de las dependencias de despliegue.
- El modelo está diseñado para superresolución, no para generación de vídeo desde cero ni para tareas de texto.
- No se publican cifras de latencia, throughput ni requisitos mínimos de VRAM, lo que dificulta el dimensionado de producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-5s-Diffusers
- VSR 1.0: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-distilled2steps-5s-Diffusers
- Colección Kandinsky 6.0 VSR: https://huggingface.co/collections/kandinskylab/kandinsky-60-vsr
- Página del modelo en KandinskyLab: https://kandinskylab.ai/models/super-resolution/
- Informe técnico (arXiv): https://arxiv.org/pdf/2610.05608
- GitHub Kandinsky 6 SR: https://github.com/kandinskylab/kandinsky-6-sr
- GitHub Kandinsky 6: https://github.com/kandinskylab/kandinsky-6
- GitHub Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Documentación Diffusers (Kandinsky6 SR): https://huggingface.co/docs/diffusers/main/en/api/pipelines/kandinsky6#video-super-resolution
- vLLM-Omni: https://docs.vllm.ai/projects/vllm-omni/en/latest/api/vllm_omni/diffusion/models/kandinsky6_sr/
- SGLang: https://docs.sglang.io/cookbook/diffusion/Kandinsky/Kandinsky6-SR
- FastVideo: https://haoailab.com/FastVideo/inference/kandinsky6_sr/
- ComfyUI: https://registry.comfy.org/nodes/kandinsky6-sr
- Demo ImageSR 2.0: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Modelo ImageSR 2.0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
