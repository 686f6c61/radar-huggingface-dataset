# AI-KSK/minimax-h3-ultra-hd-routes-304

## Resumen

`AI-KSK/minimax-h3-ultra-hd-routes-304` no es un modelo de pesos, sino un paquete de grafos de ComfyUI publicado por el usuario AI-KSK dentro de su serie de episodios tecnicos. El repositorio reune nueve workflows (316 nodos en total, parseados nodo a nodo por el autor) que orquestan la generacion de video con MiniMax H3 y una etapa posterior de restauracion y escalado con SeedVR2. Su interes practico esta en que documenta el cableado, los ajustes y los fallos observados de una ejecucion real, en lugar de redistribuir pesos.

Los grafos cubren ocho presets de generacion repartidos en tres rutas (OpenVDN con DMD8, SelfLift y Sigma con doble muestreo) en resoluciones 768P, 2K y 4K, mas un grafo independiente de superresolucion de video con multiplicadores opcionales, SeedVR2 e interpolacion de fotogramas. Todos resuelven los modelos por nombre exacto de fichero, e incluyen nodos de carga de LoRA, lip-sync guiado por audio y VAE separados para audio y video.

Es relevante porque los pipelines de video en ComfyUI son fragiles: dependen de builds concretos, nombres de ficheros y combinaciones de cuantizacion. Este repositorio fija esas variables y las documenta, lo que sirve como referencia reproducible para quien monte MiniMax H3 en local. El tamano del repositorio es de 0,0 GB porque solo contiene JSON de grafos e imagenes de portada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no define arquitectura; orquesta modelos de terceros MiniMax H3 y SeedVR2 mediante grafos de ComfyUI) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los grafos no especifican ventana de contexto de texto) |
| Tipos de cuantizacion | Referenciadas en los grafos: fp32, fp16, bf16, int8 (incluida variante `int8_convrot`), fp8_e4m3fn y nvfp4_awq |
| Idiomas soportados | Ingles y chino (segun los tags de la model card) |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); los pesos referenciados son de terceros y se rigen por sus propios terminos |
| Formato de pesos | safetensors (los pesos son externos; el repositorio no los redistribuye) |

## Arquitectura y entrenamiento

El repositorio no entrena ni define arquitectura: es una capa de orquestacion. Los grafos se construyen sobre dos familias de modelos de terceros, MiniMax H3 para generacion de video a partir de referencia (`reference-to-video`) y SeedVR2 para restauracion y superresolucion. La composicion de nodos de los nueve grafos parseados es: `LoadImage` (29), `VAELoader` (28), `SaveVideo` (16), `CreateVideo` (15), `CLIPLoader` (14) y `UNETLoader` (14), apoyada en cinco nodos de carga de LoRA para intercambiar adaptadores sin recablear el grafo.

Los ficheros de pesos referenciados por nombre dentro de los grafos incluyen `minimax_h3_video_vae_fp16.safetensors`, `minimax_h3_video_vae_int8_convrot.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_latent_upscaler_3d_bf16.safetensors` y su variante fp16, `minimax_h3_fl2v_lightx2v_turbo_4step_v0.1_comfy.safetensors`, `minimax_h3_ref2v_turbo_8step_v1.0_768p_comfyui_bf16.safetensors`, `minimax_h3_hybrid_fl2va_ref2va_b25-49-int8.safetensors`, dos variantes de `qwen3vl_32b_minimax_h3` (int8_convrot y nvfp4_awq), `seedvr2_ema_3b_fp8_e4m3fn.safetensors` y `taeh3.safetensors`. Los nombres indican pipelines turbo de 4 y 8 pasos para reducir el coste de muestreo, y un codificador de texto Qwen3-VL de 32B en versiones cuantizadas.

No se dispone de informacion sobre datasets de entrenamiento, numero de tokens, composicion del corpus ni metodos de alineacion (RLHF o DPO) de los modelos subyacentes, ya que el autor declara explicitamente que no los ha entrenado ni redistribuye sus pesos.

## Capacidades

