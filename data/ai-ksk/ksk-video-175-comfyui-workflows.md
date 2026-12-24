# AI-KSK/ksk-video-175-comfyui-workflows

## Resumen

AI-KSK/ksk-video-175-comfyui-workflows es un repositorio de flujos de trabajo para ComfyUI publicado por el creador de contenido AI-KSK como parte del episodio 175 de su serie. No contiene pesos de modelos ni un modelo entrenado: redistribuye un grafo JSON (25 nodos) y cuatro imagenes de portada que documentan un tutorial sobre control de pose e iluminacion manteniendo la consistencia de un personaje.

El flujo se apoya en modelos de terceros de la familia Qwen-Image-Edit (en concreto Qwen-Image-Edit 2511), combinados con el nodo de terceros VNCCS Pose Studio, que integra el maniqui, la pose y la iluminacion dentro de ComfyUI. El modelo de edicion recibe tres imagenes: el render de la pose, la imagen fuente y la imagen detectada. De este modo se evita el ida y vuelta por Blender o Poser que normalmente exige cambiar la pose de un personaje sin perder su identidad.

Es relevante para desarrolladores y artistas tecnicos porque documenta una cadena de nodos concreta, con las rutas de pesos exactas y los ajustes que realmente se ejecutaron, lo que sirve como referencia reproducible (o como punto de partida para depurar) en pipelines de edicion de imagen por prompt dentro de ComfyUI. El repositorio pesa 0.0 GB y no incluye ningun modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de flujos de trabajo ComfyUI (grafo JSON de 25 nodos) sobre modelos Qwen-Image-Edit de terceros |
| Parametros totales | No disponible (los pesos no se redistribuyen en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian ficheros bf16 y fp8 de terceros) |
| Idiomas soportados | Ingles (etiqueta `language: [en]` en la model card) |
| Licencia | `other` en la metadata del repositorio; la model card indica Apache-2.0 para los grafos y notas de AI-KSK, y terminos propios para los modelos de terceros referenciados |
| Formato de pesos | No aplica al repositorio; los grafos referencian `.safetensors`, `.pt` (TorchScript) y `.onnx` de terceros por nombre de fichero exacto |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido es un grafo de ComfyUI (`一致性姿态与光影控制VNCCS Pose Studio+2511.json`, 25 nodos) que orquesta modelos de terceros: Qwen-Image-Edit 2511 (en version bf16 y variante Lightning de 4 pasos), el adaptador VNCCS Pose Studio para Qwen-Image-Edit 2511, el detector de poses `dw-ll_ucoco_384_bs5.torchscript.pt`, el modelo de vision-lenguaje `qwen_2.5_vl_7b_fp8_scaled.safetensors`, el VAE `qwen_image_vae.safetensors` y el detector `yolox_l.onnx`. La composicion de nodos incluye dos `TextEncodeQwenImageEditPlus`, dos `LoraLoaderModelOnly`, dos `FluxKontextMultiReferenceLatentMethod`, un `CLIPLoader`, un `VAELoader` y dos `PreviewImage`.

La innovacion practica del flujo es la integracion del maniqui, la pose y la iluminacion dentro de ComfyUI mediante VNCCS Pose Studio, de forma que el modelo de edicion recibe tres imagenes (render de pose, imagen fuente e imagen detectada) y mantiene la consistencia del personaje sin cambiar de herramienta. Los grafos se conservan tal como se exportaron, con el layout original de nodos y los ajustes incomodos sin limpiar; AI-KSK no afirma ser autor de los modelos y no redistribuye sus pesos. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO, porque no se entrena ningun modelo en este repositorio.

## Capacidades

- Edicion de imagen guiada por prompt dentro de ComfyUI sobre modelos Qwen-Image-Edit.
- Control de pose mediante un maniqui renderizado que actua como referencia adicional.
- Control de iluminacion integrado en la misma escena del maniqui.
- Consistencia de personaje entre la imagen fuente y la imagen editada.
- Carga de adaptadores LoRA sin recablear el grafo (dos nodos `LoraLoaderModelOnly`).
- Deteccion automatica de pose con `dw-ll_ucoco_384_bs5.torchscript.pt` y `yolox_l.onnx`.
- Salida en imagenes PNG con nodos de previsualizacion intermedios.
- No es un modelo de texto: no ofrece generacion de lenguaje, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Ilustracion de personajes con poses variadas: a partir de una imagen fuente con identidad fija, se renderiza un maniqui en la pose deseada y el flujo edita la imagen conservando rasgos y vestuario, evitando el paso intermedio por Blender o Poser.
- Storyboard y comics: generar varias viñetas del mismo personaje en poses distintas con iluminacion coherente entre escenas, usando el mismo grafo y cambiando solo el render del maniqui y el prompt.
- Prototipado de personajes para videojuegos o animacion: iterar poses y esquemas de luz antes de pasar a un pipeline 3D, con PNG de salida como referencia para modelado o texturizado.
- Retoque fotografico de estudio: reproducir la iluminacion de una referencia sobre un retrato existente sin rehacer la sesion, gracias al control de luz del nodo VNCCS Pose Studio.
- Documentacion tecnica de pipelines: usar el JSON exportado (25 nodos, layout original) como plantilla de arranque para equipos que construyen flujos de edicion con Qwen-Image-Edit en ComfyUI.
- Formacion y divulgacion: el repositorio incluye cuatro imagenes de portada extraidas de la ejecucion real, utiles como material didactico para explicar la cadena de nodos en talleres o cursos.
- Depuracion de grafos: al conservar los ajustes que fallaron y las rutas exactas de pesos, sirve como caso de estudio de por que un grafo correcto deja de cargar al renombrar ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se publica ningun benchmark de tiempo de ejecucion, porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y cualquier cifra sin esos parametros seria enganosa.

