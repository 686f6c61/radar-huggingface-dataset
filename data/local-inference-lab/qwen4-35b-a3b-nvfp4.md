# local-inference-lab/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es un checkpoint cuantificado en precision mixta del modelo Qwen/Qwen4-35B-A3B, publicado por el colectivo local-inference-lab. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 39.858.509.680 parametros totales y 3.000 millones de parametros activos por token (de ahi el sufijo A3B), orientado a tareas multimodales de imagen-texto a texto. Esta version ha sido generada con NVIDIA Model Optimizer aplicando cuantizacion NVFP4 (4 bits para pesos) combinada con tablas FP8, lo que reduce el peso en GPU hasta 23,4 GiB de pesos efectivos.

El checkpoint es relevante porque demuestra que la cuantizacion agresiva a 4 bits puede mantener, e incluso superar ligeramente, el rendimiento del modelo en BF16 en benchmarks de codigo y razonamiento cientifico, con una recuperacion del 101,7% en LiveCodeBench v6 y del 99,0% en GPQA Diamond. Esto lo convierte en una opcion atractiva para despliegue en produccion con vLLM sobre GPUs de una sola tarjeta, manteniendo la licencia Apache-2.0 del modelo original.

La ficha se centra en el checkpoint cuantificado; los datos de arquitectura y entrenamiento del modelo base se infieren de la informacion disponible y se marcan como no disponibles cuando no se han podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), tag `qwen4_moe` |
| Parametros totales | 39.858.509.680 (~39,9 B) |
| Parametros activos | ~3 B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible (servido con `--max-model-len auto`) |
| Tipos de cuantizacion | NVFP4 (pesos), MXFP8/FP8 (tablas PLE n-gram), KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Model Optimizer, `modelopt_mixed`) |
| Tamano del checkpoint | 42,5 GiB total (23,4 GiB pesos GPU + 19,1 GiB tabla PLE FP8) |
| Modalidad | image-text-to-text |
| Libreria | Model Optimizer (NVIDIA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con aproximadamente 39,9 mil millones de parametros totales y unos 3 mil millones activos por token, lo que permite un coste de inferencia cercano a un modelo denso de 3 B manteniendo la capacidad de representacion de un modelo mucho mayor. El checkpoint cuantificado conserva esa topologia y anade una tabla PLE (probablemente positional/language embedding o n-gram lookup) en FP8 de 19,1 GiB, separada de los pesos principales en GPU (23,4 GiB).

La cuantizacion se ha realizado con NVIDIA Model Optimizer en modo `modelopt_mixed`, combinando NVFP4 para los pesos del transformer con FP8 para la tabla PLE y para la KV cache. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. El checkpoint incluye soporte para decodificacion especulativa mediante MTP (multi-token prediction) con 3 tokens especulativos y comparticion de indice entre iteraciones, segun la configuracion de vLLM recomendada por el autor.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo "thinking" configurable mediante `reasoning_effort="high"`.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`): entrada de imagenes junto con prompts de texto.
- Generacion de codigo, con rendimiento medido en LiveCodeBench v6 (78,5 en NVFP4).
- Razonamiento cientifico y de nivel experto, medido en GPQA Diamond (86,0 en NVFP4).
- Tool calling / function calling nativo, con parser `qwen4` en vLLM.
- Soporte de agentes y razonamiento multi-paso mediante `--enable-auto-tool-choice` y parser de razonamiento `qwen4`.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para autocompletado, revision de parches y generacion de tests, apoyandose en su rendimiento en LiveCodeBench v6 y en el soporte de tool calling para invocar linters o ejecutar tests.
- Razonamiento cientifico asistido: con 86,0 en GPQA Diamond, es adecuado para responder preguntas de nivel experto en fisica, quimica y biologia, integrado en herramientas de investigacion que requieran justificacion paso a paso con modo thinking.
- Agentes autonomos multi-paso: el soporte de `--enable-auto-tool-choice`, parser de razonamiento y decodificacion especulativa permite construir agentes que planifican, invocan herramientas y verifican resultados en bucles largos.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o graficos junto con texto para tareas de extraccion y resumen en entornos de oficina o back-office.
- Atencion al cliente tecnica: el modelo puede gestionar conversaciones multi-turno con contexto gestionado por vLLM (prefix caching activado), respondiendo consultas de soporte y escalando mediante tool calling a sistemas internos.
- Despliegue en una sola GPU: con 23,4 GiB de pesos en GPU y KV cache en FP8, es viable servirlo con vLLM en una GPU de 48 GB o superior, lo que facilita entornos de inferencia on-premise con requisitos de privacidad.
- Generacion de codigo en entornos con restricciones de latencia: la decodificacion especulativa MTP con 3 tokens reduce el tiempo por token en comparacion con decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

| Benchmark | BF16 | NVFP4 | Recuperacion |
|---|---:|---:|---:|
| LiveCodeBench v6 | 77,2 | 78,5 | 101,7% |
| GPQA Diamond | 86,9* | 86,0 | 99,0% |

\* Valor tomado de la model card de Qwen/Qwen4-35B-A3B. Evaluacion realizada con `vllm/vllm-openai:qwen4`, 3 ejecuciones promediadas (`avg@3`), sampling por defecto de Thinking Mode (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `reasoning_effort="high"`).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23,4 GiB de pesos en GPU mas la KV cache en FP8; el checkpoint completo ocupa 42,5 GiB en disco (incluye la tabla PLE FP8 de 19,1 GiB).
- GPU recomendadas: una sola GPU con al menos 48 GB de VRAM (A6000, L40S, A100 80 GB, H100). El autor indica `--tensor-parallel-size 1`.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 (24 GB) queda al limite por los 23,4 GiB de pesos mas KV cache y overhead, por lo que no se recomienda sin cuantizacion adicional o offload.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`) con `--quantization modelopt_mixed`, `--trust-remote-code`, `--enable-prefix-caching`, `--kv-cache-dtype fp8` y decodificacion especulativa MTP. No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la decodificacion especulativa con 3 tokens MTP y la KV cache FP8 estan orientadas a reducir latencia y memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | ~39,9 B | ~3 B | no disponible | Apache-2.0 | safetensors NVFP4/FP8 | Cuantizado 4 bits, image-text-to-text |
| Qwen4-35B-A3B (base) | ~39,9 B | ~3 B | no disponible | Apache-2.0 | safetensors BF16 | Referencia de rendimiento (LiveCodeBench 77,2; GPQA 86,9) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede degradar tareas no evaluadas; solo se han publicado resultados de LiveCodeBench v6 y GPQA Diamond.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Longitud de contexto no especificada; el despliegue recomendado usa `--max-model-len auto`, lo que delega la configuracion en vLLM.
- Requiere `--trust-remote-code` y la imagen especifica `vllm/vllm-openai:qwen4`, lo que limita la portabilidad a otras pilas de inferencia.
- La tabla PLE FP8 de 19,1 GiB incrementa el uso de disco y memoria; hay que planificar el almacenamiento en consecuencia.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar los terminos del modelo original.
- El checkpoint esta fechado en diciembre de 2026; verificar compatibilidad con versiones de vLLM y Model Optimizer posteriores.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- README del tokenizer del checkpoint: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4/blob/main/README-tokenizer.md
- Licencia del checkpoint: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4/blob/main/LICENSE
