# AI-KSK/minimax-h3-refmod-workflows-327

## Resumen

AI-KSK/minimax-h3-refmod-workflows-327 no es un modelo de IA, sino una coleccion de seis flujos de trabajo (workflows) en formato JSON para ComfyUI, publicada por el usuario AI-KSK como episodio 327 de su serie de videos tecnicos. La coleccion implementa un pipeline de generacion de video con referencia (reference-to-video) basado en MiniMax H3, un modelo de terceros que el repositorio no entrena ni redistribuye: los grafos simplemente referencian los pesos por nombre de fichero.

El repositorio incluye seis grafos originales sin modificar (56 nodos en total) y seis imagenes de portada en formato 3:4 extraidas de ejecuciones reales. Los cuatro primeros grafos construyen activos reutilizables de tipo RefMod (personaje, accion, audio y escena de dojo en doble vista) y los dos ultimos aplican esos activos guardados para generar video H3.

Su relevancia es practica: documenta el cableado, los ajustes y los fallos observados de un pipeline de video generativo con MiniMax H3 en ComfyUI, incluyendo los nombres exactos de los ficheros de pesos (VAE de audio, VAE de video, modelo ref2v turbo de 4 pasos y un codificador Qwen3-VL de 32B cuantizado). Es material de referencia para quien quiera reproducir el flujo, no un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos en bf16, fp32, int8 y nvfp4/awq de terceros) |
| Idiomas soportados | Ingles y chino (segun etiquetas del repositorio) |
| Licencia | Apache-2.0 (contenido del repositorio; los pesos referenciados son de terceros) |
| Formato de pesos | No aplica (los grafos son JSON; los pesos referenciados son safetensors) |

## Arquitectura y entrenamiento

El repositorio no contiene ningun modelo entrenado. Su contenido son seis grafos JSON de ComfyUI que orquestan nodos de terceros. La composicion de nodos de los grafos analizados es: `VAELoader` x8, `MiniMaxH3RefModInspect` x5, `MiniMaxH3RefModExtract` x3, `PreviewImage` x3, `MiniMaxH3RefModsLoader` x3 y `LoadImage` x2, ademas de dos nodos de carga de LoRA y el nodo `VHS_VideoCombine` de VideoHelperSuite para ensamblar MP4.

Los grafos referencian cinco ficheros de pesos de MiniMax H3 por nombre exacto: `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors`, `minimax_h3_ref2va_pruned_int8_convrot.safetensors`, `minimax_h3_video_vae_int8_convrot.safetensors` y `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`. No se proporciona informacion sobre la arquitectura interna de MiniMax H3, sus datos de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de video a partir de referencias (reference-to-video) mediante MiniMax H3, con activos RefMod reutilizables.
- Creacion de activos RefMod de personaje a partir de una imagen o de una carpeta en lote (grafo 01).
- Creacion de activos RefMod de accion a partir de un video o de una carpeta en lote (grafo 02).
- Creacion de activos RefMod de audio a partir de un material fuente (grafo 03).
- Creacion de activos RefMod de escena (dojo) en doble vista por lotes (grafo 04).
- Generacion multi-referencia combinando activos guardados (grafos 05 y 06).
- Ensamblado de video MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Carga de adaptadores LoRA sin recablear el grafo (dos nodos de carga de LoRA).
- Inspeccion y extraccion de activos RefMod mediante nodos dedicados (`MiniMaxH3RefModInspect`, `MiniMaxH3RefModExtract`).
- Soporte de prompts de texto, imagenes fijas, video fuente y pistas de audio como entradas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Generacion de video con personaje consistente: usar el grafo 01 para construir un activo RefMod de personaje a partir de una imagen y despues los grafos 05 y 06 para generar video manteniendo la identidad del personaje entre tomas.
- Transferencia de accion desde video: el grafo 02 extrae un activo de accion desde un video fuente y lo reutiliza como referencia en generaciones posteriores, util para replicar coreografias o movimientos de camara.
- Sincronizacion con audio: el grafo 03 crea un activo de audio que los grafos de generacion usan como referencia, adecuado para videos musicales o doblaje donde el movimiento debe acompanar a la pista.
- Produccion de escenas por lotes: el grafo 04 genera activos de escena en doble vista por lotes, pensado para fondos recurrentes como un dojo en una serie de episodios.
- Prototipado rapido de video generativo en ComfyUI: los grafos estan pensados para ejecutar una pasada, inspeccionar los nodos de previsualizacion intermedios y reejecutar solo la etapa que falla, lo que reduce el coste de iteracion.
- Documentacion y reproduccion de pipelines: el repositorio conserva los grafos tal como se ejecutaron, con los ajustes incomodos incluidos, lo que sirve como registro de referencia para depurar fallos de carga de pesos o incompatibilidades entre versiones de ComfyUI.
- Integracion de LoRA en flujos de video: los dos nodos de carga de LoRA permiten intercambiar adaptadores sin recablear el grafo, util para experimentar con estilos o dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio indica que no publica ninguna medicion de tiempo de reloj (wall-clock) y que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible. Los grafos referencian un codificador Qwen3-VL de 32B en nvfp4/awq, un modelo ref2v turbo en bf16 y VAE en fp32 e int8, lo que implica requisitos elevados, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible. El repositorio no especifica GPU de referencia.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en ninguna GPU de consumo concreta.
- Opciones de despliegue: ComfyUI (build reciente) con la extension ComfyUI-VideoHelperSuite. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el repositorio declara explicitamente que no publica mediciones de tiempo.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas con otros modelos ni con otras colecciones de workflows, y no se dispone de datos de rendimiento para establecer una comparacion.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros se renombran o se colocan en otra subcarpeta, los cargadores fallan (de forma silenciosa o ruidosa segun el nodo). Es la causa mas comun de fallo segun el propio repositorio.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye los pesos de MiniMax H3 ni de Qwen3-VL; cada usuario debe obtenerlos por su cuenta y cumplir sus terminos, que son independientes de la licencia Apache-2.0 del repositorio.
- La licencia Apache-2.0 cubre los grafos y las notas de AI-KSK, no los modelos de terceros referenciados.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma del modelo subyacente, porque el repositorio no entrena ni evalua el modelo.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que indica que solo contiene JSON e imagenes, sin pesos.
- El README incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no es material tecnico del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-refmod-workflows-327
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-refmod-workflows-327
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1F2nZ6SEA7/
- Tutorial en YouTube: https://www.youtube.com/watch?v=H5L5sO7dRu8
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
