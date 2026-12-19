# AI-KSK/ksk-video-228-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-228-comfyui-workflows` no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como parte del episodio 228 de la serie AI-KSK. Contiene dos grafos JSON (71 y 89 nodos, 160 en total) que orquestan la generacion de video imagen-a-video sobre la pila LTX-2 de 19B-22B con codificador de texto Gemma-3, incorporando LoRAs de razonamiento VBVR (240K y 96K), renderizado en tres niveles, sincronizacion labial guiada por audio y un ayudante de recorte en cuadricula de cuatro para transiciones de primer/ultimo fotograma.

El interes practico del repositorio es que documenta una configuracion concreta que el autor considera "optima" y que fue realmente ejecutada, incluyendo ajustes incomodos y fallos conocidos, en lugar de una reconstruccion limpia. No redistribuye pesos: los grafos referencian por nombre exacto de fichero modelos de terceros (LTX 2.3 en variantes dev, distilled 1.1, LoRAs VBVR, upscaler espacial, MelBandRoFormer y Gemma 3 12B IT).

Es relevante ahora porque el ecosistema de generacion de video open source en ComfyUI depende cada vez mas de cadenas de LoRAs y etapas de postprocesado, y este tipo de repositorios sirven como referencia reproducible de cableado, no como modelo evaluable en si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI); los grafos invocan LTX-2, pila de video de 19B-22B con codificador de texto Gemma-3 |
| Parametros totales | No disponible (no es un modelo; los pesos referenciados son de terceros, p. ej. `ltx-2.3-22b-dev.safetensors`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian ficheros safetensors fp16 y fp8 no confirmados; `MelBandRoformer_fp16.safetensors` aparece en fp16) |
| Idiomas soportados | Ingles (`en` en metadatos); las notas y nombres de fichero incluyen chino |
| Licencia | `other` en metadatos de Hugging Face; el contenido del repositorio (grafos y notas) se declara Apache-2.0, los pesos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | No aplica al repositorio (JSON de workflows); los pesos referenciados son `.safetensors` |
| Tamano del repositorio | 0.0 GB (solo grafos JSON e imagenes de portada) |
| Pipeline declarado | `image-to-video` |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-11-09 |
| Ultima actualizacion | 2026-12-18 |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica pesos. Lo que aporta es el cableado de dos grafos de ComfyUI construidos sobre LTX-2 (pila de video de 19B con codificador de texto Gemma-3), en concreto sobre las variantes `ltx-2.3-22b-dev`, `ltx-2.3-22b-distilled-1.1` y `ltx-2.3-22b-distilled-lora-384`, combinadas con LoRAs de razonamiento VBVR (`Ltx2.3-Licon-VBVR-I2V-240K-R32` y `Ltx2.3-Licon-VBVR-I2V-96000-R32`), un LoRA de control de trayectoria de movimiento (`ltx-2.3-22b-ic-lora-motion-track-control-ref0.5`), un upscaler espacial x2 (`ltx-2.3-spatial-upscaler-x2-1.0`) y un modulo de transicion (`ltx2.3-transition`). Para el audio se referencia `MelBandRoformer_fp16` dentro de `MelBandRoformer_comfy`.

La composicion de nodos de los grafos analizados es repetitiva y orientada al muestreo: `KSamplerSelect` x6, `ManualSigmas` x6, `RandomNoise` x6, `CFGGuider` x6, `SamplerCustomAdvanced` x6 y `LTXVConcatAVLatent` x6, ademas de 5 nodos cargadores de LoRA que permiten intercambiar adaptadores sin recablear. El grafo de mayor tamano (89 nodos) implementa un flujo de transicion de primer y ultimo fotograma mediante un ayudante de recorte en cuadricula de cuatro; el otro (71 nodos) corresponde a la ruta de "digital human" de alta probabilidad con destilado 1.1 y VBVR 240K. No se documenta en la informacion disponible ningun detalle de entrenamiento (tokens, composicion del dataset, RLHF/DPO) porque el autor no entrena los modelos base.

## Capacidades

- Generacion de video imagen-a-video a partir de una o varias imagenes fijas y una pista de audio.
- Sincronizacion labial guiada por audio (audio-driven lip sync) mediante el modulo MelBandRoFormer referenciado.
- Renderizado en tres niveles con etapa dedicada de upscale y restauracion.
- Repintado enmascarado (masked repaint) para retoques localizados.
- Transiciones de primer y ultimo fotograma mediante un ayudante de recorte en cuadricula de cuatro.
- Carga de hasta 5 LoRAs simultaneos en el grafo, con advertencia explicita de que apilar varios LoRAs multiplica su efecto en lugar de mezclarlo.
- Control de trayectoria de movimiento mediante LoRA especifico.
- Montaje de MP4 a traves de `VHS_VideoCombine` (VideoHelperSuite) y salida de imagenes PNG.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking: el repositorio es de generacion de video, no de texto.

