# DiffSynth-Studio/Qwen-Image-Edit-Lowres-Fix

## Resumen

Qwen-Image-Edit-Lowres-Fix es un adaptador LoRA publicado por DiffSynth-Studio para el modelo de edicion de imagen Qwen/Qwen-Image-Edit. Resuelve un problema concreto de ese modelo: cuando la imagen de entrada tiene una resolucion inferior a la resolucion objetivo de generacion, el DiT pierde capacidad de preservar el detalle de la imagen original.

La solucion combina dos cambios. Primero, una interpolacion del codificado posicional RoPE del DiT de Qwen-Image, que se aplica en tiempo de inferencia mediante el parametro `edit_rope_interpolation=True` de DiffSynth-Studio. Segundo, un LoRA entrenado sobre el DiT para mejorar la generalizacion de ese codificado interpolado. El resultado es que el modelo puede editar imagenes de baja resolucion manteniendo consistencia visual con la entrada y reduciendo de forma notable el tiempo de inferencia (de 98 s en A100 con entrada de 1024x1024 a 39 s con entrada de 256x256).

Es relevante ahora porque permite flujos de edicion de imagen mas rapidos y economicos en produccion, aceptando entradas de baja resolucion sin degradar la coherencia de la salida. El repositorio ocupa 0,5 GB y contiene los pesos del adaptador en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adaptador sobre DiT de Qwen-Image-Edit (base_model_relation: adapter) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se carga sobre el DiT (diffusion transformer) de Qwen-Image-Edit mediante `pipe.load_lora(pipe.dit, ...)`. Juega con el codificado posicional RoPE: la implementacion de DiffSynth-Studio permite sustituir el codificado posicional de la imagen de entrada por un muestreo interpolado del codificado correspondiente a la resolucion objetivo, expuesto con el flag `edit_rope_interpolation=True` y complementado con `edit_image_auto_resize=False` para evitar el reescalado automatico de la entrada.

El LoRA se entrena rapidamente ("entrenamiento rapido de un LoRA") sobre ese codificado interpolado para que el DiT generalice mejor al cambio. No se indican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF/DPO, que en este caso no aplican con claridad al tratarse de un adaptador de difusion.

## Capacidades

- Edicion de imagen guiada por instrucciones de texto (image-to-image editing) mediante Qwen-Image-Edit como modelo base.
- Edicion con preservacion de detalle cuando la imagen de entrada tiene una resolucion menor que la resolucion de generacion objetivo.
- Reduccion del tiempo de inferencia al procesar entradas de baja resolucion (de 98 s a 39 s en A100 segun la model card).
- Control del proceso mediante los parametros `edit_rope_interpolation` y `edit_image_auto_resize` del pipeline de DiffSynth-Studio.
- Inferencia con `torch.bfloat16` en GPU CUDA.
- No se indican capacidades de tool calling, agentes, multilingues ni otras modalidades en la informacion disponible.

## Casos de uso

- Edicion rapida de imagenes de previsualizacion: al aceptar entradas de 256x256 o 512x512, el tiempo de inferencia en A100 baja a 39 s y 50 s respectivamente, lo que permite generar versiones editadas en flujos de trabajo iterativos de diseno.
- Prototipado de pipelines de edicion de imagen sobre DiffSynth-Studio: permite experimentar con el parametro `edit_rope_interpolation` sin modificar los pesos del modelo base, util para investigar efectos del codificado posicional.
- Edicion de imagenes en aplicaciones con constraints de coste: entradas de baja resolucion abaratan el coste por request en equipos con GPU limitadas, manteniendo coherencia visual con la entrada.
- Integracion con ModelScope y DiffSynth-Studio: el adaptador se carga con `pipe.load_lora` tras descargar los componentes del modelo base, encajando en despliegues que ya usen este stack.
- Experimentos de cambio de propiedades en productos (por ejemplo, cambiar el color de una prenda) sobre imagenes de catalogo de baja resolucion, como el caso mostrado en la model card ("将裙子变成粉色").
- Generacion de pares entrada/salida para metodologias de evaluacion de preservation de detalle en tareas de edicion, aprovechando que el reescalado automatico se desactiva con `edit_image_auto_resize=False`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Si se reportan datos de tiempo de inferencia en A100 segun la model card:

| Resolucion de entrada | Tiempo en A100 |
|---|---|
| 256x256 | 39 s |
| 512x512 | 50 s |
| 768x768 | 67 s |
| 1024x1024 | 98 s |

Estos tiempos corresponden al ejemplo de edicion de la model card ("将裙子变成粉色") y no constituyen un benchmark comparativo estandarizado.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repo del adaptador ocupa 0,5 GB, pero el modelo base Qwen-Image-Edit debe cargarse adicionalmente.
- GPU recomendadas: la model card usa una A100; no se especifican otras GPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: DiffSynth-Studio (`diffsynth.pipelines.qwen_image.QwenImagePipeline`, `snapshot_download` de modelscope, `pipe.load_lora`). No se indican vLLM, llama.cpp, Ollama ni TGI (orientado a difusion, no a LLM).
- Tiempos de inferencia en A100: 39 s para 256x256, 50 s para 512x512, 67 s para 768x768 y 98 s para 1024x1024 segun la model card. No se reporta throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados ni caracteristicas de adaptadores LoRA alternativos para Qwen-Image-Edit.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-Edit-Lowres-Fix | no disponible | no disponible | no disponible | other | Hugging Face (DiffSynth-Studio) |
| Qwen/Qwen-Image-Edit (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face / ModelScope |
| Alternativas LoRA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Con entradas de baja resolucion y generacion en alta resolucion, el tiempo baja mucho pero puede degradarse la calidad de la edicion. La model card lo advierte explicitamente.
- El analisis de la model card se centra unicamente en la capacidad de preservacion de detalle; no sirve como evidencia de superioridad en otras dimensiones.
- Licencia "other": no se especifican en la informacion disponible los terminos para uso comercial. Habria que revisar el texto completo del licenciamiento antes de usarlo en produccion.
- Requiere cargar los componentes del modelo base Qwen-Image-Edit y Qwen-Image (transformer, text_encoder, vae, processor), lo que implica dependencias adicionales de descarga y almacenamiento no cuantificadas aqui.
- Los tiempos reportados corresponden a una unica configuracion de A100 y un ejemplo de inferencia, no a mediciones sistematicas.
- El repositorio tiene 0 descargas en el momento de la consulta y el recuento de parametros no esta verificado, por lo que no se debe inferir su tamano a partir de ese dato.
- No hay informacion sobre sesgos, riesgo de alucinacion (en el sentido de fidelidad visual), idiomas o contextos soportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DiffSynth-Studio/Qwen-Image-Edit-Lowres-Fix
- Modelo base Qwen-Image-Edit (ModelScope): https://www.modelscope.cn/models/Qwen/Qwen-Image-Edit
- Repositorio de codigo DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- No se han encontrado otros enlaces (papers, blogs o demos) en la informacion disponible.
