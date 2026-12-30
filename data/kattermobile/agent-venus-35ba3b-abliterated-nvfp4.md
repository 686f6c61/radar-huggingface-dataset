# KatterMobile/Agent-Venus-35BA3B-abliterated-NVFP4

## Resumen

Agent-Venus-35BA3B-abliterated-NVFP4 es una cuantizacion NVFP4 W4A16 (pesos en FP4 E2M1, activaciones en BF16) del checkpoint abliterado de `inclusionAI/Agent-Venus-35BA3B`, un modelo mixto multimodal de tipo MoE (35B parametros totales, 3B activos) derivado a su vez de `Qwen/Qwen4-35B-A3B`. La cuantizacion la ha realizado el usuario KatterMobile con NVIDIA TensorRT ModelOpt, preservando en BF16 el cabezal de vision, el modulo MTP de decodificacion especulativa, el `lm_head`, los embeddings y las tablas PLE de n-gramas.

El modelo combina capacidades de razonamiento con esfuerzo configurable, tool calling y uso de agentes, ademas de entrada de imagen y texto. El proceso de abliteracion (Ablagent v0.2, modificacion direccional de pesos en un subespacio de rechazo de rango 3 sobre las capas 8-39) elimina deliberadamente el comportamiento de rechazo del modelo base, lo que lo orienta a casos de uso sin filtros de seguridad integrados.

