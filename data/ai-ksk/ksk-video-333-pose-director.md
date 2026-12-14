# AI-KSK/ksk-video-333-pose-director

## Resumen

`AI-KSK/ksk-video-333-pose-director` no es un modelo de pesos, sino un registro de episodio de la serie independiente AI-KSK: un paquete de ficheros de trabajo (un workflow JSON de ComfyUI, portada y checksums) que documenta cómo convertir un esqueleto 3D posado manualmente (VNCCS) en una imagen de personaje de alta resolución en 6 pasos, manteniendo la identidad del personaje a partir de una imagen de referencia. El modelo subyacente que se invoca es MiniMax-H3-Image, junto con un VAE fp16 y dos modelos auxiliares de la familia Qwen (Qwen3.5-9B en W4A8 GPTQ y Qwen3VL-32B en INT8).

El repositorio tiene 0.0 GB y no incluye pesos: solo el JSON `H3-Image-pose-director-manual.json` (58 nodos, 2 ramas), `cover.png` y `CHECKSUMS.txt`. La rama A (posing manual) es la que se distribuye; la rama B (extracción de pose desde foto con SAM3D) solo está disponible como experiencia online en RunningHub, sin JSON distribuible. La licencia declarada es `other`, sin idiomas especificados y sin pipeline asignado.

