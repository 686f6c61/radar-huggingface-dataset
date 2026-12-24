# AI-KSK/ksk-video-243-comfyui-workflows

## Resumen

AI-KSK/ksk-video-243-comfyui-workflows no es un modelo en sentido estricto, sino un repositorio de flujos de trabajo de ComfyUI publicado por el usuario AI-KSK como episodio 243 de su serie divulgativa. Contiene un grafo de 35 nodos construido alrededor del nodo LTX Director que unifica en una sola línea de tiempo lo que de otro modo requeriría cinco flujos separados de LTX 2.3, combinando imagenes, texto y audio, e incorporando el LoRA audio-video OmniNFT.

El repositorio actua como capa de orquestacion: no entrena ni redistribuye pesos, sino que documenta el cableado, los ajustes concretos y los fallos observados sobre la pila de generacion de video LTX-2 (mencionada como de 19B-22B segun el archivo de pesos, con codificador de texto Gemma-3). Su relevancia es practica: permite reproducir un pipeline de generacion de video con sincronizacion labial y etapa de reescalado sin reconstruir el grafo manualmente.

El tamano del repo es de 0.0 GB porque no incluye modelos; todas las dependencias se resuelven por nombre exacto de archivo en los nodos cargadores. La licencia declarada del repositorio es Apache-2.0 para grafos y notas (la etiqueta de Hugging Face marca "other"), mientras que los modelos referenciados son de terceros y se rigen por sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: grafo de ComfyUI con 35 nodos sobre la pila LTX-2 (sistema referenciado como "LTX-2 19B video stack" con codificador Gemma-3) |
| Parametros totales | No disponible (repo sin pesos; 0.0 GB). Los archivos de pesos referenciados incluyen un LTX-2.3 de 22B segun el nombre del archivo y un Gemma 3 12B IT en fp8 |
| Parametros activos | No disponible (no se especifica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como modelo; los archivos referenciados incluyen bf16 (`LTX23_audio_vae_bf16.safetensors`, `ltx-2.3_text_projection_bf16.safetensors`), fp8 e4m3fn (`gemma_3_12B_it_fp8_e4m3fn.safetensors`) y un checkpoint destilado DARE-TIES 1.1 |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Repositorio (grafos y notas): Apache-2.0. Etiqueta en Hugging Face: "other". Modelos referenciados: de terceros, bajo sus propios terminos |
| Formato de pesos | safetensors (referenciados por nombre de archivo; no redistribuidos en el repositorio) |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio. Lo que contiene es un grafo de inferencia de ComfyUI con 35 nodos, guardado tal como fue exportado y ejecutado, sin reconstruccion posterior. La composicion de nodos documentada incluye `MarkdownNote` x3, `VAELoaderKJ` x2, `BasicScheduler` x2, `SamplerCustomAdvanced` x2, `KSamplerSelect` x2 y `LTXVConcatAVLatent` x2, ademas de un nodo cargador de LoRA que permite intercambiar adaptadores sin recablear el grafo. El flujo integra una etapa dedicada de reescalado/restauracion y el ensamblaje a MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).

Los modelos referenciados por nombre dentro de los grafos son `LTX23_audio_vae_bf16.safetensors`, `OmniNFT-comfyui.safetensors`, `gemma_3_12B_it_fp8_e4m3fn.safetensors`, `ltx-2.3-22b-dev-dare-ties-distilled-1.1.safetensors`, `ltx-2.3-spatial-upscaler-x2-1.1.safetensors`, `ltx-2.3_text_projection_bf16.safetensors` y `taeltx2_3.safetensors`. Los nodos resuelven estos archivos por nombre exacto, de modo que renombrarlos o moverlos de subcarpeta obliga a editar los cargadores; segun el autor, es la causa mas frecuente de fallo de un grafo que por lo demas es correcto. El LoRA OmniNFT aporta la componente audio-video (sincronizacion labial). Se desconoce la composicion de datos de entrenamiento, el numero de tokens y si se aplicaron tecnicas de RLHF o DPO, porque no es informacion publicada en el repositorio.

## Capacidades

- Generacion de video a partir de una linea de tiempo unificada que admite imagenes, texto y audio en el mismo grafo.
- Sincronizacion labial guiada por audio (audio-driven lip sync) mediante el LoRA audio-video OmniNFT.
- Etapa dedicada de reescalado y restauracion espacial, con el modelo `ltx-2.3-spatial-upscaler-x2-1.1.safetensors`.
- Ensamblaje automatico de la salida a MP4 mediante `VHS_VideoCombine` de VideoHelperSuite.
- Carga de adaptadores LoRA sin recablear: un solo nodo cargador de LoRA en el grafo.
- Control de la generacion mediante semilla, ajustes de muestreo y previsualizacion de nodos intermedios antes del render final.
- Reejecucion selectiva de una etapa fallida, dado que los grafos estan encadenados.
- Texto y prompts en ingles (unico idioma declarado).

