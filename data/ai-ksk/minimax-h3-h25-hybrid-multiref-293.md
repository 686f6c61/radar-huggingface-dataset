# AI-KSK/minimax-h3-h25-hybrid-multiref-293

## Resumen

AI-KSK/minimax-h3-h25-hybrid-multiref-293 no es un modelo de pesos, sino un paquete de flujos de trabajo (workflows) para ComfyUI publicado por el autor AI-KSK dentro de su serie "Episode 293". Concretamente, distribuye un grafo JSON de 47 nodos (`MiniMax+H3+H25+Hybrid+多参8步最优实现.json`) que orquesta una generacion de video por referencia multiple con 8 pasos de muestreo sobre los modelos MiniMax H3 (referencia-a-video) y un codificador Qwen3-VL de 32 mil millones de parametros.

El repositorio no incluye pesos ni checkpoints: los grafos resuelven por nombre de fichero modelos de terceros (VAE de audio y de video, modelos bf16 de fl2v, fl2va y ref2va, y el Qwen3-VL en formato NVFP4 AWQ) que el usuario debe descargar y colocar en las rutas esperadas. El paquete resuelve un problema de reproducibilidad: documenta el cableado, los ajustes de nodo y los fallos encontrados al ejecutar el pipeline.

Es relevante para desarrolladores e investigadores que trabajan con generacion de video en ComfyUI y necesitan una referencia funcional de un grafo multi-referencia de 8 pasos, aunque el paquete no acompaña ningun benchmark de rendimiento ni comparativa de calidad. El repo ocupa 0,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es Apache-2.0 para los contenidos propios del repositorio (grafo y notas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de workflow para ComfyUI); los modelos referenciados son MiniMax H3 (referencia-a-video) y Qwen3-VL 32B como codificador |
| Parametros totales | no disponible (los pesos no se redistribuyen en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | referenciadas por nombre de fichero: bf16 (fl2v turbo, fl2va, ref2va), fp16 (VAE de video), fp32 (VAE de audio), NVFP4 AWQ (Qwen3-VL 32B) |
| Idiomas soportados | en, zh (segun las etiquetas de la model card) |
| Licencia | Apache-2.0 para el contenido del repositorio; los pesos referenciados se rigen por sus propias licencias de terceros |
| Formato de pesos | safetensors (ficheros referenciados, no incluidos) |
| Tamano del repositorio | 0,0 GB |
| Numero de ficheros de workflow | 1 (47 nodos) |
| Software requerido | ComfyUI reciente, ComfyUI-KJNodes, ComfyMath / nodos de extraccion JSON |

Ficheros de modelo referenciados dentro de los grafos:

| Fichero |
|---|
| `minimax_h3_audio_vae_fp32.safetensors` |
| `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors` |
| `minimax_h3_fl2va_bf16.safetensors` |
| `minimax_h3_ref2va_bf16.safetensors` |
| `minimax_h3_video_vae_fp16.safetensors` |
| `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` |

Composicion de nodos del grafo analizado: `LoadImage` x9, `ImageScaleToTotalPixels` x9, `VAELoader` x2, `LoadAudio` x2, `TrimAudioDuration` x2, `ResolutionSelector` x1, mas un nodo cargador de LoRA.

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado propio. AI-KSK declara explicitamente que no ha entrenado los modelos MiniMax H3, que no redistribuye sus pesos y que no reclama autoria sobre ellos; lo que aporta es el cableado del grafo, los ajustes de los nodos y el registro de los intentos fallidos.

Los grafos se construyen sobre MiniMax H3 en su variante referencia-a-video, combinando el modelo `ref2va` (referencia a video y audio) con `fl2v_turbo_8step` para un muestreo de 8 pasos, los VAE de video (fp16) y de audio (fp32), y Qwen3-VL 32B en cuantizacion NVFP4 AWQ como codificador de texto/vision. La entrada declarada incluye una o mas imagenes fijas, un video fuente y una pista de audio, con nodos de escalado a pixeles totales para normalizar las referencias. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de post-entrenamiento (RLHF/DPO) de los modelos subyacentes.

## Capacidades

- Generacion de video condicionada por multiples imagenes de referencia (multi-reference) con 8 pasos de muestreo.
- Generacion condicionada por audio y por video fuente (los grafos declaran `LoadAudio` y entrada de video).
- Uso de LoRA: un nodo cargador de LoRA permite intercambiar adaptadores sin recablear el grafo.
- Codificacion multimodal texto-imagen mediante Qwen3-VL 32B en formato NVFP4 AWQ.
- Flujos encadenados por etapas, con nodos de previsualizacion intermedia antes del render final.
- Soporte multilingue limitado a ingles y chino segun las etiquetas declaradas.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.

## Casos de uso

- Generacion de video a partir de varias imagenes de referencia: el grafo tiene 9 nodos `LoadImage` con normalizacion por `ImageScaleToTotalPixels`, lo que permite fijar la identidad de un personaje o producto en varias vistas antes de sintetizar el clip.
- Sincronizacion de video con pista de audio: los nodos `LoadAudio` y `TrimAudioDuration` recortan la pista a la duracion objetivo, adecuado para clips musicales o doblaje.
- Prototipado rapido con 8 pasos: el checkpoint `fl2v_turbo_8step` reduce el numero de pasos de muestreo, util para iterar sobre prompts y referencias antes de un render largo.
- Integracion en pipelines de ComfyUI ya existentes: el grafo se puede cargar tal cual y sustituir unicamente las rutas de los cargadores, lo que encaja en estudios que ya automatizan ComfyUI por API.
- Evaluacion de cuantizaciones: el repositorio referencia el mismo VAE en fp16/fp32 y un codificador en NVFP4 AWQ, por lo que sirve como base para comparar precision y consumo de VRAM entre variantes.
- Reproduccion de resultados de la serie AI-KSK: la model card documenta los ajustes exactos ejecutados, de modo que el grafo actua como registro reproducible del episodio 293.
- Ajuste de identidad con LoRA: el nodo cargador de LoRA permite insertar adaptadores entrenados por el usuario sin reescribir el grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no hay ningun benchmark de tiempo de ejecucion publicado, que el rendimiento depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload, y que la ejecucion de referencia solo se documenta en una imagen de portada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible. La presencia de un codificador Qwen3-VL de 32.000 millones de parametros y de checkpoints bf16 de MiniMax H3 sugiere GPUs de gama alta o de centro de datos, pero el autor no publica requisitos minimos.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (requisito obligatorio), con dependencias ComfyUI-KJNodes y ComfyMath / nodos de extraccion JSON. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card rechaza explicitamente publicar cifras sin parametros de GPU, resolucion, pasos y offload.
- Nota de portabilidad: los resultados dependen de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparativas con otros workflows, y no se dispone de resultados cuantitativos de este paquete frente a alternativas.

| Aspecto | Este repositorio | Alternativas |
|---|---|---|
| Tipo | Workflow ComfyUI (47 nodos) sobre MiniMax H3 | no disponible |
| Parametros | no disponible (pesos de terceros) | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no publicado | no disponible |
| Licencia | Apache-2.0 (repositorio); pesos bajo licencias de terceros | no disponible |
| Disponibilidad | Hugging Face (repo 0,0 GB), ModelScope, RunningHub, Quark drive | no disponible |

## Limitaciones y advertencias

- No es un modelo: el repositorio contiene un grafo JSON y una imagen de portada; no se distribuyen pesos y no se reclama autoria sobre los modelos MiniMax H3 ni Qwen3-VL.
- Dependencia critica de nombres de fichero: los grafos resuelven los pesos por nombre exacto; renombrar los ficheros o moverlos de subcarpeta provoca fallos de carga, silenciosos o con error segun el nodo. Es la causa mas comun de fallo documentada.
- Fragilidad de versiones: los resultados dependen del hardware y de la version de ComfyUI; un grafo valido puede romperse sin cambios en el JSON.
- Sin validacion de calidad: el autor indica que no se produjo render, medicion de tiempos ni comparativa de calidad para este paquete; la unica evidencia visual es una imagen de portada.
- Licencias de terceros: aunque el repositorio se publica bajo Apache-2.0, los pesos MiniMax H3 y Qwen3-VL referenciados se rigen por sus propios terminos, que no se detallan y deben verificarse antes de un uso comercial.
- Dependencias externas obligatorias: ComfyUI-KJNodes y ComfyMath / nodos de extraccion JSON deben estar instalados.
- Idiomas: las etiquetas declaran solo ingles y chino; no hay informacion sobre comportamiento en castellano.
- Enlaces con afiliacion: la model card incluye un enlace de referido a una plataforma de API (88API) con divulgacion de comision.
- Sin datos de sesgo, alucinacion ni contexto maximo: no hay informacion disponible sobre estos aspectos en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-h25-hybrid-multiref-293
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-h25-hybrid-multiref-293
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1dygg6EE6W/
- Tutorial en YouTube: https://www.youtube.com/watch?v=9x-GKFry8OM
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2088213692442173441?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2088221911972106242?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/07bdc81784ce
- Plataforma de API con enlace de afiliado (88API): https://88api.ai/sign-up?aff=usx3
