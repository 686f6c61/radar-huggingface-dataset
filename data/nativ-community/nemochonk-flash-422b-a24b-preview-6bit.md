# nativ-community/NemoChonk-Flash-422B-A24B-Preview-6bit

## Resumen

NemoChonk Flash 422B A24B Preview 6-bit es una conversion cuantizada de tipo mixto del checkpoint original de Mistral, `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por la comunidad Nativ para ejecucion en Apple silicon mediante MLX. El modelo es multimodal (entrada de texto e imagen, pipeline `image-text-to-text`) y emplea una arquitectura Mistral 5 de tipo mezcla de expertos (MoE), con 422B parametros totales y 24B activos por token segun el propio nombre del checkpoint.

La relevancia de esta version concreta radica en el formato: las 320 proyecciones del modelo de lenguaje (atencion y capas feed-forward) se almacenan en 6 bits afines con grupos de 64, mientras que los expertos enrutados conservan su formato original MXFP4 con grupos de 32, y el codificador de vision, los embeddings, la cabeza de salida, los routers y las normalizaciones se mantienen en su precision nativa. Ademas, el repositorio incluye un drafter MTP (multi-token prediction) que permite decodificacion especulativa automatica en MLX-VLM, reduciendo la latencia de generacion en hardware Apple.

El objetivo es hacer viable en un Mac con memoria unificada un modelo de 422B parametros que, en su formato original, no cabria en equipos de consumo; el repositorio ocupa 242,6 GB, con 236,08 GB de tensores objetivo y 6,52 GB adicionales del archivo MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 5 con mezcla de expertos (MoE), multimodal texto-imagen |
| Parametros totales | 422B (segun nombre del checkpoint; recuento no verificado) |
| Parametros activos | 24B (segun nombre del checkpoint; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (grupos de 64) en proyecciones de lenguaje; MXFP4 (grupos de 32) en expertos enrutados; precision nativa en vision, embeddings, cabeza de salida, routers y normalizacion |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | safetensors (MLX), con archivo adicional `mtp-native.safetensors` |
| Tamano del repositorio | 242,6 GB (236,08 GB tensores objetivo + 6,52 GB MTP) |
| Libreria de inferencia | mlx, mlx-vlm |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |

## Arquitectura y entrenamiento

El checkpoint deriva de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo Mistral 5 de arquitectura MoE con 422B parametros totales y 24B activos, disenado para entrada multimodal de texto e imagen. La conversion realizada por Nativ Community no reentrena el modelo: aplica una cuantizacion mixta selectiva sobre el checkpoint original (revision `9f04c09b0444936bcae65aff4709310582a5650a`). Las proyecciones de atencion y feed-forward del modelo de lenguaje pasan a 6 bits afines con grupos de 64; los expertos enrutados, que concentran la mayor parte del peso, mantienen el formato MXFP4 original con grupos de 32; y los componentes sensibles a la precision (codificador de vision, embeddings, cabeza de salida, routers y normalizaciones) se preservan en su precision nativa.

Como innovacion tecnica destacable, el repositorio incluye `mtp-native.safetensors`, un drafter de prediccion multi-token con los tensores originales de Mistral (incluidos expertos MXFP4). Con la revision de MLX-VLM indicada (`ff87dd13`), este drafter se activa automaticamente para decodificacion especulativa en Apple silicon; tambien puede desactivarse con `--no-mtp` o habilitarse manualmente con `--draft-model` en versiones anteriores de MLX-VLM. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con control de esfuerzo de razonamiento mediante el parametro `--reasoning-effort` (por ejemplo, `low`).
- Entrada multimodal de imagen y texto: preguntas visuales mediante `--image` en MLX-VLM.
- Decodificacion especulativa integrada mediante el drafter MTP incluido en el repositorio.
- Cuantizacion mixta optimizada para memoria unificada de Apple silicon.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de gama alta: el formato 6-bit permite cargar un modelo MoE de 422B parametros en equipos Apple con memoria unificada elevada, usando MLX-VLM con decodificacion especulativa MTP para reducir la latencia por token.
- Analisis de imagenes con preguntas en lenguaje natural: el pipeline `image-text-to-text` admite pasar una imagen con `--image` y formular preguntas sobre su contenido, util para prototipos de vision-lenguaje en local.
- Prototipado de asistentes multimodales sin conexion: al ejecutarse integramente en local con MLX, es adecuado para entornos con requisitos de privacidad donde no se quiere enviar imagenes ni texto a servicios externos.
- Evaluacion comparativa de formatos de cuantizacion: el repositorio forma parte de una coleccion de Nativ Community con distintos formatos de cuantizacion del mismo modelo base, lo que permite medir el impacto de 6-bit affine frente a otras variantes en calidad y memoria.
- Investigacion sobre decodificacion especulativa en Apple silicon: el drafter MTP incluido y las opciones `--no-mtp` y `--draft-model` permiten comparar decodificacion autoregresiva estandar frente a especulativa en el mismo checkpoint.
- Generacion de texto con control de esfuerzo de razonamiento: el parametro `--reasoning-effort` permite ajustar el coste computacional en tareas donde no se requiere razonamiento profundo, como respuestas cortas o clasificacion simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los tensores objetivo ocupan 236,08 GB y el archivo MTP anade 6,52 GB; la memoria en tiempo de ejecucion depende ademas de la longitud de contexto y de la configuracion de cache. El repositorio completo ocupa 242,6 GB.
- GPU recomendadas: el checkpoint esta en formato MLX y su uso previsto es Apple silicon con memoria unificada; no se proporcionan datos de ejecucion en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales por el tamano de los pesos; requiere un Mac con memoria unificada muy elevada.
- Opciones de despliegue: MLX-VLM (revision `ff87dd13` de Neywa-Labs/mlx-vlm para MTP automatico; versiones anteriores con soporte Mistral 5 pueden usar `--draft-model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; el uso de MTP con decodificacion especulativa reduce la latencia frente a la decodificacion autoregresiva estandar, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Flash 422B A24B Preview 6-bit (este) | 422B totales / 24B activos (no verificado) | no disponible | MLX safetensors, 6-bit affine + MXFP4 | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 39 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos (segun nombre) | no disponible | safetensors originales | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo base) |
| Otras variantes de cuantizacion de Nativ Community | 422B totales / 24B activos | no disponible | MLX, distintos formatos de cuantizacion | Mistral 5 Ecosystem Open-Weight License | Coleccion en Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (422B totales, 24B activos) procede del nombre del checkpoint y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion mixta introduce perdida de precision en las proyecciones de lenguaje respecto al checkpoint original; no se publican evaluaciones que cuantifiquen esa degradacion.
- El checkpoint esta orientado a MLX y Apple silicon; no se documenta compatibilidad con otros runtimes (vLLM, llama.cpp, TGI).
- La decodificacion especulativa MTP requiere la revision concreta de MLX-VLM indicada (`ff87dd13`) o el uso manual de `--draft-model` en versiones anteriores.
- La licencia es la Mistral 5 Ecosystem Open-Weight License, con terminos propios que deben revisarse antes de cualquier uso comercial.
- Idiomas soportados, longitud de contexto, sesgos conocidos y riesgo de alucinacion no estan documentados en la informacion disponible; la model card remite a la del modelo original de Mistral para detalles y limitaciones.
- El modelo tiene un numero muy bajo de descargas (39) y ningun like, por lo que su validacion en produccion por parte de la comunidad es limitada.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Flash-422B-A24B-Preview-6bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revision del modelo base usada en la conversion: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/9f04c09b0444936bcae65aff4709310582a5650a
- Coleccion de formatos de cuantizacion de Nativ Community: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (fork de Neywa-Labs, revision ff87dd13): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Sitio de Nativ: https://runnativ.ai/
