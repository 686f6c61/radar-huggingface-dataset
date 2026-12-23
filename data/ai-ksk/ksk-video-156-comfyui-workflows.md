# AI-KSK/ksk-video-156-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-156-comfyui-workflows` no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como parte del episodio 156 de la serie AI-KSK. Su contenido son 17 archivos JSON con grafos de nodos que orquestan un pipeline de ampliacion (upscale) y generacion de video basado en LTX-2, el stack de video de 19B parametros, junto con el codificador de texto Gemma-3 de 12B. El autor no entrena ni redistribuye pesos: aporta el cableado de nodos, los ajustes concretos y el registro de configuraciones que funcionaron.

El caso de uso principal es la inspeccion y mejora de planos de video (el ejemplo documentado es un plano de Batman) buscando arrugas y artefactos entre fotogramas, con una ruta de ampliacion cercana a 2K que el autor cifra en unos 15 GB de VRAM, y una ruta separada de generacion 1080p de cinco segundos en configuracion cuantizada que cabe en 8 GB. La relevancia practica esta en que documenta combinaciones de cuantizacion (fp8, Q4_K_M, nvfp4) y LoRAs que permiten ejecutar un stack de video de gran tamano en GPU de consumo.

El repositorio se publica bajo licencia Apache-2.0 para los grafos y notas, mientras que los modelos referenciados son releases de terceros sujetos a sus propias condiciones. No incluye resultados de benchmarks ni el video de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI); los grafos orquestan LTX-2 (video, 19B) y Gemma-3 (texto, 12B) |
| Parametros totales | No disponible (depende de los modelos de terceros referenciados: LTX-2 19B, Gemma-3 12B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referenciados en los grafos: fp8 (`ltx-2-19b-dev-fp8.safetensors`), Q4_K_M GGUF (`ltx-2-19b-dev_Q4_K_M.gguf`), Q4_0 GGUF (`gemma-3-12b-it-q4_0.gguf`), nvfp4 sin calibrar (`gemma_3_12B_it_nvfp4_uncalibrated.safetensors`), bf16 |
| Idiomas soportados | Ingles y chino (segun tags de la model card) |
| Licencia | Apache-2.0 (contenido del repositorio: grafos y notas); los pesos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | No aplica al repositorio; los grafos referencian safetensors y GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene ningun modelo entrenado. Lo que contiene son grafos de nodos de ComfyUI que conectan modelos de terceros: LTX-2 en su variante de 19B (con VAE en bf16, embeddings connector en bf16, LoRA destilada de 384 y LoRA detailer) y Gemma-3 de 12B como codificador de texto, en tres formatos alternativos (safetensors bf16, GGUF Q4_0 y nvfp4 sin calibrar). El autor declara explicitamente que no ha entrenado ni redistribuye estos pesos y que no reclama autoria sobre ellos.

La composicion de nodos de los tres grafos analizados nodo a nodo (410 nodos en total) incluye 368 nodos no identificados en el extracto, 4 `LoraLoaderModelOnly`, 2 `KSamplerSelect`, 2 `CFGGuider`, 2 `LTXVConditioning` y 2 `RandomNoise`. Los grafos usan nodos nativos de LTX-2 en ComfyUI, ComfyUI-VideoHelperSuite para el ensamblado de MP4 y ComfyUI-KJNodes. La innovacion practica del repositorio es la combinacion de cuantizaciones (LTX-2 en fp8 o Q4_K_M junto a Gemma-3 en GGUF o nvfp4) y el uso de LoRAs de detalle para ampliacion, no una arquitectura nueva.

## Capacidades

- Generacion de video a partir de texto y video (pipeline LTX-2), con salida MP4 mediante `VHS_VideoCombine`.
- Ampliacion (upscale) de video hacia resolucion cercana a 2K con LoRA detailer (`ltx-2-19b-ic-lora-detailer.safetensors`).
- Inspeccion fotograma a fotograma de planos de video para detectar arrugas y artefactos.
- Generacion de clips de cinco segundos a 1080p en configuracion cuantizada (ejemplo de 8 GB de VRAM).
- Carga de LoRAs intercambiables sin recablear el grafo (4 nodos `LoraLoaderModelOnly`).
- Segmentacion de fuentes a partir de subtitulos (grafos `source_segments_from_srt.json` y `source_segments_from_translation_source_text.json`, 184 nodos cada uno).
- Condicionamiento de video con `LTXVConditioning` y guiado con `CFGGuider`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision mas alla del propio pipeline de video.

## Casos de uso

- Restauracion y ampliacion de planos rodados o generados: el grafo `LTX 2视频放大.json` (42 nodos) aplica el LoRA detailer sobre un video de entrada para llevar la resolucion cerca de 2K, corrigiendo texturas y artefactos entre fotogramas.
- Control de calidad de video generado por IA: el flujo de inspeccion fotograma a fotograma permite localizar arrugas y artefactos temporales antes de publicar un plano, reejecutando solo la etapa que falla.
- Generacion de clips cortos en GPU de consumo: la ruta cuantizada (LTX-2 Q4_K_M o fp8 con Gemma-3 en GGUF Q4_0) permite producir cinco segundos a 1080p con unos 8 GB de VRAM.
- Produccion de video a partir de guiones con subtitulos: los grafos de 184 nodos segmentan el texto fuente o las traducciones en segmentos y generan clips por segmento, utiles para videos narrados o doblados.
- Prototipado de estilos y movimientos de camara: los cuatro nodos de carga de LoRA permiten cambiar adaptadores de estilo o movimiento sin rehacer el grafo, aunque el autor advierte de que apilar varios LoRAs multiplica su efecto en lugar de mezclarlo.
- Reproduccion de experimentos de la serie AI-KSK: los grafos se guardan tal como se ejecutaron, con los ajustes incomodos incluidos, lo que sirve como referencia reproducible de configuraciones que funcionaron.
- Ejecucion remota sin hardware propio: las copias en RunningHub permiten lanzar los mismos grafos en la nube con los pesos ya disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no publica mediciones de tiempo de ejecucion porque dependen de la GPU, la resolucion, el numero de pasos y la configuracion de offload. Los unicos datos de rendimiento son las cifras de VRAM declaradas: aproximadamente 15 GB para la ampliacion cercana a 2K y 8 GB para el ejemplo de cinco segundos a 1080p cuantizado.

## Requisitos de hardware

- VRAM estimada: unos 15 GB para la ruta de ampliacion cercana a 2K; unos 8 GB para la ruta de generacion 1080p de cinco segundos con configuracion cuantizada.
- GPU recomendadas: no disponibles de forma explicita; por los requisitos de VRAM, la ruta de 8 GB cabe en GPU de consumo de gama alta (RTX 4080/4090 o superiores) y la de 15 GB requiere 16 GB o mas. No se mencionan A100 ni H100.
- Cabe en GPU de consumo: si, en el caso de la ruta cuantizada de 8 GB.
- Opciones de despliegue: ComfyUI (build reciente), ComfyUI-VideoHelperSuite, nodos nativos de LTX-2 en ComfyUI y ComfyUI-KJNodes. Tambien hay copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; el autor no publica tiempos de ejecucion.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino un conjunto de workflows para LTX-2 y Gemma-3, por lo que no existe una categoria de modelos comparables directa. Como referencia de las piezas que orquesta:

| Componente | Parametros | Formato referenciado | Licencia | Disponibilidad |
|---|---|---|---|---|
| LTX-2 (video) | 19B | fp8 safetensors, Q4_K_M GGUF | No disponible (terceros) | Pesos no redistribuidos en este repositorio |
| Gemma-3 (texto) | 12B | safetensors bf16, GGUF Q4_0, nvfp4 | No disponible (terceros) | Pesos no redistribuidos en este repositorio |
| Este repositorio | No aplica | JSON de ComfyUI | Apache-2.0 | Hugging Face, ModelScope, Civitai, RunningHub |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun el autor.
- Apilar varios LoRAs multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo cada vez.
- Los archivos `merge_segments*.json` son utilidades de segmentos de subtitulos, no grafos de ComfyUI; cargarlos produce un lienzo vacio.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye pesos: el usuario debe obtener LTX-2 y Gemma-3 por su cuenta y cumplir sus licencias de terceros, que no se detallan aqui.
- No hay benchmarks ni tiempos de ejecucion publicados, por lo que las cifras de VRAM son declaraciones del autor sin verificacion independiente.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no afecta al contenido tecnico pero conviene tenerlo en cuenta.
- No se documentan sesgos del modelo, ya que el repositorio no entrena modelos propios; los sesgos serian los de LTX-2 y Gemma-3, no disponibles en esta informacion.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-156-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1ForaBfE8s/
- Tutorial en YouTube: https://www.youtube.com/watch?v=gV1mTrJa_kg
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2010029707667968001?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999251241902080?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-156-comfyui-workflows
- Workflow en Civitai: https://civitai.com/models/3066136
