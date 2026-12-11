# AI-KSK/ksk-video-1-comfyui-workflows

## Resumen

AI-KSK/ksk-video-1-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que orquestan el modelo de generacion de video Wan2.1 VACE de 14B parametros. Lo publica AI-KSK (AIKSK), un creador de contenido que documenta y distribuye configuraciones de ComfyUI para modelos de imagen y video. El repositorio recoge los 7 workflows nativos del episodio 1 del autor, que cubren tareas como referencia de imagen unica, referencia dual, ControlNet mas referencia, primer y ultimo fotograma, edicion por referencia, extension de video y texto a video.

El problema que resuelve es practico: Wan2.1 VACE es un modelo de difusion para video con capacidad de control (image-to-video, video-to-video, control por referencia), pero configurarlo en ComfyUI requiere encadenar nodos nativos, nodos personalizados (KJNodes, VideoHelperSuite, WanVideoWrapper) y pesos especificos. Este repositorio empaqueta esos grafos ya cableados en JSON, con hashes SHA-256 y enlaces a los pesos publicos, de modo que un usuario puede cargarlos y ejecutarlos sin reconstruir el pipeline desde cero.

Es relevante ahora porque Wan2.1 VACE se distribuye con licencia Apache-2.0 y pesos abiertos, y porque el ecosistema ComfyUI se ha convertido en la via principal para experimentar con generacion de video controlable en hardware de consumo. El repositorio en si no contiene pesos (tamano 0.0 GB); solo contiene los JSON de workflow y material de portada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows ComfyUI (JSON) sobre el modelo de difusion Wan2.1 VACE 14B |
| Parametros totales | No disponible para el repositorio; el modelo subyacente Wan2.1 VACE es de 14B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El workflow referencia pesos fp16 (`wan2.1_vace_14B_fp16.safetensors`) y un text encoder FP8 (`umt5_xxl_fp8_e4m3fn_scaled.safetensors`); no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | No disponible (los prompts del text encoder UMT5-XXL admiten multiples idiomas, pero no se especifica) |
| Licencia | Apache-2.0 |
| Formato de pesos | El repositorio no incluye pesos; los workflows apuntan a safetensors (modelo, VAE, text encoder y LoRA) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido son 7 archivos JSON de workflow para ComfyUI, cada uno con un grafo de nodos distinto: entre 19 y 39 nodos y entre 18.168 y 37.836 bytes. Los grafos combinan nodos nativos de ComfyUI (`WanVaceToVideo`, `TrimVideoLatent`, `UNETLoader`, `CLIPLoader`, `VAELoader`, `ModelSamplingSD3`, `KSampler`) con nodos personalizados de KJNodes (`TorchCompileModelWanVideo`, `PatchModelPatcherOrder`, `WanVideoEnhanceAVideoKJ`, `CFGZeroStarAndInit`, `ImageResizeKJ`, `ImagePadKJ`), VideoHelperSuite (`VHS_LoadVideo`, `VHS_VideoCombine`) y WanVideoWrapper para la tarea de primer y ultimo fotograma.

El modelo subyacente, Wan2.1 VACE 14B, es un modelo de difusion para video con control por referencia y por estructura. Los workflows cargan pesos oficiales: el modelo de difusion en fp16, el VAE de video Wan2.1, el text encoder UMT5-XXL en FP8 y una LoRA de aceleracion CausVid de rango 32 (`Wan21_CausVid_14B_T2V_lora_rank32`). Ademas, dos workflows (referencia dual y edicion) usan SAM2.1 Hiera Large para matting, y se referencia Florence-2 (PromptGen v2.0 y Flux-Large) para captioning y deteccion. No se documentan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante el workflow de 19 nodos.
- Generacion de video a partir de una imagen de referencia (single image reference).
- Generacion de video a partir de dos imagenes de referencia (dual image reference), con matting via SAM2.1.
- Control estructural combinado con referencia (ControlNet + reference).
- Interpolacion entre primer y ultimo fotograma (first-and-last-frame).
- Edicion de video por referencia (reference video editing).
- Extension y outpainting de video (video outpainting and extension).
- Captioning y deteccion de imagenes como preproceso, via Florence-2.
- Aceleracion de inferencia mediante la LoRA CausVid y compilacion de modelo con `TorchCompileModelWanVideo`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, ya que no es un modelo de lenguaje.

## Casos de uso

