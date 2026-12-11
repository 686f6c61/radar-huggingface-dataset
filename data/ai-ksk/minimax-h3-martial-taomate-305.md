# AI-KSK/minimax-h3-martial-taomate-305

## Resumen

`AI-KSK/minimax-h3-martial-taomate-305` es un repositorio de Hugging Face que no contiene un modelo entrenado, sino un paquete de flujos de trabajo (workflows) en formato JSON para ComfyUI orientados a la generacion de video con la familia MiniMax H3. El autor, AI-KSK, publica dos flujos independientes: uno centrado en control de movimiento de artes marciales con esquema de dos pasadas (two-pass) y otro, denominado TaoMate, con siete ramas de ejemplo guardadas y una configuracion de tres pasos con aceleracion por LoRA.

El repositorio no incluye pesos del modelo base ni nuevos resultados de entrenamiento o benchmark. La model card es explicita: se trata de descripciones estaticas de grafos de nodos, estados de ramas y ajustes guardados. Los archivos referenciados en los flujos (VAE de audio y video, text encoder Qwen3-VL 32B en int8, LoRAs de refinamiento y upscaler latente) son dependencias externas que el usuario debe obtener por separado.

Su relevancia es practica para quien ya trabaja con pipelines de generacion de video en ComfyUI: documenta con detalle la topologia de nodos, las rutas nombradas Set/Get, los overrides de parametros y las trampas habituales (widgets obsoletos que no reflejan los valores activos, ramas desconectadas, LoRAs en bypass). No es un modelo evaluable de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (workflows JSON para ComfyUI sobre MiniMax H3; el modelo base es de video generativo, arquitectura no detallada en la informacion) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias a int8 (text encoder `qwen3vl_32b_minimax_h3_int8_convrot`), bf16 y fp16/fp32 en VAE y LoRAs |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Workflows en JSON; assets referenciados en safetensors (bf16, fp16, fp32, int8) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo. Lo que contiene son dos grafos de ComfyUI que orquestan un stack de inferencia de video: VAE de audio en fp32 (`minimax_h3_audio_vae_fp32`), VAE de video en fp16 (`minimax_h3_video_vae_fp16`), text encoder Qwen3-VL 32B cuantizado a int8 (`qwen3vl_32b_minimax_h3_int8_convrot`), un modelo de referencia a video turbo de 8 pasos (`minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_bf16`), LoRAs de estilo y fisica (`wushu_e3_fl2va_1000step_fullint8_bf16te`, `wushu_spatial_physics_clean_2500`, `Motion_Repair`, `minimax_h3_hybrid_fl2va_ref2va_b25-49-bf16-v1.01`) y un upscaler latente 3D (`minimax_h3_latent_upscaler_3d_bf16`).

El flujo de artes marciales usa dos pasadas con un `H3SigmaRefiner` compartido configurado con `extra_steps 1`, `start_at_sigma 0.6`, `end_at_sigma 0` y espaciado coseno. La primera salida denoizada se divide: el video pasa por el upscaler aprendido y el audio se transporta al segundo latente; el segundo sampler reutiliza el mismo guider y la misma schedule de sigma transformada, sin reconstruir el conditioner de alta resolucion. La model card advierte de que la etiqueta de ocho pasos del nombre del archivo y el LoRA Ref2V de ocho pasos no garantizan una ejecucion real de ocho pasos, y que no debe inferirse el NFE total sin validacion en tiempo de ejecucion.

El flujo TaoMate contiene siete ramas repetidas en un unico JSON, con estados de bypass distintos (A completamente desactivada, B y C en 9:16, D en 16:9 con el cargador de imagen de primer fotograma en bypass, E con generacion y decodificacion desactivadas pero LoRAs y guardado activos, F y G en 3:4). Los schedulers activos guardan `simple/3/denoise1` con Euler, y `SelfLift` fija semilla 666, CFG 1, `transition_step 1`, `lowres_scale 0.4`, `rho 0`, `w_min 0.5` y `w_max 1`. Son ajustes guardados, no evidencia de NFE ni de tiempos de ejecucion reales.

## Capacidades

- Orquestacion de generacion de video texto-a-video e imagen-a-video mediante ComfyUI sobre el stack MiniMax H3.
- Control de movimiento de artes marciales con LoRAs especificos de wushu, fisica espacial y reparacion de movimiento.
- Generacion de audio asociado al video: ambos flujos decodifican audio muestreado, no passthrough de la fuente.
- Referencia a video con LoRA turbo de ocho pasos (`ref2v_turbo_8step`) y variante hibrida fl2va/ref2va.
- Escalado latente 3D aprendido hacia 1 MP en modo megapixeles (no garantiza 1080p).
- Control de dimensiones con selector 4:3 / 1MP / multiple32 y overrides enlazados sobre widgets obsoletos de 1344x768 y 124 fotogramas.
- Duracion nominal de 10 segundos que, por la formula de alineacion guardada, solicita 243 fotogramas (243/24 = 10,125 s aritmeticos).
- Guardado en H.264 a 24 fps con CRF 19 y `trim_to_audio=false` mediante nodos VHS.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no aplica a este tipo de repositorio.

