# kandinskylab/Kandinsky-6.0-VSR-distilled2steps-5s-Diffusers

## Resumen

Kandinsky 6.0 VSR (video super-resolution) es un modelo de difusion para superresolucion de video desarrollado por KandinskyLab, presentado como un paquete completo para la libreria Diffusers. Esta version concreta es la variante destilada con la tecnica pi-Flow DX, que reduce la inferencia a solo 2 evaluaciones del modelo por tile, frente a las 4 pasos Euler del modelo profesor de flow matching. El modelo forma parte de la familia Kandinsky 6.0, orientada a generacion de video y audio sincronizados, donde la superresolucion actua como complemento para elevar la resolucion de salida hasta Full-HD (1920x1080).

El modelo resuelve el problema de escalar video de baja calidad (por ejemplo, salida de un generador de video) a resoluciones mayores con detalle natural, operando en el espacio latente del VAE de video KVAE. Permite factores de escala de x2, x2.25 y x4 mediante difusion por tiles, y el bundle incluye el DiT de superresolucion de 1.4B parametros, el VAE de video y el banco de upscalers latentes x2/x4. Es relevante ahora porque ofrece una via de inferencia muy rapida (2 evaluaciones por tile) integrada de serie en Diffusers, con soporte adicional en vLLM-Omni, SGLang, FastVideo y ComfyUI.

Con 1.414.263.936 parametros y un repositorio de 28 GB, el modelo se distribuye bajo licencia MIT, lo que facilita su adopcion comercial. La model card advierte de que existe una version posterior, VSR 2.0, que restaura mas detalle natural y produce un upscale x4 mas limpio (SD a 2K) con la misma velocidad, VAE, upscalers y pipeline; este repositorio contiene VSR 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de superresolucion sobre espacio latente KVAE, con difusion por tiles |
| Parametros totales | 1.414.263.936 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de video, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de video sin condicionamiento textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (bundle Diffusers) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de 1.4B parametros que opera en el espacio latente del VAE de video KVAE. La superresolucion se realiza mediante difusion por tiles, lo que permite procesar videos de alta resolucion sin requerir memoria proporcional al area total del fotograma. El bundle incluye el DiT de SR, el VAE KVAE y el banco de upscalers latentes x2 y x4, de modo que el pipeline completo se carga con `from_pretrained`.

La innovacion principal es la destilacion con pi-Flow DX, que reduce el coste de inferencia a exactamente 2 evaluaciones del modelo por tile, frente a las 4 pasos Euler del profesor de flow matching. Esto implica un ahorro del 50% en pasos de muestreo manteniendo el mismo VAE, upscalers y pipeline. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un modelo de difusion de este tipo). Tampoco se especifican los pasos de destilacion ni el dataset de video utilizado.

## Capacidades

- Superresolucion de video con factores de escala x2, x2.25 y x4.
- Procesamiento por tiles en espacio latente KVAE, lo que permite escalar a resoluciones Full-HD (1920x1080) con memoria controlada.
- Inferencia destilada a 2 evaluaciones del modelo por tile (pi-Flow DX), con la misma calidad de pipeline que el profesor de flow matching.
- Integracion nativa con Diffusers mediante `Kandinsky6SRPipeline`, con soporte de atencion flex y compilacion de bloques repetidos (`compile_repeated_blocks`).
- Soporte de offload de modelo a CPU (`enable_model_cpu_offload`) para reducir requisitos de VRAM.
- Salida de video a 24 fps mediante `export_to_video`.
- El pipeline es solo de video: si el material original tiene audio, debe remultiplexarse manualmente en la salida.
- No incluye condicionamiento textual ni capacidades de generacion desde cero; es exclusivamente video-a-video.

## Casos de uso

