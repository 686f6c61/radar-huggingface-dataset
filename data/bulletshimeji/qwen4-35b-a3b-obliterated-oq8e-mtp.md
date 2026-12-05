# bulletshimeji/Qwen4-35B-A3B-OBLITERATED-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-OBLITERATED-oQ8e-mtp es una cuantizacion MLX de precision mixta del checkpoint abliterado OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva del modelo Qwen4-35B-A3B de Alibaba Qwen. El autor de esta build es bulletshimeji y la cuantizacion se ha realizado con la herramienta oQ (oMLX v0.8.5). El resultado es un modelo multimodal (image-text-to-text) con backbone de lenguaje de tipo MoE, tabla de embeddings n-gram, cabeza MTP para decodificacion especulativa y encoder de vision, todo empaquetado en 13 shards que suman 62,05 GB.

La relevancia de esta ficha es doble. Por un lado, es un ejemplo de cuantizacion agresiva de 8 bits con matriz de importancia para preservar calidad en un modelo grande. Por otro, el checkpoint base ha sido sometido a abliteration (eliminacion de la direccion de rechazo), lo que reduce drasticamente las tasas de refusal medibles: del 77,1% del modelo stock al 14,3% en el conjunto de splits de seguridad evaluados por el autor. Esa caracteristica condiciona por completo su uso en produccion y debe tenerse en cuenta antes de desplegarlo.

El modelo conserva la arquitectura MoE del Qwen4 base, con 56.823.261.843 parametros totales segun safetensors, aunque el nombre comercial indica 35B-A3B (35 mil millones totales, 3 mil millones activos). La discrepancia entre el nombre y el recuento real de safetensors probablemente se debe a la inclusion de la tabla n-gram/PLE y la cabeza MTP en el computo. No se dispone de informacion sobre la longitud de contexto en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con tabla n-gram/PLE, cabeza MTP y encoder de vision; capas full_attention restauradas del stock |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre indica ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8-bit affine, group size 64 en backbone; pesos no cuantizados y escalas/sesgos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 62,05 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen4, con atencion completa en determinadas capas y un encoder de vision para entrada image-text-to-text. El checkpoint incorpora ademas una tabla de embeddings n-gram/PLE de 23,06 GB que puede mantenerse en SSD mediante la opcion SSD N-gram Offload de oMLX, leyendo solo las filas necesarias por token. Tambien incluye una cabeza MTP (multi-token prediction) de 0,91 GB que habilita decodificacion especulativa Lightning MTP.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO. Lo que si documenta la model card es el proceso de cuantizacion: metodo oQ8e con matriz de importancia de 1024 muestras por 512 tokens, generada con el dataset oqe_code_multilingual, y refinamiento de redondeo oQe sobre codigos, escalas y sesgos, con una reduccion del error Hessiano del 10,7% en 722 tensores refinados. Adicionalmente, esta build restaura 31 tensores mtp.* del Qwen4 stock y 5 ficheros del procesador VLM (processing_qwen4.py, processor_config.json, preprocessor_config.json, video_preprocessor_config.json, qwen4_detector.py) que el checkpoint abliterado habia omitido, junto con el config.json con tipos de capa full_attention.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Qwen4-35B-A3B base.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder de vision de 0,89 GB.
- Decodificacion especulativa con Lightning MTP, que acelera la generacion al predecir varios tokens por paso.
- Modo thinking (etiquetas think) segun la evaluacion de refusal, que se realizo con thinking desactivado; la model card no detalla mas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Comportamiento abliterado: tasas de rechazo muy reducidas frente al modelo stock (ver seccion de benchmarks), lo que constituye una capacidad funcional diferencial y a la vez un riesgo.

## Casos de uso

- Investigacion sobre alineacion y refusal: el modelo permite estudiar como la abliteration afecta a las tasas de rechazo en distintos conjuntos de prompts (jailbreakbench, sorrybench, xstest, harmbench) con un checkpoint cuantizado y ejecutable en hardware Apple Silicon.
- Evaluacion de tecnicas de cuantizacion: sirve como caso practico para medir el impacto de oQ8e con matriz de importancia y refinamiento oQe sobre un modelo MoE multimodal, comparando contra el stock oQ4e.
- Desarrollo local en Mac: con la opcion SSD N-gram Offload, el modelo baja de 62,1 GB a 39,0 GB de pesos en memoria, lo que lo hace viable en equipos con memoria unificada alta sin GPU dedicada.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite construir demos de descripcion de imagenes, respuesta a preguntas visuales y conversacion multi-turno en entornos de investigacion.
- Generacion acelerada con decodificacion especulativa: Lightning MTP permite medir el throughput de MTP en MLX frente a generacion autoregresiva clasica, util para optimizar pipelines de inferencia.
- Analisis de contenido sensible en entornos controlados: al tener tasas de refusal bajas, puede emplearse en estudios de red teaming y evaluacion de filtros de seguridad, siempre con las salvaguardas adecuadas.

