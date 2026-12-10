# Matty777/qwen-image-edit-plus-nsfw-lora

## Resumen

MCNL v1 (Multi Concept NSFW LoRA) es un adaptador LoRA para el pipeline de difusion Qwen-Image-Edit-2511, desarrollado por el usuario Matty777 (publicado tambien bajo el espacio ScottzillaSystems). Su proposito es habilitar la generacion y edicion de contenido para adultos (NSFW) sobre la base del modelo de edicion de imagenes de Qwen, inyectando conceptos especificos mediante palabras de activacion. Se distribuye como un unico archivo safetensors de aproximadamente 563 MB, lo que lo hace ligero y facil de cargar sobre el modelo base sin necesidad de reentrenamiento completo.

El adaptador se enmarca en la familia Qwen-Image-Edit, un modelo de difusion de tipo MMDiT (multimodal diffusion transformer) orientado a tareas de edicion de imagen guiadas por texto. Este LoRA no modifica la arquitectura del modelo base, sino que ajusta sus pesos para sesgar la generacion hacia un conjunto cerrado de conceptos y poses explicitos definidos por el autor mediante palabras clave. Su relevancia es acotada: interesa a quienes ya trabajan con Qwen-Image-Edit y necesitan explorar la personalizacion de contenido adulto en un entorno controlado y con licencia OpenRAIL++.

La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face. No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos, la tasa de aprendizaje ni resultados cuantitativos, por lo que varios apartados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre QwenImageTransformer2DModel (MMDiT) del modelo base Qwen-Image-Edit-2511 |
| Parametros totales | no disponible (el archivo pesa ~563 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base de difusion) |
| Tipos de cuantizacion | no disponible (adaptador en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Modelo base | Qwen/Qwen-Image-Edit-2511 |
| Pipeline | image-to-image |
| Libreria | diffusers |

## Arquitectura y entrenamiento

El LoRA se aplica sobre el transformer de difusion QwenImageTransformer2DModel, de tipo MMDiT, que es el componente central del pipeline Qwen-Image-Edit-2511. Al tratarse de un adaptador de bajo rango, no reemplaza los pesos del modelo base: se cargan mediante `load_lora_weights` en diffusers y se activan con `set_adapters`, lo que permite combinarlo con otros adaptadores o desactivarlo sin alterar el modelo original. El ejemplo de la model card emplea `QwenImageEditPlusPipeline` con `torch_dtype=torch.bfloat16`, 40 pasos de inferencia, `true_cfg_scale=4.0` y un prompt negativo vacio.

No se publican datos sobre el conjunto de entrenamiento: no se indica el numero de imagenes, su procedencia, la resolucion, el numero de pasos de entrenamiento, el rango del LoRA ni la estrategia de regularizacion. Tampoco se documenta si hubo curacion del dataset o filtrado de contenido. La unica informacion tecnica verificable es el tamano del archivo (~563 MB) y el formato safetensors. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa y no se incluye.

## Capacidades

- Edicion de imagen guiada por texto sobre el pipeline Qwen-Image-Edit-2511 (image-to-image).
- Generacion de contenido para adultos (NSFW) mediante palabras de activacion especificas.
- Aplicacion de conceptos y poses concretos definidos por el autor: `nsfw`, `nipples`, `vagina`, `penis`, `missionary`, `cowgirlout`, `reversecowgirlpov`, `blowjob`, `cum_on_face`, `creamp1e`, `l1ck`.
- Carga y descarga dinamica como adaptador LoRA en diffusers, compatible con el flujo de `load_lora_weights` y `set_adapters`.
- Uso a traves del Space ScottzillaSystems Image Editor, que permite seleccionar el adaptador "MCNL-NSFW-v1" desde un desplegable.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue, ya que no son aplicables a un modelo de difusion de imagenes.

## Casos de uso

- Edicion de imagenes para adultos en entornos privados: el adaptador se aplica sobre una imagen de entrada y un prompt con las palabras de activacion para generar variaciones del contenido, usando el pipeline image-to-image del modelo base.
- Prototipado de pipelines de edicion NSFW con diffusers: sirve para probar la integracion de LoRAs sobre Qwen-Image-Edit-2511 en scripts de Python, cargando y descargando el adaptador segun la tarea.
- Investigacion sobre personalizacion de modelos de difusion: permite estudiar como un LoRA de bajo rango sesga la generacion hacia un conjunto cerrado de conceptos sin reentrenar el modelo base.
- Demostraciones en el Space ScottzillaSystems: util para evaluar el adaptador de forma interactiva antes de integrarlo en un flujo propio.
- Comparacion de adaptadores LoRA: al coexistir con MCNL v2, permite contrastar el comportamiento de dos versiones del mismo concepto sobre la misma base.
- Pruebas de seguridad y moderacion de contenido: util para equipos que necesitan generar muestras NSFW controladas y evaluar filtros o clasificadores de contenido.
- Integracion en flujos creativos con control de semilla y pasos: el ejemplo de la model card (40 pasos, cfg 4.0) sirve como punto de partida reproducible para experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; depende del modelo base Qwen-Image-Edit-2511, no del LoRA, cuyo archivo pesa ~563 MB.
- El adaptador en si ocupa poco espacio en disco (~0,6 GB) y en memoria respecto al modelo base.
- GPU recomendadas: no especificadas por el autor. El ejemplo usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que sugiere una GPU con soporte bfloat16.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: diffusers (metodo documentado), ademas del Space ScottzillaSystems Image Editor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCNL v1 (este) | Qwen-Image-Edit-2511 | LoRA safetensors | ~563 MB | OpenRAIL++ | Hugging Face (Matty777) |
| MCNL v2 | Qwen-Image-Edit-2511 | LoRA safetensors | no disponible | no disponible | Hugging Face (ScottzillaSystems) |
| Qwen-Image-Edit-2511 (base) | — | Modelo completo | no disponible | no disponible en esta ficha | Hugging Face (Qwen) |

No se dispone de datos de rendimiento ni de parametros de los adaptadores comparados, por lo que la comparativa se limita a base, formato y licencia.

## Limitaciones y advertencias

- Contenido para adultos: el adaptador esta disenado para generar material NSFW y lleva la etiqueta `not-for-all-audiences`. No debe usarse en entornos no controlados ni con menores.
- Sesgos: no documentados, pero al entrenarse sobre un conjunto cerrado de conceptos y poses, la diversidad de resultados puede ser limitada y estereotipada.
- Alucinacion visual: como todo modelo de difusion, puede producir artefactos anatomicos, incoherencias y resultados no solicitados.
- Idiomas: no disponibles; las palabras de activacion estan en ingles.
- Licencia OpenRAIL++: impone restricciones de uso (uso responsable, prohibicion de usos daninos). Debe revisarse antes de cualquier uso comercial.
- Sin datos de entrenamiento: la ausencia de documentacion sobre el dataset impide evaluar la procedencia del contenido y posibles problemas de derechos.
- Dependencia del modelo base: el rendimiento y los requisitos de hardware vienen determinados por Qwen-Image-Edit-2511, no por el LoRA.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia de validacion por la comunidad.
- El autor referencia una version posterior (MCNL v2) que podria corregir o ampliar capacidades; conviene evaluar cual usar.

## Enlaces

- Hugging Face: https://huggingface.co/Matty777/qwen-image-edit-plus-nsfw-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- MCNL v2: https://huggingface.co/ScottzillaSystems/qwen-image-edit-plus-nsfw-lora2
- Space del editor: https://huggingface.co/spaces/ScottzillaSystems/Qwen-Image-Edit-2511-LoRAs-Fast
