# AI-KSK/ksk-video-220-comfyui-workflows

## Resumen

El repositorio AI-KSK/ksk-video-220-comfyui-workflows no es un modelo de IA en sentido estricto, sino un paquete de flujos de trabajo (workflows) de ComfyUI publicado por el creador AI-KSK como material complementario de un episodio de video comparativo. El contenido principal son dos archivos JSON de grafos de ComfyUI: uno para edicion de imagen individual con JoyAI-Image-Edit (13 nodos) y otro para comparacion entre JoyAI y Qwen-Image-Edit 2511 (51 nodos).

El proposito del repositorio es documentar una comparativa de once pruebas entre JoyAI-Image-Edit y Qwen-Image-Edit 2511, centrada en instrucciones de multiples pasos, control de camara y cambios de punto de vista. La tesis del autor es que la "edicion progresiva" (progressive prompting) es la diferencia real entre ambos sistemas a la hora de ejecutar ediciones compuestas.

Es relevante como recurso practico para desarrolladores que trabajan con pipelines de edicion de imagen en ComfyUI, ya que incluye los valores de UNET, CLIP, VAE y LoRA extraidos directamente de los JSON, asi como la tecnica de prompt progresivo. No contiene pesos de modelo, datos de entrenamiento ni informacion de arquitectura de los sistemas comparados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene workflows JSON, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | no disponible (archivos de workflow JSON de ComfyUI) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) para ningun modelo. El repositorio no incluye pesos ni checkpoints: su contenido son dos grafos de ComfyUI en formato JSON.

Los grafos documentan la composicion de nodos necesaria para ejecutar edicion de imagen con JoyAI-Image-Edit y con Qwen-Image-Edit 2511 dentro de ComfyUI, incluyendo los valores de UNET, CLIP, VAE y LoRA parseados de los propios JSON. La innovacion tecnica descrita no es arquitectonica sino de uso: la tecnica de "prompt progresivo" para que las ediciones compuestas se apliquen correctamente en lugar de perderse en instrucciones multi-paso.

## Capacidades

- Edicion de imagen mediante instrucciones en lenguaje natural, ejecutada a traves de grafos de ComfyUI.
- Edicion progresiva: aplicacion de instrucciones compuestas mediante prompts encadenados.
- Control de camara y cambios de punto de vista (con al menos un fallo documentado en las pruebas del autor).
- Comparacion directa entre JoyAI-Image-Edit y Qwen-Image-Edit 2511 en un mismo grafo de 51 nodos.
- Soporte de flujos de trabajo reutilizables exportables como JSON de ComfyUI.
- Idioma de los prompts y documentacion: ingles.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision general ni audio.

## Casos de uso

- Evaluacion de modelos de edicion de imagen: el grafo de 51 nodos permite ejecutar la misma instruccion sobre JoyAI-Image-Edit y Qwen-Image-Edit 2511 y comparar resultados lado a lado en una sola sesion de ComfyUI.
- Aprendizaje de prompt progresivo: sirve como referencia practica para encadenar instrucciones de edicion compuesta y evitar que los cambios se diluyan en prompts largos.
- Prototipado de pipelines de edicion en ComfyUI: los JSON incluyen los valores de UNET, CLIP, VAE y LoRA, lo que facilita reconstruir el entorno y adaptarlo a otros modelos.
- Control de camara en postproduccion: el flujo de JoyAI permite experimentar con cambios de punto de vista, aunque el propio autor advierte de al menos un fallo en esta prueba.
- Conversion de materiales en imagenes comerciales: util para probar la sustitucion de materiales (por ejemplo, textiles o acabados industriales), terreno donde el autor senala que 2511 obtiene mejores resultados.
- Reproduccion de tutoriales en video: los workflows acompanan a los episodios en YouTube y Bilibili, lo que permite seguir el tutorial con exactamente los mismos grafos.
- Docencia y formacion en generacion de imagen: material listo para usar en talleres sobre ComfyUI y edicion basada en instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El autor describe una comparativa cualitativa de once pruebas, con las siguientes conclusiones textuales:

| Prueba | Resultado segun el autor |
|---|---|
| Control de camara | JoyAI fallo al menos en una prueba; la ventaja no es limpia |
| Conversion de materiales | 2511 mejor en materiales industriales y acabado comercial general |
| Edicion multi-imagen | Derrota clara para la build de JoyAI no-Plus |
| Edicion progresiva multi-paso | Diferencia principal a favor de JoyAI segun la tesis del episodio |

No se aportan puntuaciones, metricas objetivas ni tamanos de muestra mas alla del recuento de once pruebas.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los modelos UNET, CLIP, VAE y LoRA referenciados en los JSON, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI es el unico entorno documentado; los flujos tambien estan publicados en RunningHub como workflows alojados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La informacion disponible no permite una comparativa de especificaciones tecnicas, ya que no se aportan parametros, contexto ni licencias de los modelos implicados. La unica comparacion documentada es la cualitativa del episodio:

| Aspecto | JoyAI-Image-Edit | Qwen-Image-Edit 2511 |
|---|---|---|
| Edicion progresiva multi-paso | Ventaja segun el autor | Inferior en este aspecto |
| Control de camara | Fallo en al menos una prueba | No documentado como fallo |
| Materiales industriales | Inferior | Mejor segun el autor |
| Acabado comercial | Inferior | Mejor segun el autor |
| Edicion multi-imagen | Derrota clara (build no-Plus) | Superior |
| Parametros, contexto, licencia | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene un modelo: son workflows JSON de ComfyUI, por lo que no puede evaluarse como modelo de IA ni desplegarse de forma autonoma.
- La licencia es "other" y no se detalla su texto; antes de un uso comercial hay que verificar las condiciones reales en el repositorio.
- La comparativa es cualitativa, de once pruebas y sin metricas objetivas; no debe tomarse como evidencia de rendimiento general.
- El propio autor reconoce que JoyAI fallo en al menos una prueba de control de camara, que 2511 fue mejor en conversion de materiales y acabado comercial, y que la edicion multi-imagen es una derrota clara para la build no-Plus de JoyAI.
- El repositorio incluye enlaces de afiliado y de invitacion (88API, RunningHub) con posible beneficio economico para el autor; conviene tratarlos como contenido promocional.
- El idioma documentado es unicamente ingles.
- El tamano del repositorio es de 0.0 GB y no registra descargas ni likes, lo que limita la validacion por parte de la comunidad.
- Riesgo de sesgos y alucinacion de los modelos subyacentes: no evaluable con la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-220-comfyui-workflows
- Video en YouTube: https://youtu.be/uv7JK5-X0jc
- Video original en Bilibili: https://www.bilibili.com/video/BV1MEQbBsE5z/
- Workflow JoyAI edicion de imagen individual (RunningHub): https://www.runninghub.ai/post/2072999122329968640?inviteCode=rh-v1111
- Workflow comparativa JoyAI vs 2511 (RunningHub): https://www.runninghub.ai/post/2072999121122009088?inviteCode=rh-v1111
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-220-comfyui-workflows
- Workflow en Civitai (edicion individual): https://civitai.com/models/3066063
- Workflow en Civitai (comparativa 2511): https://civitai.com/models/3066065
- Recursos del creador en Quark: https://pan.quark.cn/s/b9834d4d8f98
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
