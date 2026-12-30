# makisekurisu-jp/MOSS-Image-SFT-Control-LoRA

## Resumen
MOSS-Image-SFT-Control-LoRA es un adaptador LoRA de tipo ControlNet para el modelo de difusion de imagenes MOSS-Image-SFT, publicado por el usuario makisekurisu-jp. Su funcion es condicionar el proceso de generacion imagen-a-imagen con senales de control estructural (pose, profundidad, canny o normales), permitiendo controlar la composicion de la salida sin reentrenar el modelo base.

El adaptador se distribuye en formato compatible con la libreria diffusers y con flujos de trabajo de ComfyUI, lo que facilita su integracion en pipelines de generacion de imagenes ya existentes. El repositorio ocupa 3,6 GB y esta etiquetado con el pipeline image-to-image, con licencia Apache 2.0 e idioma declarado ingles.

Su relevancia radica en que extiende un modelo base de generacion de imagenes con control fino de la estructura, algo util para tareas de edicion y produccion donde se necesita preservar la geometria de la imagen de referencia. No se dispone de informacion sobre la arquitectura interna, el numero de parametros del backbone ni el proceso de entrenamiento del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de tipo ControlNet sobre MOSS-Image-SFT (modelo de difusion no detallado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos diffusers (formato exacto no especificado); compatible con ComfyUI |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA con funcion de ControlNet que se aplica sobre el checkpoint base OpenMOSS-Team/MOSS-Image-SFT. La relacion declarada con el modelo base es de tipo adapter, de modo que el adaptador modifica la generacion del backbone sin sustituirlo. El pipeline declarado es image-to-image, por lo que la condicion de control se aplica sobre una imagen de entrada.

La model card enlaza otros adaptadores de control del mismo ecosistema (pose, profundidad, canny y normales) y presenta tablas de compatibilidad con LoRAs de destilacion de 4 y 8 pasos, con sus valores de CFG, muestreador, planificador y secuencias de sigmas recomendadas. No se proporciona informacion sobre el conjunto de datos de entrenamiento, el numero de pasos de entrenamiento, el rango de los LoRA ni si se emplearon tecnicas de refuerzo o alineacion. El valor de CFG recomendado en todos los casos enlazados es 1, con muestreador euler y planificador ManualSigmas.

## Capacidades
- Generacion y edicion de imagenes condicionada por senales de control estructural (pose, profundidad, canny, normales, segun los adaptadores enlazados).
- Flujo image-to-image: transforma una imagen de entrada manteniendo la estructura indicada por el control.
- Compatibilidad con la libreria diffusers y con flujos de ComfyUI.
- Integracion con LoRAs de destilacion para inferencia en 4 u 8 pasos con CFG igual a 1.
- Capacidades de generacion de texto, razonamiento, codigo, vision o tool calling: no aplican a un modelo de generacion de imagenes.
- Soporte multilingue: no disponible; el modelo esta etiquetado unicamente en ingles y el prompt textual no es el foco del adaptador.

## Casos de uso
- Edicion de imagenes con preservacion de postura: el adaptador de pose permite reutilizar la estructura corporal de una imagen de referencia para generar variaciones de vestuario o estilo manteniendo el esqueleto original.
- Control de composicion en produccion grafica: con el adaptador de profundidad se puede fijar la disposicion espacial de primer plano y fondo para mantener el layout entre iteraciones de diseno.
- Generacion asistida por bocetos: el adaptador de canny permite convertir un contorno o sketch en una imagen final respetando las lineas de la entrada.
- Flujos de trabajo en ComfyUI: el etiquetado comfyui y el formato compatible permiten insertar el adaptador en grafos nodales existentes sin modificar el modelo base.
- Iteracion rapida con destilacion: combinado con los LoRAs de 4 u 8 pasos y las secuencias de sigmas documentadas, permite generar variantes en pocos pasos para revisiones creativas.
- Prototipado de pipelines image-to-image: sirve como pieza de evaluacion para equipos que quieran incorporar control estructural a un flujo de edicion sin entrenar un ControlNet propio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,6 GB, por lo que el adaptador anade una huella adicional sobre la del modelo base.
- GPU recomendadas: no disponible; depende del checkpoint base MOSS-Image-SFT, cuyos requisitos no se detallan en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; no se especifica el tamano del modelo base ni los requisitos de memoria.
- Opciones de despliegue: diffusers y ComfyUI (etiquetas declaradas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagenes.
- Latencia y throughput estimados: no disponible; la model card indica 4 u 8 pasos con CFG 1 cuando se combina con LoRAs de destilacion, pero no aporta tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Control | Licencia | Disponibilidad |
|---|---|---|---|---|
| makisekurisu-jp/MOSS-Image-SFT-Control-LoRA | LoRA ControlNet sobre MOSS-Image-SFT | no especificado en la card | Apache 2.0 | Hugging Face (544 descargas, 1 like) |
| thedeoxen/MOSS-Image-pose-control-lora | LoRA de control de pose sobre el mismo ecosistema | OpenPose / DWPose | no disponible | Hugging Face (enlazado en la card) |
| thedeoxen/MOSS-Image-depth-control-lora | LoRA de control de profundidad | Depth | no disponible | Hugging Face (enlazado en la card) |
| thedeoxen/MOSS-Image-canny-control-lora | LoRA de control de bordes | Canny | no disponible | Hugging Face (enlazado en la card) |
| lvladikov/MOSS-SFT-Distill-4step-LoRA | LoRA de destilacion para 4 pasos | no aplica | no disponible | Hugging Face (enlazado en la card) |

No se dispone de datos de parametros, contexto ni rendimiento comparativo entre estos adaptadores.

## Limitaciones y advertencias
- La model card no especifica que tipo de control concreto implementa este adaptador, por lo que su comportamiento exacto debe verificarse antes de usarlo en produccion.
- El idioma declarado es unicamente ingles; no hay informacion sobre el comportamiento con prompts en otros idiomas.
- No se documentan sesgos, tasas de alucinacion visual ni limitaciones de resolucion o de longitud de prompt.
- Al ser un adaptador, su comportamiento depende del checkpoint base OpenMOSS-Team/MOSS-Image-SFT y de la version de diffusers utilizada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar tambien la licencia del modelo base y de los LoRAs de destilacion enlazados.
- El repositorio tiene pocas descargas y un unico like, por lo que la validacion comunitaria es limitada.
- Las secuencias de sigmas y los valores de CFG documentados corresponden a LoRAs de destilacion concretos; usarlos con otros modelos puede degradar la calidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/makisekurisu-jp/MOSS-Image-SFT-Control-LoRA
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA de control de pose: https://huggingface.co/thedeoxen/MOSS-Image-pose-control-lora
- LoRA de control de profundidad: https://huggingface.co/thedeoxen/MOSS-Image-depth-control-lora
- LoRA de control de canny: https://huggingface.co/thedeoxen/MOSS-Image-canny-control-lora
- LoRA de control de normales: https://huggingface.co/thedeoxen/MOSS-Image-normal-control-lora
- LoRA de destilacion de 4 pasos: https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
- LoRAs Turbo de 8 pasos (OPD y DMD2): https://huggingface.co/DiffSynth-Studio/MOSS-Image-SFT-TurboLoRA
- Papers, blogs, repositorios adicionales y demos: no disponible
