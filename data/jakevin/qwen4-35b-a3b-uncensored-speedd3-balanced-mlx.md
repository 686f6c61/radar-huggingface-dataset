# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario Jakevin. Se trata de un derivado "abliterated" (sin rechazos de seguridad) construido a partir de los pesos BF16 oficiales de Qwen4-35B-A3B, pensado para ejecutarse en hardware Apple Silicon mediante la libreria mlx-lm. El modelo conserva la arquitectura MoE original de Qwen4 con 35B parametros nominales y aproximadamente 3B activos por token, e incorpora innovaciones propias de la familia Qwen4 como Gated DeltaNet, QSA (atención con indice) y Hyper-Connections.

La receta de cuantizacion Speed-D3 aplica precision mixta selectiva: los expertos enrutados y compartidos en 4 bits, las proyecciones de atencion y `lm_head` en 6 bits, las capas Hyper-Connections y `embed_tokens` en 8 bits, y la tabla n-gram PLE de 20B en 3 bits. El resultado ocupa 29,6 GB en disco y esta optimizado para ancho de banda de memoria, con un consumo de 2555,7 MB de bytes activos por token.

El modelo esta pensado para investigacion (la propia model card indica "research use only") y su interes principal reside en la combinacion de cuantizacion agresiva con preservacion de calidad (PPL de 7,52 frente a 7,28 de referencia) y velocidad de decodificacion en un Apple M4 Pro. No obstante, no se han publicado benchmarks estandar de capacidades ni resultados de evaluacion mas alla de las metricas de fidelidad de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, QSA y Hyper-Connections (familia Qwen4) |
| Parametros totales | 55.518.002.048 (55,5B segun safetensors; nomenclatura comercial 35B-A3B) |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B) |
| Longitud de contexto | No disponible (la model card menciona decodificacion verificada con presupuesto QSA >2048 tokens, pero no especifica la ventana maxima) |
| Tipos de cuantizacion | Mixta: 3 bits (tabla PLE), 4 bits (expertos enrutados y compartidos), 6 bits (proyecciones de atencion y lm_head), 8 bits (Hyper-Connections, embed_tokens), BF16/F32 (routers, norms, conv1d, indexer QSA); group_size=64, mode=affine |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con mecanismos hibridos: Gated DeltaNet (una variante de atencion lineal con estado recurrente), QSA (atencion con indice para contexto largo) y Hyper-Connections (conexiones residuales mejoradas). La model card de esta cuantizacion no detalla el dataset de entrenamiento original ni si hubo fases de RLHF o DPO; esa informacion corresponderia al modelo base Qwen/Qwen4-35B-A3B, no reproducida aqui.

La innovacion tecnica de esta ficha es la receta de cuantizacion Speed-D3, que asigna precision de forma selectiva por tipo de capa para minimizar el ancho de banda de memoria sin degradar en exceso la calidad. La tabla n-gram PLE de 20B se reduce a 3 bits (8,96 GB frente a 11,52 GB en 4 bits), lo que supone un ahorro significativo de disco. Ademas, el autor aplica abliteration con alpha=1,5 sobre la capa L20 usando el mismo overlay BF16 que el modelo base sin censura, lo que reduce los rechazos de seguridad. La model card reporta 0 de 32 rechazos ante peticiones daninas en una prueba puntual con thinking desactivado y decodificacion greedy.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso y modo thinking (la model card menciona pruebas con thinking desactivado).
- Procesamiento de contexto largo mediante QSA (verificado con presupuesto de decodificacion >2048 tokens).
- Cuantizacion de pesos que permite ejecucion en memoria unificada de Apple Silicon.
- Reduccion de rechazos de seguridad (abliterated), orientada a investigacion.
- No incluye torre de vision ni MTP (la model card indica "text-only: no MTP or vision tower").
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el caracter abliterated permite estudiar el comportamiento del modelo ante peticiones que normalmente serian rechazadas, en un entorno controlado de laboratorio.
- Despliegue local en Apple Silicon: con 29,6 GB en disco y 30,61 GB de memoria pico en MLX, es viable en un Mac con memoria unificada de 36 GB o superior para prototipos y demos.
- Generacion de texto en ingles y chino: util para tareas de redaccion, resumen o traduccion bidireccional en esos dos idiomas.
- Experimentacion con cuantizacion mixta: la receta Speed-D3 sirve como referencia para estudiar el impacto de precisiones selectivas en modelos MoE.
- Evaluacion de contexto largo: el soporte QSA permite probar tareas de recuperacion de informacion en ventanas de varios miles de tokens.
- Desarrollo de asistentes conversacionales sin filtros: para entornos de investigacion donde se requiere estudiar respuestas sin capas de rechazo.
- Benchmarking de rendimiento en hardware Apple: las metricas de prefill (656 tok/s) y decode (43,75 tok/s) sirven para comparar configuraciones de mlx-lm.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo se publican metricas de fidelidad de cuantizacion y rendimiento en Apple M4 Pro:

| Metrica | Valor |
|---|---|
| Tamano en disco | 29,610 GB |
| Bytes activos por token | 2555,7 MB |
| Memoria pico MLX | 30,61 GB |
| Tiempo de primera carga | 8,46 s |
| Perplejidad (WikiText-2, chunks 0-19) | 7,5229 |
| KL medio frente a referencia | 0,101258 |
| Coincidencia Top-1 | 86,39% |
| Prefill (512 tokens) | 656,11 tok/s |
| Decodificacion (128 tokens) | 43,75 tok/s |
| Prueba de contexto largo | Superada (QSA >2048 tokens) |

No se han publicado resultados de benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 32 GB para inferencia (memoria pico medida de 30,61 GB en M4 Pro); se recomienda 36 GB o mas para margen.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M4 Pro segun mediciones del autor); no se documenta compatibilidad con GPU NVIDIA.
- Cabe en GPU consumer: solo en equipos Apple Silicon con suficiente memoria unificada; no aplica a GPUs discretas convencionales por el formato MLX.
- Opciones de despliegue: mlx-lm (libreria indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 656,11 tok/s y decode de 43,75 tok/s medidos en Apple M4 Pro con mlx-lm estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX (este) | 55,5B totales / ~3B activos | No disponible | PPL 7,52; decode 43,75 tok/s en M4 Pro | Apache-2.0 | MLX, Hugging Face |
| Jakevin/Qwen4-35B-A3B-uncensored-MLX (base de este) | 55,5B totales / ~3B activos | No disponible | No disponible | Apache-2.0 | MLX, Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales / ~3B activos | No disponible | No disponible en esta informacion | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los rechazos de seguridad se han reducido deliberadamente (0/32 en la prueba del autor), lo que implica riesgo de generar contenido danino; la model card lo restringe a uso de investigacion.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion; se desconoce el comportamiento en dominios sensibles.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano ni de otros idiomas.
- La cuantizacion agresiva (3-4 bits en componentes clave) puede degradar la calidad frente al modelo BF16 original; la coincidencia Top-1 del 86,39% indica divergencia respecto a la referencia.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a ecosistemas CUDA sin conversion.
- No incluye torre de vision ni MTP, por lo que carece de capacidades multimodales.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin filtros de seguridad conlleva riesgos legales y reputacionales que deben evaluarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Modelo base (uncensored MLX): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
