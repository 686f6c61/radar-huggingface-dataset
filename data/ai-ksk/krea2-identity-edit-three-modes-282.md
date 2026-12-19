# AI-KSK/krea2-identity-edit-three-modes-282

## Resumen

AI-KSK/krea2-identity-edit-three-modes-282 es un repositorio de flujos de trabajo para ComfyUI publicado por el usuario AI-KSK dentro de su serie "AI-KSK Episode 282". No contiene pesos de modelo: distribuye tres grafos JSON (24, 22 y 22 nodos respectivamente, 68 nodos en total) que implementan tres modos de edicion de imagen sobre el mismo LoRA de edicion de identidad, Krea 2 Identity Edit v1.2: edicion de una sola imagen, edicion de una sola imagen con mascara y edicion con dos imagenes de referencia.

Los grafos se construyen sobre los modelos de imagen Qwen-Image (Qwen-Image-Edit), de terceros, y referencian por nombre de fichero exacto `krea2_identity_edit_v1_2_fp16.safetensors`, `krea2_turbo_fp8_scaled.safetensors`, `qwen3vl_4b_fp8_scaled.safetensors` y `qwen_image_HDR_vae_fp32_comfy.safetensors`. El valor del repositorio no es un modelo nuevo, sino la configuracion concreta de nodos, ajustes y registro de fallos de una ejecucion real, lo que resulta relevante para quien quiera reproducir un pipeline de edicion de identidad en ComfyUI sin partir de cero.

El tamano del repositorio es de 0,0 GB, con 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado ningun benchmark de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio contiene grafos de ComfyUI, no un modelo. Los grafos se apoyan en modelos Qwen-Image / Qwen-Image-Edit de terceros |
| Parametros totales | No disponible (no se redistribuyen pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los grafos referencian ficheros fp16, fp8_scaled y fp32 (VAE); no se documentan otras cuantizaciones |
| Idiomas soportados | en, zh (segun etiquetas de la model card) |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); los modelos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | No aplica al repositorio; los grafos referencian ficheros `.safetensors` de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica ningun modelo. Su contenido son tres grafos de ComfyUI exportados, con 24, 22 y 22 nodos, que comparten la misma base (Krea 2 Identity Edit v1.2 LoRA sobre Qwen-Image-Edit) y difieren unicamente en como se alimenta la imagen de referencia y en como se restringe la edicion.

La composicion de nodos de los grafos analizados es: `Note` x10, `Krea2EditGroundedEncode` x6, `VAEEncode` x5, `LoadImage` x5, `KSampler` x3 y `VAEDecode` x3. Incluyen tres nodos cargadores de LoRA, de modo que los adaptadores pueden intercambiarse sin recablear el grafo, y una etapa dedicada de reescalado/restauracion junto con repintado por mascara en el modo correspondiente.

Los grafos resuelven los pesos por nombre de fichero exacto. Si las copias locales estan renombradas o en otra subcarpeta, los cargadores fallan; segun la model card, es la causa mas comun de que un grafo por lo demas correcto no funcione. El autor indica explicitamente que no entreno los modelos base, no redistribuye sus pesos y no reclama autoria sobre ellos.

## Capacidades

- Edicion de imagen a partir de una sola imagen de entrada (modo 01).
- Edicion con mascara sobre una sola imagen, mediante repintado de la region enmascarada (modo 02).
- Edicion con dos imagenes, usando una como referencia de identidad (modo 03).
- Etapa de reescalado y restauracion integrada en el grafo.
- Carga de adaptadores LoRA intercambiable mediante tres nodos cargadores.
- Salida en imagenes PNG.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision general ni audio.

## Casos de uso

- Edicion de retratos con preservacion de identidad: el modo 01 permite cargar un retrato y aplicar cambios de estilo o de entorno manteniendo los rasgos faciales, apoyandose en el LoRA de edicion de identidad.
- Retoque localizado por mascara: el modo 02 permite repintar solo la region enmascarada (ropa, fondo, objeto concreto) sin regenerar el resto de la imagen, lo que reduce el riesgo de deriva de identidad.
- Transferencia de identidad entre dos imagenes: el modo 03 usa una segunda imagen como referencia para trasladar la identidad de una persona a otra escena o pose.
- Produccion de material para redes o catalogos: el pipeline de reescalado/restauracion integrado permite obtener salidas a mayor resolucion sin un paso externo adicional.
- Reproducibilidad de experimentos: los grafos conservan la disposicion original de nodos y los ajustes tal como se ejecutaron, lo que sirve como registro auditable de una configuracion que funciono.
- Arranque rapido en ComfyUI: para equipos que ya tienen los pesos de Qwen-Image-Edit y el LoRA, los grafos aportan el cableado listo para usar en lugar de reconstruir la cadena de nodos desde cero.
- Ejecucion en la nube: la model card enlaza seis copias ejecutables en RunningHub, utiles cuando no se dispone de GPU local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que no se publica ningun benchmark de tiempo de ejecucion y que el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload; cualquier cifra sin esos parametros seria carente de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los modelos Qwen-Image-Edit de terceros, la resolucion y los ajustes de offload, ninguno de los cuales se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: ComfyUI (build reciente) con los nodos personalizados nombrados dentro de los grafos; ComfyUI lista en la carga cualquier clase que falte. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Alternativa sin hardware local: seis copias ejecutables en RunningHub enlazadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino un conjunto de grafos de ComfyUI, y la informacion proporcionada no incluye comparaciones con otros repositorios de grafos ni con otros adaptadores de edicion de identidad.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de fichero exacto; renombrar los ficheros rompe los cargadores, de forma silenciosa o ruidosa segun el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la model card recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version: un grafo que funciona en un build de ComfyUI puede fallar en otro sin cambios en el JSON.
- El repositorio no incluye pesos: es necesario obtener por separado los modelos de Qwen-Image-Edit, el LoRA y el VAE, cada uno bajo sus propios terminos.
- La licencia Apache-2.0 cubre solo los grafos y notas del repositorio; no se extiende a los modelos de terceros referenciados.
- No hay datos de benchmarks ni de rendimiento medido, por lo que no es posible estimar coste de inferencia a partir de la informacion disponible.
- Uno de los enlaces de la model card es un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision por parte del autor.
- El repositorio presenta 0 descargas y 0 likes, sin evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/krea2-identity-edit-three-modes-282
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/krea2-identity-edit-three-modes-282
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1bJgy6eEei/
- Tutorial en YouTube: https://www.youtube.com/watch?v=CU1UKxjWBRo
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2079889918284877826?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2079889925343891458?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2079971231356506114?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 4: https://www.runninghub.ai/post/2080144267242422274?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 5: https://www.runninghub.ai/post/2080144274498277378?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 6: https://www.runninghub.ai/post/2080145098521104386?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/07bdc81784ce
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
