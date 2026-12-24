# AI-KSK/ksk-video-233-comfyui-workflows

## Resumen

AI-KSK Episode 233 es un paquete de cinco grafos de ComfyUI (archivos JSON) para generacion de video texto-a-video e imagen-a-video construidos sobre el stack LTX-2.3. No es un modelo de pesos: el repositorio no contiene checkpoints propios (0,0 GB) ni redistribuye los modelos de terceros que los grafos cargan por nombre de fichero exacto. Su aportacion es el cableado, los ajustes de nodos y la documentacion de fallos de una suite de produccion denominada "LTX 2.3 Production Suite 2.0", con tres niveles de renderizado (three-tier rendering) y Prompt Relay.

Los grafos estan orientados a tareas de produccion concretas: digital humano con sincronizacion labial por audio, imagen-a-video, generacion de fotogramas inicial y final a partir de multiples imagenes y una variante "uno a cuatro". Incluyen un LoRA de razonamiento VBVR de 390K, el upscaler espacial x2 1.1 y un codificador de texto Gemma-3 de 12B.

Es relevante ahora porque documenta una combinacion funcional completa sobre LTX-2 de 19B y 22B en ComfyUI con nodos nativos LTX-2, lo que sirve como referencia reproducible de configuracion para pipelines de video corto; las limitaciones son explicitamente reconocidas por el autor (dependencia de nombres exactos de fichero y de version de ComfyUI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de ComfyUI sobre el stack LTX-2 (modelo de video 19B/22B con codificador de texto Gemma-3 12B); no es un modelo entrenado por el autor |
| Parametros totales | No disponible como modelo propio; los checkpoints referenciados son de terceros: `ltx-2.3-22b-dev.safetensors`, `ltx-2.3-22b-distilled-1.1.safetensors`, `LTX2.3_Crisp_Enhance.safetensors` y LoRA VBVR de 390K y 96000 (rank 32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos usan safetensors; `MelBandRoformer_fp16.safetensors` explicita fp16 en su nombre) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other`: contenido del repositorio (grafos y notas) bajo Apache-2.0 segun la model card; pesos de terceros bajo sus propias condiciones |
| Formato de pesos | JSON de grafos ComfyUI (.json) y MP4/PNG de salida; los pesos referenciados son `.safetensors` |

## Arquitectura y entrenamiento

El repositorio contiene cinco grafos exportados de ComfyUI con un total de 363 nodos, que se apoyan en LTX-2 (stack de video LTX-2 19B/22B) con codificador de texto Gemma-3 12B. La composicion de nodos repetida en cada grafo es KSamplerSelect x15, ManualSigmas x15, RandomNoise x15, LTXVConcatAVLatent x15, CFGGuider x15 y SamplerCustomAdvanced x15, ademas de 11 nodos de carga de LoRA que permiten intercambiar adaptadores sin recablear el grafo.

El autor no entrena ni redistribuye modelos: aporta el cableado, los parametros de los nodos fijados manualmente (sigmas manuales, guiado CFG) y un registro de configuraciones que fallaron. Se referencian checkpoints de terceros como `ltx-2.3-22b-dev`, `ltx-2.3-22b-distilled-1.1`, un LoRA de destilacion de 384, un LoRA de control de motion track, el upscaler espacial x2 1.1, el LoRA VBVR-I2V de 390K rank 32 y MelBandRoformer fp16 para separacion de audio. No hay datos de numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO, pues es un repositorio de grafos.

## Capacidades

- Generacion de video texto-a-video (pipeline `text-to-video`).
- Generacion de video imagen-a-video (I2V) a partir de fotogramas iniciales y finales, con variante de multi-imagen.
- Digital humano con sincronizacion labial guiada por pista de audio (lip sync), y una variante sin audio.
- Renderizado en tres niveles (three-tier rendering) con etapa dedicada de upscale y restauracion.
- Prompt Relay para encadenamiento de prompts a lo largo del renderizado.
- Repintado con mascara (masked repaint) y ensamblado de MP4 mediante `VHS_VideoCombine`.
- Carga de adaptadores LoRA por nodo, swappable sin recomponer el grafo.
- Composicion de audio y video latentes (`LTXVConcatAVLatent`) y separacion de audio con MelBandRoformer.
- Salidas en video MP4 y en imagenes PNG.

## Casos de uso

- Publicacion de video corto a partir de una sola imagen: se carga el grafo de imagen-a-video y se obtiene una secuencia con el upscaler x2 aplicado en la etapa final, uti l para creadores que necesitan consistencia de encuadre.
- Clips de presentacion con locucion: el grafo de digital humano con audio permite sincronizar la boca con la voz grabada, util para piezas de formacion o explicaciones de producto.
- Transiciones entre dos imagenes (fotograma inicial y final): el grafo de multi-imagen interpola el movimiento entre la imagen de partida y la de llegada, aplicable a teasers de catalogo.
- Variantes "uno a cuatro" para redes sociales: el grafo de 92 nodos permite unir varias imagenes en una secuencia coherente, reducido trabajo de montaje.
- Prototipado de conceptos audiovisuales: la combinacion Prompt Relay y sigmas manuales permite iterar el estilo sin regenerar de cero, ahorrando tiempo de GPU.
- Restauracion y escalado de planos: la etapa de upscale y restauracion (`ltx-2.3-spatial-upscaler-x2-1.1`) sirve para realzar material generado a baja resolucion antes de ensamblar el MP4 final.
- Reproduccion reproducible de una animacion: cada grafo guarda la semilla y los parametros usados, lo que permite re-ejecutar una escena exacta y cambiar solo una variable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no hay mediciones wall-clock ni latencia: el rendimiento depende de GPU, resolucion, numero de pasos y configuracion de offload.

## Requisitos de hardware

- VRAM estimada: no disponible como dato del autor; en general, modelos de video de 19B-22B en safetensors requieren varias decenas de GB en precision completa y dependen del quantization/offload de ComfyUI.
- GPU recomendadas: no disponibles; el desarrollo de LTX-2.3 requiere GPU de gama alta para el stack 22B con Gemma-3 12B como codificador.
- Consumer GPU: no confirmado; la combinacion de checkpoint 22B mas Gemma-3 12B y upscaler x2 excede habitualmente la VRAM de una sola tarjeta de gama de consumo, por lo que suele requerir offload o GPUs de 24 GB o superiores.
- Despliegue: ComfyUI (build reciente) con nodos nativos LTX-2, plus VideoHelperSuite, KJNodes, Easy-Use y LayerStyle. Existen copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; dependen de resolucion, pasos y offload.

## Comparativa con modelos similares

| Aspecto | AI-KSK Episode 233 (grafos LTX-2.3) | LTX-2.3 (checkpoints) | Otros stacks video-2 (Wan/Hunyuan Video) |
|---|---|---|---|
| Tipo | Suite de grafos ComfyUI | Modelo de video base | Modelos de video base |
| Parametros | No disponible (usa checkpoints 19B/22B) | 19B/22B | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | No disponible | No disponible | No disponible |
| Licencia | Apache-2.0 para grafos; `other` en HF | Terceros | Terceros |
| Disponibilidad | JSON en HF, ModelScope, Civitai y RunningHub | Safetensors de terceros | No disponible |

Al no existir datos publicados de rendimiento ni de parametros propios en la informacion, la comparativa solo puede establecerse a nivel de tipo de artefacto y licencia.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si se renombran o se colocan en otra carpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo, siendo la causa mas frecuente de ejecucion fallida.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o estilo a la vez.
- Resultados dependientes de hardware y version de ComfyUI: un grafo correcto en una build puede fallar en otra sin cambios en el JSON.
- No hay mediciones de rendimiento; cualquier promesa de velocidad o calidad seria especulacion.
- Licencia `other`: no aclara permisos de uso comercial de los pesos de terceros referenciados; solo el contenido del repo esta marcado como Apache-2.0.
- El contenido textual de los grafos y de la model card esta en chino para los ficheros de workflow, lo que puede obstaculizar la trazabilidad de rutas y parametros si no se domina el idioma.
- Riesgo de alucinacion y sesgos del modelo subyacente LTX-2 no documentados en la informacion.
- No es un modelo entrenado por el autor; no debe atribuirse al mismo repositorio legitimidad sobre los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-233-comfyui-workflows
- Walkthrough en Bilibili: https://www.bilibili.com/video/BV1uhRyBGEFi/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=1oVIWDqje-E
- Copia ejecutable RunningHub 1: https://www.runninghub.ai/post/2050912405437333506?inviteCode=rh-v1111
- Copia ejecutable RunningHub 2: https://www.runninghub.ai/post/2072999030323716096?inviteCode=rh-v1111
- Copia ejecutable RunningHub 3: https://www.runninghub.ai/post/2072999032622194688?inviteCode=rh-v1111
- Copia ejecutable RunningHub 4: https://www.runninghub.ai/post/2072999033297477632?inviteCode=rh-v1111
- Copia ejecutable RunningHub 5: https://www.runninghub.ai/post/2072999034278944768?inviteCode=rh-v1111
- Bundle en Quark: https://pan.quark.cn/s/20c6f6f8d87b
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-233-comfyui-workflows
- Civitai (digital humano): https://civitai.com/models/3066084
- Civitai (imagen-a-video): https://civitai.com/models/3066085
