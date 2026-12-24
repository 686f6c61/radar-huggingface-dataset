# AI-KSK/ksk-video-267-comfyui-workflows

## Resumen

AI-KSK Episode 267 es un repositorio de flujos de trabajo (workflows) para ComfyUI orientados a generacion de video con la pila LTX-2, publicado por AI-KSK el 9 de noviembre de 2026 y actualizado el 15 de diciembre de 2026. No contiene pesos de modelo: es un conjunto de grafos JSON, imagenes de portada y notas que documentan ocho rutas de produccion verificadas (bloqueo multi-imagen MSR, RetalkPro, director de storyboard, tablero de seis cuadros, avatar, expansion de fotogramas, eliminacion de marcas de agua y coincidencia de primer fotograma).

El repositorio se apoya en modelos de terceros que no redistribuye: la pila de video LTX-2 (variantes de 19B y 22B en desarrollo y destiladas), el codificador de texto Gemma-3 de 12B en formato fp8 y una coleccion de LoRA de identidad, control, lipdub, outpaint y mejora. El valor anadido no es el modelo, sino el cableado de nodos, los ajustes concretos y el registro de combinaciones que funcionan, con 271 nodos analizados en tres grafos y 16 imagenes de portada procedentes de ejecuciones reales.

Es relevante ahora porque LTX-2.3 y 3.5 han desplazado el interes hacia pipelines de video de codigo abierto con audio sincronizado, y este repositorio documenta una configuracion reproducible de esas rutas, aunque con la advertencia explicita de que las rutas dependen de nombres de fichero exactos y de la version de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos de ComfyUI sobre la pila LTX-2 (transformer de video LTX-2.3 de 19B/22B con codificador de texto Gemma-3 12B); no es un modelo propio |
| Parametros totales | No disponible (el repositorio no distribuye pesos; las variantes referenciadas son de 19B y 22B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como dato del repo; los grafos referencian checkpoints en bf16 y fp8 (fp8_e4m3fn y fp8_scaled) |
| Idiomas soportados | Ingles (`language: en`) en la metadata; los prompts admiten texto libre |
| Licencia | Repositorio (grafos y notas): Apache-2.0 segun el README; la metadata de Hugging Face marca `license: other`; los modelos referenciados son de terceros con sus propias condiciones |
| Formato de pesos | No aplica (no se redistribuyen pesos); los modelos referenciados usan `.safetensors`, `.pt` (torchscript) y `.torchscript.pt` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los grafos se construyen sobre LTX-2, la pila de video de 19B con codificador de texto Gemma-3, y sobre variantes LTX-2.3 de 22B en versiones dev y destiladas. La composicion de nodos de los tres grafos analizados es reveladora: 47 nodos `LoraLoaderModelOnly`, lo que permite intercambiar adaptadores sin recablear el grafo; 11 nodos `VAEDecodeTiled` para decodificacion por mosaicos y ahorro de VRAM; 10 nodos `LTXVAudioVAEDecode` junto con 9 `LTXVSeparateAVLatent` y 9 `LTXVConcatAVLatent`, lo que confirma un flujo de latentes de audio y video acoplados; y 9 `SamplerCustomAdvanced` para el muestreo.

Los modelos referenciados por nombre exacto incluyen checkpoints base y destilados (`ltx-2.3-22b-dev_transformer_only_fp8_scaled.safetensors`, `ltx-2.3-22b-dev-dare-ties-distilled-1.1.safetensors`, `ltx-2.3-22b-distilled.safetensors`), LoRA destilados de 384 canales (`ltx-2.3-22b-distilled-lora-384-1.1.safetensors`), LoRA de control y edicion (`ltx-2.3-22b-ic-lora-lipdub-0.9`, `motion-track-control-ref0.5`, `outpaint`, `union-control-ref0.5`), LoRA de identidad y mejora (`LTX2.3-IC-LORA-Dual-Character`, `LTX2.3_Crisp_Enhance`, `LTX2.3_Reasoning_V1`, `LTX-2.3-OmniNFT-RL-Lora_bf16`, `Singularity LTX-2.3 OmniCine`), VAE de video y audio (`LTX23_video_vae_bf16`, `LTX23_audio_vae_bf16`), un escalador espacial x2 (`ltx-2.3-spatial-upscaler-x2-1.1`), proyeccion de texto (`ltx-2.3_text_projection_bf16`) y el codificador `gemma_3_12B_it_fp8_e4m3fn.safetensors`. No se documentan datos de entrenamiento, volumen de tokens ni metodologia de RLHF/DPO: esa informacion corresponde a los modelos de terceros.

## Capacidades

- Generacion de video a partir de texto, de imagen y de video fuente, con ensamblado a MP4 mediante `VHS_VideoCombine` y salida de imagenes PNG.
- Audio sincronizado con labios impulsado por audio (`LTXVAudioVAEDecode`, rutas RetalkPro y lipdub), que constituye una de las ocho rutas verificadas.
- Edicion y expansion de video: repintado enmascarado (masked repaint), expansion de fotogramas (outpaint mediante `ltx-2.3-22b-ic-lora-outpaint`) y coincidencia de primer fotograma.
- Control de movimiento y estructura mediante LoRA de `motion-track-control` y `union-control`.
- Storyboard director y tablero de seis cuadros (seis paneles en un mismo fotograma) con `分镜别乱·六宫格故事板导演台.json` (101 nodos).
- Etapa dedicada de escalado y restauracion de alta resolucion, con `ltx-2.3-spatial-upscaler-x2-1.1` y decodificacion por mosaicos.
- Intercambio de adaptadores sin recablear: 47 nodos de carga de LoRA distribuidos en los grafos analizados.
- Eliminacion de marcas de agua y bloqueo multi-imagen MSR como rutas especificas documentadas en el README.
- No es un modelo de chat ni de razonamiento textual general: el codificador de texto Gemma-3 actua como encoder dentro del pipeline, no como interfaz conversacional.

## Casos de uso

- Produccion de cortos con audio sincronizado: la ruta RetalkPro y los nodos de VAE de audio permiten generar video con lipsync a partir de un audio fuente, util para avatares y presentaciones donde la sincronia labial es requisito.
- Storyboard a video en seis paneles: el grafo `分镜别乱·六宫格故事板导演台.json` sirve para planificar secuencias de seis planos y pasar directamente al render, reduciendo la iteracion manual entre guion visual y video.
- Edicion de video existente: las rutas de repintado enmascarado y expansion de fotogramas permiten corregir o ampliar tomas sin regenerar la escena completa, algo adecuado para postproduccion de material rodado.
- Avatares y personajes consistentes: el LoRA de doble personaje (`LTX2.3-IC-LORA-Dual-Character`) y el bloqueo multi-imagen MSR mantienen la identidad entre cuadros, adecuado para series cortas con personajes recurrentes.
- Restauracion y reescalado de material generado: la etapa de escalado x2 y los nodos `VAEDecodeTiled` permiten subir resolucion de clips con control de VRAM.
- Control de movimiento para visualizacion arquitectonica o de producto: la gramatica de control con `motion-track-control` orienta el movimiento de camara sin reentrenar.
- Prototipado rapido en ComfyUI: al estar los grafos documentados node-by-node con los ajustes reales y las combinaciones fallidas registradas, sirven como base para evitar los fallos tipicos de acoplamiento de LoRA y nombres de fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No hay benchmark de tiempo de reloj en el repositorio; el autor indica que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload, y que cualquier cifra sin esos parametros carece de sentido.
- La presencia de checkpoints de 19B y 22B en bf16 y fp8, junto con 11 nodos `VAEDecodeTiled`, apunta a un requisito alto de VRAM; no se disponen valores concretos.
- No se indican GPU recomendadas por parte del autor.
- Opciones de despliegue: ComfyUI (build reciente) con nodos nativos LTX-2, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use y ComfyUI-LayerStyle. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta pila.
- Existen nueve copias ejecutables en RunningHub enlazadas al final del repositorio, lo que sugiere que el autor cuando menos ha validado la ejecucion en ese entorno gestionado.

## Comparativa con modelos similares

| Criterio | AI-KSK/ksk-video-267-comfyui-workflows | Pila LTX-2.3 de terceros | Otros pipelines de video ComfyUI |
|---|---|---|---|
| Tipo | Repositorio de grafos y notas | Modelos de video con codificador Gemma-3 | Grafos y nodos propios |
| Pesos incluidos | No | Si (no redistribuidos aqui) | No aplica |
| Licencia | Apache-2.0 en contenidos, metadata de HF `other` | Propias de cada tercero | Variable |
| Contexto de parametros | 19B/22B referenciados | 19B/22B | No disponible |
| Benchmarks publicados | No | No disponibles en esta ficha | No disponible |
| Despliegue | ComfyUI y RunningHub | ComfyUI | ComfyUI |

No hay modelos comparables equivalentes en la informacion disponible, porque el objeto es un conjunto de workflows y no un modelo con parametros y metricas propias.

## Limitaciones y advertencias

- No se envian los ficheros JSON de workflow segun el propio README, pese a que se enumeran ocho ficheros de workflow, tres de ellos analizados; existe una contradiccion explicita entre la advertencia inicial y el recuento de la descripcion.
- Los grafos resuelven los pesos por nombre de fichero exacto: renombrar o mover los checkpoints rompe los cargadores de forma silenciosa o ruidosa segun el nodo. Es la causa mas frecuente de fallo documentada.
- Acumular varios LoRA multiplica su efecto en lugar de mezclarlo; hay que cargar un movimiento o un estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- La licencia del repositorio aparece como Apache-2.0 en el README y como `other` en la metadata de Hugging Face; para uso comercial hay que verificar ambas y, sobre todo, las condiciones de los modelos de terceros referenciados.
- El proyecto no redistribuye pesos ni reclama autoria sobre LTX-2 o Gemma-3; cualquier distribucion de los clips generados debe ajustarse a las licencias de esos modelos.
- El idioma declarado es exclusivamente ingles, aunque los grafos tienen nombres en chino y los tutoriales se publican en bilibili y YouTube.
- El repositorio ocupa 0.0 GB, lo que confirma que no incluye material pesado y que toda la carga de modelos recae en el usuario.
- Es un articulo de tutorial de un episodio de serie, con una unica version; no hay garantia de mantenimiento ni de compatibilidad futura con los nodos indicados.
- Las rutas de eliminacion de marcas de agua pueden tener implicaciones legales en funcion de la procedencia del material de entrada; conviene revisar antes de su uso productivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-267-comfyui-workflows
- Tutorial en bilibili (chino): https://www.bilibili.com/video/BV1xw7F6XE7K/
- Tutorial en YouTube: https://www.youtube.com/watch?v=sRS4Z5Kj59Y
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2067652016737968129?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2067822291773378561?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2067822318637895681
