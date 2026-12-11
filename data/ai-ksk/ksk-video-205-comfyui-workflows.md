# AI-KSK/ksk-video-205-comfyui-workflows

## Resumen

AI-KSK/ksk-video-205-comfyui-workflows no es un modelo de pesos en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que documenta una tecnica de muestreo en tres etapas para la generacion de video a partir de imagen (image-to-video) con el modelo LTX 2.3. El autor, AI-KSK, publica las notas de un tutorial en video (Bilibili y YouTube) que describe como reaplicar el acondicionamiento de imagen despues de cada escalado latente para preservar la identidad a lo largo de un clip de diez segundos. El repositorio tiene un tamano de 0,0 GB y no contiene pesos de modelo, solo el grafo JSON y la documentacion asociada.

La relevancia de esta ficha es limitada como modelo propiamente dicho: se trata de material de referencia sobre una tecnica de inferencia (three-stage sampling con latent upscale) aplicada a un checkpoint externo, `ltx-2.3-22b-dev.safetensors`, que no se distribuye en este repositorio. El interes tecnico reside en la mecanica del pipeline: 145 nodos, tres ensamblajes de muestreo duplicados, un LoRA de destilacion a 0,5 y una cadena de sigmas especifica por etapa.

No se dispone de informacion sobre parametros, arquitectura interna ni datos de entrenamiento del modelo base LTX 2.3 mas alla de lo que el autor cita en las notas del flujo. Esta ficha documenta, por tanto, el workflow y las especificaciones que el autor declara, marcando como "no disponible" todo aquello que no se menciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el workflow referencia el checkpoint externo LTX 2.3, sin detallar su arquitectura) |
| Parametros totales | no disponible (el nombre del checkpoint sugiere 22B, `ltx-2.3-22b-dev`, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el workflow usa safetensors sin cuantizacion declarada) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (checkpoint `ltx-2.3-22b-dev.safetensors` referenciado, no incluido en el repo) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un grafo de ComfyUI de 145 nodos que orquesta el checkpoint `ltx-2.3-22b-dev.safetensors` junto con un LoRA de destilacion (`distil-384` a escala 0,5) y un escalador espacial (`ltx-2.3-spatial-upscaler-x2-1.0.safetensors`). La tecnica documentada es un muestreo en tres etapas: la primera pasada construye el movimiento sobre un latente de imagen de baja resolucion (320x288x97) emparejado con un latente de audio de 97 fotogramas a 25 fps; tras cada pasada, el latente audiovisual se separa, el latente de video se duplica y ambos se vuelven a unir. El nodo de image-to-video aparece en cada pasada y re-referencia la misma imagen de 1536 aristas, lo que constituye el paso de "corregir mientras se escala".

Los parametros de muestreo declarados son: primera pasada con `euler_ancestral_cfg_pp`, CFG 1 y una cadena de nueve valores sigma; pasadas segunda y tercera con `euler_cfg_pp`, CFG 1 y sigmas `0.85, 0.7250, 0.4219, 0.0`. La salida de demostracion es de 2048x1024 y 241 fotogramas a 24 fps (diez segundos). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO, ya que el autor no lo documenta en estas notas.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con acondicionamiento de identidad reaplicado en cada etapa de escalado.
- Generacion audiovisual conjunta: el pipeline maneja latentes de video y de audio emparejados (97 fotogramas a 25 fps en la primera pasada).
- Escalado latente espacial x2 entre pasadas mediante el escalador `ltx-2.3-spatial-upscaler-x2-1.0`.
- Modo text-to-video conmutable mediante un booleano en el nodo de image-to-video.
- Control de la fuerza de referencia de imagen mediante el valor `18` (desenfoque de la referencia), que debe reajustarse si se reduce el numero de pasadas.
- Salida de hasta 2048x1024 y clips de diez segundos (241 fotogramas a 24 fps) segun la demostracion del autor.
- Idioma de la documentacion y de los prompts: ingles.

## Casos de uso

- Prototipado de pipelines image-to-video en ComfyUI: el grafo sirve como plantilla reproducible para experimentar con muestreo en tres etapas y escalado latente, gracias a que el JSON esta disponible y documentado nodo a nodo.
- Preservacion de identidad en clips largos: la reaplicacion del acondicionamiento de imagen tras cada escalado permite mantener rasgos del sujeto de referencia hasta el final de un clip de diez segundos, util en animacion de retratos o productos.
- Generacion audiovisual sincronizada: al emparejar latentes de video y audio, el flujo es adecuado para clips cortos con banda sonora generada de forma conjunta.
- Iteracion rapida de parametros de muestreo: la separacion explicita de las tres cadenas de sigmas y los schedulers (`euler_ancestral_cfg_pp` y `euler_cfg_pp`) facilita comparar variantes sin reescribir el grafo.
- Educacion y divulgacion tecnica: las notas acompanan a un tutorial en video, por lo que el repositorio sirve como material de aprendizaje sobre latent upscale y acondicionamiento iterativo.
- Integracion en entornos de generacion alojada: el autor enlaza una version del flujo en RunningHub, lo que permite ejecutarlo sin infraestructura local propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint referenciado se nombra como 22B, pero el autor no declara requisitos de memoria ni cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (formato nativo del grafo); el autor tambien enlaza una ejecucion alojada en RunningHub.
- Latencia y throughput: no disponibles. La demostracion produce 241 fotogramas a 24 fps en 2048x1024, pero no se indica el tiempo de generacion ni la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-205-comfyui-workflows | no disponible | no disponible | Workflow ComfyUI sobre LTX 2.3 | other | Hugging Face, ModelScope, Civitai |
| LTX 2.3 (`ltx-2.3-22b-dev`) | 22B segun nombre, no confirmado | no disponible | Modelo base image-to-video referenciado | no disponible | Referenciado, no incluido en este repo |
| Alternativas de image-to-video open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es documentacion y un grafo JSON que depende de checkpoints externos (`ltx-2.3-22b-dev.safetensors`, LoRA `distil-384`, escalador `ltx-2.3-spatial-upscaler-x2-1.0`).
- Ausencia de ruta de prompt negativo con CFG 1, segun reconoce el propio autor.
- El grafo tiene 145 nodos porque duplica tres ensamblajes de muestreo, lo que complica su mantenimiento y edicion.
- Inconsistencia declarada: el JSON referencia el escalador 1.0 mientras el autor recomienda el 1.1 en local.
- El valor `18` de desenfoque de la referencia debe reajustarse si se reduce el numero de pasadas; de lo contrario la salida resulta mas estatica.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere verificar la licencia del checkpoint base y de los componentes externos.
- Idioma documentado: solo ingles.
- El repositorio incluye enlaces de afiliado y de invitacion (88API, RunningHub) que pueden generar beneficios al autor; no afectan a la funcionalidad pero conviene tenerlos en cuenta.
- Riesgo de alucinacion y sesgos: no evaluables sin acceso al modelo base ni a su model card.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-205-comfyui-workflows
- YouTube (tutorial): https://www.youtube.com/watch?v=wzYUP2QeM6o
- Bilibili (video original): https://www.bilibili.com/video/BV1t9woz8Ev5
- RunningHub (ejecucion alojada): https://www.runninghub.ai/post/2072999192257404928?inviteCode=rh-v1111
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-205-comfyui-workflows
- Civitai (workflow): https://civitai.com/models/2620366
- Recursos del creador (Quark): https://pan.quark.cn/s/211fdd2355a7
- 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
