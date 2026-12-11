# goodmai/Inkling-2-Mini-PV-MACaQ-3bit-Affine-MLX

## Resumen

Inkling-2-Mini-PV-MACaQ-3bit-Affine-MLX es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario goodmai. Se trata de un checkpoint en formato MLX disenado especificamente para ejecucion en Apple Silicon, obtenido mediante la tecnica propietaria PV-MACaQ implementada en la libreria basalt del mismo autor. El modelo parte de una version ya cuantizada en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), que se deconstruye y recuantiza a un esquema mixto de 3 bits para los expertos MoE, 4 bits para las proyecciones de atencion y 6 bits para embeddings y cabeza de salida.

El checkpoint resultante ocupa 11,92 GB y contiene 19.966.056.960 parametros segun los safetensors publicados, lo que lo situa en la categoria de modelos de aproximadamente 20.000 millones de parametros. La arquitectura subyacente es de tipo MoE segun se deduce de la presencia de modulos de expertos cuantizados a 3 bits y controladores como `mlp.gate`, aunque la model card no detalla la configuracion completa del transformer ni el numero de parametros activos.

La relevancia de esta publicacion es fundamentalmente practica: permite ejecutar un modelo de ~20B en hardware Apple Silicon con un consumo de memoria muy reducido (menos de 12 GB de pesos), a costa de una perdida de calidad medida en 20,15 dB de SQNR medio. Es una ficha de interes para desarrolladores que trabajan con MLX y quieren evaluar el equilibrio entre compresion y fidelidad numerica en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida por la presencia de modulos de expertos y `mlp.gate`; configuracion detallada no disponible |
| Parametros totales | 19.966.056.960 (~20B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (expertos MoE), 4 bits (proyecciones de atencion), 6 bits (embeddings y cabeza); group_size=64, hadamard_block=64; esquema PV-MACaQ affine |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/Inkling-2-Mini emplea una arquitectura de mezcla de expertos, segun se desprende de la estructura de cuantizacion del checkpoint: los modulos de expertos MoE se cuantizan a 3 bits, mientras que las proyecciones de atencion lo hacen a 4 bits y los embeddings y la cabeza a 6 bits. La model card menciona componentes especificos como `attn_res` (queries de atencion residual), `sconv`, `l2_clip`, `rel_logits_proj`, `sink_proj` y `message_gate`, que se preservan en BF16/F32 por su sensibilidad numerica. Estos nombres sugieren mecanismos de atencion con normalizacion L2, proyecciones de logits relativos y compuertas de mensaje, aunque la model card no documenta su funcion exacta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La cuantizacion PV-MACaQ parte de un checkpoint ya comprimido (NVFP4 para las capas 0-19 y MXFP8 para las capas 20-23) y lo recuantiza con un esquema mixto por capas. El proceso preserva en BF16/F32 los controladores criticos y las normas, y aplica transformaciones Hadamard por bloques de 64 elementos. El SQNR medio resultante es de 20,15 dB sobre 192 modulos, con 15,45 dB para los expertos MoE a 3 bits, 21,53 dB para las capas densas a 4 bits y 33,20 dB para embeddings y cabeza a 6 bits, con un minimo de 15,44 dB.

## Capacidades

- Generacion de texto y razonamiento general: heredadas del modelo base thinkingmachines/Inkling-2-Mini, aunque la model card no detalla capacidades especificas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se documentan idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia en Apple Silicon: capacidad operativa principal de esta publicacion, gracias al formato MLX y al bajo peso del checkpoint.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el checkpoint de 11,92 GB permite cargar un modelo de ~20B en equipos Apple Silicon con 16 GB o 24 GB de memoria unificada, algo inviable con pesos en BF16 (que superarian los 40 GB). Es adecuado para prototipado y experimentacion en portatiles y Mac mini.
- Evaluacion de tecnicas de cuantizacion: el esquema PV-MACaQ con capas mixtas (3/4/6 bits) y SQNR documentado por modulo sirve como banco de pruebas para investigar el impacto de la compresion en la calidad de generacion, comparando salidas frente al modelo base.
- Desarrollo de aplicaciones MLX: al usar la libreria mlx y safetensors, se integra directamente en el ecosistema de Apple (mlx-lm, mlx-examples) para construir asistentes de texto locales sin dependencia de la nube.
- Prototipado de asistentes conversacionales en local: util para desarrolladores que necesitan un modelo de gran tamano en un entorno de desarrollo Mac antes de desplegar en servidores con GPUs, manteniendo el mismo modelo base.
- Investigacion sobre robustez numerica: los controladores preservados en BF16/F32 (`attn_res`, `sconv`, `l2_clip`, `mlp.gate`, `sink_proj`, `message_gate`) permiten estudiar que componentes son mas sensibles a la cuantizacion y como afecta el SQNR minimo de 15,44 dB al comportamiento del modelo.
- Educacion y demostraciones: un modelo de ~20B ejecutable en un Mac de gama alta es adecuado para talleres y demos sobre cuantizacion, MoE e inferencia local, sin necesidad de infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad proporcionada es el SQNR medio de 20,15 dB sobre 192 modulos PV-MACaQ, con desglose por tipo de modulo (MoE 3 bits: 15,45 dB; denso 4 bits: 21,53 dB; embeddings/cabeza 6 bits: 33,20 dB; minimo: 15,44 dB). No se ofrecen resultados de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: los pesos ocupan 11,92 GB; se necesita memoria adicional para el contexto KV y buffers de ejecucion, por lo que se recomienda un minimo de 16 GB de memoria unificada y preferiblemente 24 GB o mas para contextos largos.
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3, M4 y posteriores) por el formato MLX. No es compatible con CUDA ni con GPUs NVIDIA/AMD de forma nativa.
- Cabe en consumer GPU: si, en equipos Apple Silicon consumer con 16 GB o mas de memoria unificada. No aplica a GPUs discretas convencionales.
- Opciones de despliegue: MLX (libreria mlx), mlx-lm para generacion de texto, y la libreria basalt del autor para el pipeline de cuantizacion PV-MACaQ. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Inkling-2-Mini-PV-MACaQ-3bit-Affine-MLX | ~20B | no disponible | 3/4/6 bits mixta (PV-MACaQ) | no disponible | Hugging Face, formato MLX |
| thinkingmachines/Inkling-2-Mini (base) | ~20B (inferido) | no disponible | NVFP4 / MXFP8 | no disponible | Hugging Face |
| Alternativas MLX de ~20B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria en terminos de rendimiento o contexto. La comparacion mas directa es con el checkpoint base del que deriva, que presenta mayor precision numerica (NVFP4/MXFP8) pero mayor tamano y requisitos de memoria.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: el SQNR minimo de 15,44 dB en los modulos MoE a 3 bits indica una fidelidad numerica baja en esos componentes, con riesgo de degradacion en tareas que dependan de los expertos.
- Dependencia de hardware: solo funciona en Apple Silicon mediante MLX; no es desplegable en GPUs NVIDIA, AMD ni en entornos de servidor convencionales.
- Licencia no disponible: al no especificarse la licencia del checkpoint ni la del modelo base en la informacion proporcionada, no se puede confirmar el uso comercial. Es imprescindible verificar la licencia de thinkingmachines/Inkling-2-Mini antes de cualquier despliegue en produccion.
- Idiomas no documentados: se desconoce el soporte multilingue real, lo que limita su uso en aplicaciones en castellano sin una evaluacion previa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion agresiva de los expertos puede incrementar la imprevisibilidad de las respuestas.
- Contexto desconocido: no se documenta la longitud de contexto soportada, por lo que no se puede garantizar su uso en tareas de contexto largo.
- Proyecto de autor individual con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni garantias de mantenimiento.
- Modelo base de terceros: cualquier limitacion del modelo thinkingmachines/Inkling-2-Mini (sesgos, datos de entrenamiento, restricciones de uso) se hereda en este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Inkling-2-Mini-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Libreria basalt (mencionada en la model card): https://huggingface.co/goodmai/basalt
- Libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
