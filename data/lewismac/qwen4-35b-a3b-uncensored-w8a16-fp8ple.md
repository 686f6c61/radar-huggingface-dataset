# lewismac/Qwen4-35B-A3B-Uncensored-W8A16-FP8PLE

## Resumen

Qwen4-35B-A3B-Uncensored-W8A16-FP8PLE es una cuantizacion INT8 de un modelo MoE derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario lewismac. El modelo parte de los pesos base de Qwen, aplica una ablacion direccional (denominada "abliterated" o "uncensored") procedente de OpenUncensored/Qwen4-35B-A3B-Uncensored y reutiliza la tabla n-gram (PLE, probablemente "probabilistic lookup embedding" o modulo equivalente) del checkpoint oficial FP8 de Qwen, copiada byte a byte.

La relevancia de esta ficha es doble: por un lado, documenta un formato de cuantizacion mixta (expertos enrutados en INT8 W8A16, tabla PLE en FP8 E4M3 y el resto en BF16) compatible con vLLM y compressed-tensors; por otro, ilustra el fenomeno de los derivados "abliterated" que eliminan direcciones de activacion asociadas al rechazo, con las implicaciones eticas y de licencia que ello conlleva.

El modelo es multimodal (pipeline image-text-to-text), esta etiquetado solo en ingles y se distribuye bajo licencia Apache-2.0 heredada del modelo base. El repo figura con 0 GB y 0 descargas en el momento de la consulta, por lo que se trata de una publicacion reciente y practicamente sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe), con atencion, expertos compartidos, enrutadores, hyper-connections, cabecera MTP y tabla n-gram (PLE) |
| Parametros totales | 35B (segun denominacion del modelo base; no se detalla desglose en la model card) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 per-channel simetrico en expertos enrutados (compressed-tensors pack-quantized, W8A16); FP8 E4M3 en tabla n-gram (PLE); BF16 en el resto de componentes |
| Idiomas soportados | Ingles (etiqueta language: en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (34 shards, 95.849 tensores, 60,2 GB / 56,1 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. La model card de esta cuantizacion menciona explicitamente componentes como la cabecera MTP (multi-token prediction), expertos compartidos, atencion, enrutadores, hyper-connections, embeddings, lm_head y una tabla n-gram (PLE). No se aportan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo original.

El proceso de esta publicacion es de post-procesado, no de entrenamiento: se aplica una ablacion direccional a partir del fichero `edit.safetensors` del checkpoint OpenUncensored, se cuantizan los expertos enrutados a INT8 con una escala por fila de salida (simetrica, formato pack-quantized de compressed-tensors) y se sustituye la tabla n-gram por la del checkpoint oficial FP8 de Qwen. El resto de tensores permanece en BF16 para preservar la calidad de atencion, enrutadores y embeddings. La conversion se realizo en 4x RTX 3090 con la imagen `vllm/vllm-openai:qwen4`.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun la etiqueta del repo.
- Prediccion multi-token mediante la cabecera MTP incluida en BF16.
- Comportamiento "uncensored": la ablacion direccional reduce la tasa de rechazos ante peticiones que el modelo base declinaria.
- Compatibilidad declarada con vLLM y con el formato compressed-tensors.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta del modelo.

## Casos de uso

- Investigacion sobre alineacion y rechazo: comparar las respuestas del modelo abliterated frente al Qwen4-35B-A3B original permite medir el efecto de la ablacion direccional sobre la tasa de rechazos y la calidad general, usando la misma tabla PLE y cuantizacion para aislar la variable.
- Despliegue en servidores con 4x RTX 3090: el formato W8A16 con expertos INT8 reduce el peso a 60,2 GB, lo que permite servirlo en cuatro GPU de 24 GB con vLLM, un escenario inasumible para el checkpoint BF16 completo.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o narrativa que requiera tematicas sensibles, aprovechando la reduccion de rechazos, siempre con revision humana y cumplimiento legal.
- Evaluacion de pipelines multimodales: al conservar la entrada image-text-to-text, sirve para probar flujos de descripcion de imagenes o extraccion de informacion visual en entornos de laboratorio.
- Benchmarking de cuantizacion: comparar este W8A16 contra el W4A16 del mismo autor (lewismac/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE) para cuantificar la perdida de calidad y el ahorro de VRAM entre INT8 e INT4.
- Prototipado de asistentes con prediccion multi-token: la cabecera MTP en BF16 permite experimentar con decodificacion especulativa o generacion acelerada en vLLM sin reentrenar.
- Analisis de robustez de formatos compressed-tensors: validar la interoperabilidad de pesos pack-quantized INT8 con vLLM en un modelo MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60,2 GB de pesos en BF16/INT8/FP8 mas overhead de cache KV y activaciones; en la practica, entre 64 y 80 GB segun longitud de contexto.
- GPU recomendadas: 4x RTX 3090 (configuracion usada por el autor), 2x A100 40 GB, 1x H100 80 GB o 2x L40S.
- Cabe en GPU consumer: si, en configuracion multi-GPU de 4x RTX 3090/4090; no cabe en una sola GPU consumer de 24 GB.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, soporte de compressed-tensors); llama.cpp, Ollama y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| lewismac/Qwen4-35B-A3B-Uncensored-W8A16-FP8PLE | 35B totales / 3B activos | no disponible | INT8 expertos + FP8 PLE + BF16 resto | Apache-2.0 | Objeto de esta ficha |
| lewismac/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE | 35B totales / 3B activos | no disponible | INT4 expertos + FP8 PLE | Apache-2.0 | Misma ablacion, menor VRAM, mayor perdida de precision |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Modelo base alineado, sin ablacion |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 (heredada) | Fuente de la ablacion direccional |

## Limitaciones y advertencias

- La ablacion direccional reduce los rechazos pero no elimina sesgos del modelo base; puede aumentar la probabilidad de contenido ofensivo, ilegal o danino.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion INT8 puede agravarlo ligeramente en tareas de razonamiento fino.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no documentada; no debe asumirse la del modelo base sin verificacion.
- El repo figura con 0 GB y 0 descargas: no hay evidencia de validacion independiente de la calidad de la cuantizacion ni de la ablacion.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- El soporte de vLLM depende de la imagen `vllm/vllm-openai:qwen4`; otras versiones pueden no cargar el formato compressed-tensors correctamente.
- El uso de la tabla PLE copiada del checkpoint FP8 oficial implica dependencia de la version concreta de dicho checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W8A16-FP8PLE
- Variante INT4 del mismo autor: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Fuente de la ablacion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