- Prototipado rapido de video generativo: cargar el workflow de texto a video en ComfyUI y obtener un clip sin escribir el grafo de nodos, util para evaluar Wan2.1 VACE antes de invertir en un pipeline propio.
- Animacion de personajes a partir de una imagen: el workflow de referencia unica permite animar un retrato o ilustracion manteniendo la identidad visual, adecuado para creadores que parten de arte estatico.
- Consistencia entre dos referencias: el workflow de referencia dual, apoyado en SAM2.1 para matting, sirve para composiciones donde dos elementos deben mantenerse coherentes a lo largo del clip.
- Control de movimiento con estructura: el workflow de ControlNet mas referencia permite guiar la generacion con mapas de control, util para previsualizacion de storyboards o animatica.
- Interpolacion de fotogramas clave: el workflow de primer y ultimo fotograma genera la transicion entre dos imagenes, aplicable a transiciones de montaje o a la creacion de bucles.
- Edicion y extension de metraje existente: los workflows de edicion por referencia y de extension permiten modificar o alargar clips ya rodados, util en postproduccion de bajo presupuesto.
- Reproducibilidad y auditoria: al incluir hashes SHA-256 por workflow y enlaces a los pesos con licencia, el repositorio sirve para verificar que un pipeline de video usa exactamente las versiones esperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no incluye pesos; el consumo depende de Wan2.1 VACE 14B. Con pesos fp16, el modelo de difusion solo ya ocupa del orden de 28 GB, por lo que la VRAM necesaria supera la de la mayoria de GPU de consumo en esa precision.
- El text encoder UMT5-XXL se distribuye en FP8 en estos workflows, lo que reduce su huella frente a fp16, pero sigue siendo un componente pesado.
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano del modelo base, se orienta a GPU de datacenter (A100, H100) o a configuraciones de consumo con cuantizacion agresiva y offloading.
- No se confirma en la informacion disponible que quepa en GPU de consumo como la RTX 4090 sin cuantizacion adicional u offloading.
- Opciones de despliegue: ComfyUI con los nodos nativos y personalizados indicados (KJNodes, VideoHelperSuite, WanVideoWrapper). Tambien se ofrecen ejecuciones online via RunningHub con enlaces de referido del autor.
- Latencia y throughput: no disponibles. La presencia de la LoRA CausVid y de `TorchCompileModelWanVideo` sugiere que los workflows estan optimizados para reducir tiempos de inferencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Aspecto | AI-KSK/ksk-video-1-comfyui-workflows | Wan2.1 VACE 14B (modelo base) | Otros repositorios AI-KSK (p. ej. ksk-video-173, ksk-video-332) |
|---|---|---|---|
| Tipo | Repositorio de workflows JSON | Modelo de difusion de video | Repositorios de workflows y tutoriales |
| Parametros | No aplica | 14B | No aplica |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible en la informacion |
| Pesos incluidos | No (0.0 GB) | Si (safetensors) | No disponible |
| Tarea | Orquestacion de image-to-video y video-to-video | Generacion y edicion de video | Varias (imagen y video) |

## Limitaciones y advertencias

- No es un modelo: no puede usarse para inferencia por si solo. Requiere ComfyUI, los nodos personalizados listados y la descarga separada de los pesos de Wan2.1 VACE, el VAE, el text encoder, la LoRA CausVid, SAM2.1 y Florence-2.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB: no hay validacion comunitaria documentada.
- Los enlaces a RunningHub son de referido y el autor puede recibir una recompensa; conviene tenerlo en cuenta al elegir la via de ejecucion.
- Los workflows estan pensados para versiones concretas de ComfyUI y de los nodos personalizados; cambios en esos nodos pueden romper los grafos.
- No se documentan sesgos, tasas de alucinacion visual ni limitaciones de idioma del modelo base en la informacion disponible.
- La licencia Apache-2.0 cubre el repositorio y los pesos referenciados, pero cada componente (Florence-2 es MIT, SAM2.1 es Apache-2.0) tiene su propia licencia que debe respetarse.
- Para uso comercial en produccion, la ausencia de benchmarks y de validacion del repositorio obliga a evaluar por cuenta propia la calidad y estabilidad de los clips generados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-1-comfyui-workflows
- Video en Bilibili: https://www.bilibili.com/video/BV1RMJBzFEuN/
- Video en YouTube: https://www.youtube.com/watch?v=IYG_TkUxgPY
- Articulo en DEV.to: https://dev.to/ai-ksk/vace-in-native-comfyui-seven-flows-three-inputs-and-the-causvid-trade-off-3la6
- Web del autor: https://aiksk.cc/en/
- Videos del autor: https://aiksk.cc/en/videos/
- Nodos personalizados del autor: https://github.com/AI-KSK/KSK-Nodes
- Pesos de Wan2.1 para ComfyUI: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- LoRA CausVid: https://huggingface.co/Kijai/WanVideo_comfy/blob/main/Wan21_CausVid_14B_T2V_lora_rank32.safetensors
- Florence-2 PromptGen: https://huggingface.co/MiaoshouAI/Florence-2-large-PromptGen-v2.0
- SAM2.1 Hiera Large: https://huggingface.co/facebook/sam2.1-hiera-large
- KJNodes: https://github.com/kijai/ComfyUI-KJNodes
- VideoHelperSuite: https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite
- Otros repositorios del autor: https://huggingface.co/AI-KSK/ksk-video-173-comfyui-workflows y https://huggingface.co/AI-KSK/ksk-video-332-comfyui-workflows
