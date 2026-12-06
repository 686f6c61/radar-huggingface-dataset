# nchapman/d3-ultra-W4A16-HGPTQ

## Resumen

d3-ultra-W4A16-HGPTQ es una version cuantizada a 4 bits del modelo vllm-sr/d3-ultra, un modelo multimodal de 26.085 millones de parametros (26B) perteneciente a la familia Decision 3.0 de vLLM Semantic Router. El modelo original esta disenado para clasificacion zero-shot, enrutamiento y toma de decisiones estructuradas en un unico paso forward, sin generacion autoregresiva de tokens (zero-decode). La cuantizacion la ha realizado el usuario nchapman y se distribuye bajo licencia Apache 2.0.

La relevancia de esta version radica en que reduce el peso en VRAM de 48,59 GiB en BF16 a 14,69 GiB en disco (3,31 veces menor), lo que permite ejecutar un modelo de 26B en GPUs de consumo de 24 GB como la RTX 3090 o la RTX 4090. Ademas, preserva la cabeza de decision (readout) en BF16 exacto, manteniendo un 100,00% de acuerdo top-1 en decisiones y una similitud coseno de logits de 0,9995 respecto al modelo base de 16 bits.

La arquitectura subyacente se etiqueta como qwen3_5 en los metadatos de Hugging Face, con pipeline de zero-shot-classification y soporte de vision. Esta optimizada para el servidor warp34, que expone endpoints /v1/decisions y /v1/systemone para inferencia de decisiones sin decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag qwen3_5), con cabeza de decision BF16 separada |
| Parametros totales | 26.085.330.160 (26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), GPTQ con Hadamard, compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), readout.safetensors en BF16 |

## Arquitectura y entrenamiento

El modelo base d3-ultra es un modelo multimodal de la familia Decision 3.0 de vLLM Semantic Router, disenado para producir decisiones clasificatorias y de enrutamiento en un unico paso forward, sin decodificacion autoregresiva. La arquitectura combina un backbone de lenguaje con un codificador de vision, y anade una cabeza de lectura (readout) que emite probabilidades calibradas para clasificacion zero-shot. Los metadatos lo etiquetan como qwen3_5, lo que sugiere una variante de la familia Qwen 3.5, aunque no se detalla la composicion exacta del backbone.

Esta version concreta es una cuantizacion post-entrenamiento W4A16 realizada con GPTQ y transformada de Hadamard, empaquetada con compressed-tensors. El backbone y el codificador de vision se cuantizan a 4 bits con calibracion, mientras que la cabeza readout se mantiene en BF16 exacto para preservar la calibracion de probabilidades. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion zero-shot: asigna etiquetas a entradas de texto (y potencialmente imagen) sin ejemplos previos, mediante la cabeza de decision calibrada.
- Enrutamiento de decisiones: emite decisiones estructuradas en un unico forward pass, pensado para enrutamiento semantico en pipelines de inferencia.
- Inferencia zero-decode: no genera tokens autoregresivamente; produce directamente la salida de decision, lo que reduce latencia.
- Procesamiento multimodal: incluye codificador de vision, segun la descripcion del modelo base.
- Endpoints dedicados: compatible con /v1/decisions y /v1/systemone del servidor warp34.
- Clasificacion con probabilidades calibradas: la cabeza readout en BF16 preserva la calibracion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo esta orientado a decisiones de un solo paso).
- Capacidades multilingues: no disponible.
- Modo thinking, audio: no disponible.

## Casos de uso

- Enrutamiento semantico en produccion: el modelo puede clasificar peticiones entrantes y dirigirlas al modelo o servicio adecuado en un router de inferencia, aprovechando su salida de decision en un solo paso y su bajo coste en VRAM.
- Clasificacion zero-shot de tickets o documentos: permite etiquetar textos entrantes en categorias predefinidas sin entrenamiento adicional, gracias a la cabeza de decision calibrada que emite probabilidades.
- Despliegue en GPUs de consumo: al ocupar 14,69 GiB, cabe en una RTX 3090 o RTX 4090 de 24 GB, lo que facilita prototipos y entornos de desarrollo sin GPU de datacenter.
- Filtrado y moderacion de contenido: clasificacion binaria o multiclase de entradas para decidir si pasan a etapas posteriores, con inferencia de baja latencia al no decodificar tokens.
- Routing multimodal: si se usa el codificador de vision, puede clasificar pares imagen-texto o decidir el tratamiento de entradas visuales en un pipeline.
- Servicio de decisiones estructuradas: integrado en warp34, expone endpoints /v1/decisions para que otros sistemas consulten decisiones sin gestionar generacion de texto.
- Evaluacion y experimentacion con modelos cuantizados: util para investigadores que quieran comparar el comportamiento de un modelo de decisiones de 26B en 4 bits frente al BF16, con acuerdo top-1 del 100%.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Acuerdo top-1 de decision vs BF16 | 100,00% |
| Similitud coseno de logits readout vs BF16 | 0,9995 |
| Reduccion de VRAM | 3,31x (14,69 GiB vs 48,59 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores son metricas de fidelidad de la cuantizacion respecto al modelo base, no de calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,69 GiB en disco para los pesos cuantizados; el uso real en VRAM puede ser algo superior por activaciones y overhead del runtime.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) segun el autor; tambien cabe en A100, H100 y otras GPUs de datacenter.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas (RTX 3090, RTX 4090). No se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: servidor warp34 (recomendado por el autor, con endpoints /v1/decisions y /v1/systemone); compatible con transformers y compressed-tensors. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles. Al ser zero-decode, se espera baja latencia por peticion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| d3-ultra-W4A16-HGPTQ | 26B | no disponible | W4A16 GPTQ | Apache 2.0 | Version cuantizada, 14,69 GiB, zero-decode |
| vllm-sr/d3-ultra (BF16) | 26B | no disponible | BF16 | Apache 2.0 | Modelo base, 48,59 GiB |
| Otras variantes de la coleccion Decision Models (GLiDE y d3) | no disponible | no disponible | W4A16-HGPTQ | no disponible | Misma familia de cuantizaciones del autor |

No se dispone de datos de rendimiento de tarea para comparar con alternativas de la misma categoria. La comparativa se limita a la relacion con el modelo base y las variantes de la coleccion del autor.

## Limitaciones y advertencias

- Modelo especializado en decisiones y clasificacion: no esta pensado para generacion de texto libre ni para tareas generativas complejas.
- Riesgo de alucinacion: aunque la cabeza calibrada reduce la ambiguedad, un clasificador puede asignar etiquetas erroneas con confianza alta en entradas fuera de distribucion.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue sin evaluacion previa.
- Longitud de contexto no documentada: limita el diseno de aplicaciones con entradas largas.
- Cuantizacion: aunque el acuerdo top-1 es del 100% en la evaluacion del autor, la cuantizacion W4A16 puede degradar el rendimiento en casos limite no cubiertos por la calibracion.
- Dependencia de warp34: el autor la presenta como optimizada para ese servidor; el soporte en otros runtimes no esta confirmado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base vllm-sr/d3-ultra, ya que la cuantizacion hereda sus restricciones.
- Adopcion limitada: 85 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/d3-ultra-W4A16-HGPTQ
- Modelo base: https://huggingface.co/vllm-sr/d3-ultra
- Servidor warp34: https://github.com/nchapman/warp34
- Repositorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Coleccion Decision Models (W4A16-HGPTQ): https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe tecnico: TECHNICAL.md (referenciado en la model card, dentro del repositorio del modelo)
