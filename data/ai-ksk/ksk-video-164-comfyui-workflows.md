# AI-KSK/ksk-video-164-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-164-comfyui-workflows` no es un modelo de IA en sentido estricto, sino un repositorio de artefactos complementarios publicado por el creador de contenido AI-KSK para acompanar el episodio 164 de su serie de tutoriales en video. El repositorio contiene un unico flujo de trabajo de ComfyUI en formato JSON (`（AnyLight).json`) junto con tres imagenes de portada, y su proposito es permitir a los espectadores reproducir la demostracion del video sobre transferencia de iluminacion mediante la tecnica AnyLight.

El contenido gira en torno a un flujo de trabajo que combina un render fisico de la guia de iluminacion en Blender con la transferencia de luz desde una imagen de referencia hacia una imagen objetivo, usando el modelo AnyLight sobre infraestructura de RunningHub. El autor menciona en el titulo la expresion "Qwen2511", que sugiere el uso de un modelo de la familia Qwen como base del pipeline, aunque la model card no documenta parametros, arquitectura ni pesos del propio modelo.

Por tanto, esta ficha describe un repositorio de workflows y no un modelo entrenado: no hay pesos, no hay tarjeta de arquitectura, no hay datos de entrenamiento y no hay benchmarks. El valor del repositorio es practico (reproducibilidad del tutorial) y su relevancia es la de un recurso educativo para usuarios de ComfyUI interesados en control de iluminacion fisicamente guiado. El tamano del repositorio es de 0.0 GB, lo que confirma que no contiene pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows de ComfyUI, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene archivos JSON de workflow e imagenes de portada) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no incluye pesos ni documentacion de arquitectura de un modelo. El artefacto principal es un grafo de ComfyUI serializado en JSON que orquesta nodos de inferencia, presumiblemente incluyendo un modelo de generacion de imagen o video (referenciado como AnyLight y, segun el titulo del autor, asociado a "Qwen2511") y utilidades de render externo en Blender.

El flujo descrito en la model card es el siguiente: primero se renderiza en Blender una guia de iluminacion fisica; despues, AnyLight transfiere la luz de una segunda imagen (referencia) sobre la primera imagen (objetivo); finalmente se desplaza la fuente de luz a la derecha y se realiza un segundo render para comparar la direccion de las sombras sobre el sujeto. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineamiento (RLHF/DPO), porque el repositorio no entrena ningun modelo.

## Capacidades

- Reproduccion de un pipeline de transferencia de iluminacion entre imagenes mediante AnyLight dentro de ComfyUI.
- Integracion de render fisico externo (Blender) como guia de iluminacion para condicionar la generacion.
- Control de la direccion de la luz y comparacion de sombras entre dos renders sucesivos.
- Exportacion e importacion de workflows de ComfyUI en formato JSON, reutilizables y editables por el usuario.
- Dependencia de modelos externos que deben existir previamente en el entorno de ComfyUI (el repositorio no los empaqueta).
- No se documentan capacidades de texto, codigo, matematicas, vision general, tool calling ni agentes, ya que no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de tutoriales de iluminacion: un usuario de ComfyUI importa `（AnyLight).json` y sigue el video para replicar la transferencia de luz, lo que resulta util porque el workflow ya viene preconfigurado con los nodos y conexiones del episodio.
- Estudio de control de sombras: el flujo permite mover la fuente de luz y comparar la direccion de las sombras, adecuado para artistas que necesitan validar coherencia fisica en composiciones generadas.
- Previsualizacion de iluminacion en produccion audiovisual: combinando el render de Blender con la transferencia de AnyLight se pueden generar variantes de iluminacion sobre un sujeto sin repetir sesiones fotograficas.
- Docencia de tecnicas hibridas 3D/IA: el repositorio sirve como material de clase para explicar como una guia fisica condiciona un modelo generativo, gracias a que el flujo es inspeccionable en JSON.
- Prototipado rapido de escenas: equipos de diseno pueden iterar sobre la direccion de la luz en minutos reutilizando el grafo, en lugar de construir el pipeline desde cero.
- Base para workflows derivados: desarrolladores pueden tomar el JSON como punto de partida y sustituir nodos o modelos, ya que el formato es texto plano y versionable en git.
- Referencia para integracion con RunningHub: el autor enlaza el workflow alojado en RunningHub, lo que facilita ejecutarlo en la nube sin montar el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de los modelos externos que el workflow invoque y que no se especifican en el repositorio.
- GPU recomendadas: no disponible por la misma razon; el requisito real lo impone el modelo de generacion subyacente (AnyLight / "Qwen2511"), no el repositorio de workflows.
- Compatibilidad con GPU de consumo: no disponible; el repositorio en si (JSON e imagenes) no requiere GPU, pero su ejecucion depende del modelo referenciado.
- Opciones de despliegue: ComfyUI como orquestador, con posibilidad de ejecucion en la nube mediante RunningHub segun los enlaces del autor; no se documentan vLLM, llama.cpp, Ollama ni TGI porque no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo de artefacto | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| AI-KSK/ksk-video-164-comfyui-workflows | Workflows de ComfyUI | 1 JSON + 3 portadas | no disponible | Hugging Face, ModelScope, Civitai |
| Repositorios de workflows ComfyUI de otros creadores | Workflows de ComfyUI | JSON variables | habitualmente no disponible | Hugging Face, Civitai |
| Modelos de transferencia de iluminacion (p. ej. AnyLight) | Modelo de difusion | Pesos y model card | no disponible en esta ficha | RunningHub / repositorios del autor |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no se puede cargar con `transformers`, `diffusers` ni motores de inferencia, y no admite cuantizacion.
- Dependencia de modelos externos: el workflow referencia modelos que deben existir en el entorno de ComfyUI; sin ellos, el JSON no se ejecuta.
- Naturaleza de tutorial: el autor indica explicitamente que son "tutorial workflows, not packaged products", por lo que no hay garantia de mantenimiento ni soporte.
- Licencia no disponible: no se especifican terminos de uso comercial, redistribucion ni atribucion, lo que supone un riesgo legal para uso en produccion.
- Enlaces de afiliado: la model card incluye enlaces con codigo de referido (RunningHub y 88API) y declara que el autor puede recibir una comision; conviene tenerlo en cuenta al evaluar recomendaciones.
- Independencia: el autor declara no estar afiliado a los autores de los modelos ni a RunningHub.
- Idioma y documentacion: la model card esta mayoritariamente en ingles con fragmentos en chino; no hay documentacion tecnica detallada del pipeline.
- Ausencia de benchmarks y de validacion externa: no hay evidencia publicada de calidad o fidelidad de la transferencia de iluminacion.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-164-comfyui-workflows
- Video original en Bilibili: https://www.bilibili.com/video/BV1drzNBTE8M/
- Video original en YouTube: https://youtu.be/zeD5FLeon9U
- Workflow AnyLight en RunningHub: https://www.runninghub.ai/post/2072999284536287232?inviteCode=rh-v1111
- Recursos del video (Quark): https://pan.quark.cn/s/20c6f6f8d87b
- RunningHub (post adicional): https://www.runninghub.cn/post/2014246399210164226/?inviteCode=rh-v1111
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-164-comfyui-workflows
- Mirror en Civitai: https://civitai.com/models/3066025
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