## Requisitos de hardware

- No hay cifras oficiales de VRAM en el repositorio. Como referencia orientativa no publicada por el autor, el flujo carga a la vez un VAE, un CLIP, un VLM de 7B en fp8 (`qwen_2.5_vl_7b_fp8_scaled`) y pesos bf16 de Qwen-Image-Edit, lo que en la practica exige una GPU con al menos 16-24 GB de VRAM o el uso de offload.
- El grafo admite la variante Lightning de 4 pasos (`Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors`), pensada para reducir el numero de pasos y, por tanto, el tiempo de generacion.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) en la informacion disponible.
- Opciones de despliegue: ComfyUI con una build reciente y los nodos personalizados que el grafo referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto.
- Latencia y throughput: no disponibles. Dependen de GPU, resolucion, pasos y offload segun la propia model card.
- Los pesos se resuelven por nombre de fichero exacto; si los ficheros se renombran o se mueven de subcarpeta, hay que editar los nodos cargadores.

## Comparativa con modelos similares

| Aspecto | AI-KSK/ksk-video-175-comfyui-workflows | Qwen-Image-Edit 2511 (modelo base de terceros) | Flujos ComfyUI de edicion de imagen en general |
|---|---|---|---|
| Tipo | Repositorio de grafos y notas | Modelo de edicion de imagen | Repositorios de terceros |
| Parametros | No disponible (no redistribuye pesos) | No disponible en la informacion proporcionada | Variable |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | Sin benchmarks publicados | No disponible en la informacion proporcionada | Variable |
| Licencia | Apache-2.0 para grafos (segun model card), metadata `other` | Terminos propios del autor del modelo | Variable |
| Disponibilidad | Repositorio HF con 0 descargas y 0 likes, espejos en ModelScope, Civitai y RunningHub | Publicado por terceros; enlazado indirectamente por el flujo | Depende de cada repositorio |

No se dispone de datos suficientes para una comparativa numerica con modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al usar modelos de edicion de imagen de terceros, los sesgos visuales de esos modelos se heredan.
- Alucinacion: no aplica en el sentido de modelos de lenguaje, pero la edicion puede alterar rasgos del personaje si la imagen de pose o la fuente no son coherentes.
- Limitaciones de idioma: la model card etiqueta el contenido como ingles; los nombres de fichero del grafo estan en chino y el tutorial de Bilibili tambien esta en chino.
- Restricciones de licencia: los grafos y notas se declaran Apache-2.0 segun la model card, pero la metadata del repositorio figura como `other`; los modelos referenciados tienen terminos propios y no se redistribuyen. Es necesario revisar cada licencia antes de un uso comercial.
- Los grafos resuelven los pesos por nombre de fichero exacto; renombrar ficheros rompe los cargadores (de forma silenciosa o visible segun el nodo).
- Los resultados dependen del hardware y de la build de ComfyUI: un grafo que funciona en una version puede fallar en otra sin cambiar el JSON.
- El repositorio pesa 0.0 GB y no incluye ningun peso; no es utilizable sin descargar por separado los siete modelos listados.
- El repositorio incluye un enlace de afiliado a la plataforma 88API; no afecta a la funcionalidad del flujo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-175-comfyui-workflows
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-175-comfyui-workflows
- Civitai (VNCCS Pose Studio + Qwen-Image-Edit-2511 JSON Workflow): https://civitai.com/models/3064858
- RunningHub (copia ejecutable): https://www.runninghub.ai/post/2072999254823837696?inviteCode=rh-v1111
- Recorrido en video (Bilibili, chino): https://www.bilibili.com/video/BV1iTcwzJEtD/
- Recorrido en video (YouTube): https://www.youtube.com/watch?v=iTMudoGSbBA
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
