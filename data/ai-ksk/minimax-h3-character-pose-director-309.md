# AI-KSK/minimax-h3-character-pose-director-309

## Resumen

`AI-KSK/minimax-h3-character-pose-director-309` es un repositorio de Hugging Face publicado por el usuario AI-KSK que, pese a su nombre, no contiene pesos de un modelo de lenguaje ni de un modelo generativo entrenado por el autor. Se trata de un paquete de distribución de un *workflow* de ComfyUI para direccion de pose de personajes, construido sobre el modelo de generacion de imagenes Qwen Image 2.1. El repositorio ocupa 0,0 GB porque no incluye ningun fichero de pesos: solo aloja el JSON del grafo de nodos, una imagen de portada y referencias a assets externos que el usuario debe descargar por su cuenta.

El flujo descrito en la model card consta de 14 nodos y 19 enlaces, y separa explicitamente la referencia de pose de la apariencia del personaje. La pose la aporta un nodo Pose Studio (asset `VNCCS_QI2_PoseStudioV1.1.safetensors`) que alimenta la entrada `image1` del encoder, mientras que la apariencia se carga desde un `LoadImage` que alimenta `image2`. La generacion se realiza con `qwen_image_2.1_int8_convrot.safetensors` como modelo base, `qwen3vl_8b_int8_convrot.safetensors` como encoder de texto y `qwen_image_2.1_vae_bf16.safetensors` como VAE.

La relevancia de esta ficha es fundamentalmente documental: el repositorio no es un modelo evaluable, sino un artefacto de automatizacion reproducible en ComfyUI. La propia model card advierte de que no se ha ejecutado el modelo, no se ha realizado aceptacion visual, no se han medido tiempos ni memoria y no se ha verificado la licencia. Cualquier evaluacion de capacidades debe hacerse, por tanto, sobre los modelos subyacentes (Qwen Image 2.1 y Qwen3-VL 8B), no sobre este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (workflow de ComfyUI); modelos subyacentes: Qwen Image 2.1 (difusion para imagen) y Qwen3-VL 8B (encoder multimodal) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referenciados en los assets: int8 (`qwen_image_2.1_int8_convrot`, `qwen3vl_8b_int8_convrot`) y bf16 (VAE) |
| Idiomas soportados | No disponible |
| Licencia | No disponible; la model card indica que el workflow se publico en Civitai sin permiso de uso comercial ni de derivados por defecto, sin evidencia de licencia separada |
| Formato de pesos | No incluidos; los assets referenciados son `.safetensors` (modelo, encoder, VAE y LoRA) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Describe un grafo de ComfyUI de 14 nodos y 19 enlaces en el que el modelo base Qwen Image 2.1 pasa por la LoRA `VNCCS_QI2_PoseStudioV1.1.safetensors` con fuerza 1 y por el nodo `QwenImage21Cache` configurado en gpu/int8. El VAE se conecta tanto al encoder como al decoder final, aunque la salida latente del encoder queda sin usar. El muestreo se realiza con `KSampler` sobre un latente vacio (`EmptyLatentImage`), con 25 pasos, CFG 1, sampler Euler/simple, denoise 1 y semilla 488345170733023 con control fijo. Las dimensiones del latente las impone un nodo `GetImageSize` que lee la imagen del editor de pose y sobrescribe los valores por defecto de 1024x1024; las capturas guardadas son de 1520x1024.

La innovacion tecnica del paquete es la separacion de roles de imagen: la pose proviene del editor Pose Studio y la identidad/apariencia de una imagen de personaje cargada aparte, de modo que el prompt activo se construye a partir de la salida `lighting_prompt` del estudio, que sobrescribe el texto antiguo del widget sobre sustituir la pose de `image2` por la de `image1`. La model card subraya que esto es generacion condicionada por imagen, no una deformacion de latente de origen ni un ControlNet de articulaciones duras, y que las referencias y la LoRA no garantizan pose, identidad, vestuario ni anatomia exactos. No se documentan datos de entrenamiento, tokens, composicion del dataset ni fases de RLHF/DPO, porque el autor no entrena ningun modelo.

## Capacidades

- Direccion de pose de personajes en imagenes generadas: el workflow permite definir una pose de referencia en el editor Pose Studio y transferirla a un personaje cuya apariencia se carga por separado.
- Separacion de identidad y pose: dos entradas de imagen independientes (`image1` para pose, `image2` para personaje) permiten controlar por separado la silueta y la apariencia.
- Generacion de imagenes condicionada por prompt de iluminacion: la salida `lighting_prompt` del estudio se inyecta en el encoder y puede sobrescribir el prompt heredado del widget.
- Exportacion en modo LIST: el estado guardado contiene tres registros de pose y tres capturas PNG de 1520x1024, lo que sugiere procesamiento por lotes, aunque la model card advierte de que el batch del latente vacio sigue siendo 1 y que el manejo de listas debe verificarse en la implementacion instalada del nodo.
- Comparacion lado a lado: el nodo `Comparer504` enfrenta la imagen generada (`image480`) con la imagen del estudio (`image488`), aunque no la compara con la imagen de personaje (`image470`); la revision de identidad debe hacerse aparte.
- Integracion con ComfyUI: el workflow es un JSON portable que puede cargarse en instalaciones de ComfyUI con los nodos y assets correspondientes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio, thinking mode ni soporte multilingue propias de este repositorio.

## Casos de uso

