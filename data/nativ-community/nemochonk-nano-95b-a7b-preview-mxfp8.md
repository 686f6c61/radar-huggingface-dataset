# nativ-community/NemoChonk-Nano-95B-A7B-Preview-mxfp8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-mxfp8 es una conversion cuantizada en MXFP8 del modelo Mistral NemoChonk Nano 95B A7B Preview, publicada por la comunidad nativ-community. Se trata de un checkpoint multimodal de tipo image-text-to-text con arquitectura Mistral 5, pensado para ejecutarse en Apple silicon mediante la libreria MLX y MLX-VLM. El nombre indica un modelo de 95B parametros totales con 7B activos, lo que sugiere una arquitectura de mezcla de expertos (MoE), aunque la model card no detalla la configuracion de expertos.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de gran tamano en hardware Apple con memoria unificada, empleando cuantizacion mixta: las proyecciones de lenguaje se convierten a MXFP8 en grupos de 32, mientras que los expertos enrutados conservan el MXFP4 original. El repositorio ocupa 60,0 GB e incluye un drafter MTP empaquetado para decodificacion especulativa automatica.

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, distribuido bajo la Mistral 5 Ecosystem Open-Weight License. La conversion preserva el codificador de vision, embeddings, cabeza de salida, routers y normalizacion en la precision nativa del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (transformer multimodal image-text-to-text; presumiblemente MoE segun el sufijo A7B, no confirmado en la model card) |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (segun el sufijo A7B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (grupos de 32) en 248 proyecciones de lenguaje; MXFP4 (grupos de 32) en expertos enrutados; precision nativa en vision encoder, embeddings, output head, routers y normalizacion |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), con archivo adicional mtp-native.safetensors para el drafter MTP |

## Arquitectura y entrenamiento

La model card describe una conversion de precision mixta sobre el checkpoint original de Mistral. Las 248 proyecciones de lenguaje (incluidas atencion y capas feed-forward) se almacenan en MXFP8 con grupos de 32, mientras que los expertos enrutados mantienen el formato MXFP4 original con grupos de 32. El codificador de vision, los embeddings, la cabeza de salida, los routers y las capas de normalizacion se conservan a la precision nativa del modelo base. Los tensores objetivo ocupan 58,04 GB y el archivo MTP anadido suma 1,88 GB.

El checkpoint incluye un drafter de prediccion multi-token (MTP) en el archivo mtp-native.safetensors, que contiene los tensores originales de Mistral, incluidos expertos MXFP4. Con la revision de MLX-VLM indicada (ff87dd13) el drafter se activa automaticamente para decodificacion especulativa en Apple silicon; tambien puede desactivarse con --no-mtp para decodificacion autoregresiva ordinaria. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con parametro --reasoning-effort configurable (por ejemplo, "low" en el ejemplo de la model card).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con soporte de preguntas visuales mediante --image.
- Decodificacion especulativa automatica mediante el drafter MTP empaquetado en Apple silicon.
- Ejecucion en Apple silicon a traves de MLX y MLX-VLM.
- Capacidades de tool calling, agentes y multi-step reasoning: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona reasoning-effort, pero no detalla etiquetas think ni modos extendidos.

## Casos de uso

- Preguntas visuales en local en Mac: el modelo acepta una imagen y una pregunta de texto mediante --image, lo que permite analizar capturas, diagramas o fotos sin enviar datos a la nube, aprovechando la memoria unificada de Apple silicon.
- Asistente de razonamiento con control de esfuerzo: el parametro --reasoning-effort permite ajustar el coste computacional por consulta, util para tareas donde se prioriza latencia baja frente a profundidad de razonamiento.
- Prototipado de aplicaciones multimodales en MLX: desarrolladores que ya trabajan con MLX-VLM pueden integrar el checkpoint directamente sin reescribir pipelines, usando el drafter MTP para acelerar la generacion.
- Evaluacion de cuantizacion en produccion: el repositorio forma parte de una coleccion de formatos de cuantizacion de Nativ Community, por lo que sirve para comparar MXFP8 frente a otras precisiones en el mismo modelo base.
- Generacion de texto en entornos sin GPU dedicada: al ejecutarse en Apple silicon, cubre escenarios de desarrollo en portatiles Mac donde no hay acceso a A100 o H100.
- Investigacion sobre decodificacion especulativa: el drafter MTP incluido permite estudiar el impacto de la prediccion multi-token en throughput y latencia respecto a decodificacion autoregresiva ordinaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los tensores objetivo ocupan 58,04 GB y el archivo MTP anade 1,88 GB; la memoria en tiempo de ejecucion depende de la longitud de contexto y de la configuracion de cache.
- Hardware objetivo: Apple silicon con memoria unificada, segun la model card ("runs on your Mac").
- GPU recomendadas: no disponibles para CUDA; el formato MLX esta orientado a Apple silicon.
- Cabe en consumer GPU: no disponible; el tamano de pesos (cerca de 60 GB) supera la VRAM de GPUs de consumo convencionales, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: MLX-VLM (revision ff87dd13 o builds mas antiguos con soporte Mistral 5 usando --draft-model); vLLM, llama.cpp, Ollama o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-mxfp8 | 95B totales / 7B activos (segun nombre, no verificado) | no disponible | MLX safetensors, MXFP8/MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face, 47 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (segun nombre) | no disponible | safetensors originales | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Otros formatos de cuantizacion de Nativ Community | mismo modelo base | no disponible | coleccion de cuantizaciones | misma licencia | Hugging Face (coleccion enlazada) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del nombre (95B totales, 7B activos) no esta verificado en la model card; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El formato del nombre del repositorio (mxfp8) aplica solo a las proyecciones de lenguaje seleccionadas; los expertos enrutados, que concentran la mayor parte de los pesos, permanecen en MXFP4, por lo que los tamanos totales varian menos de lo que sugieren los bits.
- La memoria en tiempo de ejecucion depende de la longitud de contexto y de la configuracion de cache; no se publican cifras de contexto maximo.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La licencia mistral-5-ecosystem-open-weight-license condiciona el uso comercial; debe revisarse el archivo LICENSE.md antes de desplegar en produccion.
- El checkpoint esta orientado a MLX y Apple silicon; no se documenta soporte para CUDA ni para otros runtimes.
- La model card remite a la model card upstream de Mistral para detalles y limitaciones del modelo base.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/nativ-community/NemoChonk-Nano-95B-A7B-Preview-mxfp8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision del modelo base citada: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Coleccion de cuantizaciones de Nativ Community: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (revision ff87dd13): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Sitio de Nativ: https://runnativ.ai/
- Licencia: LICENSE.md en el repositorio del checkpoint
