# bit-limit/Qwen4-35B-A3B-BitLimit-3bpw

## Resumen

Qwen4-35B-A3B-BitLimit-3bpw es una version cuantizada a 2.999 bits por peso (bpw) del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario bit-limit el 27 de diciembre de 2026 bajo licencia Apache 2.0. El modelo base es un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos, con ventana de contexto de 256K, vision multimodal, razonamiento y tool calling. Esta version comprime el cuerpo transformer a 11,70 GiB, con una huella total en GPU de 15,18 GiB.

La cuantizacion emplea el formato propietario BitLimit, que requiere un plugin externo de vLLM (bitlimit-inference) para cargar los pesos. El repositorio no incluye la tabla PLE de n-gramas de 38,15 GiB del modelo base, que se monta en RAM del host o NVMe en tiempo de carga y no ocupa VRAM. Segun la model card, el modelo alcanza una paridad casi total con la version FP8 (8,42 bpw) en benchmarks de agentes, codigo, multimodal y escritorio.

Su relevancia radica en que permite desplegar un MoE de 35B con vision y contexto de 256K en GPUs de consumo o de gama media con 16-24 GB de VRAM, con una perdida de rendimiento inferior al 1% en la mayoria de benchmarks frente a FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder (ViT) y tabla PLE de n-gramas |
| Parametros totales | 35B (modelo base); 5.029.804.755 parametros en pesos completos del repo segun metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BitLimit a 2.999 bpw (expertos MoE en ~2.999 bpw, proyecciones densas cuantizadas; embeddings, lm_head, norms, gates y ViT en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere plugin bitlimit-inference para vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos: 40 capas con 256 expertos enrutados y un tronco denso con 249 proyecciones. Incorpora un encoder de vision (ViT) para entrada image-text-to-text y una tabla PLE (Probabilistic Lexicon Embedding) de n-gramas de 38,15 GiB que el repositorio base mantiene en el host. Esta version cuantizada conserva el ViT, los embeddings, el lm_head, las normas, las compuertas de enrutamiento y las conexiones HyperConn en BF16, y comprime unicamente los expertos MoE (10,80 GiB) y las proyecciones densas (0,90 GiB).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion del corpus ni si hubo fases de RLHF o DPO. La cuantizacion BitLimit se aplica tras el entrenamiento y no modifica la arquitectura. El modelo requiere un plugin de vLLM que gestiona la carga de los pesos cuantizados y el montaje automatico de la tabla PLE desde el repositorio base o desde una ruta local.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`reasoning_effort=high` en evaluacion).
- Generacion de codigo y resolucion de tareas de ingenieria de software (evaluado en DeepSWE v1.1).
- Razonamiento multimodal image-text-to-text mediante el encoder ViT integrado.
- Tool calling y function calling, con parser `qwen4` habilitado en vLLM y auto-seleccion de herramientas.
- Soporte para agentes y razonamiento multi-paso, con parser de razonamiento `qwen4`.
- Capacidades de escritorio y automatizacion de entorno (evaluado en OSWorld-V2.1).
- Multilingue: no se especifican los idiomas disponibles.
- Modo thinking y parser de razonamiento: la model card menciona etiquetas think compatibles con vLLM.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de 256K tokens, suficiente para mantener historial largo de incidencias y documentacion de producto en una misma sesion, con tool calling para consultar APIs internas.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD o en asistentes IDE con tool calling y parser qwen4, y su huella de 15,18 GiB permite autodespliegue en GPUs de 24 GB sin depender de infraestructura en la nube.
- Agentes de automatizacion de escritorio: la evaluacion en OSWorld-V2.1 (34,89%) indica capacidad para operar interfaces, de modo que puede usarse en flujos de tareas repetitivas de escritorio con supervisacion humana.
- Analisis de documentos con imagenes: el pipeline image-text-to-text y la ventana de 256K permiten procesar capturas, graficos y paginas escaneadas junto con texto largo, por ejemplo en revisiones de facturas o informes.
- Asistentes de investigacion y sintesis: el razonamiento multi-paso y el modo de esfuerzo alto se adaptan a tareas de extraccion de hechos, comparativas tecnicas y generacion de resumenes extensos sobre corpus de hasta 256K tokens.
- Despliegue en entornos con RAM limitada: el montaje de la tabla PLE en NVMe (`disk_offload`) permite ejecutar el modelo en maquinas con poca RAM de host conservando solo 15,18 GiB de pesos en GPU.
- Evaluacion y benchmarking de tecnicas de cuantizacion: el repositorio agrupa comparativas frente a FP8 y NVFP4 en benchmarks de agentes, util para investigadores que estudian el compromiso precision-rendimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos bajo configuracion unificada (`vllm serve`, KV cache en bfloat16, contexto 256K, `reasoning_effort=high`, temperature 1.0, top_p 0.95, top_k 20):

