# AI-KSK/ksk-video-207-comfyui-workflows

## Resumen

AI-KSK/ksk-video-207-comfyui-workflows no es un modelo de lenguaje ni de vision entrenado, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que implementan una tecnica de renderizado digital humano en tres etapas con sincronizacion labial, construida sobre la pila de video LTX-2 y LTX 2.3. El autor, AI-KSK, publica aqui los grafos JSON correspondientes al episodio 207 de su serie de tutoriales, junto con notas de uso y capturas de la ejecucion real.

Los grafos estan disenados para mejorar el resultado de digital humans con lip-sync mediante un render en tres fases: una etapa inicial de generacion condicionada por imagen y audio, una etapa intermedia de upscale/restauracion espacial y una etapa final de repintado enmascarado (masked repaint). El repositorio incluye dos variantes: una basada en LTX 2.3 (22B) y otra basada en LTX 2 (19B), esta ultima pensada para planos con rostros pequenos.

La relevancia del repositorio reside en que documenta la configuracion exacta, los nombres de fichero de pesos de terceros y los fallos encontrados durante la ejecucion real, en lugar de una version idealizada. No se redistribuyen pesos: todos los modelos referenciados son de terceros y dispuestos bajo sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos de ComfyUI sobre la pila de video LTX-2 (encoder de texto Gemma-3) |
| Parametros totales | No aplica al repositorio; los modelos referenciados son LTX-2 19B y LTX 2.3 22B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros referenciados son fp16 y safetensors de difusion; no se listan cuantizaciones GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Grafos y notas del repositorio: Apache-2.0; los pesos referenciados son de terceros bajo sus propios terminos (campo de licencia del repo: "other") |
| Formato de pesos | safetensors (referenciados por nombre de fichero, no incluidos en el repositorio) |

## Arquitectura y entrenamiento

El repositorio no contiene ningun modelo entrenado, solo dos grafos de ComfyUI (64 y 69 nodos respectivamente) que encadenan nodos nativos de LTX-2 con nodos de ComfyUI-KJNodes. Los grafos estan construidos sobre la pila LTX-2 de generacion de video, que emplea un transformer de difusion de 19B (version LTX 2) o 22B (version LTX 2.3) y un encoder de texto Gemma-3 de 12B (`gemma_3_12B_it.safetensors`). No se proporcionan datos de entrenamiento, etapa de RLHF/DPO ni composicion de datasets porque el autor no entrena modelos.

La composicion de nodos dominante en los grafos parseados es `LTXVImgToVideoConditionOnly` (x6), `KSamplerSelect` (x6), `ManualSigmas` (x6), `LTXVSeparateAVLatent` (x6), `SamplerCustomAdvanced` (x6) y `RandomNoise` (x6), con 4 nodos de carga de LoRA que permiten intercambiar adaptadores sin recablear el grafo. La innovacion tecnica del flujo es el esquema de tres etapas: generacion condicionada por imagen+audio, upscale/restauracion espacial (usando `ltx-2-spatial-upscaler-x2-1.0.safetensors` o su equivalente de 2.3) y repintado enmascarado. En la variante LTX 2.3 se incluye ademas un LoRA de control de trayectoria de movimiento (`ltx-2.3-22b-ic-lora-motion-track-control-ref0.5.safetensors`) y un LoRA de control de camara estatico en la variante LTX 2 (`ltx-2-19b-lora-camera-control-static.safetensors`).

## Capacidades

- Generacion de video digital human condicionada por una o varias imagenes fijas, una pista de audio y prompts de texto.
- Sincronizacion labial (lip-sync) guiada por audio.
- Renderizado en tres etapas con upscale/restauracion espacial intermedia y repintado enmascarado final.
- Carga de LoRA intercambiable (4 nodos de carga de LoRA) para ajustar estilo, movimiento o camara.
- Soporte de variantes por tamano de plano: LTX 2.3 para planos generales, LTX 2 para planos con rostros pequenos.
- Integracion con ComfyUI y nodos nativos de LTX-2 mas ComfyUI-KJNodes.
- Capacidad de ejecucion via copias publicadas en RunningHub.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision mas alla de la condicion por imagen.

## Casos de uso

- Generacion de presentadores virtuales: el grafo toma un retrato estatico y una pista de audio y produce un video con lip-sync en tres etapas, adecuado para crear avatares de video bajo demanda.
- Prototipado de contenido de formacion o e-learning: conversion de una locucion de audio en un video con un digital human a partir de una sola imagen, util para cursos y tutoriales con presentador sintetico.
- Marketing y comunicacion de producto: generacion de videos cortos con un rostro de marca a partir de una imagen y un guion locutado, usando la etapa de restauracion espacial para mejorar detalle.
- Postproduccion de lip-sync sobre material existente: el repintado enmascarado final permite corregir la boca sobre planos ya generados sin rehacer toda la generacion.
- Planos con rostros pequenos o multiples sujetos: la variante LTX 2 de 19B esta pensada para este caso, donde la variante de 22B puede perder detalle facial.
- Investigacion y benchmarking de pipelines de video generativo: los grafos documentan los parametros exactos y los fallos encontrados, utiles como referencia reproducible para comparar variantes de LTX-2.
- Despliegue en plataformas sin GPU local: las copias en RunningHub permiten ejecutar los mismos grafos en la nube sin instalar pesos ni ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica mediciones de tiempo de reloj (wall-clock) porque el rendimiento depende de la GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; los grafos referencian LTX-2 19B y LTX 2.3 22B, ademas de Gemma-3 12B como encoder de texto, lo que implica requisitos elevados incluso en fp16.
- GPU recomendadas: no disponible en la documentacion.
- Compatibilidad con GPU de consumo: no documentada; el tamano de los modelos de difusion (19B/22B) hace improbable su ejecucion completa en GPUs de consumo sin cuantizacion u offload, pero no se dan datos concretos.
- Opciones de despliegue: ComfyUI (build reciente), nodos nativos de LTX-2 y ComfyUI-KJNodes; tambien copias ejecutables en RunningHub.
- Latencia y throughput estimados: no disponibles.
- La seccion "Known issues" advierte de que los resultados dependen del hardware y de la version de ComfyUI.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo propio con el que comparar; las alternativas comparables serian los modelos subyacentes LXT-2 (19B) y LTX 2.3 (22B), pero no se proporcionan datos comparativos.

## Limitaciones y advertencias

- El repositorio no redistribuye pesos: todos los modelos referenciados son de terceros y estan sujetos a sus propias licencias; la licencia Apache-2.0 solo cubre los grafos y las notas.
- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros se renombran o se colocan en otra subcarpeta, los nodos de carga fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un LoRA de movimiento o de estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- No hay benchmarks publicados, por lo que no se puede garantizar el rendimiento ni la calidad frente a alternativas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Limitaciones de idioma: el repositorio esta etiquetado solo como ingles.
- No se documentan restricciones adicionales de uso comercial especificas mas alla de las licencias de terceros de los pesos referenciados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-207-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1HgApzdEm3/
- Tutorial en YouTube: https://www.youtube.com/watch?v=GTuHi9KdNg0
- Tutorial en YouTube: https://www.youtube.com/watch?v=m5Mg3OHFPHg
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999189602410496?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999190147670016?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/211fdd2355a7
- Mirror en Civitai (LTX 2.3): https://civitai.com/models/3066056
- Mirror en Civitai (LTX 2): https://civitai.com/models/3066057
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-207-comfyui-workflows
- Enlace de afiliado a 88API: https://88api.ai/sign-up?aff=usx3
