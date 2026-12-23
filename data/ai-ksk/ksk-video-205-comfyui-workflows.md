# AI-KSK/ksk-video-205-comfyui-workflows

## Resumen

AI-KSK/ksk-video-205-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el autor AI-KSK dentro de su serie de tutoriales "Episode 205". El repositorio contiene un unico grafo JSON de 145 nodos que implementa un pipeline de generacion de video a partir de imagen (image-to-video) con muestreo en tres etapas sobre el stack LTX-2.3, junto con cinco imagenes de portada extraidas de la ejecucion real.

El objetivo del flujo es mantener la identidad del sujeto a lo largo de un clip de diez segundos reaplicando el condicionamiento de imagen despues de cada escalado latente (latent upscale). Para ello encadena nodos nativos de ComfyUI para LTX-2 (`LTXVConcatAVLatent`, `LTXVSeparateAVLatent`, `CFGGuider`, `KSamplerSelect`, `ManualSigmas` y `SamplerCustomAdvanced`, nueve instancias de cada uno) y carga tres adaptadores LoRA mediante nodos dedicados.

Es relevante porque documenta una configuracion concreta y reproducible de un pipeline audio-visual de LTX-2.3 con 22B parametros, incluyendo los ajustes que fallaron, en lugar de presentar solo el resultado final. El repositorio no redistribuye pesos: los modelos referenciados son de terceros y deben obtenerse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows ComfyUI sobre LTX-2.3 (stack de video LTX-2 con codificador de texto Gemma-3) |
| Parametros totales | No disponible (los pesos referenciados son de terceros; el archivo principal citado es `ltx-2.3-22b-dev.safetensors`, 22B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` para el repositorio (el texto de la model card indica Apache-2.0 para grafos y notas); los pesos referenciados tienen sus propias condiciones |
| Formato de pesos | No aplica al repositorio (grafo JSON de ComfyUI); los pesos referenciados son `.safetensors` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Lo que aporta es el cableado de un grafo de ComfyUI construido sobre LTX-2, descrito en la model card como el stack de video LTX-2 de 19B con codificador de texto Gemma-3, aunque los archivos de pesos listados incluyen `ltx-2.3-22b-dev.safetensors` y `gemma_3_12B_it.safetensors`. La discrepancia entre "19B" y "22b" en el nombre del archivo aparece tal cual en la documentacion proporcionada y no se resuelve en ella.

El pipeline aplica muestreo en tres etapas con reaplicacion del condicionamiento de imagen tras cada escalado latente. La composicion de nodos del grafo parseado es: `LTXVConcatAVLatent` x9, `CFGGuider` x9, `KSamplerSelect` x9, `ManualSigmas` x9, `LTXVSeparateAVLatent` x9 y `SamplerCustomAdvanced` x9, ademas de tres nodos de carga de LoRA. Los archivos de pesos referenciados por nombre exacto son `gemma_3_12B_it.safetensors`, `ltx-2.3-22b-dev.safetensors`, `ltx-2.3-22b-distilled-lora-384.safetensors` y `ltx-2.3-spatial-upscaler-x2-1.0.safetensors`. No se documenta en la informacion disponible ningun dato sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con un grafo de 145 nodos.
- Sincronizacion labial guiada por audio (audio-driven lip sync), segun la seccion de caracteristicas del repositorio.
- Etapa dedicada de escalado y restauracion (upscale/restore) con `ltx-2.3-spatial-upscaler-x2-1.0.safetensors`.
- Carga de adaptadores LoRA sin recablear el grafo (tres nodos de carga de LoRA).
- Reaplicacion de condicionamiento de imagen tras cada escalado latente para preservar la identidad del sujeto en clips de diez segundos.
- Entradas: una o mas imagenes fijas y prompts de texto. Salidas: imagenes PNG (fotogramas del video generado).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; el repositorio es un conjunto de grafos de generacion visual, no un modelo de lenguaje conversacional.

## Casos de uso

- Prototipado de image-to-video con identidad estable: usar el grafo como punto de partida para generar clips de diez segundos donde el sujeto de la imagen de entrada no se degrade tras los escalados, gracias a la reaplicacion de condicionamiento en cada etapa.
- Doblaje o sincronizacion labial: emplear la capacidad audio-driven lip sync para animar un retrato fijo con una pista de voz, util en piezas de comunicacion interna o demos de producto.
- Restauracion y reescalado de clips generados: aprovechar la etapa de upscale/restore con el modelo `ltx-2.3-spatial-upscaler-x2-1.0.safetensors` para recuperar detalle en material de baja resolucion.
- Experimentacion con adaptadores LoRA: intercambiar estilos o movimientos cargando un unico LoRA a la vez en los tres nodos de carga, sin tocar el resto del grafo; la model card advierte de que apilar varios LoRA multiplica su efecto en lugar de mezclarlo.
- Reproduccion de resultados de tutorial: fijar la semilla y ejecutar el grafo tal como se exporto (con el layout original de nodos) para comparar con los fotogramas de portada incluidos en el repositorio.
- Formacion y documentacion tecnica: el repositorio conserva los ajustes que fallaron y las notas del episodio, por lo que sirve como material de estudio de un pipeline de muestreo en tres etapas.
- Ejecucion en la nube sin instalacion local: la model card enlaza una copia ejecutable en RunningHub del mismo build, util para probar el flujo antes de montar el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj (wall-clock) con el repositorio y que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se proporcionan cifras de memoria; los pesos referenciados incluyen un modelo de 22B y un codificador de texto Gemma-3 de 12B, lo que implica requisitos elevados, pero no se documenta una estimacion concreta.
- GPU recomendadas: no disponible. La model card solo senala que el tiempo de ejecucion depende de la GPU.
- Compatibilidad con GPU de consumo: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos nativos de LTX-2, mas los archivos de pesos colocados donde los loaders los esperan. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables ni metricas que permitan una comparacion cuantitativa. Como referencia cualitativa, el propio repositorio enlaza una copia en Civitai del mismo flujo ("LTX 2.3 Three-Stage Image-to-Video Performance Workflow") y una copia en ModelScope, que son el mismo build y no variantes.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se colocan en otra subcarpeta, los loaders fallan, de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun la model card.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye pesos ni reclama autoria sobre los modelos de terceros; el uso comercial queda sujeto a las condiciones de cada modelo referenciado, no solo a la licencia del repositorio.
- La licencia del repositorio figura como `other` en los metadatos de Hugging Face, mientras que la model card atribuye Apache-2.0 a grafos y notas; conviene verificar cual aplica antes de reutilizar el contenido.
- El unico idioma declarado es ingles; el nombre del archivo de workflow esta en chino.
- No se publican benchmarks de rendimiento, por lo que no hay garantia cuantitativa de calidad ni de tiempos.
- Riesgo de alucinacion y sesgos: no disponible; no se documentan evaluaciones de sesgo ni de fidelidad para este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-205-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1t9woz8Ev5/
- Tutorial en YouTube: https://www.youtube.com/watch?v=wzYUP2QeM6o
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999192257404928?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/211fdd2355a7
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-205-comfyui-workflows
- Workflow en Civitai: https://civitai.com/models/2620366
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
