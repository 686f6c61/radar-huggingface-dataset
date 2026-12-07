# fastforks/sam2-1-hiera-tiny-fp16

## Resumen

`fastforks/sam2-1-hiera-tiny-fp16` es una conversion a float16 del checkpoint oficial SAM 2.1 Hiera Tiny de Meta, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni reentrenado: es el mismo conjunto de pesos de segmentacion promptable de SAM 2.1, pero empaquetado en formato safetensors y con 64 de sus 471 tensores de punto flotante reducidos a media precision. El objetivo es facilitar su carga en runners que trabajan en float16 sobre CUDA, reduciendo el peso del fichero de 156,0 MB a 105,3 MB.

SAM 2 (Segment Anything Model 2) es un modelo de segmentacion de imagenes y video con prompts (puntos, cajas, mascaras), basado en un image encoder jerarquico Hiera y un decoder de mascaras con memoria para seguimiento temporal en video. La variante Tiny es la mas pequena de la familia y esta pensada para inferencia en hardware modesto, incluida GPU de consumo.

La relevancia de esta ficha es practica: el autor documenta de forma exhaustiva el proceso de conversion, las claves que se mantienen en float32 por estabilidad numerica y una verificacion de equivalencia byte a byte frente al original en el runner de fastforks. Para quien quiera desplegar SAM 2.1 Tiny en produccion con pesos ligeros y trazabilidad de la conversion, este repositorio ofrece esa garantia; para quien necesite el modelo canonico, el checkpoint original de Meta sigue siendo la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con image encoder Hiera (jerarquico, tipo transformer) y decoder de mascaras con memoria |
| Parametros totales | no disponible (checkpoint de 156,0 MB en float32; 105,3 MB en esta version float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica ventana de texto) |
| Tipos de cuantizacion | float16 parcial (64 de 471 tensores en fp16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (modelo de segmentacion, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero unico `sam2-1-hiera-tiny-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente es SAM 2.1 Hiera Tiny, publicado por Meta en septiembre de 2024. Combina un image encoder basado en Hiera, una jerarquia de transformers con atencion y patch embedding, con un prompt encoder y un mask decoder que aceptan puntos, cajas y mascaras como indicaciones. Para video incorpora un memory encoder que propaga informacion entre fotogramas y permite el seguimiento de objetos a lo largo de una secuencia.

Esta publicacion no incluye entrenamiento ni ajuste fino: es una conversion determinista del checkpoint oficial `sam2.1_hiera_tiny.pt`. El pipeline lee el pickle con `torch.load(weights_only=True)`, lo aplana a safetensors en float32 y aplica `convert_fp16.py`, que redondea a float16 solo los tensores seguros. Quedan en float32 las estadisticas de normalizacion, embeddings de posicion y token, tensores de dimension 0 y 1, matrices cuyo rango excederia 65504 o cuya error relativo superaria 1e-3, y todos los tensores bajo `image_encoder.neck.`, `image_encoder.trunk.patch_embed.`, `memory_encoder.`, `sam_mask_decoder.`, `sam_prompt_encoder.` y varios bloques concretos del trunk. Los nombres de claves, las formas y los tensores enteros se conservan intactos.

## Capacidades

- Segmentacion promptable de imagenes mediante puntos, cajas delimitadoras o mascaras de entrada.
- Segmentacion y seguimiento de objetos en video con propagacion de mascaras entre fotogramas a traves del memory encoder.
- Generacion de multiples mascaras candidatas por prompt con puntuaciones de confianza (IoU estimado).
- Refinamiento iterativo de mascaras anadiendo prompts positivos y negativos.
- Segmentacion zero-shot de objetos no vistos durante el entrenamiento, sin necesidad de ajuste por clase.
- Integracion en pipelines de vision por computador como etapa de preprocesado o anotacion.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Anotacion automatica de datasets de vision: el modelo genera mascaras iniciales a partir de cajas o puntos que un anotador humano solo tiene que revisar, reduciendo el coste de etiquetado en tareas de deteccion y segmentacion.
- Segmentacion interactiva en herramientas de edicion: un editor grafico puede usar el modelo para recortar objetos con un clic, ya que acepta prompts de punto y devuelve mascaras refinables de forma iterativa.
- Seguimiento de objetos en video: gracias al memory encoder, permite mantener la mascara de un objeto a lo largo de una secuencia, util en analitica de video, deportes o vigilancia.
- Preprocesado para modelos de difusion o inpainting: la mascara generada por SAM 2.1 Tiny puede alimentar pipelines de edicion de imagen que necesitan aislar la region a modificar.
- Robotica y vision embebida: al ser la variante Tiny y pesar 105,3 MB en float16, cabe en GPU de consumo y en dispositivos con recursos limitados para tareas de percepcion en tiempo real.
- Analisis medico o biologico asistido: segmentacion de regiones de interes en imagenes microscopicas o radiologicas como paso previo a la medicion o clasificacion, siempre con supervision experta.
- Control de calidad industrial: deteccion y delimitacion de defectos o piezas en cadenas de produccion mediante mascaras promptadas por cajas generadas por un detector previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de verificacion de equivalencia numerica entre este fichero y el checkpoint original en el runner de fastforks, con errores medios y maximos acotados por el test golden del proyecto (por ejemplo, `pred_masks` con error medio 0,001141 y maximo 0,00498, dentro de los limites 0,0037 y 0,015). No se aportan metricas de calidad de segmentacion como mIoU o J&F sobre SA-V, MOSE o DAVIS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el fichero de pesos ocupa 105,3 MB, por lo que el modelo completo en float16 con activaciones cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos unos pocos GB de VRAM; el autor verifico la conversion en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media y baja con suficiente VRAM para el encoder y las activaciones.
- Opciones de despliegue: el repositorio esta pensado para el runner de fastforks (modos portable y kernels). Al ser safetensors compatible con las claves originales, tambien puede cargarse con el codigo oficial de SAM 2 de Meta tras mapear las claves. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fastforks/sam2-1-hiera-tiny-fp16 | no disponible (105,3 MB en fp16) | Imagenes y video con prompts | Apache-2.0 | Hugging Face (fastforks) | Conversion float16 parcial del SAM 2.1 Tiny oficial |
| SAM 2.1 Hiera Tiny (original de Meta) | no disponible (156,0 MB en fp32) | Imagenes y video con prompts | Apache-2.0 | Descarga directa de Meta | Checkpoint canonico en torch pickle float32 |
| SAM 2.1 Hiera Base+ / Large | no disponible | Imagenes y video con prompts | Apache-2.0 | Descarga directa de Meta | Mayor capacidad y coste computacional que Tiny |
| SAM original (v1) | no disponible | Solo imagenes | Apache-2.0 | Repositorio de Meta | Sin soporte de video ni memory encoder |

## Limitaciones y advertencias

- Es una conversion, no un modelo nuevo: cualquier limitacion del SAM 2.1 Hiera Tiny original se hereda integra.
- La cuantizacion float16 es parcial y selectiva; los tensores mantenidos en float32 son necesarios para la estabilidad numerica y no deben convertirse sin validacion.
- La verificacion de equivalencia se realizo unicamente en el runner de fastforks sobre una RTX 5060 Ti; no se garantiza el mismo comportamiento en otros frameworks o versiones de CUDA.
- El modelo no genera texto ni razona: no debe presentarse como un modelo de lenguaje ni usarse para tareas linguisticas.
- Riesgo de mascaras imprecisas en objetos muy pequenos, oclusiones severas o dominios muy alejados de los datos de entrenamiento; se recomienda validacion en el dominio objetivo.
- No se documentan sesgos especificos en la informacion disponible, pero al ser un modelo de vision pueden aparecer sesgos de representacion heredados del dataset de entrenamiento de SAM 2.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del checkpoint original de Meta y citar adecuadamente el trabajo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/sam2-1-hiera-tiny-fp16
- Checkpoint original de Meta: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_tiny.pt
- Proyecto fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` en el repositorio fastforks (commit `c54bf4152`)
