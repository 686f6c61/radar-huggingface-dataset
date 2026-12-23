# AI-KSK/qwen-image-21-visual-prompt-reconstruction-310

## Resumen

AI-KSK/qwen-image-21-visual-prompt-reconstruction-310 no es un modelo de pesos, sino un repositorio de flujo de trabajo (workflow) para ComfyUI publicado por AI-KSK dentro de su serie "Episode 310". Contiene un unico grafo JSON de 18 nodos y 24 enlaces que implementa una reconstruccion de imagen asistida por prompt: combina descripcion visual, instrucciones de preservacion y generacion condicionada por imagen sobre los modelos Qwen-Image 2.1 y Qwen-Image-Edit.

El repositorio no entrena ni redistribuye pesos: los grafos referencian archivos de terceros por nombre exacto (`qwen_image_2.1_bf16.safetensors`, `qwen_image_2.1_vae_bf16.safetensors`, `qwen3vl_8b_fp8_scaled.safetensors` y un LoRA detailer `elusarcas-qwen2-1-detailer-v1.safetensors`). Su aportacion es el cableado de nodos, los ajustes y el registro de lo que fallo.

Es relevante ahora porque Qwen-Image 2.1 es una familia reciente de modelos de edicion de imagen y este tipo de repositorios muestra configuraciones reproducibles para tareas de reconstruccion y detallado de imagen en pipelines locales de ComfyUI. El tamano del repositorio es 0.0 GB, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de workflow; los grafos se apoyan en Qwen-Image y Qwen-Image-Edit) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se referencian pesos bf16 y fp8_scaled de terceros) |
| Idiomas soportados | Ingles y chino (segun etiquetas de la model card) |
| Licencia | Apache-2.0 para el contenido del repositorio; los pesos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | No se redistribuyen pesos; los grafos referencian archivos `.safetensors` de terceros |

## Arquitectura y entrenamiento

El repositorio no define ni entrena una arquitectura propia. Los grafos se construyen sobre Qwen-Image y Qwen-Image-Edit, modelos de terceros que AI-KSK no ha entrenado ni redistribuye. El grafo analizado contiene 18 nodos y 24 enlaces, con la siguiente composicion: `MathExpression|pysssss` x2, `CLIPLoader` x1, `VAELoader` x1, `EmptyLatentImage` x1, `GetImageSize` x1, `UNETLoader` x1, ademas de un nodo cargador de LoRA que permite intercambiar adaptadores sin recablear el grafo.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO, porque el repositorio no entrena modelos. La innovacion practica del repositorio es el propio cableado: un unico grafo que integra descripcion visual, instrucciones de preservacion e generacion condicionada por imagen, mantenido tal como se ejecuto, con los ajustes incomodos sin limpiar.

## Capacidades

- Reconstruccion de imagen asistida por prompt: combina descripcion visual e instrucciones de preservacion para regenerar o detallar una imagen de entrada.
- Generacion condicionada por imagen mediante Qwen-Image-Edit.
- Carga de LoRA intercambiable para adaptar el detallado sin recablear el grafo.
- Entrada de una o varias imagenes fijas y prompts de texto; salida en PNG.
- Soporte de idiomas ingles y chino segun las etiquetas declaradas.
- Ejecucion local en ComfyUI con nodos de terceros (`ComfyUI-Easy-Use`, `rgthree-comfy`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision conversacional mas alla del propio pipeline de imagen.

## Casos de uso

- Reconstruccion y detallado de imagenes fijas: cargar una imagen en el grafo y aplicar el LoRA detailer para recuperar o reforzar detalle fino antes de exportar el PNG final.
- Restauracion de imagenes con preservacion de contenido: usar las instrucciones de preservacion del grafo para mantener rostros, texto o composicion mientras se regeneran zonas degradadas.
- Iteracion rapida de prompts visuales: el nodo de descripcion visual permite generar prompts intermedios y ajustarlos antes de la generacion condicionada, reduciendo el numero de pasadas completas.
- Prototipado de pipelines de edicion de imagen en ComfyUI: servir como plantilla de 18 nodos para integrar Qwen-Image 2.1 y Qwen-Image-Edit en flujos propios.
- Experimentacion con adaptadores LoRA: el cargador de LoRA permite comparar variantes de detallado sin tocar el resto del grafo.
- Reproduccion de una ejecucion registrada: la imagen de portada del repositorio es un fotograma de la ejecucion grabada, util para validar que la configuracion local coincide con la documentada.
- Ejecucion en la nube sin instalacion local: las copias en RunningHub permiten lanzar el mismo grafo sin montar ComfyUI ni descargar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara explicitamente que no publica ningun benchmark de tiempo de reloj ("wall-clock") y que el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los pesos de terceros referenciados (Qwen-Image 2.1 en bf16, VAE en bf16 y Qwen3-VL 8B en fp8_scaled), cuya huella no se detalla en el repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el repositorio no indica si cabe en GPU consumer ni en que modelos.
- Despliegue: ComfyUI con build reciente, mas las extensiones `ComfyUI-Easy-Use` y `rgthree-comfy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que cualquier cifra sin GPU, resolucion, pasos y offload seria carente de sentido.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con pesos propios y la informacion proporcionada no incluye comparativas con otros workflows o repositorios equivalentes.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo: si los archivos locales se renombran o se colocan en otra subcarpeta, los cargadores fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun el autor.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El titulo de la fuente menciona 15 grupos de ejemplo, pero no son 15 archivos de workflow independientes ni pruebas verificadas nuevas; el repositorio contiene un unico archivo de workflow.
- Los pesos referenciados son de terceros y no se redistribuyen; su uso queda sujeto a los terminos de sus autores, no a la licencia Apache-2.0 del repositorio.
- La licencia Apache-2.0 cubre solo los grafos y notas del repositorio.
- No hay datos de sesgos, riesgo de alucinacion ni limitaciones de contexto porque el repositorio no expone un modelo de lenguaje con esos parametros.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no forma parte tecnica del workflow.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/qwen-image-21-visual-prompt-reconstruction-310
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1SxaT6nEvk/
- Tutorial en YouTube: https://www.youtube.com/watch?v=-80Jf67eOF8
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2102985000311418882?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2103123291263606786?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Plataforma API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
