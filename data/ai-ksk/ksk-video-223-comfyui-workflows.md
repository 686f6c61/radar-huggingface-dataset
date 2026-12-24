# AI-KSK/ksk-video-223-comfyui-workflows

## Resumen

AI-KSK/ksk-video-223-comfyui-workflows es un repositorio de flujos de trabajo de ComfyUI publicado por AI-KSK dentro de la serie Episodio 223, centrado en la generacion de video a partir de imagen y en la creacion de avatares digitales (digital humans) con sincronizacion labial guiada por audio y clonacion de voz. No contiene pesos de modelo: redistribuye dos grafos JSON (78 y 71 nodos respectivamente) mas cinco imagenes de portada, y hace referencia a pesos de terceros que el usuario debe descargar por su cuenta.

Los grafos se construyen sobre el stack LTX-2, con un codificador de texto Gemma-3 de 12B y variantes destiladas de LTX 2.3 de 22B, junto con LoRA de aceleracion, upscaler espacial x2, un modelo de separacion de audio (MelBandRoFormer) y un LoRA de control de movimiento. Es relevante ahora porque documenta la actualizacion a LTX 2.3 distilled 1.1 como sustituto directo (swap de loader, eliminacion del LoRA de aceleracion, mantenimiento de VBVR), reportando mejoras en el movimiento de boca de avatares digitales y en la estabilidad del image-to-video, algo de interes inmediato para quien ya tiene pipelines de video generativo montados en ComfyUI.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara pipeline, ocupa 0.0 GB y su licencia es "other"; el codigo de los grafos y las notas se publican bajo Apache-2.0 segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: son grafos de ComfyUI sobre LTX-2 (stack de video) con codificador de texto Gemma-3 |
| Parametros totales | No disponible (pesos de terceros referenciados, no redistribuidos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se referencia un audio encoder en fp16 y un LoRA en rango 32 y otro en rango 384) |
| Idiomas soportados | Ingles (segun metadatos); los walkthroughs del autor estan en chino |
| Licencia | other (grafos y notas bajo Apache-2.0; los pesos referenciados tienen sus propios terminos) |
| Formato de pesos | safetensors en los ficheros referenciados por los grafos; los artefactos del repo son JSON de ComfyUI y PNG/MP4 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los grafos encadenan nodos nativos de LTX-2 en ComfyUI alrededor de modelos de terceros, principalmente `ltx-2.3-22b-dev.safetensors`, `ltx-2.3-22b-distilled-1.1.safetensors` y su LoRA de aceleracion `ltx-2.3-22b-distilled-lora-384.safetensors`, mas el codificador `gemma_3_12B_it.safetensors`. A esto se suman `Ltx2.3-Licon-VBVR-I2V-96000-R32.safetensors` (LoRA de image-to-video para efectos de primer y ultimo fotograma), `ltx-2.3-22b-ic-lora-motion-track-control-ref0.5.safetensors` (control de trayectoria de movimiento), `ltx-2.3-spatial-upscaler-x2-1.0.safetensors` (etapa de reescalado espacial x2) y `MelBandRoformer_fp16.safetensors` para separacion o aislado de audio.

La composicion de nodos de los grafos analizados incluye seis instancias de cada uno de `PrimitiveFloat`, `KSamplerSelect`, `ManualSigmas`, `RandomNoise`, `CFGGuider` y `LTXVConcatAVLatent`, lo que refleja que las latentes de audio y video se concatenan y se muestrean con sigmas manuales predefinidas, no con schedulers automaticos. Hay cinco nodos cargadores de LoRA, de modo que los adaptadores pueden intercambiarse sin reconectar el grafo. La innovacion practica del episodio es la migracion a LTX 2.3 distilled 1.1 como sustituto directo: cambiar el loader, quitar el LoRA de aceleracion y conservar el LoRA VBVR.

## Capacidades

- Generacion de video a partir de una o varias imagenes fijas (image-to-video), incluida la ruta de primer y ultimo fotograma con el LoRA VBVR.
- Avatares digitales con sincronizacion labial guiada por audio.
- Clonacion de voz y comparativa de tres vias entre metodos de clonacion dentro del episodio.
- Etapa dedicada de reescalado y restauracion espacial x2.
- Repintado enmascarado (masked repaint) para corregir zonas concretas sin regenerar el plano completo.
- Montaje final a MP4 mediante VideoHelperSuite (`VHS_VideoCombine`) y exportacion de PNG.
- Prompts de texto en ingles procesados por el codificador Gemma-3 de 12B.
- Acepta como entradas imagenes fijas, pista de audio y prompts de texto; no hay soporte declarado de tool calling, function calling ni agentes, por tratarse de un pipeline de difusion de video y no de un LLM conversacional.