| Modelo | Precision efectiva | MMMU-Pro (1.730) | GDPval-AA (220) | WorkBuddy (260) | DeepSWE v1.1 (113) | OSWorld-V2.1 (78) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B-FP8 | 8,42 bpw | 74,97% | 72,73% | 60,06% | 47,79% | 30,28% |
| nvidia/Qwen4-35B-A3B-NVFP4 | 5,10 bpw | 75,14% | no disponible | 61,97% | 46,90% | no disponible |
| bit-limit/Qwen4-35B-A3B-BitLimit-3bpw | 2,999 bpw | 74,22% | 71,82% | 59,51% | 46,90% | 34,89% |

La diferencia frente a FP8 es de 0,75 puntos en MMMU-Pro, 0,91 en GDPval-AA, 0,55 en WorkBuddy y 0,89 en DeepSWE v1.1; en OSWorld-V2.1 la version cuantizada obtiene 4,61 puntos mas.

## Requisitos de hardware

- VRAM para inferencia: 15,18 GiB de pesos en GPU (11,70 GiB de cuerpo cuantizado + 3,48 GiB de embeddings, lm_head, normas y ViT en BF16), mas KV cache segun longitud de contexto.
- Tabla PLE: 38,15 GiB en RAM del host o en NVMe; no consume VRAM. En maquinas con poca RAM se usa `--ple-mode disk_nvme` o `--engram-config '{"disk_offload": true}'`.
- GPUs recomendadas: A100 40/80 GB, H100 para despliegues de produccion con contexto completo; RTX 4090 (24 GB) o RTX 5090 son suficientes para los pesos y contexto moderado.
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090, RTX 5090) con contexto reducido; en GPUs de 16 GB solo con contextos muy cortos y KV cache reducido.
- Opciones de despliegue: vLLM con el plugin bitlimit-inference (`bitlimit-serve` o `vllm serve` con `--trust-remote-code`), sin soporte conocido para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Precision | Parametros | Contexto | Licencia | MMMU-Pro | WorkBuddy | OSWorld-V2.1 |
|---|---|---|---:|---|---:|---:|---:|
| bit-limit/Qwen4-35B-A3B-BitLimit-3bpw | 2,999 bpw | 35B / 3B activos | 256K | Apache 2.0 | 74,22% | 59,51% | 34,89% |
| Qwen/Qwen4-35B-A3B-FP8 | 8,42 bpw | 35B / 3B activos | 256K | Apache 2.0 | 74,97% | 60,06% | 30,28% |
| nvidia/Qwen4-35B-A3B-NVFP4 | 5,10 bpw | 35B / 3B activos | 256K | Apache 2.0 (probable, no confirmado) | 75,14% | 61,97% | no disponible |

La version BitLimit ocupa aproximadamente un tercio de los bits por peso de FP8 y un 59% de NVFP4, con rendimiento comparable y mejor resultado en OSWorld-V2.1.

## Limitaciones y advertencias

- La cuantizacion de expertos MoE a ~2.999 bpw puede degradar tareas fuera de los benchmarks publicados; se recomienda validar en el dominio especifico antes de produccion.
- El modelo requiere el plugin bitlimit-inference y `--trust-remote-code`; no es compatible con vLLM estandar sin el plugin ni con otros motores de inferencia.
- La tabla PLE de 38,15 GiB debe estar disponible en RAM del host o NVMe; su ausencia o mal montaje impide la carga.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la model card.
- Idiomas soportados no especificados.
- La licencia Apache 2.0 se hereda del modelo base; no consta ninguna restriccion adicional para uso comercial, aunque conviene revisar la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Datos de fecha en la informacion proporcionada (diciembre de 2026) y de benchmarks sin replicacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bit-limit/Qwen4-35B-A3B-BitLimit-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del plugin: https://github.com/bit-limit/bitlimit-inference
- Modelo FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo NVFP4: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
