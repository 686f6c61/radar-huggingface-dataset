# alrobles/clay-v1.5-safetensors

## Resumen

Clay v1.5 es un modelo fundacional de observacion de la Tierra (Earth Observation, EO) desarrollado por la Clay Foundation. Se trata de un Vision Transformer (ViT) de 311 millones de parametros disenado para extraer representaciones (embeddings) densas a partir de imagenes satelitales multiespectrales. Este repositorio concreto, publicado por el usuario alrobles, no es el modelo original, sino una exportacion limpia en formato SafeTensors del submodulo encoder de Clay v1.5, pensada para inferencia sin Python a traves del paquete de R `{rclay}` y LibTorch.

La relevancia de esta ficha radica en que facilita el uso del modelo en entornos de ciencia de datos basados en R, un ecosistema muy extendido en teledeteccion y geoespacial. El encoder conserva la arquitectura original con atencion condicionada por metadatos (DOFA, Dynamic One-For-All), lo que permite generar embeddings tanto "metadata-free" como "metadata-aware" a partir de rasters de `terra::SpatRaster`.

El modelo no genera texto ni responde a prompts: es un extractor de caracteristicas visuales. Su salida son vectores de 1024 dimensiones por token latente, utiles para tareas aguas abajo como clasificacion de coberturas del suelo, segmentacion, deteccion de cambios o recuperacion por similitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con patch embedding condicionado por metadatos (DOFA) |
| Parametros totales | 311.442.944 (265 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del numero de parches de la imagen de entrada; `num_latent_tokens = 128`) |
| Tipos de cuantizacion | float32 y float16 (ficheros preexportados); no se documentan otros formatos |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`clay_v15_encoder_fp32.safetensors`, `clay_v15_encoder_fp16.safetensors`) |

## Arquitectura y entrenamiento

El encoder es un ViT con `patch_size = 8`, `dim = 1024`, `depth = 24`, `heads = 16`, `dim_head = 64` y `mlp_ratio = 4.0` (FFN de 4096). Incluye un token de clase (`cls_token`) y 128 tokens latentes (`num_latent_tokens = 128`). La innovacion principal es el mecanismo DOFA: un hiperred (`WavesTransformer`, `wave_dim = 128`) que genera dinamicamente los pesos del patch embedding a partir de metadatos del sensor (por ejemplo, longitudes de onda de Sentinel-2 L2A). Esto permite al mismo modelo procesar imagenes de distintos sensores sin reentrenar el backbone.

El repositorio solo contiene el submodulo de inferencia `model.encoder.*`; se han omitido el decodificador de reconstruccion MAE y los estados del optimizador. Los pesos estan serializados en float32 (1,16 GiB) y float16 (594,1 MiB) con digests SHA-256 verificados. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se recogen en la informacion disponible; el modelo upstream es `made-with-clay/Clay` v1.5, cuyo paper y repositorio de arquitectura se enlazan mas abajo.

## Capacidades

- Extraccion de embeddings de imagenes satelitales multiespectrales (pipeline `image-feature-extraction`).
- Generacion de embeddings "metadata-free" (sin informacion de sensor) y "metadata-aware" (con metadatos de sensor, p. ej. Sentinel-2 L2A).
- Procesamiento de rasters geoespaciales via `terra::SpatRaster` en R.
- Condicionamiento dinamico por longitudes de onda mediante hiperred DOFA, lo que permite adaptarse a distintos sensores.
- Inferencia sin Python mediante LibTorch (`{torch}`) y `{safetensors}` en R.
- No soporta generacion de texto, tool calling, agentes, vision-language, audio ni razonamiento multi-paso.

## Casos de uso

- Clasificacion de coberturas del suelo: extraer embeddings por parche con `clay_embed()` y entrenar un clasificador ligero (regresion logistica, Random Forest) encima, aprovechando que el encoder ya captura patrones espectrales y espaciales.
- Segmentacion semantica de imagenes Sentinel-2: usar los mapas de caracteristicas del ViT como entrada a un decoder tipo U-Net para delimitar cultivos, masas de agua o zonas urbanas.
- Deteccion de cambios multitemporal: generar embeddings de dos fechas y calcular distancias coseno por pixel o parche para localizar zonas alteradas (deforestacion, incendios, construccion).
- Recuperacion por similitud (image retrieval): indexar embeddings de un catalogo de escenas y buscar imagenes similares mediante busqueda vectorial, util en catalogos de observacion de la Tierra.
- Downstream con pocas etiquetas: al ser un modelo fundacional preentrenado con MAE, sirve como extractor congelado para tareas con datasets pequenos, reduciendo la necesidad de anotacion.
- Integracion en pipelines de R sin Python: equipos de teledeteccion que ya trabajan con `terra` y `sf` pueden incorporar el encoder en flujos existentes sin dependencias de PyTorch, usando `clay_load_encoder()` con verificacion SHA-256 automatica.
- Analisis de series temporales de cultivos: combinar embeddings de varias fechas para monitorizar fenologia o estimar rendimiento agricola.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en float32 y 0,6 GB en float16 solo para los pesos; el consumo real depende del tamano de la imagen de entrada y del numero de parches procesados.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para imagenes moderadas; A100 o H100 no son necesarias para inferencia, pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, incluso en float32.
- Opciones de despliegue: `{rclay}` con LibTorch en R (via `{torch}` y `{safetensors}`); en Python, el modelo upstream `made-with-clay/Clay` a traves de PyTorch. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clay v1.5 (este encoder) | 311 M | Parches de 8 px, 128 tokens latentes | Embeddings EO multiespectral | Apache 2.0 | Hugging Face (`made-with-clay/Clay`, `alrobles/clay-v1.5-safetensors`) |
| Clay v1 (upstream previo) | no disponible | no disponible | Embeddings EO | Apache 2.0 | Hugging Face |
| Otros modelos fundacionales EO (p. ej. Prithvi, SatMAE) | no disponible en esta informacion | no disponible | Embeddings EO | variable | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Este repositorio contiene unicamente el encoder; no incluye el decodificador MAE ni estados del optimizador, por lo que no sirve para reentrenamiento completo sin recuperar los pesos upstream.
- Modelo de vision: no procesa texto ni responde a instrucciones; no debe presentarse como un LLM.
- El rendimiento depende del sensor y de la correcta configuracion de metadatos; el modo "metadata-free" puede degradar la calidad de los embeddings frente al modo "full".
- Riesgo de sesgo geografico y temporal heredado de los datos de entrenamiento del modelo upstream (no documentados en esta ficha); puede rendir peor en regiones o sensores poco representados.
- No se documentan limitaciones de contexto ni de idioma porque no aplican a un encoder de vision.
- Licencia Apache 2.0 permite uso comercial, pero conviene citar al autor upstream (Clay Foundation) en trabajos cientificos.
- Verificar los digests SHA-256 antes de usar los pesos en produccion; el repositorio es una exportacion de terceros, no oficial de la Clay Foundation.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria.

## Enlaces

- Repositorio de este encoder: https://huggingface.co/alrobles/clay-v1.5-safetensors
- Modelo upstream Clay v1.5: https://huggingface.co/made-with-clay/Clay
- Repositorio de arquitectura: https://github.com/Clay-foundation/model (commit `f14e698f3c237cabf8d28dec669a362d66625381`)
- Paquete R `{rclay}`: https://github.com/alrobles/rclay
- Documentacion SafeTensors: https://huggingface.co/docs/safetensors/index