## Casos de uso

- Produccion de clips con sincronizacion labial: el flujo integra audio y video en una sola linea de tiempo con el LoRA OmniNFT, lo que permite generar tomas de habla sin concatenar flujos independientes de audio y video.
- Prototipado rapido de video generativo desde imagenes: el grafo acepta una imagen de referencia y un prompt de texto, sirviendo para explorar variaciones de escena antes de comprometer un render largo.
- Restauracion y mejora de resolucion de video generado: la etapa de upscaler x2 con `ltx-2.3-spatial-upscaler-x2-1.1.safetensors` permite partir de una generacion a baja resolucion y escalarla sin salir del grafo.
- Automatizacion de contenido para redes o demos: el ensamblaje directo a MP4 mediante VideoHelperSuite reduce el trabajo manual de postprocesado.
- Docencia y aprendizaje de pipelines de video en ComfyUI: el repositorio incluye notas y preserva los ajustes originales, incluidos los problematicos, lo que sirve como material de referencia sobre que funciona y que falla.
- Ejecucion en la nube sin instalacion local: las copias en RunningHub enlazadas en la model card permiten lanzar el mismo grafo sin montar ComfyUI ni descargar los pesos.
- Reproduccion de resultados: al fijar la semilla y conservar el JSON exportado, es posible repetir la ejecucion registrada y comparar con la imagen de portada del repositorio, que procede de esa ejecucion real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio indica que no publica tiempos de ejecucion medidos y argumenta que cualquier cifra sin GPU, resolucion, numero de pasos y ajustes de offload resultaria engañosa.

## Requisitos de hardware

- VRAM estimada: no disponible como dato publicado. Como referencia indirecta, el repositorio referencia pesos de un LTX-2.3 de 22B, un Gemma 3 12B IT en fp8 y un VAE de audio en bf16, lo que situa el requisito dentro de la gama de GPU de 24 GB o superiores solo si se aplican offload y cuantizacion; no hay confirmacion en la documentacion.
- GPU recomendadas: no disponible. El autor indica explicitamente que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload.
- Encaje en GPU de consumo: no disponible; el repositorio no declara que el grafo se haya ejecutado en GPU de consumo.
- Opciones de despliegue: ComfyUI (build reciente), ComfyUI-VideoHelperSuite, nodos nativos LTX-2 de ComfyUI y ComfyUI-KJNodes. Ademas, copias ejecutables en RunningHub y un paquete en Quark drive.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Este repositorio (AI-KSK ep. 243) | Flujos LTX 2.3 separados (segun la model card, cinco grafos) | Copias en RunningHub del mismo grafo |
|---|---|---|---|
| Tipo | Grafo de ComfyUI con 35 nodos | Conjunto de grafos independientes | Ejecucion en la nube del mismo build |
| Unifica imagen, texto y audio | Si, en una linea de tiempo | No, repartido entre flujos | Si |
| LoRA audio-video (OmniNFT) | Si, con nodo cargador dedicado | No disponible en la informacion | Si, mismo build |
| Licencia | Apache-2.0 para grafos; pesos de terceros | No disponible | No disponible |
| Pesos incluidos | No (0.0 GB) | No disponible | No (se ejecuta en la plataforma) |
| Reproducibilidad local | Si, con los archivos por nombre exacto | No disponible | No local |

## Limitaciones y advertencias

- Los nodos resuelven los pesos por nombre exacto de archivo; cualquier cambio de nombre o de subcarpeta rompe los cargadores, de forma silenciosa o con error segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin ningun cambio en el JSON.
- No se redistribuyen los pesos; cada usuario debe obtener los modelos de terceros bajo sus propios terminos, y la licencia "other" de la etiqueta de Hugging Face no exime de revisar las licencias de LTX-2, Gemma 3 y el LoRA OmniNFT.
- El modelo esta declarado unicamente en ingles (`en`); no hay soporte multilingue documentado.
- No hay benchmarks publicados ni cifras de rendimiento; no es posible estimar calidad o velocidad de forma objetiva con la informacion disponible.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no es una dependencia tecnica del flujo.
- Algunos recursos auxiliares (walkthrough en Bilibili, paquete en Quark) estan en chino o requieren cuenta en servicios externos, lo que puede dificultar el acceso fuera de esas plataformas.
- Sesgos conocidos y riesgo de alucinacion: no evaluables directamente, ya que el repositorio no entrena modelos; dependen de los modelos de terceros referenciados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-243-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1FhLz6JEgJ/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=4-W-j7KNLTA
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2056305995550388226?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072998971230167040?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-243-comfyui-workflows
- Workflow en Civitai: https://civitai.com/models/3066101
- Plataforma 88API (enlace de afiliado, no dependencia tecnica): https://88api.ai/sign-up?aff=usx3
