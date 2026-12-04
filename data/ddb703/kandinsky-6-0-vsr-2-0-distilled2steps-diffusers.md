# Ddb703/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers

## Resumen

Kandinsky 6.0 VSR 2.0 distilled2steps es un modelo de superresolucion de video (video super-resolution, VSR) desarrollado por KandinskyLab y distribuido en este repositorio por el usuario Ddb703. Forma parte de la familia Kandinsky 6.0, una coleccion de modelos de difusion para generacion de video y audio, y se presenta como un paquete unico de Diffusers que agrupa el DiT de superresolucion de 1.4B parametros, el VAE de video KVAE y el banco de upscalers latentes x2/x4.

El modelo aplica difusion por mosaicos (tiled diffusion) en el espacio latente de KVAE para aumentar la resolucion de un video por factores de x2, x2.25 o x4. Su principal innovacion es la destilacion con pi-Flow DX, que reduce la inferencia a exactamente 2 evaluaciones del modelo por mosaico, lo que abarata drasticamente el coste computacional frente a un sampler de flow-matching convencional.

Esta version 2.0 mantiene la misma arquitectura, codigo de pipeline y banco de VAE/upscalers que la VSR 1.0, y solo cambia los pesos del DiT de SR y el desplazamiento del sampler (de 3.5 a 5). Segun la model card, produce detalle mas natural y un escalado x4 (de SD a 2K) notablemente mas limpio. Es relevante para quienes necesitan restaurar o ampliar video de baja calidad en pipelines de produccion con latencia reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de superresolucion sobre VAE de video KVAE, con banco de upscalers latentes x2/x4 |
| Parametros totales | 1.414.263.936 (aprox. 1.4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, uso tipico en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un DiT de superresolucion que opera en el espacio latente del VAE de video KVAE, combinado con un banco de upscalers latentes que permite factores de escala x2, x2.25 y x4. La inferencia se realiza con difusion por mosaicos (tiled diffusion) para procesar videos de resolucion arbitraria sin exceder la memoria de la GPU. El pipeline `Kandinsky6SRPipeline` integra todos los componentes necesarios para `from_pretrained`.

La innovacion tecnica central es la destilacion con pi-Flow DX, que reduce el numero de evaluaciones del modelo por mosaico a exactamente 2, frente a los 4 pasos por defecto del sampler de flow-matching. La model card advierte que es obligatorio pasar `num_inference_steps=2`, ya que el pipeline por defecto usa 4 y no toma el numero de pasos del bundle. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de difusion de este tipo).

## Capacidades

