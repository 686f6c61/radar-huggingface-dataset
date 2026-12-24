# AI-KSK/fasth3-omniref-r2v-322

## Resumen

AI-KSK/fasth3-omniref-r2v-322 es un repositorio de Hugging Face que no contiene pesos de un modelo, sino un template oficial de ComfyUI para generacion de video a partir de imagenes de referencia (reference-to-video) mediante el flujo FastVideo FastH3 OmniRef en 8 pasos con VSA. El paquete corresponde al episodio 322 de la serie AI-KSK y el unico activo operativo es un grafo JSON de 25 nodos (`workflows/video_fasth3_ominiref_r2v.json`) acompanado de una imagen de portada extraida de una ejecucion real.

El grafo se construye sobre MiniMax H3, un modelo third-party de reference-to-video, y referencia por nombre exacto cuatro ficheros de pesos que el autor no redistribuye: el checkpoint `fasth3_omniref_8step_pruned_int8_convrot.safetensors`, un VAE de audio en fp32, un VAE de video int8 y un codificador de texto basado en Qwen3-VL de 32B cuantizado NVFP4/AWQ. El interes practico del repositorio esta en documentar el cableado, los ajustes y los errores conocidos de un pipeline concreto, no en ofrecer un modelo entrenado por AI-KSK.