## Casos de uso

- Produccion de videos de "digital human" con sincronizacion labial: el grafo de 71 nodos combina el destilado 1.1 con el LoRA VBVR 240K para generar planos de persona hablando a partir de una imagen fija y una pista de audio, lo que permite iterar rapido sobre guiones y voces sin reentrenar.
- Transiciones entre planos con primer y ultimo fotograma: el grafo de 89 nodos usa el ayudante de recorte en cuadricula de cuatro para interpolar entre dos imagenes clave, util en montaje de piezas cortas y demos.
- Repintado localizado de planos existentes: la etapa de masked repaint permite corregir zonas concretas de un video ya generado sin rehacer la secuencia completa.
- Restauracion y reescalado de material generado: el upscaler espacial x2 y la etapa de restore se pueden encadenar al final del grafo para subir resolucion de salidas de baja calidad.
- Prototipado de pipelines de video en ComfyUI: los JSON sirven como plantilla reproducible para equipos que quieran montar su propia cadena LTX-2 con LoRAs y medir que etapa falla, dado que los grafos estan encadenados y permiten re-ejecutar solo la etapa defectuosa.
- Control de movimiento en planos generados: el LoRA de motion-track permite imponer una trayectoria de camara o de sujeto concreta sobre la generacion imagen-a-video.
- Referencia de depuracion para integradores: el repositorio documenta explicitamente los fallos mas comunes (renombrado de pesos, apilado de LoRAs, dependencia de version de ComfyUI), lo que lo hace util como checklist de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload, de modo que cualquier cifra sin esos parametros seria enganosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Los grafos referencian pesos de hasta 22B en safetensors, lo que en la practica exige GPUs de gama alta o tecnicas de offload, pero el repositorio no publica cifras.
- GPU recomendadas: no disponible. El autor no especifica GPU de referencia.
- Cabe en GPU de consumo: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos nativos de LTX-2, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use y ComfyUI-LayerStyle. Existen copias ejecutables en RunningHub enlazadas por el autor.
- Latencia y throughput: no disponible. La model card declara que no hay benchmark de wall-clock y que el rendimiento depende de GPU, resolucion, pasos y offload.
- Dependencia critica de ficheros: los grafos resuelven los pesos por nombre exacto de fichero; renombrar o mover los `.safetensors` rompe los cargadores de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun el autor.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con pesos propios y la informacion proporcionada no incluye comparativas con otros repositorios de workflows ni con otras pilas de generacion de video. Como referencia interna, el propio autor enlaza copias equivalentes en ModelScope, Civitai y RunningHub, pero se trata del mismo build y no de alternativas.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no se puede evaluar con benchmarks de modelo y su licencia `other` en Hugging Face convive con una declaracion Apache-2.0 solo para los grafos y notas.
- Los pesos referenciados son de terceros y no se redistribuyen; el autor no reclama autoria sobre LTX-2, Gemma-3 ni los LoRAs VBVR.
- Los grafos resuelven pesos por nombre exacto de fichero; cualquier renombrado o cambio de subcarpeta rompe los cargadores.
- Apilar varios LoRAs multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- No hay benchmark de rendimiento publicado; no se deben asumir cifras de latencia o throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion independiente.
- Idioma declarado: ingles; las notas y nombres de fichero incluyen chino, lo que puede dificultar el mantenimiento en equipos no familiarizados.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no afecta tecnicamente al repositorio pero conviene tenerlo en cuenta al citarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-228-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1x6oLB8E1d/
- Tutorial en YouTube: https://www.youtube.com/watch?v=s3Ct_F3-ndU
- Copia ejecutable en RunningHub (grafo 1): https://www.runninghub.ai/post/2072999064146583552?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (grafo 2): https://www.runninghub.ai/post/2072999065048358912?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-228-comfyui-workflows
- Civitai, workflow "LTX 2.3 Distill 1.1 + VBVR 240K": https://civitai.com/models/3066072
- Civitai, workflow "cuadricula de cuatro, primer y ultimo fotograma": https://civitai.com/models/3066075