## Casos de uso

- Generacion de planos image-to-video con primer y ultimo fotograma: el grafo `LTX 2.3 1.1 + VBVR 多图首尾帧.json` (78 nodos) encadena sus dos fotogramas clave y deja que el LoRA VBVR interpole el movimiento, util para transiciones controladas en piezas de marketing.
- Avatares digitales para formacion interna: el grafo `LTX 2.3 1.1 + VBVR 数字人.json` (71 nodos) sincroniza la boca con una pista de audio grabada, de modo que un guion en off se convierte en un presentador animado sin rodaje.
- Localizacion de video corporativo con clonacion de voz: la comparativa de tres vias del episodio permite decidir que metodo de clonacion usar antes de escalar la produccion de variantes de un mismo plano.
- Doblaje y postsincronizacion: separando el audio con `MelBandRoformer_fp16.safetensors` y regenerando el video con la nueva pista, se rehacen labios y voz de un clip existente.
- Retoque de tomas fallidas con masked repaint: en lugar de volver a renderizar todo el plano, se repinta solo la region enmascarada, lo que reduce el tiempo de iteracion en grafos encadenados.
- Prototipado de storyboards animados: con una imagen fija por escena y prompt en ingles se obtienen clips cortos antes de decidir que escenas merecen produccion completa.
- Automatizacion de contenido social: el pipeline completo (image-to-video, upscale y montaje MP4) se puede ejecutar por lotes desde ComfyUI con seeds fijas, generando variantes repetibles de un mismo anuncio.
- Control de movimiento en tomas de producto: el LoRA `ltx-2.3-22b-ic-lora-motion-track-control-ref0.5.safetensors` permite marcar la trayectoria del objeto y mantenerla estable durante el clip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica tiempos de ejecucion medidos y que el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Los pesos de referencia incluyen un modelo de video de 22B y un codificador de texto de 12B, combinacion que en la practica exige capacidades de gama alta o estrategias de offload.
- GPU recomendadas: no disponible. El repositorio no indica modelos de GPU probados; enlaza copias ejecutables en RunningHub, lo que sugiere ejecucion en plataforma en la nube.
- Cabe en GPU consumer: no disponible; no hay confirmacion en la documentacion.
- Opciones de despliegue: ComfyUI (build reciente), con las extensiones ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use, ComfyUI-LayerStyle y los nodos nativos de LTX-2. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponible. El autor descarta publicar numeros sin especificar GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible: el repositorio no incluye datos de rendimiento ni comparaciones cuantitativas con otros pipelines de video o de avatares digitales, mas alla de la comparativa cualitativa de tres metodos de clonacion de voz mencionada en el episodio.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero: si se renombran o se colocan en otra subcarpeta, los loaders fallan, de forma silenciosa o ruidosa segun el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version: un grafo que funciona en una build de ComfyUI puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos; cada modelo referenciado se rige por sus propios terminos, por lo que el uso comercial debe verificarse fichero por fichero.
- La licencia declarada en Hugging Face es "other": Apache-2.0 se aplica solo a los grafos y notas de AI-KSK, no a los modelos de terceros.
- Solo se declara soporte de ingles; los walkthroughs y algunos nombres de fichero estan en chino, lo que complica el mantenimiento.
- Los ficheros publicados son exactamente los ejecutados, con ajustes no depurados incluidos: no cabe esperar una version optimizada.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni validacion comunitaria; la evidencia de funcionamiento son las portadas del episodio y las copias en RunningHub.
- Riesgo de alucinacion visual y de artefactos en manos y texto no documentado; la documentacion no menciona evaluaciones de calidad subjetiva.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-223-comfyui-workflows
- Walkthrough en Bilibili (en chino): https://www.bilibili.com/video/BV17Td5BgETn/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=fRRc0RnsoQo
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999092667850752?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999094286852096?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999095406731264?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-223-comfyui-workflows
- Civitai (grafo de avatar digital): https://civitai.com/models/3066066
- Civitai (grafo de primer y ultimo fotograma): https://civitai.com/models/3066067
- Plataforma de API 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
