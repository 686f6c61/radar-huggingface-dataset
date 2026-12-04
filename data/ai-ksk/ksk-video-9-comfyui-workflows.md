# AI-KSK/ksk-video-9-comfyui-workflows

## Resumen

AI-KSK/ksk-video-9-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el creador AI-KSK (AIKSK) como parte de su "Episodio 9". Contiene dos ficheros JSON que orquestan pipelines de video-to-video y texto-a-video empleando los pesos públicos de Wan2.1 VACE 14B y el modelo fusionado Wan14B T2V FusioniX, ambos bajo licencia Apache-2.0. El repositorio en sí ocupa 0.0 GB porque solo almacena los grafos de nodos, no los pesos de los modelos subyacentes.

El interés de este repositorio es práctico: documenta una configuración reproducible de ComfyUI para edición y repintado de vídeo con control preciso de pose (extracción mixta con OpenPose/DWPose) y para generación texto-a-vídeo con el modelo FusioniX. Incluye referencias verificadas a los pesos upstream, dependencias de nodos personalizados y enlaces a tutoriales en Bilibili, YouTube y DEV.to.

Dado que el repositorio no contiene un modelo entrenado propio, las secciones de arquitectura, entrenamiento, benchmarks y requisitos de hardware se refieren a los componentes que los workflows orquestan (Wan2.1 VACE 14B, Wan14B T2V FusioniX, UMT5-XXL, VAE Wan2.1), no a un modelo de AI-KSK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (workflows ComfyUI). Modelos subyacentes: difusion de video Wan2.1 VACE 14B y Wan14B T2V FusioniX |
| Parametros totales | No disponible para el repositorio. Los modelos referenciados son de 14B (Wan2.1 VACE 14B, Wan14B T2V FusioniX) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos referenciados en fp16, bf16 y fp8_e4m3fn (modulo VACE, text encoder UMT5-XXL) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Workflows en JSON; pesos referenciados en safetensors (fp16, bf16, fp8_e4m3fn) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo. Distribuye dos grafos JSON de ComfyUI: el primero, "VACE - More Precise Pose Adjustment - Video Repainting" (59 nodos, 63.846 bytes), y el segundo, "Wan14B T2V FusioniX - VACE - Seven Practical Experiments" (194 nodos, 218.482 bytes). Ambos SHA-256 estan documentados en la model card.

Los pipelines se apoyan en la arquitectura de difusion de video de Wan2.1: un difusor VACE 14B en fp16, un modulo wrapper VACE 14B en bf16 o fp8_e4m3fn, el VAE de video Wan2.1, el text encoder UMT5-XXL (en fp8_e4m3fn escalado o bf16) y, para aceleracion, el LoRA CausVid 14B v2 (rank 32) sobre el modelo T2V. El modelo FusioniX es una fusion de pesos publicada por vrgamedevgirl84. Para extraccion de pose se emplean DWPreprocessor, OpenposePreprocessor y AIO_Preprocessor (comfyui_controlnet_aux), junto con el editor de proporciones OpenPose de ComfyUI-ultimate-openpose-editor y MyOpenPoseNode de ComfyUI-fastblend. La segmentacion se cubre con Florence-2 (PromptGen v2.0) y SAM2.1 Hiera Large. No se detallan datos de entrenamiento ni procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Edicion y repintado de video (video-to-video) con control de pose preciso mediante extraccion mixta OpenPose/DWPose.
- Ajuste de proporciones de esqueleto con editor OpenPose dedicado.
- Generacion texto-a-video con el modelo Wan14B T2V FusioniX.
- Composicion de siete experimentos practicos en un unico grafo de 194 nodos.
- Segmentacion y prompt generation auxiliares con Florence-2 y SAM2.1.
- Aceleracion de muestreo mediante LoRA CausVid 14B v2.
- Orquestacion reproducible en ComfyUI con dependencias de nodos documentadas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue para este repositorio.

## Casos de uso

