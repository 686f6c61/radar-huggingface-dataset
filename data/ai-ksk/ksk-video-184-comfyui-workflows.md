# AI-KSK/ksk-video-184-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-184-comfyui-workflows` no es un modelo de IA, sino un repositorio de grafos de ComfyUI publicados por el creador AI-KSK dentro de su serie episodica (episodio 184). Contiene tres flujos de trabajo JSON para edicion de imagen sobre FireRed Image Edit 1.0, que a su vez se apoya en los modelos Qwen-Image y en un acelerador Lightning LoRA de 8 pasos. El repositorio no aloja pesos: solo incluye los grafos exportados y seis imagenes de portada extraidas de la ejecucion real.

El valor practico del repositorio esta en el cableado del grafo y en los ajustes documentados, no en un modelo entrenado por AI-KSK. Los tres grafos cubren tres rutas: edicion de una imagen con control anti-deriva (conserva estable las regiones no editadas mediante un latente de referencia), edicion divergente con mayor libertad de cambio a costa de la similitud facial, y edicion con dos imagenes de entrada. El repositorio esta en ingles, con licencia `other`, sin descargas ni likes, y con un tamano declarado de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de grafos ComfyUI; los grafos se construyen sobre modelos Qwen-Image) |
| Parametros totales | no disponible (no se redistribuyen pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8_e4m3fn (FireRed Image Edit 1.0), bf16 (Lightning LoRA), fp8_scaled (qwen_2.5_vl_7b) |
| Idiomas soportados | en |
| Licencia | other (contenido del repositorio: grafos y notas bajo Apache-2.0 segun la model card; los modelos referenciados tienen sus propios terminos) |
| Formato de pesos | no se incluyen pesos; los grafos referencian safetensors externos |

## Arquitectura y entrenamiento

Este repositorio no incluye ningun entrenamiento ni arquitectura propia: es un conjunto de tres grafos ComfyUI exportados que orquestan modelos de terceros. La model card indica explicitamente que AI-KSK no entreno ni redistribuye los pesos, y que su aportacion es el cableado, los ajustes y el registro de lo que fallo. Los grafos se apoyan en Qwen-Image (concretamente los modelos de edicion Qwen-Image-Edit) junto con FireRed Image Edit 1.0 y un acelerador Lightning LoRA de 8 pasos.

La composicion de nodos de los grafos analizados (85 nodos en total) es: `LoadImage` x10, `ImageScaleToTotalPixels` x9, `TextEncodeQwenImageEditPlus` x6, `FluxKontextMultiReferenceLatentMethod` x4, `CLIPLoader` x3, `ModelSamplingAuraFlow` x3 y tres nodos cargadores de LoRA. Se referencian cuatro archivos de pesos: `FireRed-Image-Edit-1.0_fp8_e4m3fn.safetensors`, `Qwen-Image-Lightning-8steps-V2.0 bf16.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors` y `qwen_image_vae.safetensors`. Los grafos resuelven estos archivos por nombre exacto, por lo que un renombrado o una ubicacion distinta provoca fallos en los cargadores.

## Capacidades

- Edicion de imagen a partir de una o dos imagenes de entrada y una instruccion en texto.
- Ruta anti-deriva: mantiene estables las regiones no editadas mediante un latente de referencia.
- Ruta divergente: permite cambios mayores en la imagen, con menor similitud facial como contrapartida.
- Ruta de dos imagenes: edicion combinando dos imagenes de entrada como referencia.
- Aceleracion de muestreo a 8 pasos mediante Lightning LoRA.
- Encadenamiento de etapas con nodos de previsualizacion intermedia para depurar por fase.
- Intercambio de adaptadores LoRA sin recablear el grafo (tres cargadores de LoRA).
- Generacion de salida en PNG.
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades de audio o video pese al nombre del repositorio.

## Casos de uso

- Edicion de retratos con control de identidad: usar el grafo anti-deriva con una foto y una instruccion concreta, de modo que el latente de referencia mantenga intactas las zonas no editadas y reduzca la deriva del rostro.
- Restyling agresivo o cambios de fondo: usar el grafo divergente cuando interesa una transformacion amplia de la imagen, aceptando la perdida de similitud facial.
- Composicion entre dos imagenes: usar el grafo de doble imagen para editar combinando una imagen de sujeto y otra de referencia o escenario.
- Prototipado rapido en estudios de diseno: ejecutar los grafos con el Lightning LoRA de 8 pasos para obtener iteraciones en pocos pasos y comparar variantes antes de comprometerse con un render mas pesado.
- Documentacion y reproduccion de experimentos: los grafos conservan la configuracion original junto con la semilla registrada, de modo que otro usuario puede reproducir la misma ejecucion.
- Despliegue en ComfyUI local: integrar los JSON en una instalacion de ComfyUI con rgthree-comfy para disponer de un pipeline de edicion reproducible por carpeta de proyecto.
- Ejecucion en la nube sin GPU local: usar las copias listas para ejecutar publicadas en RunningHub enlazadas desde la model card, que corresponden a la misma compilacion de los grafos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no publica ninguna medicion de tiempo de ejecucion y que el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Los pesos referenciados emplean fp8_e4m3fn para el modelo de edicion, bf16 para el LoRA y fp8_scaled para el codificador de texto, lo que reduce el consumo respecto a versiones en fp16/bf16 completas.
- GPU recomendadas: no disponible. El repositorio no documenta ninguna GPU de referencia ni valores de latencia.
- Compatibilidad con GPU de consumo: no disponible; no hay datos confirmados.
- Opciones de despliegue: ComfyUI (compilacion reciente) con la extension rgthree-comfy, y ejecucion remota mediante las copias en RunningHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este repositorio (AI-KSK ep. 184) | Modelo base FireRed Image Edit 1.0 | Modelos Qwen-Image-Edit | Flujos ComfyUI convencionales de edicion |
|---|---|---|---|---|
| Tipo | Grafos ComfyUI (JSON) | Modelo de edicion de imagen | Modelos de edicion de imagen | Grafos de la comunidad |
| Pesos incluidos | No | Distribuidos por su autor | Distribuidos por Qwen | Varian entre autores |
| Parametros | no disponible | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Rendimiento | Sin benchmark publicado | no disponible | no disponible | no disponible |
| Licencia | other (grafos Apache-2.0) | Terminos propios | Terminos propios | Varia |
| Disponibilidad | Hugging Face, ModelScope, Civitai, RunningHub | Hugging Face | Hugging Face | Civitai, GitHub |

Los datos de parametros, contexto y rendimiento de los modelos base no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a tipo de artefacto, pesos y licencia.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; un archivo renombrado o movido de subcarpeta rompe los cargadores, en silencio o de forma visible segun el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la model card recomienda cargar un movimiento o un estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una compilacion puede fallar en otra sin cambiar el JSON.
- El grafo divergente reduce la similitud facial por diseno; no es adecuado cuando la identidad debe preservarse.
- La licencia del repositorio figura como `other`: el contenido propio se declara Apache-2.0, pero los modelos de terceros referenciados tienen sus propios terminos que deben revisarse antes de un uso comercial.
- No se publica ninguna medicion de rendimiento ni requisito de hardware; cualquier estimacion de VRAM o latencia es una extrapolacion no verificada.
- El repositorio no contiene pesos, por lo que el usuario debe obtener FireRed Image Edit 1.0, Qwen-Image Lightning, Qwen 2.5 VL 7B y el VAE de Qwen-Image por su cuenta.
- Uso de LoRA de aceleracion de 8 pasos: puede degradar la calidad frente a un muestreo con mas pasos, aunque la model card no cuantifica la perdida.
- El nombre del repositorio alude a video, pero los grafos documentados cubren edicion de imagen, no video.
- La model card incluye un enlace de afiliado (88API) con divulgacion de comisiones; no afecta al funcionamiento del modelo, pero conviene tenerlo presente al seguir los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-184-comfyui-workflows
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-184-comfyui-workflows
- Civitai · FireRed Image Edit 1.0单图编辑防偏移: https://civitai.com/models/3066139
- Civitai · FireRed Image Edit 1.0双图编辑: https://civitai.com/models/3066140
- Civitai · FireRed Image Edit 1.0单图编辑发散: https://civitai.com/models/3066141
- RunningHub (copia ejecutable 1): https://www.runninghub.ai/post/2072999237144846336?inviteCode=rh-v1111
- RunningHub (copia ejecutable 2): https://www.runninghub.ai/post/2072999237602025472?inviteCode=rh-v1111
- RunningHub (copia ejecutable 3): https://www.runninghub.ai/post/2072999238264725504?inviteCode=rh-v1111
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1R3ZBBrEik/
- Tutorial en YouTube: https://www.youtube.com/watch?v=luvedSu-t_I
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