## Casos de uso

- Produccion de clips de artes marciales con control de movimiento: el flujo de dos pasadas permite generar una primera pasada a baja resolucion, escalar el latente y refinar en una segunda pasada reutilizando guider y schedule, lo que resulta adecuado para secuencias de accion con fisica de wushu.
- Iteracion rapida de variantes de estilo: las siete ramas TaoMate con distintos pesos de LoRA (TaoMate 1, wushu 0,75, Combat 0,35, camera-motion 0,35, spatial-physics 0,3, Motion Repair 0,2, Bunny 0,1) permiten comparar configuraciones desde un unico JSON.
- Generacion de video con audio sincronizado para prototipos audiovisuales: ambos flujos decodifican audio muestreado y lo empaquetan en el contenedor de salida, util para maquetas de videoclip o cortinillas.
- Integracion en pipelines de postproduccion automatizada: los nodos VHS con H.264, CRF 19 y 24 fps producen archivos directamente consumibles por herramientas de edicion.
- Experimentacion con upscaling latente 3D: el upscaler aprendido en bf16 permite probar el paso de 1 MP sin reentrenar el modelo base, util para estudiar la relacion entre megapixeles objetivo y detalle percibido.
- Docencia y auditoria de grafos ComfyUI: la model card describe rutas Set/Get nombradas, overrides de widgets y estados de bypass, lo que sirve como material de referencia para entender como se comporta un grafo complejo antes de encolar trabajos.
- Pruebas de aceleracion por LoRA: la configuracion de tres pasos con Euler y `SelfLift` (semilla 666, CFG 1) permite medir empiricamente si la aceleracion se sostiene, dado que el autor no aporta tiempos de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay nueva ejecucion del modelo ni benchmark, y que los ajustes guardados (tres pasos, ocho pasos nominales, `extra_steps 1`) no constituyen evidencia de NFE, tamano intermedio ni tiempo de reloj.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no incluye pesos y la model card no aporta mediciones de memoria; advierte ademas que las utilidades de atencion no son resultados medidos de memoria ni de kernel.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el stack referenciado (text encoder Qwen3-VL 32B en int8, VAE de video fp16, upscaler 3D bf16) cabe esperar requisitos elevados, pero no se confirma ningun dato concreto.
- Cabeza en GPU de consumo: no disponible. No se especifica.
- Opciones de despliegue: ComfyUI con frontend compatible con expansion de rutas virtuales; nodos VHS para guardado de video. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles. La model card insiste en que los pasos configurados no son evidencia de velocidad medida.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con parametros y contexto comparables, sino una coleccion de workflows para el stack MiniMax H3. La informacion proporcionada no incluye alternativas de la misma categoria ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: sin los assets externos referenciados (VAEs, text encoder, LoRAs, upscaler) los flujos no son ejecutables.
- La licencia no esta declarada; no puede asumirse uso comercial sin consultar al autor y a los titulares de los assets referenciados.
- Los ajustes guardados no equivalen a ejecucion verificada: la etiqueta de ocho pasos del nombre del archivo y el LoRA Ref2V de ocho pasos no demuestran una ejecucion de ocho pasos, y el NFE total no debe inferirse sin validacion en tiempo de ejecucion.
- En el flujo TaoMate, la rama E tiene la generacion y decodificacion desactivadas pero conserva LoRAs, imagen y guardado activos; encolarla sin revisar puede producir resultados inesperados o fallos.
- La rama D no debe considerarse imagen-a-video asegurada, ya que el cargador de imagen de primer fotograma esta en bypass.
- Los widgets de 1344x768 y 124 fotogramas estan obsoletos y son sobrescritos por controles enlazados; leerlos como valores efectivos induce a error.
- El upscaler aprendido apunta a 1 MP en modo megapixeles, no garantiza ampliacion ni salida 1080p.
- La duracion de 10,125 s es aritmetica (243/24) y no una longitud de archivo medida.
- El audio transportado a la segunda pasada no esta probado como inalterado tras el remuestreo, y todo audio de salida proviene de un decodificador de audio muestreado, no de muxing directo de la fuente.
- No hay datos de sesgos, alucinacion ni cobertura idiomatica del modelo base en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere que no contiene artefactos pesados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-martial-taomate-305
- Tutorial original en YouTube: https://youtu.be/bXFhG_OlEUU
- Video en Bilibili: https://www.bilibili.com/video/BV1MYec6uEoN/
- Workflow JSON de artes marciales: workflows/MiniMax+H3｜8步武术动作控制.json
- Workflow JSON de TaoMate: workflows/MiniMax+H3｜TaoMate+3步加速+lora.json
