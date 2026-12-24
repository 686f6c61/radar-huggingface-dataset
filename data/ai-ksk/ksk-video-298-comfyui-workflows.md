# AI-KSK/ksk-video-298-comfyui-workflows

## Resumen

AI-KSK Episode 298 es un repositorio de flujos de trabajo (workflows) para ComfyUI, no un modelo de inteligencia artificial entrenado. Lo publica el usuario AI-KSK bajo licencia Apache-2.0 y contiene un unico grafo JSON de 15 nodos acompanado de cuatro imagenes de portada, con un tamano total de repositorio de 0,0 GB. El repositorio no redistribuye pesos de ningun modelo.

El grafo implementa una "director console" para generacion de video de duracion prolongada mediante encadenamiento de contexto (context relay) y extension mas alla de los 15 segundos, con el objetivo de producir un corto narrativo completo en un solo pase. Se apoya en modelos de terceros de MiniMax H3, una arquitectura de referencia a video (reference-to-video), combinada con adaptadores LoRA y nodes de parcheo de atencion (SageAttention) para reducir memoria.

Es relevante ahora porque ilustra un patron practico de orquestacion de video generativo en ComfyUI: montaje MP4 con VideoHelperSuite, carga de LoRA sin recableado y decodificacion de audio y video con VAEs separados. La fecha de creacion es el 14 de noviembre de 2026 y la ultima actualizacion el 14 de diciembre de 2026.

## Especificaciones tecnicas

Este repositorio no es un modelo, por lo que las especificaciones de parametros, contexto y cuantizacion no aplican a un modelo propio. Se indican los datos del repositorio y de los modelos de terceros a los que hace referencia.

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de ComfyUI (15 nodos) sobre modelos de terceros MiniMax H3 referencia-a-video |
| Parametros totales | No disponible (no redistribuye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el grafo encadena contexto para superar 15 segundos de video) |
| Tipos de cuantizacion | Referencias a fp32, bf16, fp16, int8, nvfp4 y awq en los nombres de fichero de pesos de terceros |
| Idiomas soportados | en, zh (segun tags del repositorio) |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas) |
| Formato de pesos | JSON del grafo; los pesos referenciados son safetensors de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica ningun modelo. Su aporte tecnico es el cableado del grafo: un unico workflow JSON de 15 nodos exportado tal cual se ejecuto. La composicion de nodos incluye tres `LoraLoaderModelOnly`, tres `MarkdownNote`, dos `VAELoader`, un `CLIPLoader`, un `MiniMaxH3MemoryEfficientSageAttentionPatch`, un `PathchSageAttentionKJ` y el nodo de ensamblaje `VHS_VideoCombine` de VideoHelperSuite.

Los grafos se apoyan en MiniMax H3 (referencia-a-video) y referencian por nombre exacto de fichero siete pesos de terceros: `HMNSFW_AIO_V2.safetensors`, `HMPenis_v2_e35.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors`, `minimax_h3_hybrid_fl2va_ref2va_b25-49-int8.safetensors`, `minimax_h3_video_vae_fp16.safetensors` y `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`. No se han publicado datos de entrenamiento, composicion de dataset ni procesos de RLHF/DPO, ya que el autor no entreno estos pesos.

## Capacidades

- Generacion de video a partir de referencias (reference-to-video) mediante MiniMax H3.
- Encadenamiento de contexto (context relay) para superar los 15 segundos y producir clips de mayor duracion.
- Ensamblaje de video MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Carga intercambiable de adaptadores LoRA (tres nodos `LoraLoaderModelOnly`) sin recablear el grafo.
- Decodificacion separada de audio y video mediante dos nodos `VAELoader` (VAE de audio en fp32 y VAE de video en fp16).
- Parcheo de atencion eficiente en memoria (SageAttention) para reducir consumo de VRAM.
- Soporte de idiomas en y zh en la documentacion y notas del repositorio.
- No incluye tool calling, agentes ni modo de razonamiento, al no ser un modelo de lenguaje propio.

## Casos de uso

