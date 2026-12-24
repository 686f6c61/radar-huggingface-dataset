# AI-KSK/ksk-video-255-comfyui-workflows

## Resumen

AI-KSK Episode 255 es un repositorio de flujos de trabajo (workflows) para ComfyUI orientados a generacion y edicion de video e imagen con control de identidad ("likeness") en tres pasadas. No es un modelo entrenado por el autor: es un conjunto de 7 grafos JSON que orquestan modelos de terceros de las familias LTX-2 (video, pila de 22B con encoder de texto Gemma-3 de 12B) y FLUX.2 (imagen, con variante destilada a 8 pasos). El repositorio no redistribuye pesos.

La aportacion concreta respecto a la version anterior (3.0) es la consolidacion del control de similitud facial en 10 segundos ("10EROS staged likeness control") repartido en tres pasadas, la eliminacion del grupo de eliminacion de subtitulos de 2.5 etapas, y la inclusion de un FLUX.2 Dev destilado a 8 pasos. Los grafos suman 519 nodos en total y se distribuyen con 9 imagenes de portada obtenidas de ejecuciones reales.

Es relevante para desarrolladores de pipelines de video generativo porque documenta el cableado exacto, los nombres de fichero de los adaptadores LoRA esperados y los ajustes que se usaron en produccion, incluidas las combinaciones que fallaron. El repositorio es de utilidad practica para reproducir o adaptar pipelines de lip-sync, repintado enmascarado, upscaling y eliminacion de marcas de agua/subtitulos, no como libreria de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de grafos ComfyUI); los grafos orquestan modelos LTX-2 (video) y FLUX.2 (imagen) de terceros |
| Parametros totales | No disponible (los modelos referenciados incluyen LTX-2.3 de 22B y encoder Gemma-3 de 12B, ambos de terceros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se referencian pesos bf16 y fp8: `gemma_3_12B_it_fp8_e4m3fn.safetensors`, `flux2_distilled_8step_fp8mixed.safetensors`) |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Grafos y notas: Apache-2.0 segun el README; campo de licencia del repo: `other`. Los pesos referenciados tienen sus propias condiciones |
| Formato de pesos | Grafos en JSON de ComfyUI; pesos referenciados en `.safetensors` (no redistribuidos) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura, corpus de entrenamiento, tokenizacion ni proceso de RLHF/DPO que describir. El autor declara explicitamente que no entreno los modelos base, no redistribuye sus pesos y no reclama autoria sobre ellos; su aportacion es el cableado de nodos, los ajustes y el registro de fallos.

Los grafos se construyen sobre dos pilas de terceros: LTX-2 (pila de video de 19B segun la model card, con encoder de texto Gemma-3) y FLUX (modelos de imagen de la familia FLUX.2, incluida una variante destilada a 8 pasos). La composicion de nodos de los grafos parseados es: `LoraLoaderModelOnly` x70, `LTXICLoRALoaderModelOnly` x18, `VAEDecodeTiled` x18, `KSamplerSelect` x17, `SamplerCustomAdvanced` x17 y `ManualSigmas` x16, entre otros. La innovacion tecnica practica es la carga masiva de adaptadores LoRA para conmutar estilos o movimiento sin recablear el grafo, y el control escalonado de similitud en tres pasadas.

## Capacidades