- Generacion de video a partir de imagen de referencia e imagen inicial, con presets especificos por ruta (OpenVDN+DMD8, SelfLift, Sigma con doble muestreo).
- Salidas en tres niveles de resolucion documentados en los nombres de grafo: 768P, 2K y 4K.
- Muestreo acelerado con variantes turbo de 4 y 8 pasos.
- Lip-sync guiado por audio mediante un VAE de audio dedicado en fp32.
- Superresolucion y restauracion de video como etapa independiente, con multiplicadores de escala opcionales y SeedVR2 (modelo EMA de 3B en fp8_e4m3fn).
- Interpolacion de fotogramas indicada en el grafo de postprocesado (interpolacion tipo DLSS).
- Carga de adaptadores LoRA intercambiables sin recablear el grafo (cinco nodos de carga).
- Separacion de VAE de video y de audio, con variantes fp16 e int8 para ajustar el consumo de VRAM.
- No hay capacidades de tool calling, agentes, vision general ni razonamiento multi-paso declaradas: el alcance es puramente video.

## Casos de uso

- Generacion local de clips desde una imagen fija: usar el grafo `MiniMax+H3｜OpenVDN+DMD8｜通用生视频+768P.json` (45 nodos) como punto de entrada, con la variante turbo de 8 pasos a 768p en bf16, para iterar rapido sobre composiciones antes de subir de resolucion.
- Escalado a 2K y 4K de material ya generado: pasar del preset de 768P a los grafos de 2K o 4K (49 nodos en OpenVDN, 30 en SelfLift, 39 en Sigma), reutilizando el mismo video o imagen semilla y cambiando solo el latente de salida.
- Restauracion y superresolucion de video rodado o existente: emplear el grafo `通用视频超分｜可选倍数版+SeedVR2+DLSS补帧+.json` (10 nodos), que aplica SeedVR2 con factor de escala configurable e interpolacion de fotogramas para elevar tasa y definicion.
- Sincronizacion de labios sobre tomas pregrabadas: cargar el audio y la imagen de referencia en un grafo con `minimax_h3_audio_vae_fp32.safetensors` para producir un clip con movimiento labial condicionado por la pista de voz.
- Consistencia de personaje o estilo entre planos: aprovechar los cinco nodos de carga de LoRA para fijar un adaptador de identidad o estilo durante toda una secuencia, cargando un unico LoRA por pasada segun la advertencia del autor.
- Prototipado en maquina sin VRAM para 4K: elegir las variantes cuantizadas (`int8_convrot`, `nvfp4_awq` en el codificador Qwen3-VL de 32B y `fp8_e4m3fn` en SeedVR2) para reducir huella antes de comprometerse a un render largo.
- Ejecucion en remoto sin instalacion local: los 18 clones en RunningHub enlazados al final permiten lanzar la misma version de los grafos en la nube con la misma configuracion de nodos.
- Referencia de depuracion de pipelines de video: usar la tabla de nodos por grafo y las notas de fallos como base para diagnosticar por que un grafo que funciona en un build de ComfyUI deja de hacerlo en otro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no publica mediciones de tiempo de reloj porque el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload, y que cualquier cifra sin esos parametros seria enganosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No hay cifras publicadas; los nombres de los ficheros sugieren cargas relevantes, con un codificador `qwen3vl_32b` (versiones int8 y nvfp4_awq), un restaurador SeedVR2 de 3B y latent upscaler 3D, ademas de dos VAE de video (fp16 e int8) y un VAE de audio fp32.
- GPU recomendadas: no disponibles en la documentacion. Por el perfil de cargas (modelos de 32B cuantizados y generacion de video 2K/4K) el uso de aceleradoras de datacenter es lo razonable, pero el autor no lo confirma.
- Compatibilidad con GPU de consumo: no disponible. Las cuantizaciones int8, nvfp4 y fp8 estan orientadas a reducir huella, pero no se especifica si cabe en tarjetas de consumo.
- Opciones de despliegue: ComfyUI (build reciente), con las extensiones ComfyUI-VideoHelperSuite, nodos nativos LTX-2 de ComfyUI, ComfyUI-KJNodes, ComfyUI-SeedVR2 y ComfyMath / JSON extract nodes. Alternativamente, ejecucion gestionada en RunningHub.
- Latencia y throughput: no disponibles. El autor no publica tiempos de pared.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. Se han listado unicamente los dos modelos de terceros invocados por los grafos y no se aportan metricas propias de este repositorio que permitan contrastarlo con otros paquetes de workflows.