- Repintado de video con control de pose: el workflow VACE de 59 nodos permite sustituir el aspecto visual de un video manteniendo la pose del sujeto, util para estilizado o conversion de metraje real a animacion.
- Extraccion de pose para previsualizacion: los nodos DWPreprocessor y OpenposePreprocessor generan esqueletos editables que se pueden ajustar antes del repintado, lo que facilita correcciones manuales de proporciones.
- Generacion texto-a-video con FusioniX: el segundo workflow permite producir clips a partir de descripciones textuales combinando el modelo FusioniX con VACE para control adicional.
- Prototipado de pipelines de video en ComfyUI: los grafos sirven como plantilla reproducible con SHA-256 verificable para equipos que quieran montar su propio entorno.
- Investigacion comparativa de modelos de video: al documentar pesos upstream y rutas exactas, el repositorio facilita reproducir experimentos con Wan2.1 VACE 14B y FusioniX.
- Aceleracion de inferencia de video: la integracion del LoRA CausVid v2 permite reducir pasos de muestreo en la generacion T2V, adecuado para iteracion rapida.
- Formacion y tutoriales: los enlaces a Bilibili, YouTube y DEV.to convierten el repositorio en material didactico para aprender flujos VACE en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los pesos referenciados son de 14B en fp16 (VACE 14B, FusioniX 14B), lo que en la practica requiere GPUs de alta gama; el modulo VACE y el text encoder se ofrecen tambien en fp8 para reducir huella.
- GPU recomendadas: no especificadas en la informacion. Por tamano de los modelos (14B en fp16 mas VAE y text encoder UMT5-XXL), se situa en el rango de A100/H100 o GPUs consumer de 24 GB o mas con cuantizacion fp8.
- Cabe en GPU consumer: no confirmado en la informacion; probablemente solo con variantes fp8 y offloading.
- Opciones de despliegue: ComfyUI con nodos personalizados (ComfyUI-WanVideoWrapper, ComfyUI-KJNodes, ComfyUI-VideoHelperSuite, ComfyUI-ultimate-openpose-editor, comfyui_controlnet_aux, ComfyUI-fastblend, ComfyUI_LayerStyle, ComfyUI-Florence2). Tambien se ofrecen ejecuciones online via RunningHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | AI-KSK ksk-video-9 (workflows) | Wan2.1 VACE 14B (upstream) | Wan14B T2V FusioniX (upstream) |
|---|---|---|---|
| Tipo | Repositorio de workflows ComfyUI | Modelo de difusion de video | Modelo fusionado T2V |
| Parametros | No aplica | 14B | 14B |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Disponibilidad | Hugging Face, RunningHub | Hugging Face (Comfy-Org repackaged) | Hugging Face (vrgamedevgirl84) |
| Rendimiento | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; sin descargar los componentes upstream no es funcional.
- Depende de multiples nodos personalizados de terceros (kijai, Fannovel16, badjano, chflame163, Kosinkadink), lo que introduce riesgo de incompatibilidades entre versiones de ComfyUI.
- Los enlaces de RunningHub son de referido y el creador puede recibir una recompensa; conviene tenerlo en cuenta al usarlos.
- No se documentan sesgos, riesgos de alucinacion visual ni limitaciones de idioma para los modelos subyacentes en la informacion disponible.
- La licencia Apache-2.0 del repositorio cubre los workflows, pero el uso comercial de los modelos subyacentes debe verificarse en sus respectivas fichas upstream.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion comunitaria.
- Las fechas de creacion y actualizacion (2026-11-29) aparecen en el futuro respecto a la fecha habitual de consulta; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-9-comfyui-workflows
- Bilibili Episodio 9: https://www.bilibili.com/video/BV1TrMgzyEHW/
- YouTube Episodio 9: https://www.youtube.com/watch?v=6JMqn5pZWVw
- Guia DEV.to: https://dev.to/ai-ksk/better-vace-redraw-mixed-pose-extraction-native-similarity-and-fusionix-8da
- RunningHub workflow 1: https://www.runninghub.ai/post/2072999744454303744
- RunningHub workflow 2: https://www.runninghub.ai/post/2072999739953815552
- Pesos Wan2.1 ComfyUI repackaged: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- WanVideo_comfy (Kijai): https://huggingface.co/Kijai/WanVideo_comfy
- Wan14BT2VFusioniX: https://huggingface.co/vrgamedevgirl84/Wan14BT2VFusioniX
- Florence-2 PromptGen v2.0: https://huggingface.co/MiaoshouAI/Florence-2-large-PromptGen-v2.0
- SAM2.1 Hiera Large: https://huggingface.co/facebook/sam2.1-hiera-large
- ComfyUI-WanVideoWrapper: https://github.com/kijai/ComfyUI-WanVideoWrapper
- ComfyUI-KJNodes: https://github.com/kijai/ComfyUI-KJNodes
- ComfyUI-VideoHelperSuite: https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite
- ComfyUI-ultimate-openpose-editor: https://github.com/badjano/ComfyUI-ultimate-openpose-editor
- comfyui_controlnet_aux: https://github.com/Fannovel16/comfyui_controlnet_aux
- ComfyUI_LayerStyle: https://github.com/chflame163/ComfyUI_LayerStyle
- ComfyUI-Florence2: https://github.com/kijai/ComfyUI-Florence2
