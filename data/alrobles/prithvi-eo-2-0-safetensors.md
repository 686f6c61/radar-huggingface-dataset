# alrobles/prithvi-eo-2.0-safetensors

## Resumen

Prithvi-EO-2.0 es una familia de codificadores (encoders) de tipo Vision Transformer desarrollada por IBM, la NASA y el centro de investigacion de Julich para teledeteccion y observacion de la Tierra. Este repositorio concreto, publicado por el usuario alrobles, no contiene el modelo original completo, sino una reexportacion de los pesos del encoder de las seis variantes oficiales (tiny-TL, 100M-TL, 300M, 300M-TL, 600M y 600M-TL) en formato SafeTensors, empaquetados para inferencia sin Python desde R mediante el paquete `{rprithvi}` sobre LibTorch.

El modelo resuelve el problema de extraer representaciones (embeddings) densas a partir de imagenes satelitales multiespectrales y multitemporales del producto HLS (Harmonized Landsat-Sentinel). Al tratarse de un encoder de caracteristicas, su salida no es texto ni etiquetas, sino vectores de caracteristicas que alimentan tareas posteriores de segmentacion, clasificacion o deteccion de cambios sobre la superficie terrestre.

La relevancia de esta version radica en dos factores: elimina la dependencia de Python y del formato pickle (riesgo de seguridad) en entornos de analisis geoespacial basados en R, y permite manejar un numero arbitrario de fotogramas temporales (T >= 1) gracias a la generacion dinamica de codificaciones posicionales 3D sin/cos, en lugar del buffer fijo de 4 fotogramas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (PrithviViT) con atencion 3D y embeddings posicionales sin/cos |
| Parametros totales | No disponible de forma explicita; variantes de 100M, 300M y 600M (segun nombre) mas una variante tiny |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en terminos de tokens; admite T >= 1 fotogramas temporales |
| Tipos de cuantizacion | float32 y float16 |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (ficheros `.safetensors` contiguos) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer adaptado a datos multiespectrales y multitemporales. Cada variante se corresponde con un tamano de encoder distinto (tiny, 100M, 300M y 600M parametros), con versiones "TL" que incorporan ajuste adicional sobre tareas especificas. El modelo original integra atencion 3D para procesar secuencias de imagenes en el tiempo, y este export elimina el decodificador MAE y el buffer de posicion fijo de 4 fotogramas, generando las codificaciones posicionales de forma dinamica para cualquier numero de fotogramas de entrada.

El entrenamiento original (Szwarcman et al. 2024, arXiv:2412.02732) se basa en aprendizaje autosupervisado tipo masked autoencoder sobre imagenes HLS. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles en esta ficha.

## Capacidades

- Extraccion de caracteristicas (embeddings) de imagenes satelitales multiespectrales del producto HLS.
- Procesamiento multitemporal con un numero arbitrario de fotogramas (T >= 1).
- Generacion dinamica de codificaciones posicionales 3D sin/cos.
- Inferencia sin Python mediante LibTorch y el paquete `{rprithvi}` en R.
- Pesos en float32 y float16 con digest SHA-256 fijado por fichero.
- No incluye generacion de texto, tool calling, agentes ni capacidades de vision general fuera del dominio de observacion de la Tierra.

## Casos de uso

- Segmentacion de coberturas del suelo: los embeddings del encoder alimentan cabezas de segmentacion para clasificar cultivos, bosque, agua o suelo urbano a partir de imagenes HLS.
- Deteccion de cambios multitemporales: al admitir T >= 1 fotogramas, permite comparar embeddings de la misma zona en fechas distintas para identificar deforestacion o crecimiento urbano.
- Monitorizacion agricola: extraccion de caracteristicas de series temporales de parcelas para estimar estado fenologico o rendimiento.
- Analisis de riesgos naturales: representaciones de imagenes previas y posteriores a un incendio o inundacion para cartografiar areas afectadas.
- Pipelines geoespaciales en R: integracion en flujos de trabajo existentes en R sin necesidad de un entorno Python, gracias a `{rprithvi}` y LibTorch.
- Preentrenamiento y ajuste fino aguas abajo: uso del encoder como extractor de caracteristicas congelado para entrenar clasificadores ligeros sobre datos etiquetados escasos.
- Investigacion en teledeteccion: reproduccion de experimentos sobre las variantes tiny, 100M, 300M y 600M con pesos verificables por checksum.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante tiny ocupa 10.8 MiB en fp16 y 21.5 MiB en fp32; la 100M, 164.5 MiB en fp16; la 300M, 579.6 MiB en fp16; la 600M, 1203.9 MiB en fp16. Estas cifras corresponden solo al encoder exportado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para la variante 600M en fp16; A100 o H100 no son necesarias para inferencia del encoder.
- Cabe en GPU de consumo: si, todas las variantes caben en tarjetas como RTX 3060, RTX 4090 o superiores.
- Opciones de despliegue: LibTorch via `{rprithvi}` en R; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prithvi-EO-2.0 (este export) | 100M, 300M, 600M y tiny | Imagenes HLS multiespectrales, T >= 1 | Apache 2.0 | Hugging Face, uso en R via `{rprithvi}` |
| Prithvi-EO-2.0 original (ibm-nasa-geospatial) | 100M, 300M, 600M y tiny | Imagenes HLS, buffer fijo de 4 fotogramas | Apache 2.0 | Hugging Face, uso en Python |
| Otros encoders de teledeteccion | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo original y a este export, ya que la informacion proporcionada no incluye otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto ni responde instrucciones; su uso esta restringido a extraccion de caracteristicas geoespaciales.
- Dependencia del producto HLS: los pesos estan entrenados sobre imagenes HLS y su rendimiento fuera de esa distribucion (otros sensores, resoluciones o bandas) no esta garantizado.
- Este repositorio es una reexportacion de terceros, no la publicacion oficial de IBM/NASA/Julich; conviene verificar los checksums SHA-256 antes de usar los pesos.
- La omision del decodificador MAE y del buffer posicional fijo implica que no se puede usar este export para reconstruccion MAE directa, solo como encoder.
- Riesgo de sesgo geografico y temporal heredado del dataset de entrenamiento original, no documentado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda mantener la atribucion a los autores originales.
- No se documentan garantias de latencia ni de rendimiento en produccion para estas variantes exportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alrobles/prithvi-eo-2.0-safetensors
- Modelos originales: https://huggingface.co/ibm-nasa-geospatial
- Paquete R `{rprithvi}`: https://github.com/alrobles/rprithvi-devel
- Documentacion SafeTensors: https://huggingface.co/docs/safetensors/index
- Paper de referencia: https://arxiv.org/abs/2412.02732
