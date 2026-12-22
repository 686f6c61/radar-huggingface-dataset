# nativ-community/NemoChonk-Nano-95B-A7B-Preview-mxfp4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-mxfp4 es una cuantizacion mixta en formato MXFP4 del modelo Mistral NemoChonk Nano 95B A7B Preview, realizada por la comunidad Nativ para su ejecucion en Apple Silicon mediante MLX-VLM. El modelo base, desarrollado por Mistral AI, es un modelo multimodal de tipo image-text-to-text con arquitectura Mixture-of-Experts (MoE) de 95.000 millones de parametros totales y aproximadamente 7.000 millones activos, segun la nomenclatura A7B del identificador.

La conversion preserva el codificador de vision, los embeddings, la cabeza de salida, los routers y las capas de normalizacion en su precision nativa, mientras que cuantiza a MXFP4 (grupos de 32) 248 proyecciones del modelo de lenguaje, incluidas las capas de atencion y feed-forward. Los expertos enrutados mantienen su formato MXFP4 original. Ademas, el repositorio incluye un drafter de prediccion multi-token (MTP) que permite decodificacion especulativa automatica en MLX-VLM.

Es relevante porque ofrece una via practica para ejecutar un modelo MoE multimodal de gran tamano en hardware Apple con memoria unificada, reduciendo el peso de los tensores objetivo a 56,38 GB mas 1,88 GB del fichero MTP, y porque incorpora decodificacion especulativa integrada sin requerir codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, segun nomenclatura A7B del modelo base |
| Parametros totales | 95B (segun identificador del modelo base) |
| Parametros activos | Aproximadamente 7B (segun identificador A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 con grupos de 32 en 248 proyecciones del modelo de lenguaje; expertos enrutados en MXFP4 original; vision encoder, embeddings, output head, routers y normalizacion en precision nativa |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (libreria mlx); fichero adicional mtp-native.safetensors |
| Tamano de tensores objetivo | 56,38 GB |
| Tamano del drafter MTP | 1,88 GB |
| Tamano total del repositorio | 58,3 GB |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de Mistral AI con 95B parametros totales y aproximadamente 7B activos por token, disenado para entrada de texto e imagen. La cuantizacion de Nativ Community aplica MXFP4 con grupos de 32 a 248 proyecciones del modelo de lenguaje (atencion y feed-forward), mientras que los expertos enrutados, que concentran la mayor parte de los pesos, conservan su MXFP4 original. El codificador de vision, los embeddings, la cabeza de salida, los routers y las normalizaciones se mantienen en precision nativa para preservar la calidad del modelo.

La innovacion tecnica destacable del repositorio es la inclusion del drafter de prediccion multi-token (MTP) original de Mistral en `mtp-native.safetensors`, que permite decodificacion especulativa automatica en MLX-VLM a partir de la revision `ff87dd13` del fork de Neywa-Labs. En versiones anteriores de MLX-VLM con soporte para Mistral 5, el mismo drafter se activa pasando `--draft-model` apuntando al propio repositorio. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text (entrada de imagenes y texto).
- Razonamiento con control de esfuerzo mediante el parametro `--reasoning-effort` (por ejemplo, `low`).
- Decodificacion especulativa integrada mediante el drafter MTP incluido en el repositorio.
- Ejecucion en Apple Silicon mediante MLX-VLM con soporte automatico de MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: el parametro `--reasoning-effort` sugiere control de razonamiento, pero no se detallan etiquetas think ni modos explicitos en la informacion disponible.

## Casos de uso

- Inferencia local multimodal en Mac: ejecutar un modelo MoE de 95B con entrada de imagen y texto directamente en Apple Silicon usando MLX-VLM, aprovechando la memoria unificada y el formato MXFP4 para reducir el peso de los tensores a 56,38 GB.
- Preguntas visuales (VQA) en local: pasar una imagen con `--image path/to/image.jpg` y un prompt para obtener respuestas sobre el contenido visual sin depender de servicios en la nube.
- Prototipado de agentes multimodales en estaciones de trabajo Apple: usar el modelo como backend de razonamiento con control de esfuerzo (`--reasoning-effort`) para tareas de analisis de imagenes y texto combinados.
- Evaluacion de cuantizaciones MXFP4: comparar la calidad de esta conversion frente al checkpoint original de Mistral y frente a otros formatos de cuantizacion de la coleccion de Nativ Community.
- Decodificacion especulativa en produccion local: activar el drafter MTP incluido para reducir la latencia de generacion en MLX-VLM sin dependencias externas, o desactivarlo con `--no-mtp` para decodificacion autoregresiva estandar.
- Investigacion sobre MoE multimodal cuantizado: estudiar el impacto de mantener routers, normalizaciones y vision encoder en precision nativa mientras se cuantizan las proyecciones del modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los tensores objetivo ocupan 56,38 GB y el drafter MTP anade 1,88 GB; la memoria en tiempo de ejecucion depende ademas de la longitud de contexto y de la configuracion de cache.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente para alojar los pesos mas la cache de contexto (el modelo esta pensado para ejecutarse en Mac).
- GPU recomendadas: no disponible en la informacion proporcionada; el formato MLX esta orientado a Apple Silicon, no a GPU NVIDIA/AMD.
- Cabe en GPU consumer: no disponible; el requisito de memoria de 56,38 GB mas overhead excede la VRAM de GPUs consumer convencionales y esta disenado para memoria unificada de Apple Silicon.
- Opciones de despliegue: MLX-VLM (revision `ff87dd13` del fork de Neywa-Labs para MTP automatico), con comando `python -m mlx_vlm generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; se espera mejora con la decodificacion especulativa MTP activada, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-mxfp4 (este) | 95B totales / ~7B activos | no disponible | MXFP4, safetensors MLX | mistral-5-ecosystem-open-weight-license | Hugging Face, 49 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | no disponible | safetensors nativo | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otras cuantizaciones de la coleccion Nativ Community | 95B totales / ~7B activos | no disponible | otros formatos de cuantizacion | mistral-5-ecosystem-open-weight-license | Hugging Face (coleccion mistral-5) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; remitirse a la model card del modelo base de Mistral.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; inherente a los modelos de lenguaje y multimodal.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; es necesario revisar el fichero LICENSE.md antes de cualquier uso comercial.
- La cuantizacion MXFP4 puede degradar la calidad respecto al checkpoint original; el repositorio preserva vision encoder, embeddings, output head, routers y normalizacion en precision nativa para mitigarlo, pero no se publican evaluaciones comparativas.
- El formato MLX esta orientado a Apple Silicon; no es directamente desplegable en ecosistemas CUDA sin reconversion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del identificador.
- La decodificacion especulativa MTP requiere la revision concreta `ff87dd13` de MLX-VLM o el parametro `--draft-model` en versiones anteriores con soporte para Mistral 5.
- El modelo es una "Preview" y puede no ser adecuado para produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Nano-95B-A7B-Preview-mxfp4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision del checkpoint base usada: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Coleccion de cuantizaciones Nativ: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (fork con MTP automatico): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Sitio de Nativ: https://runnativ.ai/
- Licencia: LICENSE.md en el repositorio de Hugging Face
