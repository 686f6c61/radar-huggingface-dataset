# AI-KSK/minimax-h3-depth-video-311

## Resumen

AI-KSK/minimax-h3-depth-video-311 no es un modelo de pesos, sino un paquete de workflows para ComfyUI publicado por el usuario AI-KSK dentro de su serie "Episode 311". El repositorio contiene dos grafos JSON independientes que suman 44 nodos y 57 enlaces, orientados a la extracción de mapas de profundidad de un vídeo y a la generación de vídeo de referencia con MiniMax H3, junto con dos imágenes de portada extraídas de la ejecución real.

La relevancia practica del repositorio radica en que documenta el cableado, los ajustes y los fallos de una tubería real, con los grafos tal y como se ejecutaron. No redistribuye pesos: los grafos resuelven por nombre exacto de fichero modelos de terceros como `minimax_h3_hybrid_fl2va_ref2va_zs05_b25-49_int8.safetensors`, los VAE de audio y vídeo de MiniMax H3, `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` y `video_depth_anything_vits.pth`, ademas de dependencias como ComfyUI-VideoHelperSuite y ComfyUI-LayerStyle.

El repositorio tiene licencia Apache-2.0 aplicada a los grafos y notas, esta etiquetado en inglés y chino, y no publica benchmarks de rendimiento ni pesos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: paquete de workflows ComfyUI basados en MiniMax H3 (reference-to-video) y Video Depth Anything |
| Parametros totales | No aplica (no se redistribuyen pesos); los grafos referencian, entre otros, un Qwen3-VL de 32B en nvfp4/awq |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al repositorio; los ficheros referenciados incluyen variantes int8 y nvfp4/awq |
| Idiomas soportados | Ingles y chino (etiquetas de la model card) |
| Licencia | Apache-2.0 (contenido del repositorio); los modelos referenciados tienen sus propios terminos |
| Formato de pesos | No se incluyen pesos; los grafos referencian safetensors y un fichero .pth |

## Arquitectura y entrenamiento

El repositorio no entrena ni aloja modelos. Se compone de dos grafos JSON de ComfyUI:

- `workflows/openvdnDMD8DepthGuided_v10.json`: 35 nodos, con una etapa dedicada de upscale/restauracion y ensamblado de MP4 mediante VideoHelperSuite.
- `workflows/videoDepthExtractorVDA_v10.json`: 9 nodos, orientado a la extraccion de profundidad con Video Depth Anything.

La composicion de nodos de los grafos analizados incluye `VAELoader` x4, `BasicGuider` x2, `SamplerCustomAdvanced` x2, `CLIPLoader` x2, `MiniMaxH3AVDecodeT8` x2 y `MiniMaxH3VDNExecutionPlanT8Advanced` x2. Los grafos no se pasan ficheros automaticamente entre si: hay que extraer e inspeccionar el clip de profundidad en `02` y cargarlo manualmente en `01`.

Los modelos referenciados por nombre exacto de fichero son `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_hybrid_fl2va_ref2va_zs05_b25-49_int8.safetensors`, `minimax_h3_video_vae_int8_convrot.safetensors`, `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` y `video_depth_anything_vits.pth`. No hay informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones tecnicas de los modelos subyacentes en la informacion disponible.

## Capacidades

