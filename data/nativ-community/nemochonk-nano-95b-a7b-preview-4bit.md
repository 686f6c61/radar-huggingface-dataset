# nativ-community/NemoChonk-Nano-95B-A7B-Preview-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-4bit es una cuantizacion en 4 bits del modelo multimodal NemoChonk Nano 95B A7B Preview de Mistral, publicada por la comunidad nativ-community. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 95.000 millones de parametros totales y unos 7.000 millones activos por token (de ahi el sufijo A7B), disenado para entrada de texto e imagen (pipeline image-text-to-text) sobre Apple Silicon mediante MLX.

Esta version concreta aplica una conversion de precision mixta: 248 proyecciones del modelo de lenguaje (atencion y capas feed-forward) pasan a 4 bits afines con grupos de 64, mientras que los expertos enrutados conservan su formato original MXFP4 con grupos de 32. El codificador visual, los embeddings, la cabeza de salida, los routers y las normalizaciones se mantienen en la precision nativa del modelo original. Ademas, el repositorio incluye un drafter de prediccion multi-token (MTP) en `mtp-native.safetensors` que permite decodificacion especulativa automatica en MLX-VLM.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware Apple con memoria unificada, gracias a los 56,49 GB de tensores objetivo mas 1,88 GB del fichero MTP. La licencia es la Mistral 5 Ecosystem Open-Weight License, por lo que su uso comercial esta sujeto a los terminos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), segun tags mistral5 y mlx-vlm |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (sufijo A7B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (grupos de 64) en proyecciones de lenguaje; MXFP4 (grupos de 32) en expertos enrutados; precision nativa en vision encoder, embeddings, output head, routers y normalizacion |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (MLX), con fichero adicional `mtp-native.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura Mistral 5, disenado para entrada multimodal de texto e imagen. La cuantizacion realizada por nativ-community es de precision mixta: las 248 proyecciones del modelo de lenguaje (atencion y feed-forward) se almacenan en 4 bits afines con grupos de 64, mientras que los expertos enrutados, que constituyen la mayor parte del peso, conservan el formato MXFP4 original con grupos de 32. El codificador visual, los embeddings, la cabeza de salida, los routers y las capas de normalizacion se mantienen en la precision nativa del checkpoint de Mistral.

Una innovacion destacable de este paquete es la inclusion del drafter MTP (multi-token prediction) original de Mistral en `mtp-native.safetensors`, que permite decodificacion especulativa automatica con MLX-VLM en Apple Silicon, reduciendo la latencia de generacion sin requerir un repositorio o codigo adicional. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible y remiten a la model card upstream de Mistral.

## Capacidades

- Generacion de texto y razonamiento, con soporte de un parametro `--reasoning-effort` (por ejemplo, `low`) que sugiere modos de esfuerzo de razonamiento configurables.
- Comprension de imagenes y respuesta a preguntas visuales (image-text-to-text), mediante el codificador visual preservado en precision nativa.
- Generacion de codigo y matematicas: la model card incluye un ejemplo de aritmetica ("What is 2 + 2?").
- Decodificacion especulativa mediante el drafter MTP incluido, activable por defecto en MLX-VLM y desactivable con `--no-mtp`.
- Soporte multimodal en un unico pipeline: se anade `--image` para consultas visuales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac con memoria unificada: el modelo puede ejecutarse en Apple Silicon gracias al formato MLX y a los 56,49 GB de tensores objetivo, permitiendo inferencia de texto e imagen sin depender de la nube.
- Analisis de documentos con imagenes: al soportar image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas y responder preguntas sobre su contenido mediante el parametro `--image`.
- Generacion de codigo asistida en el puesto de trabajo: el ejemplo de la model card con `--temperature 0` y `--reasoning-effort low` muestra un uso de baja latencia para consultas tecnicas y aritmeticas.
- Prototipado de agentes multimodales: el drafter MTP integrado acelera la generacion autoregresiva, util en bucles de razonamiento multi-paso donde la latencia importa.
- Evaluacion comparativa de cuantizaciones: el repositorio forma parte de una coleccion de formatos de cuantizacion de Mistral 5, lo que permite comparar calidad y tamano entre variantes 4-bit y otras.
- Despliegue en entornos con restricciones de red: al ser un checkpoint local en safetensors, puede servirse en infraestructura propia sin llamadas externas, sujeto a la licencia Mistral 5 Ecosystem Open-Weight.
- Investigacion sobre decodificacion especulativa: el fichero `mtp-native.safetensors` permite estudiar el impacto del drafter MTP frente a decodificacion autoregresiva ordinaria (`--no-mtp`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los tensores objetivo ocupan 56,49 GB y el drafter MTP anade 1,88 GB; la memoria en tiempo de ejecucion depende ademas de la longitud de contexto y de la configuracion de cache.
- Hardware objetivo: Apple Silicon con memoria unificada (el paquete usa MLX y MLX-VLM); no se especifican modelos concretos de chip.
- GPU consumer: no disponible para GPUs NVIDIA/AMD en la informacion proporcionada; el formato es MLX, orientado a Apple Silicon.
- Opciones de despliegue: MLX-VLM en la revision `ff87dd13` de Neywa-Labs (instalacion via `git+https://github.com/Neywa-Labs/mlx-vlm.git@ff87dd133c86ba61475517a3ef0fd2fa4a0efe54`), con generacion mediante `python -m mlx_vlm generate`.
- Latencia y throughput: no disponibles; el drafter MTP reduce la latencia frente a decodificacion autoregresiva, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-4bit (esta ficha) | 95B totales / 7B activos (no verificado) | no disponible | Si (texto e imagen) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos (no verificado) | no disponible | Si (texto e imagen) | mistral-5-ecosystem-open-weight-license | Hugging Face, precision nativa |
| Otras variantes de la coleccion nativ-community Mistral 5 | no disponible | no disponible | Si | mistral-5-ecosystem-open-weight-license | Hugging Face, distintos formatos de cuantizacion |

No se dispone de datos de rendimiento ni de contexto para comparar con alternativas de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits en las proyecciones de lenguaje puede degradar la calidad frente al checkpoint original de Mistral; no se publican evaluaciones que cuantifiquen esa perdida.
- El recuento de parametros (95B totales, 7B activos) procede del nombre del modelo y no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones especificas para uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en produccion.
- El modelo esta orientado a Apple Silicon mediante MLX; su uso en GPUs NVIDIA/AMD no esta soportado por este paquete.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; se remite a la model card upstream de Mistral.
- La memoria en tiempo de ejecucion crece con la longitud de contexto y la configuracion de cache, por lo que los 56,49 GB de tensores no son el unico requisito de memoria.
- El soporte de tool calling y agentes no esta documentado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Nano-95B-A7B-Preview-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision del checkpoint original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Coleccion de cuantizaciones Mistral 5: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (revision ff87dd13): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Sitio de Nativ: https://runnativ.ai/
