# AI-KSK/ksk-video-197-comfyui-workflows

## Resumen

AI-KSK Episode 197 — ComfyUI workflows no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el autor AI-KSK como complemento del episodio 197 de su serie de tutoriales. El repositorio contiene tres grafos JSON que orquestan modelos de imagen de terceros: en concreto, los modelos Z-Image Base y Z-Image Turbo, junto con adaptadores LoRA de destilacion (distill) de 2, 4 y 8 pasos y un ControlNet Union para la familia Turbo, tal como se referencian por nombre de archivo dentro de los grafos.

El interes practico del repositorio reside en la configuracion concreta: los grafos comparan estrategias de aceleracion por LoRA en Z-Image Base y muestran un flujo de ControlNet con renderizado segmentado en dos etapas (alta y baja frecuencia de ruido) para Z-Image Turbo. Incluye 151 nodos repartidos entre tres archivos, con nodos de carga de LoRA, codificacion de texto, decodificacion VAE y muestreo.

Es relevante ahora como material de referencia reproducible para quien experimenta con generacion de imagen en ComfyUI, aunque no aporta pesos propios ni resultados medidos. El autor no redistribuye los modelos de terceros y limita su aportacion al cableado de nodos, los ajustes y la documentacion de lo que fallo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; es un repositorio de grafos ComfyUI (JSON) que orquestan modelos Z-Image y LoRA de terceros |
| Parametros totales | No disponible (no redistribuye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible; los grafos referencian archivos en bf16 y safetensors |
| Idiomas soportados | Ingles y chino (segun la model card y las etiquetas del repositorio) |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); los modelos referenciados tienen sus propias licencias |
| Formato de pesos | No aplica al repositorio (solo JSON); los modelos referenciados se cargan como archivos .safetensors |

## Arquitectura y entrenamiento

No hay entrenamiento propio. El repositorio agrupa tres grafos de ComfyUI que referencian, por nombre exacto de archivo, los modelos `z_image_bf16.safetensors`, `z_image_turbo_bf16.safetensors`, `qwen_3_4b.safetensors`, `ae.safetensors`, cinco LoRA `Z-Image-Fun-Lora-Distill-*-Steps-2602/2603-ComfyUI.safetensors` y el ControlNet `Z-Image-Turbo-Fun-Controlnet-Union-2.1-2601-8steps.safetensors`. El autor declara explicitamente que no entreno estos modelos, no los redistribuye y no reclama autoria sobre ellos.

La composicion de nodos de los grafos analizados es: 20 `CLIPTextEncode`, 11 `VAEDecode`, 10 `ModelSamplingAuraFlow`, 8 `String Literal`, 8 `SaveImage` y 8 `LoraLoaderModelOnly`, entre otros. Los grafos incluyen etapas de upscale/restore y guiado por ControlNet, y se conservan tal como se exportaron (151 nodos en total) en lugar de reconstruirlos en una version limpia.

## Capacidades

- Generacion y edicion de imagen a partir de prompts de texto e imagenes de entrada, usando ComfyUI como motor.
- Flujo de comparacion de LoRA de destilacion de 2, 4 y 8 pasos sobre Z-Image Base (grafo de 65 nodos).
- Flujo de ControlNet sobre Z-Image Turbo con renderizado segmentado por niveles de ruido (grafos de 41 y 45 nodos).
- Etapa dedicada de upscale y restauracion.
- Carga y sustitucion de adaptadores LoRA sin recablear el grafo (8 nodos `LoraLoaderModelOnly`).
- Exportacion de imagenes a PNG.
- No soporta texto conversacional, razonamiento, codigo ni tool calling: no es un LLM.

## Casos de uso

- Comparacion empirica de LoRA de destilacion: usar el grafo de 65 nodos para medir visualmente la calidad de Z-Image Base con LoRA de 2, 4 y 8 pasos bajo el mismo seed.
- Generacion de imagen controlada por estructura: los grafos de ControlNet permiten imponer composicion o contorno sobre una imagen de referencia en tareas de diseno.
- Renderizado jerarquico de dos etapas: el flujo de alto y bajo ruido separa la formacion de estructura de la de detalle, util para retratos o productos donde la geometria debe quedar fija.
- Postprocesado y restauracion de imagen: la etapa de upscale/restore sirve para reescalar activos de baja resolucion antes de publicar.
- Produccion de ilustraciones repetibles: al fijar seed y conservar los grafo originales se pueden reproducir exactamente las ejecuciones registradas en el episodio.
- Base para experimentos propios: los grafos sirven como plantilla para montar variantes con otros LoRA o ControlNet en la misma arquitectura de nodos.
- Documentacion didactica: el repositorio conserva configuraciones "incómodas" y fallos, util como material de aprendizaje en talleres de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica mediciones de tiempo de ejecucion y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; los grafos usan modelos `z_image_bf16` y `z_image_turbo_bf16` en bf16, lo que implica cargas de memoria propias de un modelo de difusion de imagen, sin cifra publicada.
- GPU recomendadas: no disponible; el autor no indica modelos concretos.
- Cabe en GPU de consumo: no disponible, aunque ComfyUI se ejecuta habitualmente en GPU de consumo; no hay confirmacion en la documentacion.
- Opciones de despliegue: ComfyUI (build reciente), con las extensiones Detail Daemon y ComfyUI-Easy-Use. El autor ofrece copias ejecutables en RunningHub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | AI-KSK/ksk-video-197-comfyui-workflows | Repositorios de workflows ComfyUI en general | Modelos Z-Image (origen) |
|---|---|---|---|
| Tipo | Grafos JSON + notas | Grafos JSON | Modelos de difusion de imagen |
| Pesos incluidos | No | Depende | Si |
| Licencia | Apache-2.0 (grafos); modelos de terceros aparte | Variable | Bajo sus propios terminos |
| Contexto/rendimiento | No publicado | Variable | No disponible aqui |
| Disponibilidad | Hugging Face, ModelScope, RunningHub | Variable | Referenciados por nombre de archivo |

No disponible informacion sobre modelos comparables especificos de la misma serie.

## Limitaciones y advertencias

- Los grafos resuelven pesos por nombre exacto de archivo: si los archivos estan renombrados o en otra carpeta, los loaders fallan, de forma silenciosa o ruidosa segun el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo puede funcionar en una build y fallar en otra sin cambios en el JSON.
- No es un modelo de lenguaje: no genera texto conversacional ni codigo.
- No se redistribuyen los pesos de terceros; las licencias de los modelos Z-Image, LoRA y ControlNet son independientes de la Apache-2.0 del repositorio y deben verificarse antes de uso comercial.
- No hay datos de benchmarks ni de rendimiento medido: cualquier uso en produccion requiere validacion propia.
- La documentacion de entrada y salida se limita a imagenes fijas y prompts de texto; no hay evidencia de soporte de video o audio pese a las etiquetas del repositorio.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) que no forma parte tecnica del flujo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-197-comfyui-workflows
- ModelScope (espejo de workflows): https://modelscope.cn/models/Sunjian520/ksk-video-197-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV141Pkz4E95/
- Tutorial en YouTube: https://www.youtube.com/watch?v=TwKRML7UFtk
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2029447461651091457?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2029507207917735938?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2029507218332196866?inviteCode=rh-v1111
