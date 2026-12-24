# AI-KSK/ksk-video-239-comfyui-workflows

## Resumen

AI-KSK/ksk-video-239-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados como parte del episodio 239 de la serie AI-KSK. Contiene siete grafos JSON orientados a generación de vídeo con la pila LTX-2 (LTX 2.3), incluyendo variantes de texto a vídeo, imagen a vídeo, referencia multi-imagen, digital human de una y dos personas, y dos grafos independientes de limpieza con IC Edit (eliminación de subtítulos, marcas de agua y restauración/upscaling). El repositorio no redistribuye pesos: los grafos referencian por nombre de fichero checkpoints y LoRAs de terceros.

El componente central al que apuntan los grafos es un checkpoint LTX 2.3 de 22B fusionado con TIES y destilado (`ltx-2.3-22b-dev-dare-ties-distilled-1.1.safetensors`), acompañado de un codificador de texto Gemma 3 12B y un conjunto de LoRAs de control (motion track, transición, upscale, eliminación de subtítulos y marcas de agua, doble personaje). La propuesta del autor es documentar el cableado, los ajustes y los fallos observados, no el entrenamiento del modelo.

El interés práctico está en disponer de grafos exportados tal como se ejecutaron, con 773 nodos parseados en total, 17 nodos cargadores de LoRA y una estructura de render por etapas (render, upscale/restore, repintado con máscara, ensamblado MP4 con VideoHelperSuite). Es material de referencia para quien ya trabaja con LTX-2 en ComfyUI y quiere reproducir una cadena de producción de vídeo con eliminación de subtítulos integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows de ComfyUI sobre la pila LTX-2 (checkpoint LTX 2.3 de 22B fusionado con TIES y destilado, más codificador de texto Gemma 3 12B) |
| Parametros totales | No disponible (el checkpoint referenciado es de 22B; el repositorio no incluye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian ficheros safetensors fp16, como `MelBandRoformer_fp16.safetensors`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` en la ficha de Hugging Face; el contenido del repositorio (grafos y notas) se declara Apache-2.0; los modelos referenciados son de terceros con sus propias condiciones |
| Formato de pesos | No aplica al repositorio (tamano 0.0 GB). Los grafos apuntan a ficheros `.safetensors` de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica modelos. Los grafos se construyen sobre LTX-2, descrito en la model card como la pila de vídeo LTX-2 de 19B con codificador de texto Gemma-3, si bien el checkpoint principal referenciado es un LTX 2.3 de 22B fusionado mediante TIES y destilado (`ltx-2.3-22b-dev-dare-ties-distilled-1.1.safetensors`). El autor declara explícitamente que no ha entrenado los modelos, no redistribuye sus pesos y no reclama autoría sobre ellos; lo que aporta es el cableado, los ajustes y el registro de lo que falló.

La composición de nodos de los grafos parseados (773 nodos en total) está dominada por `ManualSigmas` (39), `KSamplerSelect` (30), `RandomNoise` (30), `CFGGuider` (30), `SamplerCustomAdvanced` (30) y `LTXVConcatAVLatent` (30), lo que indica cadenas de muestreo personalizadas con concatenación de latentes de audio y vídeo. Se incluyen 17 nodos cargadores de LoRA para intercambiar adaptadores sin recablear el grafo. Entre los modelos referenciados figuran LoRAs de doble personaje, control de motion track, transición, upscale de vídeo, eliminación de subtítulos y eliminación de marcas de agua, además de un separador de audio MelBandRoFormer y dos upscalers espaciales x2 de LTX 2.3.

## Capacidades

- Generación de vídeo a partir de texto, imagen, múltiples imágenes de referencia y vídeo fuente, según el grafo elegido.
- Digital human de una y de dos personas con sincronización labial guiada por audio.
- Eliminación de subtítulos integrados en el vídeo mediante grafos IC Edit independientes.
- Eliminación de marcas de agua mediante LoRA específica y grafo dedicado.
- Restauración y upscale de vídeo en una etapa separada del render principal.
- Repintado con máscara (masked repaint) y ensamblado de MP4 con VideoHelperSuite.
- Control de movimiento y transiciones mediante LoRAs de terceros.
- No incluye tool calling, capacidades de agente ni razonamiento multi-paso: es un conjunto de grafos de generación de vídeo.

## Casos de uso

- Producción de vídeo con digital human para presentaciones o formación: el grafo de digital human de una persona (109 nodos) sincroniza labios con una pista de audio y produce MP4 listo para publicar.
- Diálogos entre dos personajes: el grafo de doble digital human (108 nodos) y el LoRA de doble personaje permiten generar escenas conversacionales con dos sujetos controlados.
- Limpieza de material de archivo: los grafos IC Edit de eliminación de subtítulos y marcas de agua permiten reprocesar vídeo existente sin volver a renderizar toda la cadena.
- Restauración y reescalado de clips: el grafo de alta definición (37 nodos) y los upscalers espaciales x2 sirven para mejorar material de baja resolución antes de su publicación.
- Generación de vídeo a partir de imagen o de varias imágenes de referencia: los grafos de imagen a vídeo (273 nodos) y de referencia multi-imagen (121 nodos) cubren casos de storyboard o producto.
- Integración en una cadena de producción de ComfyUI: al estar los grafos exportados con su disposición original de nodos y 17 cargadores de LoRA, se pueden reutilizar como plantilla y sustituir adaptadores sin recablear.
- Reproducción de experimentos: los grafos conservan los ajustes tal como se ejecutaron, lo que permite reproducir una ejecución concreta fijando la semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se publica ninguna medición de tiempo de ejecución y que el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende del checkpoint LTX 2.3 de 22B, del codificador Gemma 3 12B y de los LoRAs cargados; la model card no ofrece cifras.
- GPU recomendadas: no disponible. El autor señala que los resultados dependen del hardware y de la versión de ComfyUI.
- Cabe en GPU de consumo: no disponible; no se indica.
- Opciones de despliegue: ComfyUI (compilación reciente) con los nodos nativos LTX-2 y las extensiones ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use, rgthree-comfy y ComfyUI-LayerStyle. También hay copias ejecutables en RunningHub enlazadas desde la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con parámetros comparables, sino un conjunto de grafos sobre LTX-2; no se han proporcionado alternativas equivalentes de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros se renombran o se colocan en otra subcarpeta, los cargadores fallan (de forma silenciosa o ruidosa según el nodo). Es la causa más común de fallo según el autor.
- Apilar varios LoRAs multiplica su efecto en lugar de mezclarlo; se recomienda cargar un movimiento o un estilo cada vez.
- Los resultados dependen del hardware y de la versión: un grafo que funciona en una compilación de ComfyUI puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos; los modelos referenciados son de terceros y están sujetos a sus propias licencias, que deben revisarse para uso comercial.
- La licencia de la ficha de Hugging Face es `other`; el contenido propio del repositorio se declara Apache-2.0.
- Idioma declarado: inglés; no se indica soporte multilingüe.
- No hay benchmarks ni mediciones de rendimiento publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que confirma que solo contiene grafos e imágenes de portada.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-239-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1za5y6FE7r/
- Tutorial en YouTube: https://www.youtube.com/watch?v=ESU7isCNZww
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2048717560673214466?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2054434432525840386?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2054453027771297794?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2054455981848965122?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2054479470995755009?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (enlace truncado en la model card): https://www.ru
