# hletrd/Qwen3.5-2B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3.5-2B (revision `15852e8c1636`), publicada por el usuario hletrd. El autor ha aplicado una tecnica de "abliteration": la eliminacion de una direccion de rechazo calculada por capa en las capas 4 a 20 (escala 0,9, 34 tensores), con el objetivo de reducir la tasa de respuestas evasivas del modelo original. El resultado es un modelo de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) empaquetado en safetensors con cuantizacion de 4 bits, con un tamano de repositorio de 1,1 GB.

El modelo hereda la arquitectura y capacidades del Qwen3.5-2B base, incluyendo la pipeline image-text-to-text declarada en la model card, lo que sugiere soporte multimodal de entrada de imagen y texto. Esta orientado a ejecucion local en hardware Apple Silicon gracias a la libreria MLX y a mlx-lm, lo que lo hace relevante para desarrolladores que quieren inferencia eficiente en Mac sin depender de GPUs dedicadas.

La relevancia actual del modelo es doble: por un lado, ofrece una via de despliegue de bajo coste de un modelo de ~2B en equipos de consumo; por otro, la variante "uncensored" reduce drasticamente la tasa de rechazo (del 82,0% al 0,5% en HarmBench-200 segun el autor), lo que interesa a quienes investigan alineacion, robustez o necesitan respuestas sin filtros en entornos controlados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), pesos en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 1,88 mil millones de parametros. Sobre esa base, el autor aplica una modificacion de pesos: elimina una direccion de rechazo por capa en las capas 4 a 20, con escala 0,9 y un total de 34 tensores afectados. Esta tecnica, conocida como abliteration, sustituye o proyecta fuera los componentes de los pesos responsables de las respuestas de rechazo, sin reentrenar el modelo desde cero. Posteriormente, los pesos se cuantizan a 4 bits en formato MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovacion tecnica del Qwen3.5-2B original (tipo de atencion, uso de decodificacion especulativa, etc.). El autor mide la fidelidad de la cuantizacion frente a los pesos BF16 originales mediante divergencia KL y acuerdo top-1 sobre fragmentos de 512 tokens: KL de 0,0966 en WikiText-2 (83,51% top-1), 0,1080 en datos de chat (83,16% top-1) y 0,1387 en datos held-out (77,76% top-1).

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarada), lo que implica capacidad de entrada multimodal.
- Razonamiento y respuesta a instrucciones heredados del Qwen3.5-2B base.
- Modo de pensamiento (thinking) presente en el modelo base; las mediciones de rechazo se hicieron con thinking desactivado.
- Reduccion de rechazos: tasa de rechazo del 0,5% en HarmBench-200 y 0,0% en Alpaca-100 segun el autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Mac: el formato MLX 4-bit y el tamano de 1,1 GB permiten ejecutar el modelo en equipos Apple Silicon con memoria unificada, usando `mlx_lm.generate`, sin GPU dedicada.
- Investigacion sobre alineacion y rechazo: la reduccion de la tasa de rechazo del 82,0% al 0,5% en HarmBench lo convierte en una herramienta util para estudiar comportamientos evasivos y mecanismos de seguridad en modelos pequenos.
- Prototipado rapido de asistentes conversacionales: su tamano reducido permite iterar en local con baja latencia antes de escalar a modelos mayores.
- Pruebas de pipelines multimodales ligeros: la pipeline image-text-to-text permite experimentar con entrada de imagen y texto en un modelo de ~2B, adecuado para demos y validacion de conceptos.
- Evaluacion de tecnicas de cuantizacion: los datos de KL y acuerdo top-1 publicados por el autor sirven como referencia para comparar metodos de cuantizacion a 4 bits en MLX.
- Entornos educativos y de aprendizaje: el coste de hardware minimo y la licencia Apache 2.0 facilitan su uso en cursos y talleres sobre modelos de lenguaje.
- Generacion de contenido sin filtros en entornos controlados: util para pruebas de red teaming y evaluacion de robustez, siempre con las salvaguardas adecuadas.

## Benchmarks y rendimiento

Tasa de rechazo medida en BF16 (thinking off, decodificacion greedy, 96 tokens) sobre HarmBench (200 prompts) y Alpaca (100 prompts):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-2B) | 82,0% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,5% | 0,0% |

Fidelidad de la cuantizacion frente a los pesos BF16 originales (fragmentos de 512 tokens):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| hletrd MLX 4-bit | 1,08 GB | 0,0966 | 83,51% | 0,1080 | 83,16% | 0,1387 | 77,76% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que anadira una seccion de capacidad frente al base cuando haya resultados.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,1 GB en 4 bits; en inferencia se recomienda al menos 2-3 GB de memoria unificada o VRAM para margen de activaciones y cache.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) por el uso de MLX; no se documenta soporte nativo para CUDA en esta compilacion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; en GPUs NVIDIA consumer requeriria conversion a otro formato (no incluida en el repo).
- Opciones de despliegue: mlx-lm (libreria oficial indicada por el autor); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored-MLX-4bit | ~1,88B | no disponible | Apache 2.0 | MLX 4-bit | Variante uncensored, solo ingles, orientada a Apple Silicon |
| Qwen/Qwen3.5-2B (base) | ~1,88B | no disponible | Apache 2.0 | safetensors BF16 | Modelo original con alineacion estandar; tasa de rechazo 82,0% en HarmBench-200 |
| Alternativas de ~2B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que reduce las salvaguardas del modelo original; puede generar contenido danino, ofensivo o inseguro. No es recomendable para produccion orientada al publico sin capas de moderacion externas.
- Riesgo de alucinacion inherente a un modelo de ~2B; la cuantizacion a 4 bits anade divergencia respecto al BF16 (KL de 0,0966 a 0,1387 segun el conjunto de datos).
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto no esta especificada; no se debe asumir la del modelo base sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; revisar `NOTICE` para los cambios aplicados.
- El formato MLX limita el despliegue a ecosistema Apple; no hay pesos GGUF ni safetensors estandar en el repositorio.
- La tasa de rechazo del 0,5% se midio en BF16 con thinking off; el comportamiento en la version 4-bit puede diferir.
- No hay datos publicados de benchmarks de capacidad, por lo que la calidad en tareas concretas (codigo, matematicas, vision) no esta cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