Su relevancia es de tipo metodológico más que de modelo: publica el grafo, las dependencias exactas y los puntos de fallo tal como se grabaron, lo que permite reproducir el flujo en otra máquina y auditar qué versión de ComfyUI y qué pesos se usaron. No es una release oficial de MiniMax ni un servicio alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no define arquitectura propia; el flujo invoca MiniMax-H3-Image con VAE fp16 y modelos auxiliares Qwen) |
| Parametros totales | no disponible (no se distribuyen pesos; el repo ocupa 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (convrot) para `minimax_h3_image_pruned_int8_convrot.safetensors` y `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`; W4A8 GPTQ para `qwen3.5_9b_w4a8_gptq.safetensors`; FP16 para `minimax_h3_image_vae_fp16.safetensors` |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors para las dependencias (no incluidas); JSON para el workflow de ComfyUI |

## Arquitectura y entrenamiento

El repositorio no entrena ni define un modelo: es un workflow de ComfyUI de 58 nodos y 2 ramas que orquesta MiniMax-H3-Image. La rama A (la distribuida) toma un esqueleto 3D posado a mano con VNCCS y una imagen de referencia del personaje, y produce una imagen de alta resolución en 6 pasos de muestreo conservando la identidad. La rama B (SAM3D, extracción de pose desde fotografía) solo existe como experiencia online en RunningHub y no se publica como JSON.

Las dependencias declaradas son cuatro ficheros de pesos que el usuario debe instalar por separado: el modelo principal podado y cuantizado a INT8 con convrot, el VAE en FP16, un Qwen3.5-9B en W4A8 GPTQ y un Qwen3VL-32B en INT8 con convrot. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovación técnica propia del repositorio más allá del uso de cuantización INT8 con rotación de convolución y W4A8 GPTQ para reducir huella de memoria en las dependencias.

## Capacidades

- Generación de imagen de personaje condicionada por un esqueleto 3D posado manualmente (rama A).
- Preservación de identidad del personaje a partir de una imagen de referencia, con deriva documentada en poses extremas.
- Muestreo rápido en 6 pasos, orientado a iterar y seleccionar entre varias ejecuciones.
- Integración con ComfyUI mediante un grafo de 58 nodos y 2 ramas.
- Extracción de pose desde fotografía con SAM3D, disponible únicamente como experiencia online en RunningHub (sin JSON distribuible).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Reproducción de un flujo de posing manual en ComfyUI: cargar `H3-Image-pose-director-manual.json`, instalar las cuatro dependencias y posar el esqueleto VNCCS para obtener una imagen de personaje en 6 pasos. Es el caso principal para el que existe el repositorio.
- Comparación horizontal de stacks de imagen y vídeo: la serie AI-KSK somete un mismo brief creativo a distintas pilas open source y publica los grafos, lo que permite contrastar H3 Image frente a otras alternativas con el mismo enunciado.
- Auditoría de reproducibilidad: los checksums SHA256 y la lista exacta de dependencias permiten verificar que el grafo ejecutado coincide con el publicado y detectar cambios de versión de ComfyUI o de pesos.
- Iteración creativa con control de pose: al fijar el esqueleto a mano, el usuario controla la postura exacta del personaje y puede variar solo la referencia de identidad o la semilla, útil para generar variantes de un mismo personaje en poses concretas.
- Punto de partida editable para estudios pequeños: el repositorio se presenta explícitamente como una base modificable, no como un producto cerrado, para quien necesite adaptar el grafo a su propio pipeline.
- Documentación de fallos en producción: la model card registra los puntos de fallo conocidos (deriva de identidad en oclusiones fuertes, perfil con extremidades cruzadas), lo que sirve como checklist de control de calidad antes de desplegar un flujo similar.
- Evaluación de cuantizaciones en imagen: el uso combinado de INT8 convrot, W4A8 GPTQ y FP16 en las dependencias permite estudiar el compromiso entre huella de memoria y calidad de salida en un caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no publica mediciones; las dependencias incluyen un modelo principal en INT8, un VAE FP16, un Qwen3.5-9B en W4A8 GPTQ y un Qwen3VL-32B en INT8, lo que implica una huella conjunta elevada, pero no se cuantifica.
- GPU recomendadas: no disponible. La model card advierte explícitamente de que los resultados dependen del hardware y de la versión de ComfyUI, y que no se garantiza que la imagen se reproduzca sin cambios en otra tarjeta.
- Cabe en GPU de consumo: no disponible. No se indica ningún modelo de tarjeta concreto (A100, H100, RTX 4090 u otros).
- Opciones de despliegue: ComfyUI con el node pack de H3 Image; ejecución online en RunningHub (rama A manual y rama B SAM3D); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se indica que el muestreo es de 6 pasos y que conviene elegir entre varias ejecuciones.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas con otros modelos de posing o de generación de imagen condicionada por esqueleto, y no se proporcionan datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo ni una release oficial: es un registro de episodio de la serie AI-KSK, sin servicio alojado y sin garantía de funcionamiento en otra GPU o versión de ComfyUI.
- El repositorio no contiene pesos: hay que instalar por separado cuatro ficheros safetensors cuyas licencias no se detallan en la información disponible.
- Licencia `other`: no se especifican los términos de uso comercial; hay que consultar la licencia del modelo base (MiniMax-H3-Image) y de cada dependencia antes de usarlo en producción.
- Deriva de identidad en poses extremas: oclusiones fuertes, perfil con extremidades cruzadas y posturas forzadas degradan la fidelidad al personaje de referencia.
- Muestreo de 6 pasos: es rápido pero no garantiza un resultado válido a la primera; la propia model card recomienda seleccionar entre varias ejecuciones.
- La imagen de captura del export original se eliminó del build distribuible por no tener licencia verificable; hay marcadores de posición en su lugar.
- La rama B (SAM3D) no tiene JSON distribuible y solo está disponible online.
- Los enlaces de RunningHub y 88API incluyen códigos de referido; el autor declara que puede obtener una comisión por compras cualificadas.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación, porque el repositorio no describe el comportamiento del modelo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-333-pose-director
- Vídeo en YouTube: https://youtu.be/Ncg4_CFSaaM
- Vídeo original en Bilibili: https://www.bilibili.com/video/BV1nSsr67EHA/
- Posing manual (online, RunningHub): https://www.runninghub.cn/post/2122731136920145921/?inviteCode=rh-v1111
- SAM3D photo reverse (online, RunningHub): https://www.runninghub.cn/post/2122731130955845634/?inviteCode=rh-v1111
- RunningHub internacional: https://www.runninghub.ai/post/2122769247785340929?inviteCode=rh-v1111
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-333-pose-director
- Civitai: https://civitai.com/models/3059760
- Colección de recursos del creador en Quark: https://pan.quark.cn/s/9ec095b95838
- Enlace de referido de 88API: https://88api.ai/sign-up?aff=usx3