- Produccion de cortos narrativos: el grafo permite encadenar contexto y superar los 15 segundos para generar un episodio completo en un solo pase, util para creadores que necesitan piezas de video con continuidad temporal.
- Prototipado rapido de video generativo en ComfyUI: un unico grafo con loaders de LoRA permite iterar estilos o movimientos cambiando solo el adaptador, sin rehacer el cableado.
- Experimentacion con atencion eficiente en memoria: los nodos SageAttention permiten ejecutar modelos de video grandes en GPUs con VRAM limitada, util para laboratorios con hardware modesto.
- Demostraciones educativas: el repositorio incluye tutoriales en Bilibili y YouTube que documentan el montaje del grafo, util para formacion en flujos de ComfyUI.
- Replicabilidad de resultados: las cuatro imagenes de portada son fotogramas reales de la ejecucion grabada, lo que permite verificar visualmente la salida del grafo.
- Integracion en pipelines de contenido: el MP4 generado puede alimentar flujos posteriores de montaje o publicacion automatica, dado que la salida es un fichero estandar por `VHS_VideoCombine`.
- Estudio de fallos y depuracion: el autor conserva las configuraciones "incomodas" y registra lo que fallo, util como referencia de depuracion de grafos encadenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica mediciones de tiempo de ejecucion y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica en el repositorio; depende de los pesos de terceros referenciados (incluyen variantes int8, nvfp4 y awq, lo que sugiere despliegues de alta demanda de memoria).
- GPU recomendadas: no especificadas por el autor. Dado el uso de MiniMax H3 y un modelo de lenguaje de 32B (qwen3vl_32b) en el grafo, se requiere hardware de gama alta; no se confirma ningun modelo concreto en la informacion disponible.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la inclusion de parches SageAttention y variantes cuantizadas sugiere intentos de reducir huella de memoria, pero sin cifras publicadas.
- Opciones de despliegue: ComfyUI (build reciente), ComfyUI-VideoHelperSuite, ComfyUI-KJNodes. Tambien hay copias ejecutables en RunningHub (dos enlaces).
- Latencia y throughput: no disponibles; el autor descarta publicar cifras sin parametros de hardware, resolucion y pasos.

## Comparativa con modelos similares

El repositorio no es un modelo, por lo que la comparativa con modelos de la misma categoria no aplica directamente. Se comparan los modelos de terceros referenciados en el propio grafo, segun los nombres de fichero.

| Elemento | Tipo | Rol en el grafo | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax H3 (varias variantes) | Modelo de video referencia-a-video de terceros | Nucleo generativo | No disponible en el repo | No redistribuido |
| qwen3vl_32b_minimax_h3_nvfp4_awq | Modelo multimodal de 32B (cuantizado) | Codificador/condicionamiento | No disponible en el repo | No redistribuido |
| HMNSFW_AIO_V2 / HMPenis_v2_e35 | Adaptadores LoRA de terceros | Estilo/contenido | No disponible en el repo | No redistribuido |
| AI-KSK Episode 298 workflows | Grafo de ComfyUI | Orquestacion | Apache-2.0 | Publico en Hugging Face y ModelScope |

## Limitaciones y advertencias

- El repositorio no redistribuye pesos; los modelos de terceros tienen sus propios terminos, que no se detallan en la informacion disponible.
- Los grafos resuelven los pesos por nombre exacto de fichero; si se renombran o se ubican en otra subcarpeta, los loaders fallan (silenciosa o ruidosamente segun el nodo). Es la causa mas comun de error.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un movimiento o un estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- No hay benchmarks ni mediciones de rendimiento publicadas.
- El contenido referenciado incluye adaptadores con nombres NSFW explicitos; debe revisarse la idoneidad para uso en produccion o en entornos institucionales.
- La licencia Apache-2.0 cubre solo el contenido del repositorio (grafos y notas), no los pesos de terceros.
- Riesgo de alucinacion y sesgos: no aplica de forma directa al no ser un modelo de lenguaje propio, pero los modelos de terceros subyacentes pueden presentar sesgos no documentados en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-298-comfyui-workflows
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-298-comfyui-workflows
- Civitai: https://civitai.com/models/3051742
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1om8m66EzP/
- Tutorial en YouTube: https://www.youtube.com/watch?v=nZV1bqNrK8s
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2090426764001636354?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2090778366399295489?inviteCode=rh-v1111
- Plataforma de APIs (enlace de afiliado declarado por el autor): https://88api.ai/sign-up?aff=usx3