El repo ocupa 0.0 GB, no tiene descargas ni likes en el momento de la consulta y fue creado el 29 de noviembre de 2026 con ultima actualizacion el 15 de diciembre de 2026. Es relevante para quienes quieran reproducir un flujo R2V de 8 pasos en ComfyUI sin tener que reconstruir el grafo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion de video reference-to-video (MiniMax H3) con codificador de texto Qwen3-VL de 32B, VAE de video y VAE de audio; orchestrado como grafo de ComfyUI |
| Parametros totales | No disponible (no se publican parametros del checkpoint `fasth3_omniref_8step_pruned_int8_convrot`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 (checkpoint principal con `pruned_int8_convrot` y VAE de video), NVFP4 + AWQ (codificador Qwen3-VL 32B), fp32 (VAE de audio) |
| Idiomas soportados | No disponible |
| Licencia | MIT (repositorio); la model card menciona tambien Apache-2.0 para grafos y notas; los pesos third-party se rigen por sus propias licencias |
| Formato de pesos | Safetensors (referenciados, no incluidos) y workflow ComfyUI en JSON |

Otros datos del repositorio: 1 grafo JSON de 25 nodos, 1 imagen de portada, tamano de repo 0.0 GB, libreria declarada `minimax-h3`.

## Arquitectura y entrenamiento

El repositorio no entrena ni fine-tunea ningun modelo. Lo que aporta es un grafo de ComfyUI (25 nodos parseados) que orquesta el pipeline FastVideo FastH3 OmniRef de MiniMax H3 para la tarea reference-to-video en 8 pasos, con VSA. La composicion de nodos incluye 3 `MarkdownNote`, 2 `VAELoader`, 1 `SaveVideo`, 1 `ResolutionSelector`, 1 `VAEDecodeAudio` y 1 `VAEDecode`, mas los nodos de carga de los checkpoints y de los codificadores implicados.

Los ficheros de pesos referenciados por el grafo son: `fasth3_omniref_8step_pruned_int8_convrot.safetensors` (checkpoint principal de generacion), `minimax_h3_video_vae_int8_convrot.safetensors` (VAE de video en int8), `minimax_h3_audio_vae_fp32.safetensors` (VAE de audio en fp32) y `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (codificador de texto Qwen3-VL 32B cuantizado NVFP4/AWQ). Todos son modelos third-party y no se redistribuyen en este repositorio.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ni sobre innovaciones tecnicas adicionales mas alla del nombre del flujo (8 pasos, VSA, pruning con cuantizacion `int8_convrot`). La model card indica explicitamente que el autor no entrena los modelos ni reclama autoria sobre ellos.

## Capacidades

- Generacion de video reference-to-video: toma una o mas imagenes de referencia como entrada y produce video condicionado por ellas.
- Generacion con audio: el pipeline incluye un `VAEDecodeAudio` y un VAE de audio dedicado, por lo que el grafo puede decodificar pista de audio.
- Inferencia rapida: flujo configurado a 8 pasos con VSA, orientado a reducir pasos de denoising frente a configuraciones de difusion mas largas.
- Selector de resolucion y codificacion de video: nodo `ResolutionSelector` y nodo `SaveVideo` en el grafo.
- Ejecucion por etapas en ComfyUI: los grafos estan encadenados y permiten re-ejecutar solo la etapa fallida.
- Capacidades multilingues: no disponibles como dato del modelo; la model card no detalla idiomas soportados.
- Tool calling, function calling y uso de agentes: no disponibles; este repositorio es un flujo de generacion de video, no un LLM de proposito general.
- Modo thinking, vision general y otras capacidades: no disponibles; la entrada declarada son imagenes de referencia y el codificador de texto es Qwen3-VL, pero no se detallan capacidades adicionales.

## Casos de uso

- Prototipado de referencia-a-video en ComfyUI: cargar `workflows/video_fasth3_ominiref_r2v.json`, apuntar los loaders a los cuatro safetensors locales y ejecutar una pasada para obtener video condicionado por imagenes de referencia; util porque el grafo ya esta cableado y documentado.
- Produccion de clips personalizados a partir de personajes o productos: usar una o varias imagenes de referencia para generar tomas cortas manteniendo la identidad visual, con el flujo de 8 pasos para reducir tiempo de denoising.
- Pruebas de generacion de video con audio sincronizado: el grafo incluye `VAEDecodeAudio`, por lo que sirve para validar pipelines R2V que devuelven video con pista de audio.
- Reproduccion de experimentos: fijar la semilla y conservar los ajustes tal cual vienen en el JSON para reproducir una ejecucion ya registrada, ya que el repositorio guarda la version efectivamente ejecutada y no un grafo limpio.
- Depuracion por etapas de pipelines de difusion: re-ejecutar unicamente la etapa que falla aprovechando el encadenado del grafo, evitando re-renders completos que ocultan donde se rompio el flujo.
- Referencia para integraciones FastVideo en ComfyUI: usar el JSON como base para adaptar el cableado de MiniMax H3 + Qwen3-VL 32B + VAE de audio/video a otros grafos propios.
- Validacion de cuantizaciones: comprobar en local el comportamiento de un checkpoint `int8_convrot` junto con un codificador `nvfp4_awq`, util para equipos que evaluan combinaciones de precision en video generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se publica ningun benchmark wall-clock y que el runtime depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. La model card indica que depende de GPU, resolucion, numero de pasos y offload. El codificador de texto Qwen3-VL 32B en NVFP4/AWQ y el checkpoint int8 implican un consumo alto, pero no se aportan cifras.
- GPU recomendadas: no disponible; no se enumeran modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; no se confirma si cabe en GPUs como RTX 4090.
- Opciones de despliegue: ComfyUI (build reciente), con nodos ComfyMath / JSON extract. La libreria declarada del repo es `minimax-h3`.
- Latencia y throughput estimados: no disponibles; la model card descarta publicar numeros sin parametros de ejecucion.
- Almacenamiento: el repo ocupa 0.0 GB; los pesos third-party se obtienen aparte.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni con los que existan datos contrastables de parametros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo grafo JSON, notas y una imagen. Sin los cuatro safetensors third-party no se puede ejecutar.
- Los loaders resuelven los ficheros por nombre exacto; si se renombran o se colocan en otra subcarpeta los fallos pueden ser silenciosos o ruidosos segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo valido en un build puede fallar en otro sin cambios en el JSON.
- Riesgo de alucinacion y sesgos: no disponibles como dato publicado para este pipeline; la model card no lo documenta.
- Idiomas y cobertura multilingue: no disponibles.
- Licencias: el repositorio y los grafos se declaran MIT (la model card menciona tambien Apache-2.0 para grafos y notas); los modelos MiniMax H3, los VAE y el codificador Qwen3-VL son third-party y se rigen por sus propios terminos, que deben revisarse antes de uso comercial.
- La model card indica que AI-KSK no entrena los modelos, no redistribuye sus pesos y no reclama autoria sobre ellos.
- La model card contiene enlaces de afiliado y promocionales a una plataforma de API (88API), con divulgacion de posible comision; no son recursos tecnicos del modelo.
- No hay benchmarks de rendimiento publicados; cualquier comparacion contra otros pipelines debe hacerse con parametros equivalentes de GPU, resolucion, pasos y offload.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AI-KSK/fasth3-omniref-r2v-322
- Walkthrough en Bilibili: https://www.bilibili.com/video/BV1AJnm6tEy7/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=RWMIgOFwAqY
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