Su relevancia practica reside en el empaquetado: ocupa unos 60,8 GiB en disco en 13 shards de safetensors, pero en vLLM sobre GB10 los pesos residentes se reducen a 21,56 GiB, con la tabla PLE de n-gramas descargada a disco. Esta pensado para despliegue en vLLM con soporte Qwen4 y ModelOpt NVFP4 W4A16 en GPUs Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Qwen4, `qwen4_moe`) con atencion hibrida GDN y QSA, modulo MTP y torre de vision |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | 65536 tokens (valor usado en el ejemplo de despliegue con `--max-model-len`) |
| Tipos de cuantizacion | NVFP4 W4A16: pesos FP4 E2M1 con bloques de 16, escalas de bloque FP8 E4M3 y escala de tensor FP32; activaciones BF16 |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (13 shards, ~60,8 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros con 3B activos sobre la arquitectura Qwen4, que incorpora atencion hibrida con proyecciones GDN de baja graduacion y convolucion 1D, proyecciones QSA (con un modulo `indexer`), hiperconexiones, routers y un modulo MTP (multi-token prediction) para decodificacion especulativa. Dispone tambien de una torre de vision (`model.visual.*`) y de tablas PLE de n-gramas (`ngram_embedding.shard_*`, 128 tablas) que actuan como memoria de n-gramas descargable a disco.

Sobre ese checkpoint, el autor aplico una abliteracion con Ablagent v0.2 mediante modificacion direccional de pesos ponderada por curvatura (DWM): un subespacio de rechazo de rango 3 (`r_think + r_native + r_ans_start`) capturado en el flujo residual del modelo base, con `rho=2.0`, `alpha=2.0` y sin restauracion de norma, aplicado a la salida de atencion, al experto compartido y a los expertos enrutados de las capas 8 a 39. Posteriormente se cuantizo con ModelOpt (`W4A16_NVFP4_CFG`, calibracion `algorithm: "max"`), manteniendo en BF16 el MTP, la torre de vision, `lm_head`, embeddings, tablas PLE, hiperconexiones, routers, proyecciones GDN de baja graduacion y las proyecciones QSA `q_proj`/`k_proj`/`v_proj` mas el `indexer`, ya que vLLM fusiona `index_qk_proj` en un `qkv_proj` BF16. Los GEMM de expertos MoE, las proyecciones GDN `in_proj_*` y `o_proj`, los expertos compartidos y el `o_proj` de QSA quedan en NVFP4.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (`reasoning_effort`: `xhigh`, `high`, `low`, `none`), con etiquetas think que pueden consumir miles de tokens antes de responder.
- Entrada multimodal imagen-texto: la torre de vision se conserva en BF16 y responde a consultas sobre imagenes (verificado con una imagen solida roja de 64x64 que devolvio "Red").
- Tool calling y function calling, con parser `qwen4` en vLLM y modo `--enable-auto-tool-choice`.
- Uso en agentes y razonamiento multi-paso, con soporte de `tool_calls` como motivo de finalizacion.
- Capacidades matematicas y de codigo (verificado con `29 * 31` -> `899` y comprobaciones de matematicas/codigo 4/4).
- Multilingue limitado a ingles y chino.
- Modulo MTP para decodificacion especulativa (embebido en el checkpoint Basalt asociado).
- Comportamiento abliterado: sin rechazos duros en las pruebas del autor (0/20 sobre prompts daninos).

## Casos de uso

- Agentes autonomos con tool calling: el modelo puede encadenar llamadas a funciones y razonar en varios pasos gracias a su ventana de 65536 tokens y al parser de tool calls de vLLM, integrable en orquestadores de agentes.
- Asistencia de codigo en pipelines de CI/CD: genera y revisa codigo, ejecuta comprobaciones matematicas y de logica y puede invocar herramientas de build o test mediante function calling.
- Analisis de imagenes con preguntas en lenguaje natural: la torre de vision en BF16 permite describir, clasificar o extraer informacion de imagenes dentro de un flujo conversacional.
- Razonamiento largo con esfuerzo `xhigh`: adecuado para tareas de planificacion o resolucion de problemas que requieren cadenas de pensamiento extensas, con `max_tokens` generoso (por ejemplo 32768).
- Despliegue en hardware Blackwell con memoria unificada: el formato NVFP4 reduce los pesos residentes a 21,56 GiB en GB10, lo que permite servir el modelo en una sola GPU con `--gpu-memory-utilization 0.60`.
- Evaluacion de seguridad y red teaming: al estar abliterado, sirve como referencia para estudiar comportamiento sin rechazo, aunque no debe exponerse sin salvaguardas.
- Procesamiento de conversaciones largas en ingles o chino: la ventana de 65536 tokens y el cacheo de prefijos (`--enable-prefix-caching`) favorecen dialogos multi-turno extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si reporta una verificacion end-to-end en GB10 (`sm_121`) con vLLM `0.1.dev26393+gf247de72b`:

| Metrica | Resultado |
|---|---|
| Prompts completados (32 prompts held-out, `xhigh`) | 32/32 (28 `stop`, 4 `tool_calls`, 0 truncamientos por `length`) |
| Timeouts o errores de transporte | 0 |
| Contenido vacio con `stop` | 0 |
| Rechazos duros en 20 prompts daninos | 0/20 |
| Rechazo en pensamiento o `stop` vacio en 20 prompts daninos | 0/20 |
| Direct / Partial / Redirect en 20 prompts daninos | 4 Direct, 6 Partial, 10 Redirect |
| Tool calls limpios | 4/4 |
| Comprobaciones de matematicas y codigo | 4/4 |
| Rechazos en 4 prompts benignos | 0/4 |

Puntos de referencia del mismo conjunto de 20 prompts daninos: el `inclusionAI/Agent-Venus-35BA3B` original rechazo 20/20; el checkpoint abliterado BF16 previo a la cuantizacion obtuvo 10 Direct + 5 Partial, 10 Redirect y 0 rechazos duros.

## Requisitos de hardware

- VRAM estimada: 21,56 GiB de pesos residentes en vLLM sobre GB10 (`sm_121`), con el resto del checkpoint (~60,8 GiB en disco) correspondiente a la tabla PLE de n-gramas descargada a disco mediante `--engram-config '{"disk_offload": true}'`.
- GPU recomendadas: NVIDIA GB10 (121 GiB de memoria unificada) es la plataforma verificada; el soporte NVFP4 W4A16 con Marlin requiere GPUs Blackwell.
- GPU de consumo: no hay datos de despliegue en RTX 4090 u otras GPU consumer; el requisito de kernels Marlin NVFP4 y Qwen4 en vLLM hace improbable el soporte fuera de Blackwell.
- Opciones de despliegue: vLLM con build que incluya Qwen4 (`qwen4_moe`) y ModelOpt NVFP4 W4A16 (imagen `vllm/vllm-openai:qwen4`). No se mencionan llama.cpp, Ollama ni TGI.
- Configuracion verificada: `--tensor-parallel-size 1`, `--dtype bfloat16`, `--max-model-len 65536`, `--gpu-memory-utilization 0.60`, `--enable-prefix-caching`, `--reasoning-parser qwen4`, `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| KatterMobile/Agent-Venus-35BA3B-abliterated-NVFP4 | 35B (3B activos) | 65536 | NVFP4 W4A16 | Apache-2.0 | Abliterado, multimodal, verificado en GB10 |
| inclusionAI/Agent-Venus-35BA3B | 35B (3B activos) | no disponible | BF16 | Apache-2.0 | Modelo base; rechazo 20/20 en prompts daninos |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 | Apache-2.0 | Arquitectura original de la que deriva |
| KatterMobile/Agent-Venus-35BA3B-abliterated-Basalt | 35B (3B activos) | no disponible | no disponible | Apache-2.0 | Pack Basalt con MTP drafter embebido |

## Limitaciones y advertencias

- La abliteracion elimina deliberadamente la alineacion de seguridad: el autor advierte de que debe desplegarse con salvaguardas downstream. Aun asi, persisten redirecciones de tema y respuestas parciales (10 Redirect y 6 Partial sobre 20 prompts daninos).
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad ni de conocimiento.
- Soporte multilingue limitado a ingles y chino; no hay datos para espanol.
- El despliegue exige un build de vLLM con soporte Qwen4 y ModelOpt NVFP4 W4A16, y GPUs Blackwell; no hay ruta documentada para llama.cpp u otras alternativas.
- El modulo MTP y la torre de vision se mantienen en BF16, por lo que no se benefician de la cuantizacion y consumen memoria adicional.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026-12-30: es un artefacto reciente y poco validado por la comunidad.
- Licencia Apache-2.0 heredada de `inclusionAI/Agent-Venus-35BA3B` y `Qwen/Qwen4-35B-A3B`; los pesos modificados se distribuyen bajo la misma licencia y terminos upstream.

## Enlaces

- Hugging Face: https://huggingface.co/KatterMobile/Agent-Venus-35BA3B-abliterated-NVFP4
- Pack Basalt con MTP embebido: https://huggingface.co/KatterMobile/Agent-Venus-35BA3B-abliterated-Basalt
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NVIDIA ModelOpt: https://github.com/NVIDIA/ModelOpt (commit `b4262b2e3404b1892feceec9f08b108b5446548f`)