- Extraccion de mapas de profundidad a partir de un vídeo fuente mediante Video Depth Anything (VDA).
- Generacion de vídeo de referencia con MiniMax H3 (reference-to-video) a partir de una o varias imagenes fijas y un vídeo fuente.
- Upscale/restauracion de vídeo en una etapa dedicada del grafo.
- Ensamblado y exportacion de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Ejecucion reproducible con control de semilla y nodos de previsualizacion intermedios.
- Re-ejecucion selectiva de etapas fallidas, ya que los grafos estan encadenados.
- Compatibilidad con ejecucion remota en RunningHub (copias runnable enlazadas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio generativo en la informacion disponible.

## Casos de uso

- Extraccion de profundidad en postproduccion: se ejecuta `videoDepthExtractorVDA_v10.json` sobre un clip para obtener mapas de profundidad y se inspecciona el resultado antes de llevarlo al grafo de generacion.
- Generacion de vídeo guiada por profundidad: se carga manualmente el clip de profundidad en `openvdnDMD8DepthGuided_v10.json` para condicionar el render de MiniMax H3 y mantener la consistencia geometrica entre planos.
- Reference-to-video para prototipado creativo: se alimenta el grafo con una o varias imagenes fijas y un vídeo fuente para generar planos de referencia con control de semilla y reproduccion de la ejecucion registrada.
- Reconstruccion de tuberias rotas: el repositorio conserva los grafos tal y como se exportaron, con los ajustes incomodos intactos, lo que permite depurar carga de pesos e identificar por que falla un loader si los ficheros se han renombrado.
- Automatizacion en RunningHub: las cuatro copias enlazadas permiten ejecutar los mismos grafos en la nube sin montar el entorno local de ComfyUI.
- Documentacion tecnica y formacion: las notas de fallos, la estructura de nodos y las imagenes de portada sirven como material de referencia para equipos que integran MiniMax H3 en ComfyUI.
- Re-ejecucion selectiva en render largos: al estar los grafos encadenados, se puede relanzar solo la etapa fallida (por ejemplo, el upscale o el ensamblado MP4) sin repetir todo el render.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica ningun benchmark de tiempo de pared ("No wall-clock benchmark is published with this repository") y que el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Depende de la GPU, la resolucion, el numero de pasos y el offload; los grafos cargan un Qwen3-VL de 32B en nvfp4/awq y varios VAE y modelos MiniMax H3.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Ejecucion en GPU de consumo: no se documenta si cabe; el autor advierte que los resultados dependen del hardware y de la version de ComfyUI.
- Despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-VideoHelperSuite y ComfyUI-LayerStyle, mas las dependencias declaradas; tambien disponible como copia ejecutable en RunningHub.
- Latencia y throughput: no disponibles; el autor no publica metricas de tiempo de pared.
- Almacenamiento: el repo ocupa 0.0 GB (no incluye pesos); los pesos referenciados deben descargarse por separado.

## Comparativa con modelos similares

| Criterio | AI-KSK/minimax-h3-depth-video-311 | MiniMax H3 (modelo referenciado) | Video Depth Anything (modelo referenciado) |
|---|---|---|---|
| Tipo | Paquete de workflows ComfyUI | Modelo de generacion de vídeo | Modelo de profundidad de vídeo |
| Parametros | No aplica | No disponible en la ficha | VDA ViT-S (peso .pth referenciado) |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | Apache-2.0 (contenido del repo) | Terminos de terceros | Terminos de terceros |
| Disponibilidad | HF + ModelScope + RunningHub | Pesos de terceros, no redistribuidos | Pesos de terceros, no redistribuidos |
| Rendimiento | Sin benchmarks publicados | No disponible | No disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el repositorio no describe sesgos de los modelos subyacentes.
- Riesgo de alucinacion: el vídeo generado por MiniMax H3 puede no reflejar fielmente la escena fuente; no se cuantifica en el repositorio.
- Los grafos resuelven los pesos por nombre exacto de fichero: si se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o explicita segun el nodo. Es la causa mas comun de fallo de un grafo correcto.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Los grafos no se pasan ficheros automaticamente entre si: hay que extraer el clip de profundidad en `02` y cargarlo manualmente en `01`.
- La licencia Apache-2.0 solo cubre los grafos y notas del repositorio; los modelos referenciados son de terceros y se rigen por sus propios terminos.
- No se redistribuyen pesos; el repositorio ocupa 0.0 GB.
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Para produccion: no hay benchmarks publicados, por lo que cualquier estimacion de rendimiento debe medirse en el hardware objetivo y con la version concreta de ComfyUI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-depth-video-311
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-depth-video-311
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1pPhU6XERp/
- Tutorial en YouTube: https://www.youtube.com/watch?v=ETAVoT2e8pM
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2103330601007927298?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2103416786740924418?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (3): https://www.runninghub.ai/post/2103499769275752450?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (4): https://www.runninghub.ai/post/2103500778686521345?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
- Plataforma de API enlazada por el autor (enlace de afiliado, revelado en la model card): https://88api.ai/sign-up?aff=usx3
