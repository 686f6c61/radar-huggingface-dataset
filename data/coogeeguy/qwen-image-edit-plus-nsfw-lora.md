# coogeeguy/qwen-image-edit-plus-nsfw-lora

## Resumen

MCNL v1 (Multi Concept NSFW LoRA) es un adaptador LoRA para el pipeline de difusion Qwen-Image-Edit-2511, desarrollado por el usuario coogeeguy bajo el paraguas de ScottzillaSystems. Su funcion es anadir capacidades de generacion y edicion de contenido para adultos (NSFW) al modelo base de edicion de imagenes de Qwen, mediante la inyeccion de conceptos especificos activados por palabras clave en el prompt.

El adaptador se aplica sobre QwenImageTransformer2DModel, la arquitectura MMDiT (multimodal diffusion transformer) del modelo base, y se distribuye en un unico fichero safetensors de aproximadamente 563 MB. No modifica los pesos del modelo base: se carga como capa adicional con `load_lora_weights` en diffusers, lo que permite alternarlo con otros adaptadores sin recargar el pipeline completo.

Es relevante para desarrolladores que trabajan en pipelines de edicion de imagen con requisitos de contenido adulto controlado, ya que demuestra el patron de extension de un modelo de difusion multimodal de gran tamano mediante LoRA de bajo coste. El repositorio no incluye documentacion sobre datos de entrenamiento, benchmarks ni evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre QwenImageTransformer2DModel (MMDiT) del modelo base Qwen-Image-Edit-2511 |
| Parametros totales | no disponible (adaptador LoRA de ~563 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | openrail++ |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el transformer de difusion MMDiT de Qwen-Image-Edit-2511. La arquitectura MMDiT combina atencion multimodal sobre tokens de texto e imagen, lo que permite condicionar la edicion de una imagen de entrada mediante un prompt textual. El LoRA anade matrices de bajo rango en las capas del transformer para desplazar la distribucion generativa hacia los conceptos NSFW definidos por el autor.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos, el rango del LoRA, la composicion de imagenes utilizadas ni si se aplicaron tecnicas de regularizacion o filtrado. La model card no documenta hiperparametros de entrenamiento ni metodologia de evaluacion. El unico dato tecnico verificable es el tamano del fichero (~563 MB) y el formato safetensors.

## Capacidades

- Edicion de imagenes existentes (image-to-image) con instrucciones en lenguaje natural, heredada del pipeline QwenImageEditPlusPipeline.
- Activacion de conceptos NSFW especificos mediante palabras clave en el prompt: el autor documenta terminos como `nsfw`, `nipples`, `vagina`, `penis`, `missionary`, `cowgirlout`, `reversecowgirlpov`, `blowjob`, `cum_on_face`, `creamp1e` y `l1ck`.
- Composicion de multiples conceptos en un mismo prompt (de ahi el nombre "Multi Concept").
- Carga y descarga dinamica de adaptadores mediante `load_lora_weights` y `set_adapters`, lo que permite combinarlo con otros LoRA sobre el mismo pipeline.
- Control de fidelidad mediante parametros del pipeline: `num_inference_steps` (40 en el ejemplo) y `true_cfg_scale` (4.0 en el ejemplo).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas.

## Casos de uso

- Edicion de imagenes para ilustracion de ficcion adulta: el adaptador permite transformar una imagen de referencia en una escena con contenido explicito controlado por prompt, usando el pipeline image-to-image de Qwen-Image-Edit-2511.
- Prototipado de pipelines de contenido para plataformas con verificacion de edad: util para desarrolladores que necesitan probar flujos de moderacion, etiquetado y filtrado sobre salidas NSFW generadas de forma controlada.
- Investigacion sobre sesgos y seguridad en modelos de difusion: permite generar un conjunto de imagenes adultas con conceptos acotados para estudiar el comportamiento de clasificadores y filtros de contenido.
- Integracion en herramientas de edicion con seleccion de adaptador: el patron de `load_lora_weights` con `adapter_name` facilita incorporar este LoRA en interfaces que ya usan Qwen-Image-Edit-2511, como el Space de ScottzillaSystems.
- Experimentacion con LoRA sobre MMDiT: sirve como referencia practica de como un adaptador de bajo rango modifica el comportamiento de un transformer de difusion multimodal sin reentrenar el modelo base.
- Generacion de material para audiencias adultas en entornos cerrados y con consentimiento: el adaptador esta pensado para despliegues privados con control de acceso, dado el caracter explicito de sus salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador. El pipeline base Qwen-Image-Edit-2511 en bfloat16 requiere una GPU con memoria suficiente para el transformer de difusion completo; el LoRA anade ~563 MB de pesos.
- GPU recomendadas: no documentadas por el autor. Por el tamano del modelo base, se orienta a GPU de datacenter (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: diffusers con `QwenImageEditPlusPipeline` (unico metodo documentado), o el Space de ScottzillaSystems como interfaz grafica.
- Latencia y throughput: no disponibles. El ejemplo de uso emplea 40 pasos de inferencia y `true_cfg_scale` de 4.0, lo que implica un coste de computo considerable por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCNL v1 (este) | LoRA NSFW para edicion de imagen | Qwen-Image-Edit-2511 | safetensors (~563 MB) | openrail++ | Hugging Face |
| MCNL v2 | LoRA NSFW, version actualizada del mismo autor | Qwen-Image-Edit-2511 | no disponible | no disponible | Hugging Face |
| Qwen-Image-Edit-2511 | Modelo base de edicion de imagen | - | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores ni con alternativas de otros autores.

## Limitaciones y advertencias

- Contenido explicito: el adaptador genera material para adultos. Su uso requiere verificacion de edad, consentimiento y cumplimiento de la legislacion aplicable en la jurisdiccion de despliegue.
- Licencia openrail++: incluye restricciones de uso (uso responsable, prohibicion de usos daninos y de generacion de contenido sexual no consentido o de menores). Es responsabilidad del desplegador revisar los terminos completos.
- Sin documentacion de entrenamiento: no se conocen el dataset, el rango del LoRA ni los hiperparametros, lo que impide evaluar sesgos, calidad o robustez de forma rigurosa.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, artefactos o composiciones incoherentes, especialmente con prompts complejos o multiples conceptos.
- Dependencia del modelo base: el comportamiento final depende de Qwen-Image-Edit-2511; cambios en el pipeline o en la version del modelo base pueden romper la compatibilidad del adaptador.
- Sin benchmarks ni evaluaciones: no hay datos objetivos de calidad, fidelidad al prompt ni tasa de exito.
- Idioma: no se documentan idiomas soportados; las palabras clave de activacion estan en ingles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- El autor referencia el adaptador como alojado en `ScottzillaSystems/qwen-image-edit-plus-nsfw-lora` en el codigo de ejemplo, mientras que el ID del repositorio consultado es `coogeeguy/qwen-image-edit-plus-nsfw-lora`; conviene verificar la ruta correcta antes de cargarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coogeeguy/qwen-image-edit-plus-nsfw-lora
- Modelo base Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- MCNL v2 (version actualizada): https://huggingface.co/ScottzillaSystems/qwen-image-edit-plus-nsfw-lora2
- Space de edicion de imagenes de ScottzillaSystems: https://huggingface.co/spaces/ScottzillaSystems/Qwen-Image-Edit-2511-LoRAs-Fast