- Prototipado de direccion de pose para ilustracion: un ilustrador define una pose en el editor Pose Studio y carga una imagen de personaje para generar variantes con esa silueta, revisando despues manos, anatomia y vestuario en el nodo `Comparer504`.
- Previsualizacion de storyboards: el flujo permite generar una imagen por pose de referencia en modo LIST, lo que facilita iterar sobre secuencias de poses antes de producir el arte final.
- Control de iluminacion en escenas de personaje: el prompt de iluminacion emitido por el estudio se inyecta en el encoder, de modo que se puede ajustar la luz de la escena sin reescribir el prompt completo.
- Evaluacion de LoRAs de pose: al fijar la semilla y la fuerza de la LoRA a 1, el workflow sirve como banco de pruebas reproducible para comparar el efecto de distintas LoRAs de pose sobre el mismo personaje.
- Automatizacion por lotes en pipelines de ComfyUI: el modo LIST y el guardado con prefijo `ComfyUI` permiten encadenar la generacion con otros nodos de postproceso, siempre que se verifique el manejo de listas del nodo instalado.
- Docencia y formacion en ComfyUI: el grafo de 14 nodos y 19 enlaces es un ejemplo didactico de separacion de referencias, cacheo int8 y comparacion de resultados en un flujo de generacion de imagenes.
- Replicacion de tutoriales: el paquete enlaza un tutorial en YouTube y otro en Bilibili, por lo que sirve como material de acompanamiento para quienes siguen esas guias, con la advertencia de que el autor no ha verificado en vivo ninguno de los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluye ninguna ejecucion del modelo, aceptacion visual, medicion de tiempos ni de memoria, y que la galeria de comparaciones historica se borra en las copias nuevas. El transcript de origen menciona 16 grupos y 2 casos fallidos, pero el paquete no revisa esos ejemplos de forma independiente ni los convierte en garantia de fiabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no contiene pesos y la model card no documenta consumo de memoria; el nodo `QwenImage21Cache` se configura en gpu/int8, pero el autor advierte de que esa configuracion no verifica ahorro de memoria, comportamiento de precision, velocidad ni compatibilidad.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI es el unico entorno documentado, con los nodos Pose Studio, `QwenImage21Cache`, `KSampler`, `EmptyLatentImage`, `GetImageSize`, `Comparer504` y `SaveImage506`, entre otros. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; no se han realizado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AI-KSK/minimax-h3-character-pose-director-309` | Workflow de ComfyUI sobre Qwen Image 2.1 | No aplica (sin pesos) | No disponible | No disponible; en Civitai sin uso comercial ni derivados por defecto | Hugging Face, RunningHub y Civitai |
| Qwen Image 2.1 (modelo subyacente) | Difusion texto-a-imagen | No disponible en la informacion | No disponible | No disponible en la informacion | Referenciado como asset `.safetensors` |
| Qwen3-VL 8B (encoder subyacente) | Vision-lenguaje | 8B (segun el nombre del asset) | No disponible | No disponible en la informacion | Referenciado como asset `.safetensors` |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos subyacentes en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; sin los assets externos (`qwen_image_2.1_int8_convrot.safetensors`, `qwen3vl_8b_int8_convrot.safetensors`, `qwen_image_2.1_vae_bf16.safetensors` y `VNCCS_QI2_PoseStudioV1.1.safetensors`) el workflow no es ejecutable.
- La model card declara que no se ha ejecutado el modelo, no ha habido aceptacion visual, ni medicion de tiempos o memoria, ni verificacion de licencia; no debe tratarse como garantia de fiabilidad.
- Riesgo de alucinacion visual y de fidelidad: la generacion es condicionada por imagen, no una deformacion de latente ni un ControlNet de articulaciones duras, por lo que no se garantiza pose, identidad, vestuario ni anatomia exactos. Hay que revisar pose, silueta, manos, identidad, vestuario, iluminacion y cambios no deseados tras cada generacion.
- El nodo `Comparer504` compara la imagen generada con la del estudio, no con la imagen de personaje, de modo que la fidelidad de identidad debe evaluarse por separado contra `image470`.
- El batch del latente vacio sigue siendo 1 aunque el modo LIST y las tres capturas de 1520x1024 sugieran procesamiento multiple; el manejo de listas y lotes debe comprobarse en la implementacion instalada del nodo.
- Editar un campo del encoder sobrescrito puede no afectar al prompt activo; conviene inspeccionar lo que emite el editor tras cada cambio, ya que el nombre del puerto no prueba que se apliquen instrucciones de iluminacion o transferencia.
- Restricciones de licencia: el workflow se publico en Civitai sin permiso de uso comercial ni de derivados por defecto, sin evidencia de licencia separada; los pesos, la LoRA, las imagenes de personaje, el contenido multimedia del editor y las portadas tienen permisos independientes que deben comprobarse por separado. No se afirma ninguna licencia comercial global.
- La galeria de comparaciones historica se borra en las copias nuevas, pero el estado completo de Pose Studio y las capturas embebidas se conservan porque pueden afectar a la ejecucion; hay que revisar el contenido y los derechos de esos medios antes de publicar.
- Las portadas seleccionadas no son muestras de salida verificadas y el tutorial enlazado no se ha verificado en vivo.
- Los enlaces de RunningHub y 88API son de referido y pueden generar un beneficio al creador; no constituyen evidencia tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-character-pose-director-309
- Workflow en RunningHub internacional: https://www.runninghub.ai/post/2102678363970605058?inviteCode=rh-v1111
- Workflow en RunningHub China: https://www.runninghub.cn/post/2102626865503625217/?inviteCode=rh-v1111
- Publicacion en Civitai: https://civitai.com/models/3031898
- Tutorial en YouTube: https://www.youtube.com/watch?v=eQep5Vq03RA
- Tutorial en Bilibili: https://www.bilibili.com/video/BV14cht6NE8D
- Plataforma 88API (enlace de referido): https://88api.ai/sign-up?aff=usx3