- Restauracion de material de archivo: se puede aplicar un factor x2 o x4 a grabaciones antiguas o de baja resolucion para obtener versiones Full-HD, usando la difusion por tiles para procesar fotogramas largos sin agotar la VRAM.
- Postproduccion de video generado por IA: los clips de 5 segundos generados por Kandinsky 6.0 Video Lite o Pro pueden elevarse a 1920x1080 con este modelo, cerrando el pipeline de generacion y escalado dentro de la misma familia.
- Mejora de metraje de vigilancia o camaras de baja calidad: el factor x2.25 permite aumentar la resolucion de grabaciones SD para analisis forense o visualizacion, con 2 evaluaciones por tile para procesar horas de video en tiempos razonables.
- Restauracion de contenido para streaming: escalar catalogo de video SD a HD antes de la codificacion final, aprovechando la licencia MIT para uso comercial en plataformas.
- Upstream en pipelines de edicion: servir como etapa de superresolucion previa a modelos de edicion o interpolacion de video, donde el detalle restaurado mejora la calidad de las etapas posteriores.
- Prototipado rapido en notebooks: gracias al offload a CPU y a la compilacion con inductor, se puede ejecutar en una sola GPU consumer para pruebas de concepto y validacion de calidad antes de desplegar en infraestructura mayor.
- Integracion en herramientas de creacion de contenido: el soporte en ComfyUI y FastVideo permite incorporar el modelo como nodo en flujos de trabajo visuales sin escribir codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.4B parametros en bfloat16 los pesos ocupan aproximadamente 2.8 GB, pero el procesamiento por tiles y el VAE KVAE incrementan el consumo segun la resolucion y el numero de tiles.
- GPU recomendadas: no especificadas en la model card. Por tamano, una GPU con 16-24 GB de VRAM (RTX 4090, A100 40GB, H100) deberia ser suficiente para resoluciones Full-HD con tiles; el offload a CPU permite reducir el pico de VRAM a costa de latencia.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 y tarjetas con 16 GB o mas, aunque no se confirma en la documentacion.
- Opciones de despliegue: Diffusers (`Kandinsky6SRPipeline`), vLLM-Omni, SGLang, FastVideo y ComfyUI (nodo `kandinsky6-sr`).
- Latencia y throughput: no disponibles. La destilacion a 2 evaluaciones por tile reduce el coste a la mitad respecto al profesor de 4 pasos, pero no se publican tiempos absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Pasos por tile | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky 6.0 VSR distilled (este) | 1.4B | DiT + KVAE, difusion por tiles, pi-Flow DX | 2 | MIT | Diffusers, vLLM-Omni, SGLang, FastVideo, ComfyUI |
| Kandinsky 6.0 VSR 2.0 distilled | No disponible | DiT + KVAE, pi-Flow DX | 2 | MIT | Diffusers |
| Kandinsky 6.0 VSR flow matching | No disponible | DiT + KVAE, flow matching | 4 (Euler) | MIT | Diffusers |

No se dispone de datos de benchmarks ni de otros modelos de superresolucion de video comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es la version 1.0: la model card recomienda explicitamente VSR 2.0, que restaura mas detalle natural y produce un upscale x4 mas limpio con la misma velocidad e infraestructura.
- El pipeline es solo de video; el audio original debe remultiplexarse manualmente si se necesita en la salida.
- Es obligatorio pasar `num_inference_steps=2`: el pipeline por defecto usa 4 pasos (configuracion de flow matching) y no toma el valor del bundle, por lo que omitir el argumento ejecuta el modelo fuera de su calendario de entrenamiento.
- Requiere configurar `torch._inductor.config.max_autotune = True` y el backend de atencion flex para que inductor seleccione tiles de flex-attention compatibles con la mascara de bloques del SR.
- Riesgo de artefactos o alucinacion de detalle en regiones de bajo contenido o movimiento rapido, inherente a los modelos de difusion de superresolucion; no cuantificado en la informacion disponible.
- No se documentan sesgos conocidos, limitaciones de idioma (no aplica condicionamiento textual) ni restricciones adicionales de licencia; MIT permite uso comercial.
- No se especifican requisitos minimos de VRAM ni tiempos de inferencia, lo que dificulta la planificacion de capacidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-distilled2steps-5s-Diffusers
- Modelo base (flow matching): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-5s-Diffusers
- Version recomendada VSR 2.0: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Pagina de modelos de superresolucion: https://kandinskylab.ai/models/super-resolution/
- GitHub: https://github.com/kandinskylab/kandinsky-6-sr
- Paper (arXiv): https://arxiv.org/pdf/2610.05608
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Coleccion de modelos: https://huggingface.co/collections/kandinskylab/kandinsky-60-vsr
- Documentacion de Diffusers: https://huggingface.co/docs/diffusers/main/en/api/pipelines/kandinsky6#video-super-resolution
- vLLM-Omni: https://docs.vllm.ai/projects/vllm-omni/en/latest/api/vllm_omni/diffusion/models/kandinsky6_sr/
- SGLang: https://docs.sglang.io/cookbook/diffusion/Kandinsky/Kandinsky6-SR
- FastVideo: https://haoailab.com/FastVideo/inference/kandinsky6_sr/
- ComfyUI: https://registry.comfy.org/nodes/kandinsky6-sr
- Kandinsky ImageSR 2.0 (modelo): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Kandinsky ImageSR 2.0 (demo): https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Kandinsky ImageSR 2.0 (GitHub): https://github.com/kandinskylab/kandinsky-image-sr