- Superresolucion de video con factores de escala x2, x2.25 y x4.
- Escalado de SD a 2K mediante el factor x4, con detalle mas limpio que la version 1.0.
- Procesamiento por mosaicos en espacio latente KVAE, lo que permite videos de alta resolucion con memoria acotada.
- Inferencia en 2 evaluaciones por mosaico gracias a la destilacion pi-Flow DX.
- Compatibilidad con aceleracion mediante flex-attention y compilacion de bloques repetidos (`compile_repeated_blocks`).
- Soporte de offload a CPU del modelo (`enable_model_cpu_offload`).
- Salida de video sin audio: el pipeline es solo de video y requiere remultiplexar el audio original si se necesita en la salida.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Restauracion de archivo audiovisual: ampliar metraje historico o de baja resolucion a Full-HD o 2K con un coste de inferencia de 2 pasos por mosaico, adecuado para digitalizaciones masivas.
- Postproduccion de video: escalar material rodado en SD o resoluciones intermedias hasta 2K antes del montaje final, aprovechando el factor x4 y el detalle mas natural de la version 2.0.
- Mejora de contenido generado por IA: los videos generados por modelos de difusion suelen salir a resoluciones modestas; este VSR los lleva a 2K dentro del mismo ecosistema Kandinsky.
- Pipelines de streaming o cuasi-tiempo real: la destilacion a 2 evaluaciones por mosaico reduce la latencia lo suficiente para integrarse en flujos de procesamiento por lotes con requisitos ajustados.
- Preprocesado para modelos de vision: aumentar la resolucion de videos de entrada antes de tareas de deteccion, segmentacion o analisis, mejorando la calidad de las caracteristicas extraidas.
- Prototipado en ComfyUI: el modelo esta disponible como nodo de ComfyUI, lo que permite a artistas y disenadores incorporar el escalado de video en flujos de trabajo visuales sin escribir codigo.
- Investigacion en difusion: servir de base para experimentos de destilacion, muestreo acelerado o superresolucion por mosaicos, dado su caracter abierto y su licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma de forma cualitativa que VSR 2.0 produce detalle mas natural y un escalado x4 mas limpio que VSR 1.0, sin cifras de PSNR, SSIM, LPIPS ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 1.4B parametros en bfloat16, los pesos ocupan aproximadamente 2.8 GB; el consumo real depende de la resolucion del video, el numero de mosaicos y el factor de escala.
- El pipeline admite `enable_model_cpu_offload()`, lo que reduce el pico de VRAM a costa de latencia.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o A100/H100 son opciones razonables para videos de alta resolucion; para clips cortos y resoluciones moderadas podria caber en GPUs consumer de 8-12 GB con offload.
- Cabe en GPU consumer: probable con offload y mosaicos pequenos, aunque no hay cifras oficiales que lo confirmen.
- Opciones de despliegue: Diffusers (`Kandinsky6SRPipeline`), vLLM Omni, SGLang, FastVideo y ComfyUI, segun los enlaces de la model card.
- Latencia y throughput: no disponibles. La model card solo indica que la destilacion reduce la inferencia a 2 evaluaciones por mosaico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky 6.0 VSR 2.0 distilled2steps (este) | 1.4B | no aplica | 2 evaluaciones por mosaico; detalle mas natural que VSR 1.0 (cualitativo) | MIT | Hugging Face, Diffusers, ComfyUI |
| Kandinsky 6.0 VSR 1.0 distilled2steps | no disponible | no aplica | 2 evaluaciones por mosaico; calidad inferior a VSR 2.0 segun el autor | MIT | Hugging Face |
| Otros modelos de VSR | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos de otros modelos de superresolucion de video en la informacion proporcionada para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- El pipeline es solo de video: no conserva el audio original, que debe remultiplexarse por separado.
- Es obligatorio pasar `num_inference_steps=2`; el valor por defecto del pipeline (4) ejecuta el modelo fuera de su calendario de entrenamiento y degrada la salida.
- Requiere `torch._inductor.config.max_autotune = True` y el backend de flex-attention para un funcionamiento correcto segun la model card.
- No hay informacion sobre sesgos, ya que es un modelo de superresolucion y no de generacion semantica; aun asi, puede amplificar artefactos o detalles espurios presentes en la entrada.
- Riesgo de alucinacion de detalle: como todo modelo de difusion, puede inventar texturas o estructuras que no estaban en el video original, especialmente en escalados x4.
- No se han publicado cifras de rendimiento ni comparaciones cuantitativas, por lo que la evaluacion de calidad es unicamente cualitativa.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los componentes base (KVAE, upscalers) y del modelo base enlazado.
- El repositorio tiene muy pocas descargas (17) y ningun like, lo que sugiere poca validacion comunitaria; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- No se especifican idiomas soportados ni limitaciones de contexto, al no ser un modelo de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ddb703/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-5s-Diffusers
- Repositorio oficial VSR 2.0: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Repositorio VSR 1.0: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-distilled2steps-5s-Diffusers
- Pagina de modelos de video de KandinskyLab: https://kandinskylab.ai/models/video/
- GitHub: https://github.com/kandinskylab/kandinsky-6-sr
- Paper: https://arxiv.org/pdf/2610.05608
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Coleccion de modelos: https://huggingface.co/collections/kandinskylab/kandinsky-60-vsr
- Documentacion de Diffusers: https://huggingface.co/docs/diffusers/main/en/api/pipelines/kandinsky6#video-super-resolution
- vLLM Omni: https://docs.vllm.ai/projects/vllm-omni/en/latest/api/vllm_omni/diffusion/models/kandinsky6_sr/
- SGLang: https://docs.sglang.io/cookbook/diffusion/Kandinsky/Kandinsky6-SR
- FastVideo: https://haoailab.com/FastVideo/inference/kandinsky6_sr/
- ComfyUI: https://registry.comfy.org/nodes/kandinsky6-sr