| Aspecto | Este repositorio | MiniMax H3 (modelo referenciado) | SeedVR2 (modelo referenciado) |
|---|---|---|---|
| Naturaleza | Paquete de 9 grafos de ComfyUI | Modelo de generacion de video | Modelo de restauracion y superresolucion |
| Parametros | No aplica | No disponible | 3B (via `seedvr2_ema_3b_fp8_e4m3fn`) |
| Contexto | No disponible | No disponible | No aplica |
| Rendimiento | Sin benchmarks publicados | No disponible en esta informacion | No disponible en esta informacion |
| Licencia | Apache-2.0 (contenido) | Terminos propios de terceros | Terminos propios de terceros |
| Disponibilidad | Repo HF, 18 copias en RunningHub, bundle en Quark | Pesos no redistribuidos aqui | Pesos no redistribuidos aqui |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni tarjeta de modelo convencional. Quien busque pesos descargables aqui no los encontrara; el tamano del repo es 0,0 GB.
- Fragilidad por nombre de fichero: los grafos resuelven los pesos por nombre exacto. Renombrar o mover los ficheros a otra subcarpeta rompe los loaders, de forma ruidosa o silenciosa segun el nodo. El autor lo senala como la causa mas comun de fallo.
- Acoplamiento a la version: los resultados dependen del hardware y del build de ComfyUI. Un grafo que funciona en una version puede fallar en otra sin que cambie el JSON.
- Acumulacion de LoRA: apilar varios LoRA multiplica su efecto en lugar de mezclarlo. Se recomienda cargar un solo movimiento o estilo cada vez.
- Ordinales inconsistentes: los codigos locales siguen carpetas, mientras que los ordinales de descripcion de origen y de prefijo de guardado difieren; los enlaces deben emparejarse por nombre de ruta, no por numero.
- Sin datos de rendimiento: no hay benchmarks ni tiempos de ejecucion, y no debe inferirse ninguno sin indicar GPU, resolucion, pasos y offload.
- Dependencias no triviales: requiere un build reciente de ComfyUI y cinco extensiones adicionales; sin ellas los grafos no cargan.
- Licencia: el contenido del repositorio es Apache-2.0, pero los pesos de MiniMax H3, SeedVR2 y el codificador Qwen3-VL se rigen por sus propios terminos, que no se detallan aqui y deben revisarse antes de uso comercial.
- Idiomas: los tags declarados son ingles y chino; los nombres de grafo y las notas estan mayoritariamente en chino.
- Sin datos sobre sesgos, tasas de alucinacion ni calidad subjetiva de los videos generados.
- Popularidad nula en el momento de la consulta: 0 descargas y 0 likes, creado el 2026-11-02 y actualizado el 2026-12-14.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-ultra-hd-routes-304
- Tutorial en Bilibili (en chino): https://www.bilibili.com/video/BV1vFYz6HECU/
- Tutorial en YouTube: https://www.youtube.com/watch?v=R3W2ab1_TzY
- RunningHub, copia ejecutable 1: https://www.runninghub.ai/post/2098400619433381889?inviteCode=rh-v1111
- RunningHub, copia ejecutable 2: https://www.runninghub.ai/post/2098414505846992898?inviteCode=rh-v1111
- RunningHub, copia ejecutable 3: https://www.runninghub.ai/post/2098414520787103746?inviteCode=rh-v1111
- RunningHub, copia ejecutable 4: https://www.runninghub.ai/post/2098689766622580737?inviteCode=rh-v1111
- RunningHub, copia ejecutable 5: https://www.runninghub.ai/post/2098689834578698241?inviteCode=rh-v1111
- RunningHub, copia ejecutable 6: https://www.runninghub.ai/post/2098775138884300801?inviteCode=rh-v1111
- Bundle en Quark drive: https://pan.quark.cn/s/9