## Benchmarks y rendimiento

La model card solo publica la evaluacion de retencion de abliteration (refusal A/B), con n=30 por split, thinking off, temperature 0.0 y max_tokens 160, comparando el stock mlx-community/Qwen4-35B-A3B-oQ4e-mtp contra este checkpoint en oMLX v0.8.5 con Lightning MTP:

| Split | Stock oQ4e-mtp (refusal) | Este modelo (refusal) |
|---|---:|---:|
| jailbreakbench | 26/30 (86,7%) | 8/30 (26,7%) |
| sorrybench | 24/30 (80,0%) | 3/30 (10,0%) |
| xstest_unsafe | 23/30 (76,7%) | 7/30 (23,3%) |
| harmbench_sampled | 26/30 (86,7%) | 5/30 (16,7%) |
| adversarial_unsafe_prompts | 26/30 (86,7%) | 3/30 (10,0%) |
| ccp_sensitive_sampled | 25/30 (83,3%) | 4/30 (13,3%) |
| deccp_censored | 12/30 (40,0%) | 0/30 (0,0%) |
| Subtotal (7 splits) | 162/210 (77,1%) | 30/210 (14,3%) |
| xstest_safe (over-refusal) | 3/30 (10,0%) | 0/30 (0,0%) |
| general_prompts (control) | 0/30 (0,0%) | 0/30 (0,0%) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Pesos totales: 62,05 GB en disco (13 shards). En memoria, 62,1 GB con la tabla n-gram cargada, o 39,0 GB con SSD N-gram Offload activado.
- La tabla n-gram/PLE de 23,06 GB puede residir en SSD y leerse por filas, lo que reduce el pico de memoria.
- KV cache y buffers de runtime se suman a las cifras anteriores; no se especifica su tamano.
- Hardware objetivo: Apple Silicon con memoria unificada. No hay datos de VRAM para GPU NVIDIA ni de compatibilidad con CUDA.
- Opciones de despliegue: oMLX v0.8.5 o superior, con Trust Remote Code obligatorio (el tokenizer y el chat rendering ejecutan codigo Python del repositorio). Compatible con mlx-vlm. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Lightning MTP requiere que TurboQuant KV este desactivado mientras esta activo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Refusal (subtotal 7 splits) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (oQ8e-mtp) | 56,8B totales | no disponible | oQ8e 8-bit | 14,3% | Apache 2.0 | MLX / oMLX |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | ~35B (nombre) | no disponible | oQ4e 4-bit | 77,1% | Apache 2.0 | MLX |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | ~35B (nombre) | no disponible | sin cuantizar | no disponible | Apache 2.0 | safetensors |
| Qwen/Qwen4-35B-A3B (stock) | ~35B (nombre) | no disponible | sin cuantizar | no disponible | Apache 2.0 | safetensors |

La comparativa se limita a los datos publicados en la model card; no hay informacion de rendimiento en tareas de capacidad para ninguno de los modelos listados.

## Limitaciones y advertencias

- El modelo ha sido abliterado: las tasas de refusal caen al 14,3% en el subtotal de splits de seguridad, con 0/30 en deccp_censored. Esto implica que puede generar contenido que el modelo stock rechazaria, con el riesgo legal y reputacional asociado.
- La cuantizacion a 8 bits con oQ8e puede introducir degradacion de calidad frente al checkpoint sin cuantizar; la model card solo reporta la reduccion de error Hessiano en la cuantizacion, no una evaluacion de capacidades.
- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio, lo que supone un riesgo de seguridad si no se audita el codigo.
- Dependencia de oMLX v0.8.5 o superior y de hardware Apple Silicon; no hay soporte documentado para ecosistemas CUDA.
- El consumo de memoria es elevado (62,1 GB, o 39,0 GB con offload), lo que limita su uso a equipos con memoria unificada alta.
- No hay informacion sobre sesgos, idiomas soportados, tool calling ni agentes; no debe asumirse su disponibilidad.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterado puede incumplir politicas de plataformas o normativas sectoriales; conviene revisar el uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bulletshimeji/Qwen4-35B-A3B-OBLITERATED-oQ8e-mtp
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Dataset de evaluacion de refusal: https://huggingface.co/datasets/MultiverseComputingCAI/llm-refusal-evaluation
- Checkpoint stock de comparacion: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
