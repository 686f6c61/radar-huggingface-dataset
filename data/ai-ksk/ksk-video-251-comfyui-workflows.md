# AI-KSK/ksk-video-251-comfyui-workflows

## Resumen

AI-KSK/ksk-video-251-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK dentro de su serie "Episode 251". El paquete contiene dos grafos JSON orientados a la generacion de avatares digitales ("digital humans") a partir de audio, con soporte para continuacion en bucle, cortes entre multiples imagenes y salida a 720p, todo ello construido sobre el modelo LongCat Avatar 1.5 y nodos de terceros.

El repositorio no entrena ni redistribuye pesos: los grafos referencian por nombre de fichero modelos externos como `LongCat-Avatar-15_bf16.safetensors`, el VAE de Wan 2.1, el encoder de texto `umt5-xxl` y el encoder de audio `whisper_large_v3`. Su relevancia practica radica en que ofrece una configuracion funcional y verificada de un pipeline complejo de generacion de video con avatar, algo que suele requerir ajustes manuales de decenas de nodos.

Los grafos suman 407 nodos repartidos en dos ficheros (`LongCat Avatar 单图循环数字人.json` con 210 nodos y `LongCat Avatar 多图切镜数字人.json` con 197) y se acompanan de seis imagenes de portada extraidas de una ejecucion real. El repositorio ocupa 0.0 GB y no contiene pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: paquete de workflows ComfyUI (grafos JSON) sobre nodos de terceros |
| Parametros totales | No disponible (los pesos referenciados son de terceros y no se redistribuyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica a un grafo de ComfyUI) |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos en bf16 y fp16) |
| Idiomas soportados | Ingles (etiqueta `language: en`); los nombres de fichero incluyen caracteres chinos |
| Licencia | `other` en la metadata; el contenido propio del repositorio (grafos y notas) se declara Apache-2.0, los modelos referenciados mantienen sus propias licencias |
| Formato de pesos | No aplica al repositorio; los grafos esperan ficheros `.safetensors` (`LongCat-Avatar-15_bf16.safetensors`, `LongCat-Avatar-15_dmd_distill_lora_rank128_bf16.safetensors`, `Wan2_1_VAE_bf16.safetensors`, `umt5-xxl-enc-bf16.safetensors`, `whisper_large_v3_encoder_fp16.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no contiene ningun modelo entrenado. Se trata de dos grafos de ComfyUI que orquestan nodos de terceros para generar video de avatar digital a partir de audio. La composicion de nodos de los grafos analizados es: `Note` x208, `WanVideoEncode` x22, `ImageResizeKJv2` x20, `ShowAnything|Mie` x20, `INTConstant` x20 y `LoadImage` x20, entre otros. El montaje final del MP4 se realiza mediante `VHS_VideoCombine` de VideoHelperSuite.

La logica del grafo se apoya en un nodo de conmutacion ("switch-driven") que permite alternar entre tres modos de operacion: conduccion por audio, continuacion en bucle y cortes duros entre varias imagenes. Los modelos subyacentes (LongCat Avatar 1.5, VAE de Wan 2.1, encoder de texto umt5-xxl y encoder de audio Whisper large v3) son releases de terceros que el autor no ha entrenado ni redistribuye. No se documenta ningun proceso de entrenamiento, dataset ni tecnica de ajuste propia del autor.

## Capacidades

- Generacion de video de avatar digital conducido por audio: el grafo toma una o varias imagenes fijas y una pista de audio y produce un video MP4 con el personaje animado.
- Continuacion en bucle (loop continuation): el grafo de un solo grafo (`单图循环数字人`) permite encadenar la animacion para mantener la continuidad del avatar.
- Cortes entre multiples imagenes (multi-image switching): el segundo grafo (`多图切镜数字人`) permite alternar entre varias imagenes con cortes duros.
- Salida a 720p: los flujos estan configurados para renderizar a resolucion 720p.
- Entradas declaradas: una o mas imagenes fijas, una pista de audio y prompts de texto.
- Salida: video MP4 mediante `VHS_VideoCombine`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision general; el alcance es exclusivamente generacion de video de avatar.

## Casos de uso

- Avatares para presentadores virtuales de video corto: el grafo de un solo grafo permite generar un presentador animado a partir de una foto y una locucion de audio, con continuacion en bucle para videos de duracion arbitraria.
- Locuciones para formacion y e-learning: se introduce una imagen del formador y el audio de la leccion, y el flujo produce un video 720p listo para publicar en una plataforma de cursos.
- Contenido de marketing con cambios de plano: el grafo de multiples imagenes permite alternar entre varias fotos del personaje o del producto con cortes duros, util para piezas promocionales cortas.
- Prototipado de personajes para videojuegos o animacion: permite validar rapidamente como se mueve un personaje 2D a partir de una imagen fija y una locucion antes de invertir en produccion.
- Doblaje y localizacion de video: se puede sustituir la pista de audio de un video existente por una locucion en otro idioma y regenerar el avatar sincronizado con el nuevo audio.
- Automatizacion de publicaciones en redes: al ser grafos de ComfyUI, se pueden encadenar con scripts que inyecten imagenes y audios desde una cola y generen videos en lote sin intervencion manual.
- Demostraciones tecnicas de pipelines de avatar: el repositorio sirve como referencia reproducible para equipos que quieran montar su propio flujo de avatar digital sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se publica ningun benchmark de tiempo de reloj ("No wall-clock benchmark is published with this repository") y que el rendimiento depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende de los pesos de terceros referenciados (LongCat Avatar 1.5 en bf16, VAE de Wan 2.1 en bf16, umt5-xxl en bf16 y Whisper large v3 en fp16), cuyo consumo concreto no se detalla.
- GPU recomendadas: no disponible. La model card solo indica que el rendimiento depende de la GPU y de la configuracion de offload, sin especificar modelos.
- Cabe en GPU de consumo: no disponible; no se indica si el pipeline completo cabe en tarjetas consumer.
- Opciones de despliegue: ComfyUI con los nodos ComfyUI-WanVideoWrapper, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use y Comfyroll. Tambien existen copias ejecutables en RunningHub (tres enlaces) y un paquete en Quark drive.
- Latencia y throughput estimados: no disponible; la model card declina publicar cifras sin parametros de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio es un paquete de workflows de ComfyUI, no un modelo, y la informacion proporcionada no incluye comparativas con otros paquetes de workflows de avatar digital ni con los modelos subyacentes (LongCat Avatar 1.5, Wan 2.1). Como referencia de categoria, los grafos compiten con otros pipelines de avatar digital para ComfyUI, pero no se aportan datos comparativos en la documentacion disponible.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero: si los ficheros se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es el fallo mas habitual documentado.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos: el usuario debe obtener los modelos de terceros por su cuenta y respetar sus licencias respectivas.
- La licencia de la metadata es `other`; el contenido propio (grafos y notas) se declara Apache-2.0, pero los modelos referenciados tienen sus propios terminos, lo que condiciona el uso comercial del pipeline completo.
- El idioma declarado es ingles; los nombres de fichero estan en chino, lo que puede complicar el manejo en entornos con problemas de codificacion.
- No se publican benchmarks de rendimiento ni cifras de latencia, por lo que no es posible estimar coste de inferencia sin probar el pipeline.
- Riesgo de alucinacion y sesgos: no aplica de forma directa al ser un grafo de generacion de video; no obstante, los modelos subyacentes de terceros pueden introducir artefactos visuales, inconsistencias de identidad del avatar y sesgos propios de sus datos de entrenamiento, no documentados en este repositorio.
- Los grafos se conservan tal como se exportaron, con la disposicion original de nodos y ajustes no depurados, lo que puede dificultar su mantenimiento.
- El repositorio incluye un enlace de afiliado a la plataforma 88API; el autor declara que puede recibir comision por registros.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-251-comfyui-workflows
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-251-comfyui-workflows
- Civitai (grafo de multiples imagenes): https://civitai.com/models/3066107
- Civitai (grafo de un solo grafo): https://civitai.com/models/3066108
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1gdG161EYB/
- Tutorial en YouTube: https://www.youtube.com/watch?v=jTgtq_YCBNU
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2059604643877056514?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2059633182730973185?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2072998928523763712?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/170b55d0eb09
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
