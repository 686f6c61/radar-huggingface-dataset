# AI-KSK/minimax-h3-video-upscale-six-routes-294

## Resumen

AI-KSK/minimax-h3-video-upscale-six-routes-294 es un repositorio de flujos de trabajo (workflows) para ComfyUI, no un modelo de pesos. Publicado por el usuario AI-KSK dentro de su serie "Episode 294", reúne seis grafos ComfyUI (315 nodos en total) orientados a reescalado generativo de video: cinco rutas basadas en MiniMax H3 (FL2VA y Ref2VA, en variantes de dos y tres etapas) y una ruta de detallado V2V con LTX 2.5. El objetivo es llevar un video existente a mayor resolución añadiendo detalle generativo en lugar de un simple remuestreo.

El repositorio no distribuye pesos: los grafos referencian por nombre de archivo modelos de terceros como `minimax_h3_fl2va_bf16.safetensors`, `ltx-2.5-22b-distilled-transformer-bf16.safetensors` o `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, que el usuario debe obtener por su cuenta. Lo que aporta el autor es el cableado de nodos, los ajustes y la documentación de lo que falló.

Es relevante ahora porque documenta una cadena de procesamiento completa y reproducible para pipelines de video generativo en ComfyUI con modelos de 2025-2026 (MiniMax H3, LTX-2.5, Qwen3-VL, Gemma-4), con licencia Apache-2.0 sobre los grafos y notas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de grafos ComfyUI); los modelos subyacentes son MiniMax H3 (referencia a video) y LTX-2 / LTX-2.5 (video stack con encoder de texto Gemma-3) |
| Parametros totales | No disponible como modelo; los archivos referenciados incluyen `ltx-2.5-22b-distilled-transformer-bf16` (22B), `ltx-2-19b-ic-lora-detailer` (19B), `qwen3vl_32b` (32B) y `gemma4-12b` (12B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como repositorio; los pesos referenciados incluyen bf16, fp32, int8 (convrot), nvfp4 AWQ |
| Idiomas soportados | en, zh (segun tags del repositorio) |
| Licencia | Apache-2.0 (contenidos del repositorio: grafos y notas) |
| Formato de pesos | No redistribuye pesos; los grafos referencian archivos `.safetensors` externos |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica modelos. Su contenido son seis grafos ComfyUI exportados tal cual se ejecutaron, construidos sobre dos stacks: MiniMax H3 (rutas referencia-a-video, incluyendo FL2VA de primer/último fotograma y Ref2VA multi-referencia, con variantes turbo de 4 y 8 pasos y modelos pruned int8) y LTX-2 / LTX-2.5 (stack de video de 19B-22B con encoder de texto Gemma-3 y VAE de video dedicado). La composición de nodos de los grafos analizados es: MarkdownNote ×26, Note ×20, VHS_VideoCombine ×15, LoadImage ×15, KSamplerSelect ×12 y LoraLoaderModelOnly ×12.

Técnicamente, los grafos encadenan etapas de generación generativa de detalle (dos o tres etapas segun la ruta), con 12 nodos de carga de LoRA que permiten intercambiar adaptadores sin recablear el grafo. El autor documenta explícitamente que no reivindica autoría sobre los modelos base y que los grafos resuelven los pesos por nombre exacto de archivo, lo que constituye la causa más frecuente de fallo.

## Capacidades

- Reescalado generativo de video a mayor resolución (hasta 2K en las rutas de tres etapas).
- Rutas de primer/último fotograma (FL2VA) para continuidad temporal.
- Rutas multi-referencia (Ref2VA) para condicionar el resultado con varias imágenes.
- Detallado video-a-video (V2V) con LTX 2.5.
- Lip sync guiado por audio (segun el autor).
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Carga y combinación de múltiples LoRA (12 nodos `LoraLoaderModelOnly`).
- Soporte multilingüe limitado a inglés y chino (tags del repositorio).

## Casos de uso

- Reescalado de material de archivo a 2K: la ruta Ref2VA de tres etapas permite subir la resolución de videos existentes añadiendo detalle generativo con varias referencias de estilo, útil para restauración de contenido antiguo.
- Mejora de cortos generados en baja resolución: los grafos FL2VA turbo de 4 pasos permiten iterar rápido sobre una primera generación y luego pasar a una etapa final de detalle sin regenerar desde cero.
- Interpolación entre fotogramas clave con coherencia temporal: la ruta FL2VA (primer y último fotograma) sirve para construir transiciones controladas en piezas publicitarias o de animación.
- Producción de video con personajes consistentes: Ref2VA permite condicionar la generación con múltiples imágenes de referencia del mismo personaje u objeto a lo largo de una secuencia.
- Postproducción de video V2V: la ruta LTX 2.5 V2V de detallado se aplica sobre metraje propio para añadir textura y nitidez sin cambiar el contenido.
- Sincronización de audio y video: la capacidad de lip sync guiado por audio facilita doblaje o locución en videos cortos dentro de un pipeline ComfyUI.
- Automatización por lotes: al ser grafos exportados de ComfyUI, pueden lanzarse mediante la API de ComfyUI para procesar una cola de videos de forma repetible, cosa que no se consigue tan directamente con scripts ad hoc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no publica tiempos de pared porque dependen de GPU, resolución, número de pasos y configuración de offload.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los pesos referenciados: el transformer LTX-2.5 de 22B en bf16 requiere del orden de decenas de GB de VRAM si se carga completo sin offload; las variantes int8 (convrot) y nvfp4 AWQ reducen el requisito.
- GPU recomendadas: no disponible en el repositorio. Por tamaño de los modelos referenciados (22B bf16, 32B en nvfp4 AWQ), se necesitan GPU de 48-80 GB (A100, H100) para las rutas completas, o configuraciones con offload a RAM/SSD.
- En consumer GPU: no disponible; sería necesaria cuantización int8/nvfp4 y offload agresivo para acercarse a GPUs de 24 GB.
- Despliegue: ComfyUI (build reciente), ComfyUI-VideoHelperSuite, nodos nativos LTX-2, ComfyUI-KJNodes, ComfyUI-Easy-Use, ComfyMath / nodos de extracción JSON.
- Latencia y throughput: no disponible. El autor advierte que los grafos son hardware- y versión-dependientes.

## Comparativa con modelos similares

No aplica como modelo aislado; el repositorio compite con colecciones de workflows de video en ComfyUI. No hay datos de rendimiento publicados que permitan comparar directamente con alternativas.

| Elemento | Este repositorio | Alternativas de tipo | Fuente |
|---|---|---|---|
| Tipo | 6 grafos ComfyUI | Repositorios de workflows ComfyUI | No disponible |
| Modelo base | MiniMax H3 y LTX-2.5 | Otros stacks de video generativo | No disponible |
| Parametros | No aplica | No disponible | — |
| Contexto | No disponible | No disponible | — |
| Licencia | Apache-2.0 en grafos y notas | Variable | — |
| Pesos redistribuidos | No | Variable | — |

## Limitaciones y advertencias

- El repositorio no incluye pesos: sin descargar los (`safetensors`) listados, ningún grafo funciona. Los modelos base son de terceros y tienen sus propios términos.
- Los grafos resuelven los pesos por nombre exacto de archivo; renombrar las copias locales hace fallar los loaders, SILENCIOSA O RUPTURAMENTE segun el nodo.
- Los resultados dependen del hardware y de la versión de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar uno cada vez.
- Riesgo de alucinación visual en detalles generados: el detalle añadido por el generador puede no corresponder a la fuente, conviene revisar fotogramas.
- Idiomas: los tags solo indican inglés y chino; la documentación incluye títulos y notas en chino.
- No hay benchmarks ni tiempos de pared publicados; no es posible estimar coste de producción sin ejecutarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-video-upscale-six-routes-294
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1kZbQ6xEMg/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=gWAvmRaJ9gY
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2088625693134512130?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2088625742452572161?inviteCode=rh-v1111