- Generacion de video texto-a-video en tres etapas de refinado ("三阶高清精修").
- Control combinado de personaje, accion y escena mediante entrada de imagen y texto.
- Mantenimiento de similitud de identidad en ventanas de 10 segundos ("10EROS") en tres pasadas.
- Soporte de multiples imagenes de referencia para mantener la estabilidad del personaje.
- Sincronizacion labial guiada por audio (lip-sync).
- Clonacion de voz / doblaje labial mediante adaptador LoRA de lipdub.
- Control de trayectoria de movimiento (motion track control) con adaptador LR de referencia 0.5.
- Outpainting (extension de encuadre) mediada por LoRA de outpaint.
- Repintado enmascarado (masked repaint) y etapa dedicada de upscale/restore con upscaler espacial x2.
- Eliminacion de subtitulos y marcas de agua en edicion con control de imagen (IC Edit).
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`); salida tambien en PNG.
- Distilacion de pasos por timestep en FLUX.2 (grafo dedicado).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso: el repositorio no es un LLM sino una coleccion de grafos de difusion.

## Casos de uso

- Produccion de videos con personaje recurrente: el grafo de multiples imagenes de referencia con bloqueo de similitud de 10 segundos permite mantener el mismo rostro a lo largo de planos sin reentrenar, encadenando las tres pasadas de refinado.
- Doblaje y sincronizacion labial de metraje existente: el flujo de "avatar digital de una persona" combina adaptador de lipdub, audio de entrada y sincronizacion para regenerar la boca del sujeto manteniendo su identidad.
- Limpieza de material de archivo: el grafo "IC Edit去水印字幕" elimina subtitulos y marcas de agua con edicion condicionada por imagen, util para reutilizar clips cuyo overlay impide una distribucion limpia.
- Preproduccion audiovisual con guiones ilustrados: el flujo texto-a-video en tres etapas permite pasar de una descripcion y una imagen clave a un plano con calidad de entrega, refinando por pasos (los grafos exponen cadenas `SamplerCustomAdvanced` con sigmas manuales).
- Restauracion y escalado de video generado o capturado: la etapa de upscale con `ltx-2.3-spatial-upscaler-x2-1.1` y `VAEDecodeTiled` permite reescalar plano a plano con decodificacion por tiles para limitar la VRAM.
- Generacion de imagenes fijas con FLUX.2 en pocos pasos: el grafo de distilacion por timestep y el modelo destilado a 8 pasos sirven para producir keyframes o portadas con menos evaluaciones del modelo que el muestreo completo.
- Experimentacion con LoRA de movimiento y transicion: el adaptador de transicion y el de control de trayectoria permiten montar planos intermedios o cambiar la direccion del movimiento de un personaje sin regenerar toda la secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README indica que no hay mediciones de tiempo de reloj publicadas y que cualquier cifra de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio. Como referencia estructural, los grafos referencian un modelo de video de 22B y un encoder de texto Gemma-3 de 12B (disponibles en bf16 y fp8), y el modelo de imagen destilado se distribuye en fp8 mixto; el README no indica minimos de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos nativos de LTX-2 y los nodos extra ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use, rgthree-comfy y ComfyUI-LayerStyle. No se documenta despliegue via vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un LLM.
- Latencia y throughput: no disponibles. El README advierte que el tiempo depende de GPU, resolucion, pasos y ajustes de offload.

## Comparativa con modelos similares

El repositorio no es un modelo comparable por parametros. Se compara a continuacion con otras formas de obtener el mismo resultado (pipelines de control de identidad en video con ComfyUI). Solo se indican datos presentes en la informacion disponible.

| Opcion | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AI-KSK Episode 255 (este repo) | Grafos ComfyUI sobre LTX-2.3 y FLUX.2 | No disponible (dependen de los modelos de terceros) | No disponible | Sin benchmarks publicados | Grafos Apache-2.0; pesos bajo sus propias condiciones | Hugging Face (repo) y copia ejecutable en RunningHub |
| LTX-2 / LTX-2.3 (terceros) | Modelo base de video | 22B (pila citada con encoder Gemma-3 de 12B) | No disponible | No disponible | Condiciones propias de terceros | Referenciado por nombre de fichero; no redistribuido aqui |
| FLUX.2 (terceros) | Modelo base de imagen | No disponible | No disponible | No disponible | Condiciones propias de terceros | Referenciado por nombre de fichero; no redistribuido aqui |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero: si se renombran o se colocan en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa segun el nodo). Es la causa mas comun de fallo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el README recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la version: un grafo que funciona en un build de ComfyUI puede fallar en otro sin cambios en el JSON.
- La licencia del repo figura como `other` en los metadatos y como Apache-2.0 para grafos y notas en el README; conviene verificar esa discrepancia antes de reutilizar contenido.
- Los modelos base son de terceros y no se redistribuyen: su uso en produccion queda sujeto a las condiciones de cada uno, que no se detallan en la informacion disponible.
- Solo hay etiqueta de idioma ingles (`en`) y los nombres de grafo y tutoriales estan en chino, por lo que la documentacion no es originalmente en castellano.
- No hay benchmarks ni cifras de latencia publicadas; cualquier estimacion de rendimiento seria especulativa.
- Metadatos del repositorio con 0 descargas y 0 likes y tamano de 0.0 GB: el contenido son solo grafos y portadas, no pesos, por lo que el autor no garantiza una ejecucion sin descargar los modelos externos.
- Riesgo de alucinacion: no aplica de forma directa; el riesgo operativo es que el lip-sync o el control de identidad degraden con audio o referencia de baja calidad, extremo no cuantificado en el repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-255-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1nVVr6QEd8/
- Tutorial en YouTube: https://www.youtube.com/watch?v=JflBem1RPZc
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2054546081706463234?inviteCode=rh-v1111
