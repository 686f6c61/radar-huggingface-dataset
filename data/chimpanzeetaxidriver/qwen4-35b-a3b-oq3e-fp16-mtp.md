# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-fp16-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, desarrollada por el usuario chimpanzeetaxidriver mediante la herramienta oQ (oMLX v0.8.5). Se trata de un checkpoint de 56.823 millones de parametros logicos almacenado en aproximadamente 29,6 GiB, con una media efectiva de 4,470 bits por peso (4,171 excluyendo la tabla de embeddings N-gram). El modelo base es un MoE multimodal de Qwen con 35.000 millones de parametros en el language model y aproximadamente 3.000 millones activos por token.

La relevancia de esta ficha radica en que muestra una estrategia de cuantizacion mixta orientada a preservar la calidad en las capas sensibles (vision, cabeza MTP, embeddings N-gram) mientras se comprime agresivamente el cuerpo del transformer a 3 bits afines. El resultado es un checkpoint que cabe en hardware de consumo de gama alta (24-32 GB de memoria unificada) manteniendo componentes en FP16/FP32 donde la precision es critica.

El modelo esta pensado para inferencia en Apple Silicon mediante MLX, con soporte de pipeline image-text-to-text, decodificacion especulativa mediante cabeza MTP y requisito de Trust Remote Code por el tokenizer y el chat template implementados en Python dentro del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (vision + lenguaje) con cabeza MTP, formato MLX |
| Parametros totales | 56.823.261.843 (logicos, incluyendo N-gram embedding) |
| Parametros activos | aproximadamente 3.000 millones (dato del nombre del modelo base, no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3/4/5/6/8 bits (grupo 64 o 128), FP16, FP32, N-gram affine 4-bit grupo 32; media 4,470 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidades multimodales (image-text-to-text), segun los tags del repositorio. Esta version concreta no ha sido reentrenada: es una cuantizacion del checkpoint original realizada con oQ (oMLX v0.8.5), que aplica precision mixta por tensor segun su sensibilidad. El desglose de almacenamiento es el siguiente: language model 35,038B en 16,677 GB, N-gram embedding 20,480B en 12,800 GB, vision 0,447B en 1,786 GB y cabeza MTP 0,859B en 0,485 GB.

La distribucion de bits revela la estrategia: el 56,7% de los pesos logicos (32,212B) se almacena en affine 3-bit grupo 64 (3,50 bits efectivos), mientras que los embeddings N-gram de 20,48B se mantienen en affine 4-bit grupo 32 (5,00 bits efectivos). Los componentes de vision (0,447B) y la cabeza MTP (0,859B) se conservan en FP32/FP16 para preservar precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica destacable es la inclusion de una cabeza MTP (multi-token prediction) de 0,859B parametros, que habilita decodificacion especulativa para acelerar la generacion. El sufijo "oQ3e" indica cuantizacion mixta oQ con 3 bits como base, y "fp16" hace referencia a los componentes preservados en media precision.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas, no verificadas en esta ficha).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con modulo de vision de 0,447B parametros.
- Decodificacion especulativa mediante cabeza MTP, orientada a reducir latencia en generacion autoregresiva.
- Arquitectura MoE con aproximadamente 3.000 millones de parametros activos, lo que reduce el coste computacional por token.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint de 29,6 GiB cabe en equipos con 32 GB o mas de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max), permitiendo ejecutar un MoE multimodal de 35B sin GPU dedicada.
- Asistentes multimodales en escritorio: el modulo de vision en FP32 (1,664 GiB) permite procesar imagenes junto a texto en aplicaciones de escritorio mediante MLX, con calidad de vision preservada frente a la compresion del cuerpo del transformer.
- Prototipado de agentes con tool calling: si el modelo base hereda las capacidades de function calling de Qwen, esta version permite probar flujos de agentes en local antes de desplegar en infraestructura cloud; no obstante, dicha capacidad no esta confirmada en la model card.
- Generacion aumentada por recuperacion (RAG) en local: la ventana de contexto del modelo base (no disponible) y la compresion a 3 bits del language model permiten montar pipelines RAG con privacidad total de datos.
- Evaluacion de tecnicas de cuantizacion mixta: el checkpoint sirve como referencia para investigadores que comparan la perdida de calidad de oQ frente a otras estrategias (GGUF Q4_K_M, AWQ, GPTQ) en modelos MoE multimodales.
- Decodificacion especulativa en produccion: la cabeza MTP de 0,859B puede aprovecharse en frameworks que soporten multi-token prediction para aumentar el throughput en servidores MLX.
- Fine-tuning ligero o LoRA sobre la version cuantizada: no recomendado por la perdida de precision en 3 bits, pero util para experimentos de adaptacion con adaptadores de bajo rango sobre las capas en 8 bits y FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 29,6 GiB de pesos mas overhead de activaciones y cache KV; se recomienda un minimo de 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con 32 GB o mas (M2 Max, M3 Max, M4 Max, M2 Ultra, M3 Ultra). No es compatible con CUDA de forma nativa por el formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta; en GPUs NVIDIA consumer (RTX 4090 con 24 GB) no cabe sin offloading, y el formato MLX no es directamente ejecutable en CUDA.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm y mlx-vlm para inferencia; no hay soporte confirmado para vLLM, llama.cpp, Ollama o TGI con este checkpoint.
- Latencia y throughput: no disponibles. La cabeza MTP sugiere mejoras por decodificacion especulativa, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-fp16-mtp (este) | 56,8B logicos (35B LM + 20,5B N-gram) | no disponible | apache-2.0 | safetensors MLX | Cuantizacion mixta 4,47 bits/peso, vision + MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B LM (3B activos) | no disponible | apache-2.0 | safetensors | Checkpoint original en BF16/FP16, mayor huella de memoria |
| Alternativas GGUF del mismo base | 35B LM | no disponible | apache-2.0 | GGUF | Ejecutables en llama.cpp/Ollama, sin modulo MTP nativo en MLX |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el chat template ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita el codigo antes de cargarlo.
- Cuantizacion agresiva: el 56,7% de los pesos esta en 3 bits afines, lo que puede degradar tareas de razonamiento complejo, matematicas o generacion de codigo frente al modelo base en BF16.
- Formato exclusivo MLX: no es portable a CUDA, ROCm ni CPU sin conversion, lo que limita su uso a ecosistema Apple.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingue sin validacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de Trust Remote Code y la ausencia de garantias del autor de la cuantizacion deben tenerse en cuenta en produccion.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion a 3 bits puede incrementarlo en tareas de recuperacion de hechos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la perdida de calidad respecto al checkpoint original, por lo que se recomienda evaluacion propia antes de desplegar.
- Modelo con muy pocas descargas (113) y sin likes: no hay validacion comunitaria que respalde la calidad de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
