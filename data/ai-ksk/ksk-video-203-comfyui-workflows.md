# AI-KSK/ksk-video-203-comfyui-workflows

## Resumen

AI-KSK/ksk-video-203-comfyui-workflows no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que documentan la generacion de video con la pila LTX-2. En concreto, reune dos grafos JSON con 79 y 106 nodos respectivamente, orientados a la generacion de video multi-imagen con control de primer/ultimo fotograma, control mediante IC-LoRA Union y sincronizacion labial (lip-sync) con audio. El autor, AI-KSK, no entrena ni redistribuye pesos: aporta el cableado de nodos, los ajustes y el registro de lo que fallo en la practica.

El repositorio es relevante para desarrolladores que quieran reproducir una tuberia de video generativo con LTX-2 en ComfyUI sin empezar de cero, ya que incluye la composicion exacta de nodos, los nombres de archivo de los pesos referenciados y notas de instalacion. El modelo subyacente es LTX-2 (pila de video de 19B con codificador de texto Gemma-3), aunque el repositorio tambien referencia variantes de 22B (LTX 2.3) y adaptadores LoRA.

El tamano del repositorio es de 0,0 GB (solo grafos e imagenes de portada), no contiene pesos y la licencia declarada es "other", con el contenido del repositorio bajo Apache-2.0 segun las notas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows ComfyUI sobre LTX-2 (video) |
| Parametros totales | No disponible (modelo subyacente LTX-2 de 19B / LTX 2.3 de 22B referenciado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias a GGUF (Q8_0, Q4_K_S, Q2_K) y FP8 en los pesos enlazados |
| Idiomas soportados | Ingles (en) |
| Licencia | other (contenido del repo: Apache-2.0 segun notas del autor) |
| Formato de pesos | No aplica al repo; los grafos referencian safetensors y GGUF de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los grafos se construyen sobre LTX-2, la pila de video de 19B con codificador de texto Gemma-3, y referencian variantes LTX 2.3 de 22B. La composicion de nodos parseada incluye `GetNode` x29, `SetNode` x18, `MarkdownNote` x8, `ImageScaleBy` x5, `ResizeImagesByLongerEdge` x5 e `ImageResizeKJv2` x5, ademas de 4 nodos cargadores de LoRA que permiten intercambiar adaptadores sin recablear el grafo.

Los grafos resuelven los pesos por nombre de archivo exacto. Entre los archivos referenciados figuran `LTX-2-dev-Q8_0.gguf`, `LTX23_audio_vae_bf16.safetensors`, `LTX23_video_vae_bf16.safetensors`, `ltx-2-19b-distilled-fp8_transformer_only.safetensors`, `ltx-2.3-22b-dev_transformer_only_fp8_scaled.safetensors`, `ltx-2.3-22b-distilled-lora-384.safetensors`, `gemma-3-12b-it-Q2_K.gguf`, `gemma_3_12B_it_fp8_e4m3fn.safetensors`, `ltx-2-spatial-upscaler-x2-1.0.safetensors`, `MelBandRoformer_fp16.safetensors` y un VAE ligero opcional (`taeltx2_3.safetensors`). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generacion de video a partir de una o varias imagenes fijas, texto y pista de audio.
- Control de primer y ultimo fotograma con grafos que admiten hasta 20 imagenes.
- Control mediante IC-LoRA Union, con 4 cargadores de LoRA intercambiables.
- Sincronizacion labial (lip-sync) dirigida por audio mediante el grafo destilado de LTX 2.
- Etapa dedicada de escalado y restauracion (upscaler espacial x2).
- Repintado enmascarado (masked repaint).
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Nodos de vista previa intermedia con VAE ligero para inspeccionar antes de renderizar.
- Entrada: imagenes fijas, pista de audio y prompts de texto. Salida: video MP4.

## Casos de uso

- Generacion de video corto con primer y ultimo fotograma fijados: util para animar transiciones entre dos imagenes de producto o escenas, usando el grafo multi-imagen de 79 nodos.
- Creacion de avatares digitales con lip-sync: el grafo destilado de LTX 2 sincroniza los labios con una pista de audio, adecuado para presentadores virtuales y videos formativos.
- Prototipado de video generativo en ComfyUI: los grafos exportados con el diseno original de nodos sirven como base reproducible para experimentar con LTX-2 sin partir de cero.
- Control estilistico y de camara mediante LoRA: los 4 cargadores de LoRA permiten aplicar adaptadores de estilo o de control de camara (por ejemplo `ltx-2-19b-lora-camera-control-static.safetensors`) sin recablear.
- Repintado enmascarado de regiones concretas: permite corregir partes de un video existente sin regenerar el plano completo.
- Escalado y restauracion de video generado: la etapa de upscaler espacial x2 mejora la resolucion de salidas de baja resolucion antes del ensamblaje final.
- Documentacion tecnica reproducible: las notas de instalacion y los nombres de pesos facilitan montar el entorno en una maquina nueva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que no publica benchmark de tiempo real porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los grafos referencian pesos LTX-2 de 19B y LTX 2.3 de 22B en cuantizaciones GGUF (Q8_0, Q4_K_S, Q2_K) y FP8, lo que sugiere que se puede reducir el consumo con cuantizacion, pero no se dan cifras.
- GPU recomendadas: no disponible. El autor no especifica modelos de GPU.
- Cabe en GPU de consumo: no disponible; la disponibilidad de cuantizaciones GGUF Q4_K_S y Q2_K indica que se busca reducir requisitos, pero sin datos confirmados.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos nativos LTX-2, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use y rgthree-comfy. Los grafos tambien tienen copias ejecutables en RunningHub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | AI-KSK ksk-video-203 | Repositorio de workflows ComfyUI generico | Modelo LTX-2 (pesos) |
|---|---|---|---|
| Tipo | Workflows JSON + notas | Workflows JSON | Modelo de video |
| Parametros | No aplica | No aplica | 19B / 22B |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | other (repo Apache-2.0) | Variable | Terminos del autor de LTX-2 |
| Disponibilidad | Hugging Face + RunningHub | Hugging Face | Pesos de terceros referenciados |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se colocan en otra subcarpeta, los cargadores fallan de forma silenciosa o ruidosa segun el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un movimiento o un estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos; los modelos referenciados son de terceros y estan sujetos a sus propios terminos.
- Licencia "other": conviene revisar los terminos antes de uso comercial, tanto del repositorio como de los pesos de LTX-2 y Gemma-3 referenciados.
- Solo se declara soporte de idioma ingles.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El contenido de los grafos incluye nombres de archivo en chino; puede requerir atencion en entornos con codificacion distinta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-203-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV186wEzRENT/
- Tutorial en YouTube: https://www.youtube.com/watch?v=Pb6oDvvj-VQ
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2032460701406601217?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999198418837504?inviteC
- VAE ligero opcional (taehv): https://github.com/madebyollin/taehv/blob/main/safetensors/taeltx2_3.safetensors
