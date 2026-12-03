# Manny6783/Z-Image-Turbo

## Resumen

Z-Image-Turbo es un modelo de difusion para generacion de imagenes a partir de texto, desarrollado originalmente por Tongyi-MAI (Alibaba) y republicado por el usuario Manny6783 como un repositorio de ficheros empaquetados para ComfyUI. El repositorio que nos ocupa no es un modelo nuevo ni un fine-tune: es un "repack" que reorganiza los pesos originales en ficheros individuales (diffusion model, text encoder, VAE y LoRA de destilacion) con la estructura de carpetas que espera ComfyUI, ademas de variantes cuantizadas int8 y nvfp4.

La relevancia de este repositorio es practica: simplifica el despliegue del modelo original en entornos ComfyUI al proporcionar todos los componentes en un unico lugar, con nombres de fichero claros y variantes de cuantizacion listas para usar. El modelo base emplea un text encoder Qwen 3 de 4B parametros, lo que sugiere un pipeline de difusion condicionado por un LLM relativamente grande para los estandares habituales en text-to-image.

El repositorio ocupa 40,7 GB e incluye pesos en bf16, int8 y nvfp4, lo que permite ajustar el consumo de VRAM segun el hardware disponible. La licencia declarada es Apache 2.0. No se dispone de informacion sobre arquitectura interna del UNet/DiT, numero de parametros del modelo de difusion ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen) |
| Tipos de cuantizacion | bf16, int8 (convrot), nvfp4; text encoder en bf16, fp8 mixed y fp4 mixed |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo de difusion (si es un UNet clasico, un transformer de difusion o un modelo hibrido). Lo que si se puede afirmar es que el pipeline consta de tres componentes: un modelo de difusion principal, un text encoder basado en Qwen 3 de 4B parametros y un VAE (`ae.safetensors`). Ademas, se incluye una LoRA de destilacion (`z_image_turbo_distill_patch_lora_bf16.safetensors`), lo que indica que el modelo ha sido destilado para reducir el numero de pasos de inferencia, coherente con el sufijo "Turbo".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (habitualmente no aplicables a modelos de difusion). Tampoco se documentan innovaciones tecnicas especificas mas alla de la destilacion implicita en el nombre del modelo y la presencia de variantes cuantizadas para diferentes precisiones.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Upscaling de imagenes hasta 2K mediante workflow dedicado.
- Control estructural mediante ControlNet (workflow "Fun Union ControlNet").
- Integracion nativa con ComfyUI mediante workflows oficiales.
- Variantes cuantizadas para reducir requisitos de VRAM (int8, nvfp4).
- Destilacion para inferencia en pocos pasos (segun el nombre "Turbo" y la LoRA de destilacion incluida).
- Soporte de text encoder Qwen 3 4B, lo que puede mejorar la comprension de prompts complejos.
- No se documentan capacidades de edicion de imagen, inpainting, audio o video.

## Casos de uso

- Generacion de ilustraciones para prototipado rapido: el modelo permite crear imagenes de referencia a partir de prompts en castellano o ingles dentro de ComfyUI, util para equipos de diseno que necesitan iterar conceptualmente sin depender de servicios en la nube.
- Upscaling de imagenes a 2K: el workflow oficial de upscaler permite aumentar la resolucion de imagenes generadas o existentes, adecuado para preparar assets para impresion o web de alta densidad.
- Control estructural con ControlNet: el workflow "Fun Union ControlNet" permite condicionar la generacion a mapas de profundidad, pose o bordes, util para integrar personajes o productos en escenas controladas.
- Despliegue local en estaciones de trabajo con GPU consumer: las variantes int8 y nvfp4 reducen el consumo de VRAM, lo que facilita ejecutar el modelo en tarjetas de gama alta para consumo (por ejemplo, RTX 4090) sin depender de infraestructura cloud.
- Generacion de contenido para marketing: creacion de banners, fondos y variaciones visuales a partir de briefs textuales, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas.
- Investigacion en difusion: al incluir pesos en multiples precisiones y una LoRA de destilacion separada, el repositorio sirve como base para experimentar con cuantizacion, destilacion y pipelines de inferencia acelerada.
- Automatizacion de pipelines creativos: al estar empaquetado para ComfyUI, se puede orquestar mediante scripts o APIs de ComfyUI para generar lotes de imagenes de forma programatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 40,7 GB en total, pero la VRAM necesaria para inferencia depende del fichero de difusion cargado: la variante bf16 requiere mas memoria que las variantes int8 o nvfp4.
- GPU recomendadas: no disponibles de forma oficial. Por el tamano del text encoder (Qwen 3 4B) y la presencia de variantes nvfp4, es razonable esperar que las variantes cuantizadas esten pensadas para GPUs con soporte de FP4 (arquitecturas recientes) y las int8 para GPUs con al menos 16-24 GB de VRAM.
- Cabe en GPU consumer: probablemente si, en tarjetas de gama alta (RTX 4090 y similares) usando las variantes cuantizadas; no confirmado por el autor.
- Opciones de despliegue: ComfyUI es el entorno objetivo declarado. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a modelos de difusion en la mayoria de casos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de difusion, por lo que no es posible establecer una comparativa rigurosa con alternativas como SDXL, FLUX u otros modelos text-to-image.

## Limitaciones y advertencias

- Este repositorio es un repack de ficheros para ComfyUI, no un modelo entrenado por el autor del repositorio; la calidad y el comportamiento dependen del modelo original Tongyi-MAI/Z-Image-Turbo.
- No se documentan sesgos conocidos, pero al ser un modelo de difusion entrenado con datos no especificados, es probable que herede sesgos presentes en dichos datos.
- Riesgo de alucinacion visual: como todo modelo generativo de imagenes, puede producir contenido incoherente, anatomia incorrecta o texto ilegible en las imagenes.
- No se especifican los idiomas soportados por el text encoder ni la calidad de los prompts en castellano; se recomienda validar el comportamiento multilingue antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar que el modelo base original mantenga la misma licencia y que no existan restricciones adicionales en los pesos redistribuidos.
- El repositorio tiene muy pocas descargas (303) y cero likes, lo que sugiere poca validacion comunitaria; conviene contrastar la integridad de los ficheros con el repositorio original.
- No se dispone de informacion sobre la fecha de creacion real del modelo base ni sobre su mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Manny6783/Z-Image-Turbo
- Modelo base original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Workflows de ComfyUI: https://comfyanonymous.github.io/ComfyUI_examples/z_image/
- Workflow text-to-image: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_z_image_turbo.json
- Workflow int8 text-to-image: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_z_image_turbo_int8.json
- Workflow upscaler 2K: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/utility_z_image_turbo_2k_upscaler.app.json
- Workflow ControlNet: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_z_image_turbo_fun_union_controlnet.json
